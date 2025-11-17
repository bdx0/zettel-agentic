# Quy trình Zettelkasten có thể lập trình

Hệ thống này dựa trên các file văn bản (Markdown), giúp bạn dễ dàng sử dụng các công cụ dòng lệnh như `grep`, `sed`, `awk` hoặc các script Python/Shell để quản lý.

## 1. Cấu trúc thư mục

Giữ tất cả các ghi chú trong một thư mục duy nhất là `zettel/`.

```
zettel-agentic/
├── docs/
│   └── programmable_workflow.md
└── zettel/
    ├── 20251116103000-y-tuong-ban-dau.md
    └── 20251116103510-ket-noi-y-tuong.md
```

## 2. Quy ước đặt tên file

Mỗi file là một ghi chú và được đặt tên theo định dạng `YYYYMMDDHHMMSS-tieu-de-ngan-gon.md`.

- **`YYYYMMDDHHMMSS`**: Đây là một ID duy nhất (UID) dựa trên thời gian tạo ghi chú (ví dụ: `20251116103000`). Nó đảm bảo mỗi ghi chú là duy nhất và giúp sắp xếp theo thứ tự thời gian.
- **`tieu-de-ngan-gon.md`**: Một mô tả ngắn gọn, không dấu, dùng dấu gạch ngang để phân cách. Phần này giúp bạn nhận biết nội dung file mà không cần mở nó.

## 3. Cấu trúc của một ghi chú (Note Template)

Mỗi ghi chú là một file Markdown với cấu trúc `YAML frontmatter` ở đầu để chứa siêu dữ liệu (metadata).

```markdown
---
title: Tiêu đề đầy đủ của ghi chú
tags: [tag1, tag2, lap-trinh]
source: "URL hoặc tên sách/tác giả"
---

Nội dung chính của ghi chú nằm ở đây.

Đây là nơi bạn diễn giải ý tưởng bằng lời của mình. Mỗi ghi chú chỉ nên tập trung vào MỘT ý tưởng duy nhất.

### Liên kết

- [[20251116103000]]
- [[YYYYMMDDHHMMSS]]
```

- **`title`**: Tiêu đề đầy đủ.
- **`tags`**: Danh sách các thẻ (tags) để phân loại.
- **`source`**: Nguồn gốc của thông tin.
- **`### Liên kết`**: Phần này chứa các liên kết đến các ghi chú khác, sử dụng cú pháp `[[UID]]`.

## 4. Cơ chế liên kết

Để liên kết đến một ghi chú khác, bạn chỉ cần tham chiếu đến **UID** của nó trong cặp dấu ngoặc vuông, ví dụ: `[[20251116103000]]`.

**Tại sao lại dùng UID?**
- **Bền vững:** Ngay cả khi bạn đổi tên file hoặc tiêu đề, liên kết vẫn không bị gãy.
- **Đơn giản:** Dễ dàng tìm kiếm và thay thế bằng script.

## 5. Các ý tưởng tự động hóa (Scripting)

Đây là những gì bạn có thể "lập trình":

1.  **Tạo ghi chú mới (`new-zettel.sh`):**
    -   Một script tự động tạo một file Markdown mới trong thư mục `zettel/`.
    -   Tự động điền UID dựa trên thời gian hiện tại.
    -   Sử dụng template ghi chú ở trên.
    -   Ví dụ: `sh new-zettel.sh "y tuong ve AI"` sẽ tạo file `YYYYMMDDHHMMSS-y-tuong-ve-ai.md`.

2.  **Tìm kiếm ghi chú (`zk-find.sh`):**
    -   Một script để tìm kiếm toàn văn bản trong tất cả các ghi chú.
    -   Ví dụ: `zk-find.sh "API"` sẽ trả về danh sách các file có chứa từ "API".
    -   Có thể mở rộng để tìm theo `tags`: `zk-find.sh --tag "lap-trinh"`.

3.  **Tìm các liên kết ngược (Backlinks):**
    -   Một script nhận vào một UID và tìm tất cả các ghi chú khác có liên kết đến UID đó.
    -   Ví dụ: `zk-backlinks.sh 20251116103000`.

4.  **Phân tích đồ thị (Graph Analysis):**
    -   Với cấu trúc này, bạn có thể viết một script phức tạp hơn để phân tích mối quan hệ giữa các ghi chú, tìm các cụm ý tưởng, hoặc thậm chí trực quan hóa mạng lưới liên kết.
