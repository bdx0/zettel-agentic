# GOAL

Xây dựng một hệ thống Zettelkasten có thể lập trình được, quản lý bằng các công cụ dòng lệnh, với khả năng mở rộng và kiểm thử đầy đủ.

---

# DEV NOTES

Đây là nhật ký ghi lại quá trình phát triển của dự án.

---

# PLAN

- [x] **Giai đoạn 1: Khởi tạo và Thiết lập cơ bản**
  - [x] Tạo thư mục `docs` để lưu trữ tài liệu.
  - [x] Nghiên cứu và định nghĩa quy trình làm việc Zettelkasten.
  - [x] Lưu quy trình làm việc vào `docs/workflow.md`.

- [x] **Giai đoạn 2: Xây dựng quy trình có thể lập trình (Scriptable Workflow)**
  - [x] Tạo thư mục `zettel` để chứa các ghi chú.
  - [x] Định nghĩa quy trình làm việc dựa trên file Markdown, UID và YAML frontmatter.
  - [x] Tạo script `new-zettel.sh` để tự động hóa việc tạo ghi chú.
  - [x] Ghi lại tài liệu cho quy trình mới trong `docs/programmable_workflow.md`.

- [x] **Giai đoạn 3: Tổ chức lại thành "Skills"**
  - [x] Tạo thư mục `skill` để chứa các script.
  - [x] Chuyển `new-zettel.sh` thành `skill/create_note.sh`.
  - [x] Tạo các script `find_note.sh` và `find_backlinks.sh`.
  - [x] Tạo file `SKILL.md` để ghi lại tài liệu cho các skill.

- [x] **Giai đoạn 4: Chuyển đổi sang Python**
  - [x] Chuyển đổi tất cả các script shell (`.sh`) sang Python (`.py`).
  - [x] Sử dụng `argparse` để xử lý tham số dòng lệnh.
  - [x] Cập nhật `SKILL.md` với hướng dẫn sử dụng script Python.
  - [x] Xóa các script shell cũ.

- [x] **Giai đoạn 5: Mở rộng tính năng**
  - [x] Cài đặt thư viện `PyYAML` để xử lý frontmatter.
  - [x] Tạo skill `find_by_tag.py`.
  - [x] Tạo skill `find_orphans.py`.
  - [x] Tạo skill `stats.py`.
  - [x] Tạo skill `export_graph.py`.
  - [x] Cập nhật `SKILL.md` với các skill mới.

- [x] **Giai đoạn 6: Đảm bảo chất lượng và Hoàn thiện tài liệu**
  - [x] Tạo thư mục `tests/`.
  - [x] Viết unit test cho tất cả các skill Python bằng thư viện `unittest`.
  - [x] Cập nhật `SKILL.md` với hướng dẫn chạy test.
  - [x] Tạo file `README.md` tổng quan về dự án.
  - [x] Tạo file `PLAN.md` để ghi lại tiến trình phát triển.
