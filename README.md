# HauntedMansionWebsite

This repo has an unofficial fan recreation of `hauntedmansiongame.com`, the official website of the game *The Haunted Mansion* from TDK Mediactive. The recreation shows the site as it was from August 2003 to April 2004. We rebuilt the site from captures in the Internet Archive Wayback Machine.

- **Site:** <https://hauntedmansion.pilzbros.com>
- **Original host:** `hauntedmansiongame.com`, from August 2003 to April 2004

Disney and TDK Mediactive do not host or endorse this site. *The Haunted Mansion* is © Disney. The original site content is © TDK Mediactive, Inc.

## Contents

```
.commit-identity            the allowed commit author
kit/                        pinned copy of WaybackSiteKit (do not edit)
social-preview.png          the 1280x640 repo picture, from the art of the site
sites/
  hauntedmansion/
    site.toml               settings of the site
    static/                 recovered files, at their original paths
    captures/               each distinct capture of each text page, unchanged
    versions.json           the version list of each page
    manifest.json           original address, capture time and SHA-256 of each file in static/
    cdx/                    saved capture index (CDX) of the site
    known_missing.txt       links that the link check accepts as known gaps
    MISSING.md              content that we could not recover, and why
    media/                  files larger than 25 MiB (empty: the two trailers are smaller)
```

## What the site shows

- Each page shows its latest real capture from the official dates (2003-08-01 to 2004-04-13).
- This is a partial site. The Internet Archive kept only some of the files of the site. `MISSING.md` tells which files are missing.
- The home page is the original Flash page. The Ruffle player plays the original `.swf` files in the browser. The Internet Archive does not have the Flash menu of the home page. Thus, the home page shows a menu that we made (MENU (NOT ORIGINAL)), and the contents page (`/contents/`) has a link to each recovered page. We wrote the menu and the contents page. They are not part of the original site. The archive notice links to the contents page.
- Each text page has a PAGE HISTORY bar below the archive notice. The bar gives each distinct older capture of the page.
- On 14 April 2004, the domain started to show the game catalog of a different publisher. From 2006, it showed spam pages. These captures are not pages or versions of this site.

## Build

You must have Python 3.11 or later and Hugo 0.131.0 or later. Do this command from the repo root:

```bash
bash kit/build.sh hauntedmansion
```

The output goes into `sites/hauntedmansion/public`. The build adds the archive notice, the PAGE HISTORY bar, the SEO tags and the sitemap. Then it does the link check, the SEO check, the file count check and the issue-reference check. When a check fails, the build stops.

> **WARNING:** Do not deploy the output of Hugo alone. That output does not have the archive notice or the PAGE HISTORY bar.

## Cloudflare Pages

| Setting | Value |
| --- | --- |
| Project name | `hauntedmansion` |
| Build command | `bash kit/build.sh hauntedmansion` |
| Build output directory | `sites/hauntedmansion/public` |
| Environment variables | `HUGO_VERSION=0.131.0`, `PYTHON_VERSION=3.11` |
| Build watch paths | `sites/hauntedmansion/*`, `kit/*` |
| Custom domain | `hauntedmansion.pilzbros.com` |
