#!/usr/bin/env python3
"""Books for you — စာအုပ်အများကြီး တစ်ခါတည်း ထည့်ရန် tool

CSV ဖိုင် (books_template.csv ပုံစံ) ကို ဖတ်ပြီး catalog.json ထဲကို
ပေါင်းထည့်ပေးပါတယ်။ id ထပ်နေတဲ့ စာအုပ်တွေကို ကျော်သွားပါတယ်
(duplicate မဖြစ်အောင်)။

သုံးနည်း:
    python3 tools/add_books.py books.csv
    python3 tools/add_books.py books.csv --catalog catalog.json
    python3 tools/add_books.py books.csv --catalog catalog.json --out catalog.json

CSV ကော်လံများ:
    title,author,category,type,format,cover_url,download_url,telegram_url,description,added_at,id
    (title နဲ့ author ပဲ မဖြစ်မနေ လိုပါတယ်။ ကျန်တာ အလွတ်ထားလို့ ရပါတယ်။
     id အလွတ်ထားရင် အလိုအလျောက် ထုတ်ပေးပါတယ်။)
"""

import argparse
import csv
import json
import re
import sys
from datetime import date
from pathlib import Path

DEFAULT_TELEGRAM = "https://t.me/Booksforyou_epub_bot"


def make_id(title, taken):
    slug = re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")
    base = slug or "book"
    candidate = base
    n = 2
    while candidate in taken:
        candidate = f"{base}-{n}"
        n += 1
    return candidate


def main():
    parser = argparse.ArgumentParser(description="CSV ကနေ catalog.json ထဲ စာအုပ်များ ပေါင်းထည့်ရန်")
    parser.add_argument("csv_file", help="စာအုပ်စာရင်း CSV ဖိုင်")
    parser.add_argument("--catalog", default="catalog.json", help="ရှိပြီးသား catalog.json (default: catalog.json)")
    parser.add_argument("--out", default=None, help="ထုတ်မယ့်ဖိုင် (default: catalog ဖိုင်ကိုပဲ ပြန်ရေးသည်)")
    args = parser.parse_args()

    catalog_path = Path(args.catalog)
    if catalog_path.exists():
        catalog = json.loads(catalog_path.read_text(encoding="utf-8"))
    else:
        catalog = {"version": 2, "updated_at": "", "books": []}
    books = catalog.get("books", [])
    taken_ids = {b.get("id") for b in books}

    added, skipped, errors = 0, 0, 0
    with open(args.csv_file, newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        for line_no, row in enumerate(reader, start=2):
            row = {k.strip(): (v or "").strip() for k, v in row.items() if k}
            title = row.get("title", "")
            author = row.get("author", "")
            if not title and not author:
                continue  # အလွတ်တန်း
            if not title or not author:
                print(f"  ! တန်း {line_no}: title/author မပြည့်စုံလို့ ကျော်သွားသည်")
                errors += 1
                continue
            book_id = row.get("id") or make_id(title, taken_ids)
            if book_id in taken_ids:
                print(f"  - ကျော် (id ထပ်နေသည်): {book_id} — {title}")
                skipped += 1
                continue
            books.append({
                "id": book_id,
                "title": title,
                "author": author,
                "category": row.get("category") or "ဝတ္ထု",
                "type": row.get("type") or "စာအုပ်",
                "format": row.get("format") or "EPUB",
                "cover_url": row.get("cover_url", ""),
                "download_url": row.get("download_url", ""),
                "telegram_url": row.get("telegram_url") or DEFAULT_TELEGRAM,
                "description": row.get("description", ""),
                "downloads": 0,
                "added_at": row.get("added_at") or date.today().isoformat(),
            })
            taken_ids.add(book_id)
            added += 1
            print(f"  + ထည့်ပြီး: {book_id} — {title} ({author})")

    catalog["books"] = books
    catalog["updated_at"] = date.today().isoformat()
    out_path = Path(args.out or args.catalog)
    out_path.write_text(json.dumps(catalog, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"\nပြီးပြီ: အသစ် {added} အုပ် ထည့်၊ {skipped} အုပ် ကျော် (id ထပ်)၊ "
          f"အမှား {errors} တန်း။ စုစုပေါင်း {len(books)} အုပ် -> {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
