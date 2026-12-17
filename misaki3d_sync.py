#!/usr/bin/env python3
"""三崎3Dマップ（/Users/yanudon/claude/misaki3d）を、公開用に misaki3d/ へ写す。

2026-12-08 ヤヌキ判断：三崎3Dマップも GitHub Pages に載せる（だれでも見られる形。三浦A邸のピンも出す）。
公開URL: https://vaseata.github.io/miura-board/misaki3d/

- 写すのは、ページが読むファイルだけ（index.html・data の9つ・トンビの声2つ）。
  元の生データ（*_raw.json）・タイル・スクショ・調べもの・候補の録音・prepare.py は写さない
- data/home.local.json は、このリポジトリの .gitignore に当たるので data/home.json という名前で写し、
  index.html の読み先も書き換える
- 元を直したら: python3 misaki3d_sync.py → python3 check_public.py → misaki3d/ を add して push
"""
import pathlib, shutil

SRC = pathlib.Path("/Users/yanudon/claude/misaki3d")
DST = pathlib.Path(__file__).resolve().parent / "misaki3d"

FILES = ["data/buildings.json", "data/buildings_info.json", "data/height.bin", "data/meta.json",
         "data/photo.jpg", "data/places.json", "data/roads.json", "data/walk.json", "data/shops.json",
         "data/wide.json", "data/wide_height.bin", "data/wide_photo.jpg",   # 2026-12-09 三浦半島ぜんたいの地図
         "sound/tobi_1.mp3", "sound/tobi_2.mp3",
         "data/walk_sanpo.json", "data/sanpo_photo.jpg", "data/sanpo_photo.json"]   # 2026-12-18 散歩アプリ walk.html（ハカセ判断で公開）


def main():
    for f in FILES:
        (DST / f).parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(SRC / f, DST / f)
    home = SRC / "data/home.local.json"
    html = (SRC / "index.html").read_text(encoding="utf-8")
    if home.exists():
        shutil.copy2(home, DST / "data/home.json")
        assert 'fetch("data/home.local.json"' in html
        html = html.replace('fetch("data/home.local.json"', 'fetch("data/home.json"')
    (DST / "index.html").write_text(html, encoding="utf-8")
    # 散歩アプリ：公開版では home.json だけを読む（home.local.json を探して 404 を出さない）
    walk = (SRC / "walk.html").read_text(encoding="utf-8")
    old = 'maybeJSON("data/home.local.json").then(h => h || maybeJSON("data/home.json"))'
    assert old in walk
    (DST / "walk.html").write_text(walk.replace(old, 'maybeJSON("data/home.json")'), encoding="utf-8")
    size = sum(p.stat().st_size for p in DST.rglob("*") if p.is_file())
    print(f"misaki3d/: {len(FILES) + 3} ファイル・{size / 1e6:.1f}MB（A邸のピン{'あり' if home.exists() else 'なし'}）")


if __name__ == "__main__":
    main()
