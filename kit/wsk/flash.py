"""Add the Ruffle Flash player to the pages that have Flash, and only to them.

Ruffle is an open-source Flash player that runs in the browser. The original
.swf files stay as they are; Ruffle plays them in place of the old plug-in.

A page has Flash when its HTML names a .swf file (in <embed>, <object>, <param>
or a script), has the Flash ActiveX class ID, or uses a Flash detection script. Those pages get one block
between <!-- ruffle:start --> and <!-- ruffle:end --> before </head> (or
directly after <body> when there is no head). The script address is
[flash] ruffle_url in site.toml. To serve Ruffle from the site itself, put the
Ruffle files in static/ruffle/ and set ruffle_url = "/ruffle/ruffle.js".

[flash] autoplay is the Ruffle autoplay mode. "auto" (the default) starts a
movie only when the browser lets the page play sound; if not, Ruffle shows a
play button and the movie stays blank until a click. "on" always starts the
movie. When the browser blocks sound, the movie plays with no sound until the
first click. Use "on" for a site whose menus are Flash movies with sound:
with "auto", the menu bar shows only a play button. [flash] unmute_overlay is
"visible" (the default) or "hidden". "visible" puts a mute icon over a movie
that plays with no sound, and the first click on the movie only turns on the
sound. "hidden" removes that icon, so the first click goes to the movie.
"""
import json
import re

from wsk import config
from wsk.html_util import (BODY_RE, HEAD_CLOSE_RE, body_start, block_re, count,
                           is_redirect_shim, pages, read, report, write)

BLOCK_RE = block_re("ruffle")
OUR_BLOCKS_RE = re.compile(
    r"<!-- (archive-banner|version-picker|seo):start -->.*?<!-- \1:end -->", re.DOTALL)
# A .swf file, the Flash ActiveX class ID, or a Flash detection script. A page
# with only a detection script (for example Macromedia's MM_FlashDispatch) also
# needs Ruffle: Ruffle tells the script that a Flash player is there, and then
# the script opens the Flash page and not the "get Flash" page.
FLASH_RE = re.compile(
    r"\.swf\b|clsid:D27CDB6E-AE6D-11cf-96B8-444553540000|application/x-shockwave-flash"
    r"|Shockwave Flash|MM_FlashDispatch|swfobject|FlashObject|AC_FL_RunContent|detectFlash",
    re.IGNORECASE)

AUTOPLAY = ("auto", "on", "off")
UNMUTE_OVERLAY = ("visible", "hidden")


def ruffle_config(autoplay="auto", unmute_overlay="visible"):
    """The script that sets window.RufflePlayer.config."""
    if autoplay not in AUTOPLAY:
        raise SystemExit("[flash] autoplay must be one of %s, not %r" % (AUTOPLAY, autoplay))
    if unmute_overlay not in UNMUTE_OVERLAY:
        raise SystemExit("[flash] unmute_overlay must be one of %s, not %r"
                         % (UNMUTE_OVERLAY, unmute_overlay))
    conf = {"autoplay": autoplay, "letterbox": "on",
            "warnOnUnsupportedContent": False, "splashScreen": True}
    if unmute_overlay != "visible":
        conf["unmuteOverlay"] = unmute_overlay
    return ("window.RufflePlayer=window.RufflePlayer||{};"
            "window.RufflePlayer.config=%s;" % json.dumps(conf, separators=(",", ":")))


def block(url, autoplay="auto", unmute_overlay="visible"):
    return ("<!-- ruffle:start -->\n<script>%s</script>\n<script src=\"%s\"></script>\n"
            "<!-- ruffle:end -->" % (ruffle_config(autoplay, unmute_overlay), url))


def has_flash(text):
    return bool(FLASH_RE.search(OUR_BLOCKS_RE.sub("", BLOCK_RE.sub("", text))))


def process(path, tag, check):
    original = read(path)
    if is_redirect_shim(original):
        return "skipped-redirect-page"
    work = BLOCK_RE.sub("", original)
    if not has_flash(work):
        new = work
        result = "no-flash"
    else:
        m = HEAD_CLOSE_RE.search(work)
        if m:
            new = work[:m.start()] + tag + "\n" + work[m.start():]
        else:
            at = body_start(work)
            if at is None:
                return "skipped-no-body"
            new = work[:at] + "\n" + tag + work[at:]
        result = "flash"
    if new != original and not check:
        write(path, new)
    return result


def main():
    args = config.parser("Add Ruffle to the pages that have Flash.").parse_args()
    site = config.load(args)
    config.need_public(site)
    f = site["flash"]
    tag = block(f["ruffle_url"], f.get("autoplay", "auto"), f.get("unmute_overlay", "visible"))
    counts = {}
    for path, _rel in pages(site.public):
        count(counts, process(path, tag, args.check))
    report("flash", "checked" if args.check else "processed", counts)


if __name__ == "__main__":
    main()
