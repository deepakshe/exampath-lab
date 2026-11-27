#!/usr/bin/env python3
import argparse
import os
import sys

sys.path.insert(0, "/home/user/exampath-lab")

from ebook.design_engine import BookBuilder
from ebook.content_part1 import render_front_matter, render_chapters_1_to_5
from ebook.content_part2 import render_chapters_6_to_workbook


def build_all(out_path, author_label):
    # Pass 1: collect exact chapter page numbers
    tmp_path = "/tmp/ebook-build/pass1.pdf"
    b1 = BookBuilder(tmp_path, author_label=author_label)
    render_front_matter(b1, None)
    render_chapters_1_to_5(b1)
    render_chapters_6_to_workbook(b1)
    toc_exact = list(b1.toc_entries)

    # Pass 2: final render with exact TOC page numbers
    b2 = BookBuilder(out_path, author_label=author_label)
    render_front_matter(b2, toc_exact)
    render_chapters_1_to_5(b2)
    render_chapters_6_to_workbook(b2)
    b2.save()

    if os.path.exists(tmp_path):
        os.remove(tmp_path)
    return b2.page_num, toc_exact


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--out",
        default="/home/user/exampath-lab/UNPLAYABLE_Dark_Psychology_GenZ_2026_Edition.pdf",
    )
    parser.add_argument("--author", default="2026 ULTIMATE GEN-Z EDITION")
    args = parser.parse_args()

    pages, toc = build_all(args.out, args.author)
    size_mb = os.path.getsize(args.out) / (1024 * 1024)
    print(f"Built {args.out} -> {pages} pages ({size_mb:.2f} MB)")
    for num, part, title, pg in toc:
        print(f"  Module {num:02d} (p.{pg:02d}): {title}")
