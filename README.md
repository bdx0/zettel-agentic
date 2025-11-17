# Zettel Agentic - Hệ thống Zettelkasten bằng Dòng lệnh

Dự án này là một hệ thống Zettelkasten được quản lý hoàn toàn bằng các công cụ dòng lệnh (command-line). Nó được xây dựng để trở nên đơn giản, mạnh mẽ, và có khả năng tùy biến cao thông qua các script Python.

Hệ thống này cho phép bạn tạo, tìm kiếm, và quản lý một mạng lưới các ghi chú theo phương pháp Zettelkasten mà không cần đến các ứng dụng GUI phức tạp.

## Tính năng chính

- **Ghi chú dạng Markdown:** Tất cả các ghi chú đều là file Markdown đơn giản, dễ dàng đọc và chỉnh sửa.
- **Quản lý bằng Script:** Cung cấp một bộ "kỹ năng" (script Python) để thực hiện các tác vụ:
  - Tạo ghi chú mới.
  - Tìm kiếm toàn văn.
  - Tìm kiếm theo thẻ (tag).
  - Tìm các liên kết ngược (backlinks).
  - Xác định các ghi chú "mồ côi".
  - Thống kê hệ thống.
  - Xuất dữ liệu mạng lưới để trực quan hóa.
- **Kiểm thử đầy đủ:** Đi kèm bộ unit test để đảm bảo các tính năng hoạt động chính xác.

## Bắt đầu

1.  **Tạo ghi chú đầu tiên của bạn:**
    ```bash
    python3 skill/create_note.py "Ghi chú đầu tiên của tôi"
    ```
    Lệnh này sẽ tạo một file mới trong thư mục `zettel/`.

2.  **Khám phá các kỹ năng khác:**
    Để biết chi tiết về tất cả các lệnh có sẵn và cách sử dụng chúng, vui lòng xem file [SKILL.md](SKILL.md).

## Chạy Tests

Để đảm bảo mọi thứ hoạt động đúng, bạn có thể chạy bộ unit test:
```bash
python3 -m unittest discover tests
```
