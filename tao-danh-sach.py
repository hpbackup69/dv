#!/usr/bin/env python3
"""Quét thư mục truyen/ và tạo danh sách cho web.

truyen/
  ten-truyen-1/
    thongtin.txt     (Tên:, Tác giả:, Giới thiệu:)
    chuong-001.txt   (dòng đầu = tên chương)
    chuong-002.txt
  ten-truyen-2/ ...

Tạo ra: thuvien.json (danh sách truyện) và truyen/<tên>/danh-sach.json (danh sách chương).
Trên GitHub script tự chạy khi bạn upload; chạy tay: python3 tao-danh-sach.py
"""
import json, re, pathlib, hashlib

root = pathlib.Path(__file__).parent
base = root / "truyen"
base.mkdir(exist_ok=True)

def natural(p):  # chuong-2 đứng trước chuong-10
    return [int(t) if t.isdigit() else t.lower() for t in re.split(r"(\d+)", p.name)]

def read_info(folder):
    info = {"title": folder.name.replace("-", " ").title(), "author": "", "description": ""}
    f = folder / "thongtin.txt"
    if not f.exists():
        return info
    desc, in_desc = [], False
    for line in f.read_text(encoding="utf-8-sig").splitlines():
        m = re.match(r"\s*(Tên|Tác giả|Giới thiệu)\s*:\s*(.*)", line, re.I)
        if m:
            key, val = m.group(1).lower(), m.group(2).strip()
            in_desc = key == "giới thiệu"
            if key == "tên" and val: info["title"] = val
            elif key == "tác giả": info["author"] = val
            elif in_desc and val: desc.append(val)
        elif in_desc and line.strip():
            desc.append(line.strip())
    info["description"] = "\n".join(desc)
    return info

library = []
for d in sorted((p for p in base.iterdir() if p.is_dir() and not p.name.startswith(".")), key=natural):
    info = read_info(d)
    chapters = []
    for f in sorted(d.glob("*.txt"), key=natural):
        if f.name.lower() == "thongtin.txt":
            continue
        text = f.read_text(encoding="utf-8-sig")
        first = next((l.strip() for l in text.splitlines() if l.strip()), f.stem)
        chapters.append({"file": f.name, "title": first,
                         "v": hashlib.md5(text.encode("utf-8")).hexdigest()[:8]})
    info["chapters"] = chapters
    (d / "danh-sach.json").write_text(json.dumps(info, ensure_ascii=False, indent=1), encoding="utf-8")
    library.append({"slug": d.name, "title": info["title"], "author": info["author"], "count": len(chapters)})
    print(f"  {info['title']}: {len(chapters)} chương")

(root / "thuvien.json").write_text(json.dumps(library, ensure_ascii=False, indent=1), encoding="utf-8")
print(f"Đã cập nhật {len(library)} truyện.")
