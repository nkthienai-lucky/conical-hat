#!/usr/bin/env python3
"""Sinh index.html từ tools/template.html + danh sách sản phẩm dưới đây.
Chạy: python3 tools/build.py
GIÁ, KÍCH THƯỚC, CHÍNH SÁCH dưới đây là SỐ LIỆU MẪU, cần thay bằng số liệu thật."""
import json, html, pathlib
from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = "https://non-quat-la-viet.onrender.com"
PHONE = "0916064725"

# cat: non | mu | quat-dan | quat-la
P = [
 dict(id="non-lam-sung", cat="non", name="Nón lâm sung", price="85.000đ", badge="Bán chạy",
      short="Vành rộng, khung chằm dây xanh chắc tay. Che nắng tốt khi đi làm, đi chợ, du lịch.",
      specs=[("Kích thước","Đường kính vành khoảng 50 cm"),("Chất liệu","Lá, khung tre, chằm bằng dây"),("Quai","Quai vải mềm")]),
 dict(id="non-bo-la", cat="non", name="Nón bo lá", price="65.000đ", badge="",
      short="Dáng nón lá truyền thống, xếp nhiều vòng đều đẹp, nhẹ, thoáng, quai mềm dễ đội.",
      specs=[("Kích thước","Đường kính vành khoảng 40 cm"),("Chất liệu","Lá, khung tre"),("Quai","Quai dây")]),
 dict(id="mu-coi-la", cat="mu", name="Mũ cối lá", price="95.000đ", badge="",
      short="Mũ cối đan từ lá, vành rộng, có quai đeo chắc chắn. Hợp làm quà, chụp ảnh, biểu diễn.",
      specs=[("Kích thước","Đường kính vành khoảng 38 cm"),("Chất liệu","Lá đan, khung tre"),("Quai","Quai đeo có khoá")]),
 dict(id="quat-dan-hoa", cat="quat-dan", name="Quạt đan nan tre họa tiết", price="35.000đ", badge="",
      short="Đan tay từ nan tre, viền vải, họa tiết hình thoi nổi bật. Dùng hằng ngày hoặc trang trí.",
      specs=[("Kích thước","Dài khoảng 45 cm"),("Chất liệu","Nan tre, viền vải"),("Màu","Họa tiết hồng, viền xanh")]),
 dict(id="quat-dan-giot", cat="quat-dan", name="Quạt đan hình giọt nước", price="25.000đ", badge="Quà tặng",
      short="Nhiều màu hồng, xanh, đỏ. Nhẹ, quạt mát, cầm xinh. Hợp làm quà, mua số lượng lớn.",
      specs=[("Kích thước","Dài khoảng 35 cm"),("Chất liệu","Nan tre nhuộm màu"),("Màu","Hồng, xanh, đỏ")]),
 dict(id="quat-co-xep", cat="quat-la", name="Quạt lá cọ xếp", price="20.000đ", badge="",
      short="Lá cọ xếp nếp trắng ngà, màu tự nhiên, mộc mạc. Quạt mát, hợp trang trí không gian.",
      specs=[("Kích thước","Dài khoảng 40 cm"),("Chất liệu","Lá cọ"),("Màu","Trắng ngà tự nhiên")]),
 dict(id="quat-la-1", cat="quat-la", name="Quạt lá", price="15.000đ", badge="",
      short="Quạt lá có cán, bo viền chắc tay. Món đồ quen thuộc của mùa hè Việt.",
      specs=[("Kích thước","Dài khoảng 45 cm"),("Chất liệu","Lá cọ, bo viền"),("Màu","Màu lá tự nhiên")]),
 dict(id="quat-la-2", cat="quat-la", name="Quạt lá cọ", price="25.000đ", badge="",
      short="Lá cọ nguyên tàu, nếp đều, màu hồng nhạt tự nhiên. Quạt mát và đẹp mắt.",
      specs=[("Kích thước","Dài khoảng 50 cm"),("Chất liệu","Lá cọ nguyên tàu"),("Màu","Hồng nhạt tự nhiên")]),
]
e = html.escape

def card(p):
    w, h = Image.open(ROOT/f"img/{p['id']}.webp").size
    imgs = [f"img/{p['id']}.webp"] + [f"img/{p['id']}-{k}.webp" for k in (2, 3, 4) if (ROOT/f"img/{p['id']}-{k}.webp").exists()]
    data = json.dumps(dict(name=p["name"], price=p["price"], imgs=imgs,
                           desc=p["short"], specs=p["specs"]), ensure_ascii=False)
    badge = f'<span class="badge">{e(p["badge"])}</span>' if p["badge"] else ""
    return f'''      <li class="pcard" data-cat="{p["cat"]}">
        <button class="pimg" type="button" data-qv='{e(data, quote=True)}' aria-label="Xem nhanh {e(p["name"])}">
          <img src="img/{p["id"]}.webp" width="{w}" height="{h}" alt="{e(p["name"])}" loading="lazy" decoding="async">{badge}
          <span class="qv-hint"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M2 12s4-7 10-7 10 7 10 7-4 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/></svg>Xem nhanh</span>
        </button>
        <div class="pbody">
          <h3>{e(p["name"])}</h3>
          <p class="price"><small>Giá tham khảo</small> {e(p["price"])}</p>
          <a class="btn zalo" href="https://zalo.me/{PHONE}" target="_blank" rel="noopener" data-product="{e(p["name"])}">Hỏi mua qua Zalo</a>
        </div>
      </li>
'''

ld = {"@context": "https://schema.org", "@type": "ItemList",
      "itemListElement": [{"@type": "ListItem", "position": i+1,
        "item": {"@type": "Product", "name": p["name"], "description": p["short"], "image": f"{SITE}/img/{p['id']}.webp"}}
        for i, p in enumerate(P)]}

t = (ROOT/"tools/template.html").read_text(encoding="utf-8")
t = t.replace("{{CARDS}}", "".join(card(p) for p in P))
t = t.replace("{{JSONLD}}", json.dumps(ld, ensure_ascii=False))
t = t.replace("{{SITE}}", SITE).replace("{{PHONE}}", PHONE)
(ROOT/"index.html").write_text(t, encoding="utf-8")
(ROOT/"sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"><url><loc>{SITE}/</loc></url></urlset>\n')
(ROOT/"robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n")
print("built", len(P), "products")
