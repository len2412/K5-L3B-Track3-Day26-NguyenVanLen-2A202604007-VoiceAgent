"""Require FAQ lookup before answering a new user turn on OpenRouter."""

from pipecat.services.openrouter.llm import OpenRouterLLMService


class LabOpenRouterLLMService(OpenRouterLLMService):
    def build_chat_completion_params(self, params_from_context):
        params = super().build_chat_completion_params(params_from_context)
        messages = params.get("messages", [])
        if params.get("tools") and messages and messages[-1].get("role") == "user":
            params["tool_choice"] = "required"
        return params
