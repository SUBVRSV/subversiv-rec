# Build

`python3 tools/emit.py s` writes the website to `site/`. Needs Pillow, ffmpeg and the npm packages @fontsource/anton and @fontsource/cousine in `npm/`. Audio files are in the branch `main` under `audio/`. Set ROOT in tools/build.py and S in tools/parse.py.
For the final launch set WIP=False in tools/render.py (removes noindex) and fill in the imprint.
