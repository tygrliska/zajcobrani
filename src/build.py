"""Sestaví public/index.html (hra, 3D) a public/lab.html (laboratoř, 2D) z src.html + kreseb."""
import base64, pathlib, re
here = pathlib.Path(__file__).parent
t = (here / "src.html").read_text(encoding="utf-8")
for k in ("CUMI", "DOMU", "TAPTAP", "LEVA", "PRAVA", "STROM", "ZADA", "CIVI", "KRAL", "LISAK", "MRKEV"):
    b = base64.b64encode((here / "img" / f"{k.lower()}.png").read_bytes()).decode()
    t = t.replace(f"__{k}__", "data:image/png;base64," + b)
for name, mode, title in (("index", "game", "Zajcobraní"), ("lab", "lab", "Zajcobraní – laboratoř")):
    o = t.replace("__MODE__", "m-" + mode).replace("__TITLE__", title)
    if mode == "lab":
        o = re.sub(r"<!--THREE-->.*?<!--/THREE-->", lambda m: re.search(r"<style>.*?</style>", m.group(0), re.S).group(0), o, flags=re.S)
    (here.parent / "public" / f"{name}.html").write_text(o, encoding="utf-8")
    print(f"public/{name}.html", len(o))
