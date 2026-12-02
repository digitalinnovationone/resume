import pathlib
import re

p = pathlib.Path.home() / "AppData" / "Local" / "Temp" / "gdrive-folder.html"
text = p.read_text(encoding="utf-8", errors="ignore")
print("len", len(text))
print("file/d", re.findall(r"/file/d/([A-Za-z0-9_-]+)", text)[:20])
print("data-id", re.findall(r'data-id="([^"]+)"', text)[:20])
print("open?id", re.findall(r"open\?id=([A-Za-z0-9_-]+)", text)[:20])
# AF_initDataCallback blobs often contain ids near filenames
for m in re.finditer(r"Curriculo\.pdf.{0,400}", text):
    print("near name:", m.group(0)[:400])
    print("---")
ids = re.findall(r"\b([A-Za-z0-9_-]{33})\b", text)
print("33-char ids sample", ids[:30])
