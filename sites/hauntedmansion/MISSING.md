# What is missing, and why

This file tells which parts of `hauntedmansiongame.com` (August 2003 to April 2004) this site does not have. This is a partial site. All gaps below have the same cause, unless the text tells a different cause: the Internet Archive has no capture of the file from the official dates.

We looked for each file in the full capture index of the domain. For most files, the only captures are from 2012 to 2021. They are redirects of the later owners of the domain, not the files. We also looked for the two header images on the TDK Mediactive hosts (`tdk-mediactive.com` and `tdk-mediactive-us.com`). The Internet Archive has no copy there.

On the site, each image that is missing shows as a box in the colours of the site. Each Flash movie that is missing shows as a box with the text "Flash movie not archived" and the name of the file.

## Flash movies

- **`nav_top_index.swf`**: the menu bar of the home page. In its place, the home page shows a menu that we made, with the text MENU (NOT ORIGINAL). It has the same links as the menu bar of the other pages. The contents page (`/contents/`) also has a link to each recovered page. We wrote the menu and the contents page. They are not part of the original site. The archive notice at the top of each page links to the contents page.
- **`about_flash.swf`**: the movie in the picture frame of the About page.
- **`faq.swf`**: the questions and answers of the FAQ page, in the latest version (March 2004). The text of that version was in this movie, thus the page now shows only its menu bar and a box. The two older versions (2003) have only the text "Coming Soon".
- **`gallery/trailer/gameplay_video.swf`**: the gameplay video of the trailer window. The two trailers of the Gallery page (`hm_trailer2.mp4` and `hm_trailer3.mp4`) are on the site.

We have these Flash movies, and they play with Ruffle:

- `flash_home.swf`: the large movie of the home page. It starts when the page opens. When the browser blocks sound, the movie plays with no sound until you click it.
- `nav_top.swf`: the menu bar of the other pages.
- `us/swf_new/nav_hm.swf`: the menu bar of the latest FAQ page (March 2004).
- `mindreader.swf`: the Mind Reader game of the Interactive page.

## Images of the main pages

- **All pages:** the backgrounds `img/background.gif`, `img/background2.gif` and `img/background_black.gif`, the header part `img/header_03.gif`, the logo bar `img/logo_bar_2.gif` and the spacer `img/spacer.gif`.
- **Versions from November 2003 and later:** the grey header bar `us/images/microsite_header_grey_776.gif`. We have the older header bar `img/microsite_header_776.gif`.
- **Home page (`/`):** the picture `img/index_copy_999.gif` below the Flash movie.
- **About (`about.html`):** the pictures `img/about_frame_01.jpg`, `img/about_frame_04.jpg`, `img/about_gba_pic_1.jpg` and `img/pic_2_about2.jpg`.
- **FAQ (`faq.html`):** the title `img/title_faq.gif`, the scroll part `img/scroll_base_2.jpg` and the pictures `img/pic_1_about1.jpg` and `img/pic_6_faq2.jpg`.
- **Gallery (`gallery.html`):** the button picture `img/gall_button_1.jpg` (screenshots) and the label `img/gall_plaque_13.gif`.
- **Interactive (`interactive.html`):** the frame parts `img/mindreader_frame_01.jpg`, `img/mindreader_frame_02.jpg`, `img/mindreader_frame_04.jpg` and `img/mindreader_frame_05.jpg` around the Mind Reader game.

## Gallery windows

The Gallery page opened two small windows.

- **Screenshot window (`gallery/`):** the Internet Archive has the pages of screenshots 1, 2, 4, 5, 6 and 7 (`gallery/?image=1` and the like). It has no capture of the page of screenshot 3 (`gallery/?image=3`). It has no screenshot pictures (`gallery/images/01.jpg` to `07.jpg`). It also has no frame parts (`gallery/images/gallery_title_haunted.gif`, `haunted_button_prev.gif`, `haunted_button_center.gif` and `haunted_button_next.gif`). The previous and next buttons still work. The link to screenshot 3 opens the first page of the window (screenshot 1), because we have no page for screenshot 3.
- **Trailer window (`gallery/trailer/index.html`):** the video (see "Flash movies"), the frame parts `gallery/trailer/assets/gallery_title_haunted.gif` and `gallery_bottom.gif`, and the page `gallery/trailer/8.html` (see the list below).

## Content that is not in this site

- **The game catalog of a different publisher (14 April 2004 to 2005):** the domain then showed the game catalog of a different publisher at `index.php`. These pages are not Haunted Mansion pages.
- **Spam, parked and WordPress pages (2006 to 2026):** the later owners of the domain put other content on it. The raw store keeps these captures, but they are not pages or versions of this site.
- **`tdk-mediactive.com`:** the site of the publisher has no Haunted Mansion pages in the Internet Archive.

<!-- gaps:start -->
## Addresses that the pages link to, but that we do not have

The `gaps` tool of the kit makes this section from the link check and the capture index. Do not edit this section. To make it again after a build, do this command: `bash kit/wsk.sh gaps hauntedmansion --write`.

| Reason | Pages | Images | Flash | Other files | Links |
| --- | ---: | ---: | ---: | ---: | ---: |
| The Internet Archive has only error captures (for example "not found") of this address. | 1 | 0 | 0 | 0 | 1 |

### The Internet Archive has only error captures (for example "not found") of this address.

- `/gallery/trailer/` (1): `8.html`

<!-- gaps:end -->
