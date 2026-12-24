# このファイルは生成AI(Claude)が作成 [一覧担当]
import re
import sqlite3
from pathlib import Path

from flask import render_template, url_for

DB_PATH = Path(__file__).parent / "closet.db"

SHAPES = {
    "トップス": ["Tシャツ", "ポロシャツ", "シャツ", "セーター", "カーディガン", "トレーナー", "パーカー"],
    "ボトムス": ["デニム", "チノパン", "スラックス", "ワイドパンツ", "カーゴパンツ", "ハーフパンツ", "スカート"],
}
COLORS = {
    "黒": "#24262b", "白": "#ffffff", "グレー": "#9a9da3", "紺": "#1f2f55",
    "青": "#3f6ea8", "ベージュ": "#cdb58c", "茶": "#7a5136", "カーキ": "#76744a",
    "緑": "#2f7a4f", "赤": "#b8343a", "黄": "#e5bf3c", "ピンク": "#e29ab0",
}
SEASONS = ["春", "夏", "秋", "冬", "通年"]


def load_items():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    rows = conn.execute("SELECT * FROM items ORDER BY id").fetchall()
    conn.close()
    items = []
    for row in rows:
        item = dict(row)
        bottom = item["shape"] in SHAPES["ボトムス"] + ["ボトムス", "パンツ"]
        item["category"] = "ボトムス" if bottom else "トップス"
        item["name"] = item["color"] + "の" + item["shape"]
        item["seasons"] = re.split("[,、・]", item["season"])
        item["hex"] = COLORS.get(item["color"], "#cccccc")
        image = item["image_file"]
        item["photo_url"] = url_for("static", filename="uploads/" + image) if image else ""
        item["edit_url"] = url_for("registration", item_id=item["id"])
        items.append(item)
    return items


def show_list():
    return render_template(
        "list.html", items=load_items(), shapes=SHAPES, colors=COLORS,
        color_names=list(COLORS), seasons=SEASONS
    )
