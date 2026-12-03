# Builds owner/index.html from index.html (run after every change to index.html):
#   python3 tools/make-owner-page.py
# The owner page needs its own fixed name and icon tags so phones save it
# as "AB Owner" with the orange icon. Everything else is the same app.
import re, pathlib
root = pathlib.Path(__file__).resolve().parent.parent
s = (root / "index.html").read_text(encoding="utf-8")
head = '''<base href="../">
<title>AB Owner – AB Building and Co</title>
<meta name="apple-mobile-web-app-title" content="AB Owner">
<meta name="application-name" content="AB Owner">
<link rel="manifest" href="manifest-owner.webmanifest">
<link rel="apple-touch-icon" href="icons/owner-apple-touch-icon.png">
<link rel="icon" type="image/png" sizes="192x192" href="icons/owner-icon-192.png">'''
s, n1 = re.subn(r"<title>.*?</title>\n", "", s, count=1)
s, n2 = re.subn(r"<script>\n// Write the home-screen name.*?</script>", head, s, count=1, flags=re.S)
assert n1 == 1 and n2 == 1, "index.html head changed; update tools/make-owner-page.py"
s = s.replace("<!DOCTYPE html>", "<!DOCTYPE html>\n<!-- GENERATED from index.html by tools/make-owner-page.py. Do not edit by hand. -->", 1)
(root / "owner").mkdir(exist_ok=True)
(root / "owner" / "index.html").write_text(s, encoding="utf-8")
print("owner/index.html written")
