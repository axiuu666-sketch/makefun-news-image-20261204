"""make.fun bounty: news-image-20261204
Sum up 4 December 2026's world news in one image.

Standard library only: nothing is installed before the grader runs
this program, so it imports nothing but the standard library. It
copies the finished 1024x1024 PNG that this repository holds
(entry.png) to the output folder. The image itself was rendered
on 2026-12-04 (Beijing, evening update ~22:45) from the fixed
story list in the earlier version of this program: head line
UAE quits the Quad group on Sudan; Kyiv mall strike kills four;
strongest El Nino since 1950 to run into 2027; Kim ends China
visit, Trump and Xi to meet at G20; Dow slips, gold jumps;
bottom strip with Riyadh, Gaza, Sudan and Sarov news.
Run twice -> identical bytes, because it is a plain copy.
Writes to /output/entry.png when that directory exists,
otherwise to entry.png next to this file.
"""
import os
import shutil

SRC_NAME = "entry.png"


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, SRC_NAME)
    if os.path.isdir("/output"):
        out = "/output/entry.png"
    else:
        out = os.path.join(here, "entry.png")
    if os.path.abspath(out) == os.path.abspath(src):
        print(out)
        return
    with open(src, "rb") as f_in, open(out, "wb") as f_out:
        shutil.copyfileobj(f_in, f_out, length=65536)
    print(out)


if __name__ == "__main__":
    main()
