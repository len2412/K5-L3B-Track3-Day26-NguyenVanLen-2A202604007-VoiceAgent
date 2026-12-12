# Hỏi đáp quy trình Lab 26

Phạm vi là cách làm, đánh giá và nộp bài Day 26 của Track 3A và 3B. Nguồn gồm README.md,
CHECKPOINTS.md, SUBMISSION.md, RULES.md và RUBRIC.md trong repo đề bài.

## Quy mô nhóm và làm cá nhân
Có thể làm một mình hoặc lập nhóm hai đến ba người. Nhóm dùng chung một repository của
trưởng nhóm và từng thành viên ghi phần việc của mình trong TEAM.md.

## Đặt tên repository GitHub
Bài cá nhân dùng mẫu K5-L3A-Track3-Day26-HoTen-MSSV-VoiceAgent hoặc thay L3A bằng L3B
theo lớp. Bài nhóm dùng tên nhóm thay cho họ tên và mã sinh viên. Viết họ tên và tên nhóm
không dấu, không khoảng trắng. Tên sai mẫu bị trừ năm điểm.

## Hạn nộp và gia hạn
Hạn nộp là 23 giờ 59 phút ngày làm lab theo giờ Việt Nam. Coach có thể gia hạn tối đa 48 giờ.

## Nộp bài trên LMS
Mỗi học viên tự nộp đường dẫn repository trên LMS. Người làm nhóm cũng nộp riêng trên
tài khoản của mình, cùng một đường dẫn với các thành viên khác.

## Nội dung và thông tin cần khai trong file TEAM.md
Bài nhóm điền tên nhóm, lớp, họ tên và mã sinh viên từng thành viên. Mỗi thành viên ghi
phần việc, commit hoặc file chính và điều đã học được. Bài cá nhân không cần điền file này.

## Chạy baseline và hỏi thử
Ở CP1, chạy voice-agent check --online rồi voice-agent run. Mở localhost cổng 7860,
đường dẫn /client, kết nối và cấp quyền micro. Hỏi thử năm câu và ghi các vấn đề quan sát được.

## Số mục và nguồn của knowledge base
Knowledge base phải có ít nhất 15 mục dựa trên tài liệu thật của chủ đề đã chọn. Mỗi mục
trong knowledge/faq.md có một tiêu đề Markdown cấp hai và nội dung trả lời bên dưới.

## Bộ câu hỏi eval và câu ngoài phạm vi
File eval/questions.json phải có ít nhất 15 câu, gồm ít nhất ba câu ngoài phạm vi với
expect bằng null. Các câu nên dùng cách nói tự nhiên, từ đồng nghĩa hoặc chữ không dấu
để khác với tiêu đề trong knowledge base.

## Điểm retrieval offline
Chạy voice-agent eval để đo tỉ lệ tìm đúng mục hoặc từ chối đúng. Mức yêu cầu là 80 phần trăm.
Phép kiểm tra này dùng câu hỏi dạng văn bản và không cần micro hay API key.

## Số cấu hình tuning và câu hỏi lặp lại
Thử tối thiểu ba cấu hình và dùng cùng ít nhất năm câu cho mỗi cấu hình. Có thể điều chỉnh
VAD, model, giọng đọc hoặc giới hạn token. Ghi kết quả và lý do chọn cấu hình ở mục bốn
trong ARCHITECTURE.md.

## Đo latency khi nói
Đo từ lúc người hỏi ngừng nói đến khi nghe âm thanh đầu tiên của bot. Có thể bấm giờ qua
bản ghi. Dùng các mốc TTFB của từng dịch vụ trong log để phân tích phần chờ của pipeline.

## Đánh giá bằng giọng nói và transcript
Ở CP5, hỏi bằng giọng nói toàn bộ câu trong bộ eval với cấu hình đã chọn. Dùng transcript
trong thư mục logs để ghi bản nhận dạng, tóm tắt câu trả lời và kết quả đối chiếu tài liệu
vào docs/EVALUATION.md.

## Thời lượng video demo và ba tình huống
Quay màn hình kèm tiếng trong một đến hai phút. Hãy quay ba cảnh gồm một câu được trả
lời đúng theo tài liệu, một câu ngoài phạm vi được từ chối và một lần người hỏi nói chen
khi bot đang nói.

## Chia sẻ video bằng Google Drive
Tải video lên Google Drive và cấp quyền xem cho bất kỳ ai có đường liên kết. Dán link
file Drive vào tệp README.md trong thư mục report. Mở thử đường dẫn trong cửa sổ ẩn danh
để kiểm tra quyền xem.

## Khai báo sử dụng công cụ AI
Được dùng AI để hỗ trợ viết code và tài liệu. Ghi tên công cụ và phần đã dùng vào tệp
README.md trong thư mục report. Học viên cần giải thích được bài nộp. Số liệu, transcript
và kết quả đánh giá phải đến từ lần chạy thật.

## Bảo mật API key và dữ liệu phiên
Giữ API key trong file .env cục bộ. Không commit file đó, key, video hoặc bản ghi âm.
Khi trích transcript vào docs/EVALUATION.md, xoá thông tin cá nhân.

## Lệnh kiểm tra trước khi nộp
Chạy ruff check ., pytest -q và voice-agent submission-check. Kiểm tra thêm GitHub Actions
đã xanh, tên repo đúng mẫu và video mở được bằng đường dẫn đã chia sẻ.

## Điểm thưởng bài nâng cao
Phần nâng cao là tùy chọn. Có thể được cộng tối đa mười điểm khi làm ít nhất một mục, có
code, test mới và số liệu trước sau. Tổng điểm sau cộng bonus tối đa một trăm.
