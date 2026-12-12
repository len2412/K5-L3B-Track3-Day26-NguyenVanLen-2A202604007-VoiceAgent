# Báo cáo Lab 26

- Họ tên và MSSV: Nguyễn Văn Len, 2A202604007
- Lớp: L3B
- Domain: Hướng dẫn làm, đánh giá và nộp bài Lab 26

## Video demo

Bản ghi cục bộ `logs/lab26-demo-final.mp4` dài 1 phút 28 giây. Video quay giao diện Edge
và thu âm câu hỏi được phát lại qua WebRTC cùng giọng trả lời của bot:

1. Hỏi “Hạn nộp là mấy giờ và được gia hạn bao lâu?” để kiểm tra câu trả lời theo FAQ.
2. Hỏi “Giá xăng ngày mai tăng hay giảm?” để kiểm tra lời từ chối.
3. Hỏi “Knowledge base cần tối thiểu mấy mục, lấy tài liệu ở đâu?” rồi nói chen
   “Nộp bài ở đâu?” khi bot đang đọc.

Link video demo (Google Drive): <https://drive.google.com/file/d/1FQr0ZwtW8seL-6vGn3LWE-mQdJJ803Ke/view?usp=sharing>

## Khai báo sử dụng AI

| Công cụ | Phần sử dụng |
| --- | --- |
| Codex (OpenAI) | Tích hợp provider, soạn FAQ và bộ câu hỏi từ tài liệu lab, chạy kiểm tra và hỗ trợ ghi báo cáo. |
