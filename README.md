# Web đọc truyện nhiều truyện (GitHub Pages)

## Cấu trúc
    index.html
    tao-danh-sach.py
    .github/workflows/deploy.yml
    truyen/
      truyen-mau/              <- mỗi truyện một thư mục
        thongtin.txt           <- tên truyện, tác giả, giới thiệu
        chuong-001.txt         <- mỗi chương một file
        chuong-002.txt
      truyen-thu-hai/
        thongtin.txt
        chuong-001.txt

## Thêm TRUYỆN mới
1. Đặt tên thư mục: chữ thường, không dấu, không khoảng trắng, nối bằng gạch ngang (vd: tien-hiep-1).
2. Trong thư mục đó tạo thongtin.txt:

       Tên: Tên truyện hiển thị
       Tác giả: Tên tác giả
       Giới thiệu:
       Nội dung giới thiệu, viết nhiều dòng cũng được.

3. Thêm các file chương (xem dưới).

## Thêm CHƯƠNG
Tạo file .txt trong thư mục của truyện, đặt tên có số thứ tự (chuong-003.txt):

    Chương 3: Tên chương ở dòng đầu tiên

    Đoạn văn thứ nhất, viết trên một dòng.

    Đoạn văn thứ hai, viết trên dòng tiếp theo.

Dòng đầu = tên chương. Mỗi dòng = một đoạn. Lưu UTF-8.

## Trên GitHub (không cần cài gì)
- Truyện mới: Add file → Create new file → gõ  truyen/ten-truyen/thongtin.txt  → dán nội dung → Commit.
- Chương mới: mở thư mục truyện → Add file → Upload files → kéo file .txt → Commit.
- Sửa chương/thông tin: mở file → biểu tượng bút chì → sửa → Commit.
- Xóa truyện: mở thư mục → ⋯ → Delete directory.
Khoảng 1 phút sau web tự cập nhật.

## Chạy thử trên máy
    python3 tao-danh-sach.py
    python3 -m http.server 8000     (mở http://localhost:8000)
