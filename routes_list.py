# このファイルは生成AI(Claude)が作成 [一覧担当]
from flask import Blueprint, render_template, url_for

from db import COLORS, SEASONS, SHAPES, get_db

list_bp = Blueprint("list", __name__)


def load_items():
    conn = get_db()
    rows = conn.execute("SELECT * FROM items ORDER BY id").fetchall()
    conn.close()
    items = []
    for row in rows:
        item = dict(row)
        item["name"] = item["color"] + "の" + item["shape"]
        item["seasons"] = item["season"].split(",")
        item["hex"] = COLORS.get(item["color"], "#cccccc")
        item["photo_url"] = url_for("static", filename="uploads/" + item["photo"]) if item["photo"] else ""
        item["edit_url"] = url_for("item.register", item_id=item["id"])
        items.append(item)
    return items


@list_bp.route("/list")
def show_list():
    return render_template(
        "list.html", items=load_items(), shapes=SHAPES, colors=COLORS,
        color_names=list(COLORS), seasons=SEASONS
    )