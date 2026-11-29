import re, pathlib
res = pathlib.Path("app/src/main/res")
# app label (launcher name)
m = pathlib.Path("app/src/main/AndroidManifest.xml")
t = m.read_text(); assert 'android:label="LOKA"' in t
m.write_text(t.replace('android:label="LOKA"', 'android:label="sakout"'))
# in-app name in strings
for p in res.glob("values*/strings.xml"):
    t = p.read_text()
    t = t.replace("LOKA DOWNLOADER", "sakout").replace("LOKA", "sakout")
    p.write_text(t)
# styled title (home header, drawer)
p = pathlib.Path("app/src/main/java/com/deniscerri/ytdl/util/ThemeUtil.kt")
t = p.read_text(); assert ">LOKA</span> DOWNLOADER" in t
p.write_text(t.replace(">LOKA</span> DOWNLOADER", ">sakout</span>"))
for f in ["ui/more/terminal/MkSession.kt", "services/TerminalSessionService.kt", "services/BgUtilsPoTokenGeneratorService.kt"]:
    p = pathlib.Path("app/src/main/java/com/deniscerri/ytdl") / f
    p.write_text(p.read_text().replace("LOKA", "sakout"))
# special edition banner at top of Settings (More) tab
p = res / "layout/fragment_more.xml"
t = p.read_text()
banner = '''
            <TextView
                android:id="@+id/sakout_banner"
                android:layout_width="match_parent"
                android:layout_height="wrap_content"
                android:gravity="center"
                android:paddingHorizontal="15dp"
                android:paddingVertical="12dp"
                android:text="Special edition for sakout"
                android:textColor="#FF2D2D"
                android:textSize="20sp"
                android:textStyle="bold" />
'''
i = t.index('android:scaleType="center" />') + len('android:scaleType="center" />')
p.write_text(t[:i] + "\n" + banner + t[i:])
# icon: orange S on the same dark background as the LOKA icon
import subprocess, glob
from PIL import Image, ImageDraw, ImageFont
subprocess.run("base64 -d .github/loka-icon-assets.b64 | tar xzf - -C app/src/main/res", shell=True, check=True)
bg = Image.open(res / "drawable-nodpi/ic_launcher_voltage_background.png").convert("RGBA")
S = bg.size[0]
font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 820)
fg = Image.new("RGBA", (S, S), (0, 0, 0, 0))
d = ImageDraw.Draw(fg)
bb = d.textbbox((0, 0), "S", font=font)
w, h = bb[2] - bb[0], bb[3] - bb[1]
d.text(((S - w) / 2 - bb[0], (S - h) / 2 - bb[1]), "S", font=font, fill=(255, 148, 0, 255), stroke_width=14, stroke_fill=(255, 148, 0, 255))
fg.save(res / "drawable-nodpi/ic_launcher_voltage_foreground.png")
full = Image.alpha_composite(bg, fg)
for f in glob.glob(str(res / "mipmap-*/ic_launcher*.png")):
    sz = Image.open(f).size[0]
    im = full.resize((sz, sz), Image.LANCZOS)
    if "round" in f:
        m = Image.new("L", (sz * 4, sz * 4), 0)
        ImageDraw.Draw(m).ellipse((0, 0, sz * 4 - 1, sz * 4 - 1), fill=255)
        im.putalpha(m.resize((sz, sz), Image.LANCZOS))
    im.save(f)
