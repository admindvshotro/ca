# Cách dùng: python doi_vat_10.py index.html  ->  tạo index_vat10.html (file gốc giữ nguyên)
import re, sys, pathlib

src = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "index.html")
html = src.read_text(encoding="utf-8")
if "bao gồm VAT 8%" not in html:
    sys.exit("Không thấy 'bao gồm VAT 8%' (file đã đổi rồi hoặc chọn nhầm file).")

def fmt(n):
    return f"{n:,}".replace(",", ".")

changes = {}
def convert(m):
    if m.group(1) == "10.800.000":          # ô kết quả của máy tính VAT, không phải giá dịch vụ
        return m.group(0)
    old = int(m.group(1).replace(".", ""))
    new = round(old / 1.08 * 1.10 / 100) * 100   # làm tròn 100đ để bỏ sai số 1đ
    changes[m.group(1)] = fmt(new)
    return fmt(new) + "đ"

html = re.sub(r"(?<![\d.])(\d{1,3}(?:\.\d{3})+)đ", convert, html)
html = html.replace("* 421đ", "* 429đ").replace("* 108đ", "* 110đ").replace("* 108 đồng", "* 110 đồng")
html = re.sub(r"VAT 8%(?! /)", "VAT 10%", html)

out = src.with_name(src.stem + "_vat10" + src.suffix)
out.write_text(html, encoding="utf-8")
for a, b in changes.items():
    print(f"{a:>12} -> {b}")
print("Đã lưu:", out)
