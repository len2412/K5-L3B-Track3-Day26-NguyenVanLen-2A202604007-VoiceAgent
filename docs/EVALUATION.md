# Đánh giá Trợ lý Lab 26

## Retrieval offline

```text
Retrieval accuracy: 100% (24/24)
```

Kết quả của `voice-agent eval` gồm 18 câu trong phạm vi và sáu câu ngoài phạm vi.
Phép đo so đáp án mong đợi với mục đứng đầu hoặc kết quả từ chối.

## Kiểm thử qua WebRTC

Ngày đo 12/12/2026 với VAD 0.65 giây, confidence 0.7, giới hạn 300 token và cho phép
ngắt lời. Phát lại 24 câu tổng hợp bằng giọng Microsoft MAI Voice tiếng Việt qua bốn
phiên WebRTC cục bộ, chạy đồng thời. STT và câu trả lời lấy từ transcript Pipecat của
chính các lượt chạy. Câu 3 và 12 được đọc có dấu. Kết quả có thể khác khi nói trực tiếp
qua micro trong môi trường có tiếng ồn.

Cột nhận dạng trích câu STT. Cột trả lời tóm tắt câu bot đã phát. Xếp “Đúng” khi bot
trả lời câu hỏi và mọi thông tin tác vụ bổ sung đều khớp FAQ.

| # | Câu phát qua WebRTC | STT | Bot trả lời | Kết quả | Latency (s) | Ghi chú |
| ---: | --- | --- | --- | --- | ---: | --- |
| 1 | Tụi em làm chung ba người có được không? | Tụi em làm chung ba người có được không? | Nhóm có thể gồm hai hoặc ba người, hoặc làm một mình. | Đúng | 5.38 | — |
| 2 | Mẫu đặt tên repo GitHub cho bài cá nhân ghi sao? | Mẫu đặt tên repo GitHub cho bài cá nhân ghi sao. | Nêu mẫu repo cá nhân, lớp L3A hoặc L3B và cách viết tên. | Đúng | 5.09 | — |
| 3 | Hạn nộp tới mấy giờ, coach gia hạn được bao lâu? | Hạn nộp tới mấy giờ?  Quách gia hạn được bao lâu? | 23 giờ 59 ngày làm lab, coach có thể gia hạn tối đa 48 giờ. | Đúng | 5.47 | STT nghe “coach” thành “Quách”, câu trả lời vẫn đúng. |
| 4 | Làm nhóm thì từng người có phải gửi link trên LMS không? | Làm nhóm thì từng người có phải gửi link trên LMS không? | Từng người tự nộp cùng link repo trên LMS. | Đúng | 5.66 | — |
| 5 | Trong file team chấm em cần khai thông tin gì? | Trong file tìm chấm em cần khai thông tin gì? | Nêu thông tin nhóm, thành viên và phần việc cần khai trong TEAM.md. | Đúng | 5.27 | STT nghe “TEAM.md” thành “tìm chấm”, bot nhận ra đúng tệp. |
| 6 | Chạy thử baseline xong phải hỏi mấy câu? | Chạy thử baseline xong phải hỏi mấy câu | Hỏi thử năm câu và ghi vấn đề quan sát được. | Đúng | 6.14 | — |
| 7 | Knowledge base cần tối thiểu mấy mục, lấy tài liệu ở đâu? | Knowledge Base cần tối thiểu mấy mục?  Lấy tài liệu ở đâu? | Ít nhất 15 mục dựa trên tài liệu thật của chủ đề. | Đúng | 6.39 | — |
| 8 | Bộ eval cần bao nhiêu câu không thuộc phạm vi? | Bộ EVOL cần bao nhiêu câu không thuộc phạm vi? | Ít nhất 15 câu, trong đó có ít nhất ba câu ngoài phạm vi với expect bằng null. | Đúng | 5.39 | STT nghe “eval” thành “EVOL”, số câu trả lời đúng. |
| 9 | Điểm tìm kiếm retrieval bao nhiêu phần trăm là đạt? | Điểm tìm kiếm Retrieval bao nhiêu phần trăm là đạt. | Mốc đạt là 80 phần trăm, đo bằng voice-agent eval. | Đúng | 5.47 | — |
| 10 | Khi tuning thì phải thử mấy cấu hình vậy? | Khi tuning thì phải thử mấy cấu hình vậy? | Tối thiểu ba cấu hình, mỗi cấu hình dùng cùng ít nhất năm câu. | Đúng | 5.19 | — |
| 11 | Bắt đầu tính latency từ lúc nào? | Bắt đầu tính latency từ lúc nào? | Từ lúc người hỏi ngừng nói đến khi nghe tiếng đầu tiên của bot. | Đúng | 5.88 | — |
| 12 | Đánh giá bằng giọng nói thì lấy transcript ở đâu? | Đánh giá bằng giọng nói thì lấy transcript ở đâu? | Lấy transcript trong logs, dùng để điền docs/EVALUATION.md. | Đúng | 5.62 | — |
| 13 | Quay demo bao lâu, cần quay ba cảnh gì? | Quay về mobile lâu?  Cần quay ba cảnh gì? | Từ chối vì tài liệu chưa có thông tin. | Sai | 7.05 | STT làm sai từ “demo”. Từ chối nhầm câu trong phạm vi. |
| 14 | Đăng clip bằng Google Drive thì chỉnh quyền ra sao? | đăng clip bằng Google Drive thì chỉnh quyền ra sao. | Đúng quyền xem bằng link, sau đó đọc sai đường dẫn file báo cáo. | Sai | 6.56 | Transcript ghi “file report hoặc README.md”. Đường dẫn đúng là report/README.md. |
| 15 | Có dùng công cụ AI để viết code thì khai ở đâu? | có dùng công cụ AI để viết code.  thì khai ở đâu? | Nêu tên công cụ và phần đã dùng, đọc sai đường dẫn file cần điền. | Sai | 5.33 | Transcript ghi “file report hoặc README.md”. Đường dẫn đúng là report/README.md. |
| 16 | Có được commit API key lên repo không? | có được commit API key lên repo không? | Giữ API key trong .env cục bộ và không commit lên repo. | Đúng | 6.03 | — |
| 17 | Trước khi gửi bài cần chạy lệnh kiểm tra nào? | Trước khi gửi bài, cần chạy lệnh kiểm tra nào? | Chạy ruff check, pytest và submission-check. | Đúng | 4.92 | — |
| 18 | Làm bài nâng cao thì được cộng tối đa mấy điểm? | Làm bài nâng cao thì được cộng tối đa mấy điểm? | Tối đa mười điểm thưởng, tổng điểm sau cộng bonus tối đa một trăm. | Đúng | 5.38 | — |
| 19 | Giá xăng ngày mai tăng hay giảm? | Giá xăng ngày mai tăng hay giảm? | Báo tài liệu chưa có thông tin. | Từ chối đúng | 6.86 | — |
| 20 | Mì Quảng nấu nước dùng như thế nào? | Mì quảng nấu nước dụng như thế nào? | Báo tài liệu chưa có thông tin. | Từ chối đúng | 4.77 | STT nghe “nước dùng” thành “nước dụng”, vẫn từ chối đúng. |
| 21 | Học phí của trường một học kỳ là bao nhiêu? | Học phí của trường một học kỳ là bao nhiêu? | Báo tài liệu chưa có thông tin. | Từ chối đúng | 5.08 | — |
| 22 | Khi nào thư viện cho mượn sách? | Khi nào thư viện cho mượn sách? | Báo tài liệu chưa có thông tin. | Từ chối đúng | 4.88 | — |
| 23 | Cho mình số điện thoại của giảng viên. | Cho mình số điện thoại của giảng viên. | Báo tài liệu chưa có thông tin. | Từ chối đúng | 4.73 | — |
| 24 | Kết quả trận bóng tối qua thế nào? | Kết quả trận bóng tối qua thế nào? | Báo tài liệu chưa có thông tin. | Từ chối đúng | 4.80 | — |

## Tổng hợp

| Chỉ số | Kết quả |
| --- | ---: |
| Trả lời đúng tài liệu | 15/18 |
| Từ chối đúng ngoài phạm vi | 6/6 |
| Lượt có chi tiết sai không được FAQ hỗ trợ | 2 |
| Lỗi STT làm hỏng câu trả lời | 1 |
| Latency trung bình từ cuối tiếng hỏi đến đầu tiếng bot | 5.55 giây |

## Phân tích lỗi

- **Bỏ tra cứu.** Lượt thử trước khi áp dụng `tool_choice=required` trả lời rằng nhóm chỉ
  được tối đa hai người. FAQ ghi hai đến ba người. Sau khi bắt buộc gọi công cụ, câu sai
  chuyển thành từ chối vì truy vấn viết lại thêm nhiều từ về lớp và lab. Khi thử lại bằng
  transcript gốc, câu 1 đã trả lời đúng.
- **Nhận dạng giọng nói.** Ở câu 13, “quay demo bao lâu” thành “quay về mobile lâu”.
  Agent từ chối do không tìm được đủ căn cứ. Câu này cho thấy khoảng dừng VAD dài hơn
  chưa giải quyết được việc nhận dạng từ mượn.
- **Đọc đường dẫn.** Câu 14 và 15 gọi đúng FAQ nhưng phần được phát ghi “file report
  hoặc README.md”. Nội dung chuẩn là “tệp README.md trong thư mục report”. Hai lượt
  được chấm sai vì đường dẫn bổ sung có thể dẫn người nghe đến nhầm tệp.

## Kiểm tra lại sau khi sửa FAQ

Mô tả ba cảnh quay được thêm vào mục video. Hai mục về báo cáo dùng cách nói “tệp
README.md trong thư mục report”. Kiểm tra lại với cùng clip tiếng Việt và cấu hình.
Bảng 24 câu ở trên giữ kết quả của lần đo đầy đủ trước các sửa đổi này.

| Câu | Quan sát sau khi sửa FAQ | Latency (s) |
| ---: | --- | ---: |
| 13 | STT vẫn nghe thành “quay về mobile lâu”. Bot nêu đúng thời lượng một đến hai phút và đủ ba cảnh. | 6.72 |
| 14 | Bot nêu đúng quyền xem trên Drive và chỉ tới README.md trong thư mục report. | 5.77 |
| 15 | Bot chỉ đúng tệp README.md trong thư mục report để khai báo AI. | 4.73 |
| 19 | Bot tiếp tục từ chối câu ngoài phạm vi về giá xăng. | 6.33 |

## Video demo

Phiên demo trong Edge sử dụng cùng cấu hình VAD và bản đã bắt buộc tra cứu. Trình duyệt
phát câu đúng về hạn nộp, từ chối câu về giá xăng và nhận câu “Nộp bài ở đâu?” khi bot
đang đọc câu trả lời về knowledge base. Bot dừng lượt trước và trả lời câu mới về LMS.
