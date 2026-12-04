from pathlib import Path

root = Path(__file__).resolve().parent
html = (root / "index.html").read_text(encoding="utf-8")
css = (root / "_luxury.css").read_text(encoding="utf-8").strip() + "\n"
start = html.find("<style>")
end = html.find("</style>")
if start < 0 or end < 0:
    raise SystemExit("style tags not found")
html = html[:start] + "<style>\n" + css + html[end:]

old_meta = '<meta name="theme-color" content="#080a0b">'
fonts = """<meta name="theme-color" content="#080a0b">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@500;600;700&family=Manrope:wght@400;500;600;700&display=swap" rel="stylesheet">"""
if old_meta not in html:
    raise SystemExit("theme-color not found")
html = html.replace(old_meta, fonts, 1)

old_label = 'button.textContent=category==="Все"?"Все":`${categoryIcons[category]||"•"}  ${category}`;'
new_label = "button.textContent=category;"
if old_label not in html:
    raise SystemExit("filter label not found")
html = html.replace(old_label, new_label, 1)

old_origin = 'origin.textContent="📍 "+product.origin;'
new_origin = "origin.textContent=product.origin;"
if old_origin not in html:
    raise SystemExit("origin label not found")
html = html.replace(old_origin, new_origin, 1)

old_icons = 'const categoryIcons={"Морепродукты":"🦐","Копчёная рыба":"♨","Слабосолёная рыба":"🐟","Икра и деликатесы":"🟠"};\n'
if old_icons not in html:
    raise SystemExit("category icons not found")
html = html.replace(old_icons, "", 1)

start_tg = html.find("if(window.Telegram?.WebApp){")
end_tg = html.find("</script>", start_tg)
if start_tg < 0 or end_tg < 0:
    raise SystemExit("telegram block not found")
html = html[:start_tg] + "if(window.Telegram?.WebApp){\n  Telegram.WebApp.ready();\n  Telegram.WebApp.expand();\n}\n" + html[end_tg:]

(root / "index.html").write_text(html, encoding="utf-8")
print("spliced", html.count("<style>"), "icons", "categoryIcons" in html)
