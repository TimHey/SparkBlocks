"""Finds a regular, a bold and a chunky heading font on Windows, Mac or Linux. Set SPARK_FONTS to a folder to use your own."""
import os
DIRS=[os.environ.get("SPARK_FONTS",""),r"C:\Windows\Fonts","/System/Library/Fonts/Supplemental","/Library/Fonts",os.path.expanduser("~/Library/Fonts"),
      "/usr/share/fonts/truetype/liberation","/usr/share/fonts/truetype/dejavu","/usr/share/fonts/liberation-sans","/usr/share/fonts/dejavu-sans-fonts"]
def find(*names):
    for n in names:
        for d in DIRS:
            p=os.path.join(d,n)
            if d and os.path.exists(p): return p
    raise SystemExit(f"No font found. Tried {names}. Put one of them in a folder and set SPARK_FONTS to that folder.")
REGULAR=find("arial.ttf","Arial.ttf","LiberationSans-Regular.ttf","DejaVuSans.ttf")
BOLD=find("arialbd.ttf","Arial Bold.ttf","LiberationSans-Bold.ttf","DejaVuSans-Bold.ttf")
HEAD=find("ARLRDBD.TTF","Arial Rounded Bold.ttf","ariblk.ttf","Arial Black.ttf","LiberationSans-Bold.ttf","DejaVuSans-Bold.ttf")
