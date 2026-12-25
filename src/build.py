"""Sestaví public/index.html (hra, 3D) a public/lab.html (laboratoř, 2D) z src.html + kreseb."""
import base64, pathlib, re
here = pathlib.Path(__file__).parent
t = (here / "src.html").read_text(encoding="utf-8")
for k in ("CUMI", "DOMU", "TAPTAP", "LEVA", "PRAVA", "STROM", "ZADA", "CIVI", "KRAL", "LISAK", "MRKEV"):
    b = base64.b64encode((here / "img" / f"{k.lower()}.png").read_bytes()).decode()
    t = t.replace(f"__{k}__", "data:image/png;base64," + b)
AT = {k: "data:image/webp;base64," + base64.b64encode((here / "img" / f"{k.lower()}.webp").read_bytes()).decode() for k in ("LICE", "RUBY")}
for name, mode, title in (("index", "game", "Zajcobraní"), ("lab", "lab", "Zajcobraní – laboratoř")):
    o = t.replace("__MODE__", "m-" + mode).replace("__TITLE__", title)
    for k, v in AT.items():  # laboratoř si vystačí s jednou kresbou na druh
        o = o.replace(f"url(__{k}__)", "none" if mode == "lab" and k == "LICE" else f"url({v})")
    if mode == "lab":
        o = re.sub(r"<!--THREE-->.*?<!--/THREE-->", lambda m: "".join(re.findall(r"<style>.*?</style>", m.group(0), re.S)), o, flags=re.S)
    (here.parent / "public" / f"{name}.html").write_text(o, encoding="utf-8")
    print(f"public/{name}.html", len(o))
