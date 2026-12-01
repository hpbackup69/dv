# Web đọc truyện (GitHub Pages)

## Cấu trúc
- index.html        : giao diện (không cần sửa)
- truyen.json       : TÊN TRUYỆN, tác giả, giới thiệu (chương do script tự điền)
- chuong/           : mỗi chương một file .txt
- tao-danh-sach.py  : quét chuong/ và cập nhật danh sách chương
- .github/workflows/deploy.yml : tự chạy script và đăng web mỗi khi bạn upload

## Đặt tên truyện, tác giả, giới thiệu
Mở truyen.json, sửa 3 dòng title, author, description (giữ nguyên dấu ngoặc kép).

## Viết một chương
Tạo file chuong/chuong-003.txt (nên đánh số 001, 002, ... cho đúng thứ tự):

    Chương 3: Tên chương ở dòng đầu tiên

    Đoạn văn thứ nhất, viết trên một dòng.

    Đoạn văn thứ hai, viết trên dòng tiếp theo.

- Dòng đầu = TÊN CHƯƠNG (hiện trong mục lục).
- Mỗi dòng = một đoạn. Dòng trống bị bỏ qua.
- Lưu file ở dạng UTF-8 (Notepad, VS Code, Ghi chú... đều mặc định đúng).

## Đưa lên GitHub Pages (làm một lần)
1. Tạo tài khoản github.com, bấm New repository, đặt tên (vd: truyen-cua-toi), chọn Public.
2. Add file → Upload files, kéo TOÀN BỘ nội dung thư mục này vào, bấm Commit.
3. Kiểm tra có thư mục .github/workflows/deploy.yml chưa. Nếu thư mục ẩn không được upload:
   Add file → Create new file, gõ tên  .github/workflows/deploy.yml  rồi dán nội dung file deploy.yml.
4. Settings → Pages → mục Source chọn "GitHub Actions".
5. Vào tab Actions, đợi dấu tích xanh (khoảng 1 phút). Web có tại:
   https://TEN-TAI-KHOAN.github.io/TEN-REPO/

## Thêm chương mới (hằng ngày)
Vào repo → thư mục chuong → Add file → Upload files → kéo file .txt mới → Commit.
Khoảng 1 phút sau chương mới xuất hiện. Không cần chạy script.
Sửa chương cũ: bấm vào file → biểu tượng bút chì → sửa → Commit.

## Chạy thử trên máy
python3 tao-danh-sach.py
python3 -m http.server 8000   → mở http://localhost:8000

## Nội dung file deploy.yml (để dán nếu cần)

    name: Cập nhật và đăng web
    
    on:
      push:
        branches: [main]
      workflow_dispatch:
    
    permissions:
      contents: read
      pages: write
      id-token: write
    
    concurrency:
      group: pages
      cancel-in-progress: true
    
    jobs:
      build:
        runs-on: ubuntu-latest
        steps:
          - uses: actions/checkout@v4
          - uses: actions/setup-python@v5
            with:
              python-version: "3.12"
          - name: Tự tạo danh sách chương
            run: python3 tao-danh-sach.py
          - name: Gom file cần đăng
            run: |
              mkdir _site
              cp -r index.html truyen.json chuong _site/
              touch _site/.nojekyll
          - uses: actions/upload-pages-artifact@v3
            with:
              path: _site
    
      deploy:
        needs: build
        runs-on: ubuntu-latest
        environment:
          name: github-pages
          url: ${{ steps.deployment.outputs.page_url }}
        steps:
          - id: deployment
            uses: actions/deploy-pages@v4
