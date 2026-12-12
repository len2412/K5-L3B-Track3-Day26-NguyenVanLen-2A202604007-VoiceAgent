# Kiến trúc Trợ lý Lab 26

## Phạm vi

Trợ lý giúp học viên Track 3A và 3B hỏi bằng tiếng Việt về cách làm, đánh giá và nộp bài
Lab 26. FAQ có 18 mục tổng hợp từ README, checkpoints, hướng dẫn nộp bài, quy định và rubric
của đề bài.

```mermaid
flowchart LR
    MIC[Micro trên trình duyệt] --> IN[WebRTC nhận PCM]
    IN --> STT[STT OpenRouter]
    IN --> VAD[Silero VAD và Smart Turn]
    VAD --> STT
    STT --> U[Ghép lượt người dùng]
    U --> LLM[LLM OpenRouter]
    LLM <--> KB[search_knowledge và FAQ]
    LLM --> TTS[TTS OpenRouter]
    TTS --> OUT[WebRTC phát âm thanh]
    U -.-> LOG[Transcript JSONL cục bộ]
    OUT -.-> LOG
```

Silero phát hiện lúc có tiếng nói và kết thúc đoạn âm thanh. Pipecat gửi đoạn WAV tới STT,
ghép kết quả thành câu hỏi rồi gọi LLM. LLM gọi công cụ tìm trong FAQ. TTS trả luồng PCM
mono 24 kHz về trình duyệt. Transcript ghi câu nhận dạng và phần bot đã nói theo phiên.

## Thành phần

| Thành phần | Provider và model | Thiết lập |
| --- | --- | --- |
| Transport | Pipecat Small WebRTC | Localhost cổng 7860 mặc định, micro và loa trên `/client` |
| STT | OpenRouter, `openai/whisper-large-v3-turbo` | Tiếng Việt `vi`, WAV theo đoạn |
| LLM | OpenRouter, `openai/gpt-4.1-mini` | Temperature 0.3, tối đa 300 token, function calling |
| TTS | OpenRouter, `elevenlabs/eleven-flash-v2.5` | Giọng `EXAVITQu4vr4xnSDxMaL`, tiếng Việt, tốc độ 1.0 |
| VAD và ngắt lời | Silero VAD, Smart Turn | Im lặng 0.65 giây, confidence 0.7, cho phép ngắt lời |
| Knowledge base | 18 mục Markdown | `KB_TOP_K=3`, `KB_MIN_SCORE=0.2` |

Dùng chung `OPENROUTER_API_KEY`. Cả ba dịch vụ dùng cùng endpoint gốc nhưng có đường dẫn
riêng cho chat, transcription và speech. STT dùng adapter Pipecat tương thích OpenAI. LLM
dùng adapter OpenRouter của Pipecat. TTS chuyển byte PCM thành frame Pipecat để phát từng phần.

## Grounding và dữ liệu

Ở lượt người dùng mới, adapter OpenRouter đặt `tool_choice=required` cho `search_knowledge`.
Sau khi có kết quả, LLM có thể trả lời dựa trên FAQ. Tool so khớp
unigram và bigram có trọng số IDF sau khi bỏ dấu tiếng Việt, ưu tiên tiêu đề và bỏ các kết
quả dưới ngưỡng. Nếu truy vấn viết lại không khớp, tool thử lại bằng câu STT gốc của lượt đó.
Khi tool trả `found=false` hoặc các mục gợi ý không trả lời đúng câu hỏi,
bot dùng lời từ chối ngắn. Câu nhận dạng mơ hồ thì bot có thể hỏi lại.

Khóa nằm trong `.env` cục bộ. Repo loại trừ `.env`, âm thanh thử và nhật ký phiên. Báo
cáo chỉ trích các lượt thử phục vụ đánh giá. Câu hỏi và phần trả lời đi qua OpenRouter.

## Thí nghiệm tuning

Cùng năm câu được phát lại qua WebRTC ở mỗi cấu hình, theo thứ tự 3, 7, 13, 16 và 19
trong bộ eval. Hai mốc đo là lúc kết thúc frame tiếng nói đầu vào và lúc máy khách nhận
frame đầu tiên có tiếng bot. Kết quả là latency trên đường WebRTC cục bộ, gồm cả thời gian
gọi OpenRouter. Phiên thử dùng clip tiếng Việt tạo bằng Microsoft MAI Voice qua OpenRouter.

| `VAD_STOP_SECS` | Latency trung bình | Lượt bot bị cắt ngoài dự kiến | Đúng theo FAQ hoặc từ chối đúng |
| --- | ---: | ---: | ---: |
| 0.20 giây | 5.28 giây | 0 | 4/5 |
| 0.45 giây | 5.29 giây | 0 | 4/5 |
| 0.65 giây | 5.76 giây | 0 | 5/5 |

Chọn 0.65 giây vì đây là cấu hình trả lời đúng cả năm câu trong mẫu, với mức tăng trung
bình 0.48 giây so với 0.20. Câu về video demo vẫn có từ bị nhận dạng sai ở cả ba lượt,
nên mẫu nhỏ này chưa đủ để quy phần cải thiện cho riêng VAD. Ba dòng trên đo trước khi
bắt buộc gọi công cụ bằng `tool_choice`. Xem báo cáo đánh giá cho lần chạy sau bản sửa.

## Hành vi khi gặp lỗi

| Tình huống | Hành vi |
| --- | --- |
| Câu ngoài tài liệu | Gọi công cụ, trả lời rằng tài liệu chưa có thông tin |
| Câu mơ hồ hoặc STT nghe sai | Hỏi lại nếu không xác định được ý. Kiểm tra các trường hợp thực tế trong báo cáo đánh giá |
| Người dùng nói chen | Pipecat gửi frame ngắt lời tới bộ phát hiện lượt và transport ngừng phát âm thanh của lượt trước |
| Key bị từ chối hoặc hết hạn mức | `voice-agent check --online` báo lỗi xác thực hoặc hạn mức. Lỗi TTS được ghi với mã HTTP hoặc loại lỗi kết nối |
| Im lặng | Chờ đầu vào có tiếng nói trước khi gọi STT |

## Tái lập

Môi trường đo là Windows x64, Python 3.12.7, Pipecat 1.18.0, WebRTC qua localhost. Mạng
cần truy cập OpenRouter. Điền key vào `.env`, chạy `voice-agent check --online`,
`voice-agent eval` và `voice-agent run`. Dùng cùng câu hỏi trong mỗi cấu hình. Hỏi hết bộ
câu hỏi ở cấu hình đã chọn rồi đối chiếu với `logs/transcript-*.jsonl`.
