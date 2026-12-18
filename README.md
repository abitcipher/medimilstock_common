# MediMilStock — public materials

Presentations, PDFs and videos about **MediMilStock**, a medical stock and fleet-kit system for
paramilitary medical units, and how it works with **MEM** (MEsh Messenger) and its Mini App.

Презентації, PDF і відео про **MediMilStock** та його роботу з **MEM** і Mini App.

| Material | Language | File |
|---|---|---|
| MediMilStock + MEM + Mini App: step by step (24 slides) | uk | [PDF](presentations/mem-mini-app/MediMilStock-MEM-mini-app-uk.pdf) · [video, 2:53](presentations/mem-mini-app/MediMilStock-MEM-mini-app-uk.mp4) |
| Partner presentation | en | [PDF](presentations/partner/MediStore-partner-presentation-en.pdf) |
| Partner presentation | uk | [PDF](presentations/partner/MediStore-partner-presentation-uk.pdf) |
| Warehouse scenarios for each role | uk | [video](video/warehouse-scenarios/MediStore-warehouse-scenarios-uk.mp4) |

The screenshots come from the demonstration installation with synthetic data. Older materials
and the interface still use the working name «MediStore».

MEM's own presentations: [abitcipher/mem_common](https://github.com/abitcipher/mem_common).

## Rebuilding

Needs Python 3, Node.js, ffmpeg (with drawtext) and jq. Once: `npm install` (Playwright and its
Chromium: `npx playwright install chromium`). Run everything from the repository root.

```sh
# MediMilStock + MEM + Mini App (texts in build.py, design in deck.css)
python3 presentations/mem-mini-app/build.py
node presentations/mem-mini-app/render.js /tmp/frames     # PDF + one PNG per slide
presentations/mem-mini-app/video.sh /tmp/frames           # MP4 with a stage label on every slide

# Partner presentation (texts written once as L(english, ukrainian))
python3 presentations/partner/build.py
node presentations/partner/render.js

# Fresh screenshots / video clips need a running MediMilStock with the demo data;
# the demo password comes from the environment.
BASE=http://localhost:4010 USER_PASSWORD=… node presentations/partner/shots-v3.js
BASE=http://localhost:4010 USER_PASSWORD=… OUT=/tmp/clips node video/warehouse-scenarios/record.js
video/warehouse-scenarios/build.sh /tmp/clips video/warehouse-scenarios/MediStore-warehouse-scenarios-uk.mp4
```

## License

[MIT](LICENSE)
