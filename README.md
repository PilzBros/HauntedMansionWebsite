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

## Update the recovered data

The raw Internet Archive data is not in this repo. To get it again, use the kit tools:

1. Set `WSK_RAW_STORE` to the raw store folder.
2. Get the capture index: `bash kit/wsk.sh cdx hauntedmansion`.
3. Download the captures: `bash kit/wsk.sh download hauntedmansion --mime any --status 200,301,302,404`.
4. Make the page versions: `bash kit/wsk.sh make_versions hauntedmansion`.
5. Put the files into `static/`: `bash kit/wsk.sh place hauntedmansion`.
6. Build the site and examine the result.

## Repo picture

GitHub has no API for the repo picture. To set it, upload `social-preview.png` one time in the repo settings (**Settings > General > Social preview**). The same art is the share image of the site (`static/share.png`).

## Commits

Each commit must have the author and the committer in `.commit-identity`. The kit hook checks this. Install the hook one time in each clone:

```bash
bash kit/install_hooks.sh
```

## Kit

The `kit/` folder is a pinned copy of WaybackSiteKit. Do not change it here. Change the kit repo, make a new version, and then do `bash kit/sync_kit.sh <version>`.
