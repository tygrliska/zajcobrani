"""Sestaví samostatný index.html: vloží kresby z img/ do src.html jako data URI."""
import base64, pathlib
here = pathlib.Path(__file__).parent
t = (here / "src.html").read_text(encoding="utf-8")
for k in ("CUMI", "DOMU", "TAPTAP", "LEVA", "PRAVA", "STROM", "ZADA"):
    b = base64.b64encode((here / "img" / f"{k.lower()}.png").read_bytes()).decode()
    t = t.replace(f"__{k}__", "data:image/png;base64," + b)
(here.parent / "public" / "index.html").write_text(t, encoding="utf-8")
print("public/index.html hotový,", len(t), "znaků")
