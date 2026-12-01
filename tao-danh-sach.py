#!/usr/bin/env python3
"""Quét thư mục chuong/ và tự tạo lại danh sách chương trong truyen.json.
- Dòng đầu tiên của mỗi file .txt là tên chương.
- Tên truyện, tác giả, giới thiệu: sửa trong truyen.json (script giữ nguyên).
Chạy tay:  python3 tao-danh-sach.py   (trên GitHub thì tự chạy khi bạn upload)
"""
import json, re, pathlib, hashlib

root = pathlib.Path(__file__).parent
meta_file = root / "truyen.json"
meta = json.loads(meta_file.read_text(encoding="utf-8")) if meta_file.exists() else {}

def natural(p):  # chuong-2 đứng trước chuong-10
    return [int(t) if t.isdigit() else t.lower() for t in re.split(r"(\d+)", p.name)]

chapters = []
for f in sorted((root / "chuong").glob("*.txt"), key=natural):
    text = f.read_text(encoding="utf-8-sig")
    first = next((l.strip() for l in text.splitlines() if l.strip()), f.stem)
    chapters.append({
        "file": f.name,
        "title": first,
        "v": hashlib.md5(text.encode("utf-8")).hexdigest()[:8],  # đổi khi sửa nội dung
    })

meta.setdefault("title", "Tên truyện")
meta.setdefault("author", "")
meta.setdefault("description", "")
meta["chapters"] = chapters
meta_file.write_text(json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"Đã cập nhật {len(chapters)} chương vào truyen.json")
