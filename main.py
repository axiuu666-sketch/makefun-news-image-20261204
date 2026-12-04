"""make.fun bounty: news-image-20261204
Sum up 4 December 2026's world news in one image.

Deterministic, no network: renders a 1024x1024 PNG front page from the
fixed story list below. Run twice -> identical bytes.
Writes to /output/entry.png when that directory exists, otherwise to
entry.png next to this file.
Stories were gathered on 2026-12-04 (Beijing, ~13:50) from public
news digests for 4 Dec 2026; figures are shown as reported, with
"reported" / "said" attribution where the source did. Evening update
2026-12-04 ~22:45 Beijing: bottom strip refreshed with evening news
(Riyadh missile debris, Gaza floods, Sudan hunger warning, Sarov blast).
Final version for submission, which closes 2026-12-06T00:00:00Z
(2026-12-06 08:00 Beijing).
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (250, 247, 238)
INK = (20, 20, 20)
RED = (178, 34, 34)
GREY = (90, 88, 82)
RULE = (180, 175, 165)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= width:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def panel(draw, x, y, w, kicker, headline, body, hsize=26, bsize=17):
    draw.text((x, y), kicker, font=font(SANS_B, 14), fill=RED)
    y += 22
    for ln in wrap(draw, headline, font(SERIF_B, hsize), w):
        draw.text((x, y), ln, font=font(SERIF_B, hsize), fill=INK)
        y += hsize + 4
    y += 4
    for ln in wrap(draw, body, font(SANS, bsize), w):
        draw.text((x, y), ln, font=font(SANS, bsize), fill=INK)
        y += bsize + 5
    return y


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    # Masthead
    d.text((32, 18), "THE WORLD IN ONE DAY", font=font(SERIF_B, 52), fill=INK)
    d.text((32, 82), "Friday 4 December 2026  |  One day, in one picture",
           font=font(SANS, 18), fill=GREY)
    d.line([(32, 116), (992, 116)], fill=RED, width=4)
    d.line([(32, 124), (992, 124)], fill=RULE, width=1)

    # Lead story, full width
    y = panel(d, 32, 140, 960,
              "LEAD  |  SUDAN",
              "UAE quits the Quad group on Sudan",
              "The United Arab Emirates withdrew from the Quad group on Sudan "
              "with immediate effect, saying its views on ending the conflict "
              "did not win full consensus. It favours an immediate, "
              "unconditional ceasefire and says its role in Sudan will now "
              "be humanitarian only. The US, Saudi Arabia and Egypt were informed.",
              hsize=34, bsize=18)
    d.line([(32, y + 8), (992, y + 8)], fill=RULE, width=1)

    # Two columns
    y0 = y + 24
    y1 = panel(d, 32, y0, 460,
               "UKRAINE  |  EUROPE",
               "Kyiv mall strike kills four",
               "Russian strikes hit a shopping mall in Kyiv, killing four "
               "people, as Moscow said it downed more than 900 Ukrainian "
               "drones. Estonia closed its border with Russia over alleged "
               "sabotage and arson plots.")
    y2 = panel(d, 532, y0, 460,
               "CLIMATE",
               "Strongest El Niño since 1950 to run into 2027",
               "The World Meteorological Organization said the strongest "
               "El Niño since records began in 1950 is expected to continue "
               "well into 2027, with a near-100% chance it lasts through "
               "March 2027, raising risks of heat, floods and drought.")
    y = max(y1, y2) + 6
    d.line([(32, y), (992, y)], fill=RULE, width=1)
    y += 16

    y1 = panel(d, 32, y, 460,
               "ASIA-PACIFIC",
               "Kim ends China visit; Trump and Xi to meet at G20",
               "North Korea's Kim Jong Un concluded his state visit to China "
               "after meeting President Xi Jinping. Trump and Xi are set to "
               "meet at the G20 summit on 14-15 December.")
    y2 = panel(d, 532, y, 460,
               "MARKETS",
               "Dow slips, gold jumps, cyber stocks surge",
               "Wall Street closed mixed: the Dow fell 100 points to 51,157. "
               "Gold rose 2.6% to $3,756 an ounce, its highest since 18 Nov. "
               "Cybersecurity stocks surged after a US warning that AI could "
               "weaken some encryption.")
    y = max(y1, y2) + 6
    d.line([(32, y), (992, y)], fill=RULE, width=1)
    y += 16

    # Bottom strip: four short items
    items = [
        ("RIYADH", "Houthi missile debris hits a Riyadh office tower; a Syrian naval chief was killed in a Saudi strike."),
        ("GAZA", "Floods hit Gaza tents as a US-led force plans 500 troops within 60 days."),
        ("SUDAN", "UN warns 19 million face hunger after a drone hit an aid site in Nyala; Sudan welcomed the UAE exit."),
        ("ALSO TODAY", "Blast kills five at Russia's Sarov nuclear centre; Papua violence kills 38; Senegal boat tragedy kills over 100."),
    ]
    x = 32
    for kicker, body in items:
        panel(d, x, y, 222, kicker, "", body, hsize=20, bsize=15)
        x += 240
    d.line([(32, 986), (992, 986)], fill=RULE, width=1)
    d.text((32, 992), "Stories as reported on 4 Dec 2026  |  Evening update",
           font=font(SANS, 13), fill=GREY)

    out = "/output/entry.png" if os.path.isdir("/output") else os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, "PNG", optimize=True)
    print(out)


if __name__ == "__main__":
    main()
