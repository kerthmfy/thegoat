---
title: making synclassic
date: 2026-11-29
topic: Development
summary: how the whole idea of making in an all in one music management for my iPod.
---

HOW TO WRITE A NOTE
1. Copy this file and rename it, e.g. notes/my-iphone-5-setup.md
   (lowercase, dashes instead of spaces). The name becomes the page's address:
   notes/my-iphone-5-setup.html
2. Change the four lines at the top (between the --- lines). The date is year-month-day.
   Not ready yet? Add a line  draft: yes  and it shows as "Coming soon" with no page.
3. Write below, then run  python3 scripts/notes.py  to see it locally, and push.
   (Or just push: GitHub runs the script for you within a minute or two.)
Files starting with "_" (like this one) are skipped, so this never gets published.
Delete everything from "HOW TO WRITE" to here in your copy.

Just type. A blank line starts a new paragraph.
A line ending in two spaces (or a \) keeps its line break, handy for lyrics.

You can write **bold**, *italics*, `some code` and [a link](https://example.com).
A plain address like https://kerthmfy.github.io/thegoat/ becomes a link by itself.

## How it came into fruition

ever since resigning.. i've recently revived my iPod Classic that i got when i was in fifth grade it has been sitting around for like almost a decade.

aside from changing the broken 3.5mm plug and replacing the battery, i've also done some mods to it such as upgrading its storage so its more fluid and fast than its old mechanical drive.

i use spotify and im more of a playlist enjoyer than listening an album in one sitting so i wanted my Spotify playlists and its order to be at my iPod too. 

So thats where the idea of Synclassic came in, i wanted to make a personal tool for my iPod to fetch my spotify playlists, download, and sync it to my iPod with ease. Instead of going back n forth into tools to download music, and copy it to my iPod and i can't even match my spotify playlists even. (id like to give some flowers to iOpenPod and CSVmusic, those opensource tools were awesome)


### A smaller heading

- A bullet point
- Another one

1. A numbered step
2. The next step

> A quote, or a thought you want to stand out.

A photo: put the file in the notes folder (iPhone HEIC is fine,
it gets turned into a JPG and shrunk), then write ![caption](file name):

![My rack in the closet](my-rack.jpg)

A block of commands or code goes between two lines of three backticks:

```
docker compose up -d
```
