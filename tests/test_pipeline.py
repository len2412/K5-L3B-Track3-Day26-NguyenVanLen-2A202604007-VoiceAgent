"""Smoke test phần Pipecat: dựng service và context mà không cần mạng hay mic.

Fail ở đây thường do (1) đổi provider mà chưa cập nhật services.py, hoặc
(2) nâng version Pipecat làm đổi API.
"""

from __future__ import annotations

import pytest

from voice_agent.config import load_config
from voice_agent.prompts import build_system_prompt
from voice_agent.services import build_llm, build_stt, build_tts, build_vad
from voice_agent.tools import SEARCH_KNOWLEDGE, knowledge_tool_schema, make_knowledge_handler


def test_bot_module_imports():
    import voice_agent.bot as bot

    assert callable(bot.bot)


@pytest.mark.parametrize(
    ("overrides", "stt_cls", "llm_cls", "tts_cls"),
    [
        ({}, "OpenAISTTService", "OpenAILLMService", "OpenAIRealtimeTTSService"),
        (
            {
                "OPENAI_API_KEY": "",
                "OPENROUTER_API_KEY": "local-test-key",
                "LLM_PROVIDER": "openrouter",
                "STT_PROVIDER": "openrouter",
                "TTS_PROVIDER": "openrouter",
            },
            "OpenAISTTService",
            "LabOpenRouterLLMService",
            "OpenRouterTTSService",
        ),
        (
            {
                "LLM_PROVIDER": "anthropic",
                "ANTHROPIC_API_KEY": "sk-ant-test",
                "STT_PROVIDER": "deepgram",
                "DEEPGRAM_API_KEY": "dg-test",
                "STT_MODEL": "",
                "TTS_PROVIDER": "cartesia",
                "CARTESIA_API_KEY": "ck-test",
                "TTS_MODEL": "",
                "TTS_VOICE": "71a7ad14-091c-4e8e-a314-022ece01c121",
            },
            "DeepgramSTTService",
            "AnthropicLLMService",
            "CartesiaTTSService",
        ),
    ],
)
def test_service_factory(base_env, overrides, stt_cls, llm_cls, tts_cls):
    cfg = load_config({**base_env, **overrides})
    cfg.validate()
    assert type(build_stt(cfg)).__name__ == stt_cls
    assert type(build_llm(cfg, build_system_prompt(cfg))).__name__ == llm_cls
    assert type(build_tts(cfg)).__name__ == tts_cls
    assert build_vad(cfg) is not None


def test_openai_compatible_base_url(base_env):
    cfg = load_config({**base_env, "LLM_BASE_URL": "http://localhost:11434/v1"})
    llm = build_llm(cfg, "x")
    assert "localhost:11434" in str(llm._client.base_url)


def test_openrouter_requires_lookup_for_new_user_turn(base_env):
    cfg = load_config({**base_env, "LLM_PROVIDER": "openrouter", "OPENROUTER_API_KEY": "test"})
    llm = build_llm(cfg, "x")
    context_params = {"tools": [{"type": "function"}], "tool_choice": "auto"}

    user_turn = llm.build_chat_completion_params(
        {**context_params, "messages": [{"role": "user", "content": "Nhóm ba người được không?"}]}
    )
    assert user_turn["tool_choice"] == "required"

    tool_reply = llm.build_chat_completion_params(
        {**context_params, "messages": [{"role": "tool", "content": "Tối đa ba người."}]}
    )
    assert tool_reply["tool_choice"] == "auto"


def test_tool_registers_on_llm(base_env):
    from voice_agent.knowledge import KnowledgeBase

    cfg = load_config(base_env)
    llm = build_llm(cfg, "x")
    kb = KnowledgeBase.from_file(cfg.knowledge_path)
    llm.register_function(SEARCH_KNOWLEDGE, make_knowledge_handler(kb, cfg))
    assert llm.has_function(SEARCH_KNOWLEDGE)
    assert knowledge_tool_schema().name == SEARCH_KNOWLEDGE


async def test_tool_handler_returns_result(base_env):
    from voice_agent.knowledge import KnowledgeBase

    cfg = load_config(base_env)
    kb = KnowledgeBase.from_file(cfg.knowledge_path)
    captured = {}

    class Params:
        arguments = {"query": "câu hỏi"}

        @staticmethod
        async def result_callback(result):
            captured.update(result)

    await make_knowledge_handler(kb, cfg)(Params())
    assert captured["found"] is True


async def test_tool_retries_with_transcript_when_rephrasing_loses_match(base_env):
    from types import SimpleNamespace

    from pipecat.processors.aggregators.llm_context import LLMContext

    from voice_agent.knowledge import KnowledgeBase

    cfg = load_config(base_env)
    kb = KnowledgeBase.from_file(cfg.knowledge_path)
    results = []

    async def capture(result):
        results.append(result)

    await make_knowledge_handler(kb, cfg)(
        SimpleNamespace(
            arguments={"query": "thời tiết"},
            context=LLMContext(messages=[{"role": "user", "content": "câu hỏi"}]),
            result_callback=capture,
        )
    )
    assert results[0]["found"] is True
    assert results[0]["query"] == "câu hỏi"


def test_system_prompt_enforces_voice_and_grounding(base_env):
    prompt = build_system_prompt(load_config({**base_env, "AGENT_NAME": "Mai"}))
    assert "Mai" in prompt
    assert SEARCH_KNOWLEDGE in prompt
    assert "markdown" in prompt
