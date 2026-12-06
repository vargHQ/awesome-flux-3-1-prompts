#!/usr/bin/env python3
"""Builds README.md, prompts.json, llms.txt and the GitHub Pages site (docs/) from the data below.

    python3 build.py           write every file
    python3 build.py --check   exit 1 if a generated file is out of date

One source for every page, so the README, the site and the JSON never disagree.
"""
import html
import json
import sys
from pathlib import Path

ROOT = Path(__file__).parent
REPO = "vargHQ/awesome-flux-3-1-prompts"
SITE = "https://varghq.github.io/awesome-flux-3-1-prompts/"
S3 = "https://s3.varg.ai/files/194b94d0-58ff-4e8b-91de-4f1959d04013/"
HOWTO = "https://varg.ai/how-to/"
UPDATED = "2026-12-06"

FACTS = [
    ("Model", "FLUX 3.1 Image by Black Forest Labs, released 2026-12-03, in two modes: Quality and Fast"),
    ("Price on varg (1K / 2K / 4K)", "Quality $0.03 / $0.06 / $0.28, Fast $0.02 / $0.04 / $0.11 an image; reference images do not change the price"),
    ("Speed on varg, request to file", "5.6-7.7 s for a 1K image, 9.6-12.6 s for an edit, 12.7-19.9 s with three references (BFL's own figure: about 3 s)"),
    ("References", "up to 10 images, 20 MB each, called image 1, image 2… in the prompt"),
    ("Edits", "a local edit leaves the rest of the picture bit for bit: 18% of the pixels changed for one sofa recolour, against 98-99% on GPT Image 2.6 and Nano Banana 2.1"),
    ("Sizes at 1K", "1:1 1024×1024 · 16:9 1360×768 · 9:16 768×1360 · 3:4 880×1184 · 4:5 912×1152"),
    ("On varg via fal, not available", "painted masks, web grounding, exact width and height"),
]

# One entry per use case. `post` is the X post that showed it; `ours` is our own FLUX 3.1 run on varg.
ITEMS = [
    {
        "id": "edit-keep-the-rest",
        "q": "How do I edit one thing with FLUX 3.1 and keep the rest of the photo?",
        "title": "Edit one thing, keep every other pixel",
        "why": "FLUX 3.1's headline feature. A local edit changes only what you name: our sofa recolour changed 18% of the pixels, all inside the sofa. GPT Image 2.6 and Nano Banana 2.1 redrew 98-99% of the frame for the same sentence.",
        "prompt": "Change only the sofa: make it deep emerald-green velvet. Keep the room, the window, the trees, the table, the vase, the light and the camera exactly the same.",
        "inputs": "one photo (the room)",
        "posts": [
            ("bfl_ai", "https://x.com/bfl_ai/status/2128552192361763083", "BFL's launch thread: \"Make it night, with the street lamp and the windows lit.\""),
            ("Intelligence_ai", "https://x.com/Intelligence_ai/status/2128585372200587501", "DesignArena: five detail edits on one café still, FLUX vs Nano Banana 2.1"),
        ],
        "image": S3 + "file_202714afeeea.jpg",
        "alt": "The same sofa edit on FLUX 3.1 Image, GPT Image 2.6 and Nano Banana 2.1, with the pixels each one changed in orange",
        "result": "$0.03, 12.3 s on varg. Changed pixels stay inside the sofa; on the other two models the trees, rug and plant all moved.",
        "tips": ["One change per call; chain the next edit from the result.", "List what must stay, including \"the camera\".", "Colours as names plus hex codes; new text in quotes.", "Do changes of light or season last: they rewrite every pixel."],
        "guide": HOWTO + "edit-a-photo-without-changing-the-rest",
    },
    {
        "id": "day-to-night",
        "q": "How do I turn a daytime photo into night with FLUX 3.1?",
        "title": "Day to night in one line",
        "why": "BFL's own launch demo. The one line names what lights up; everything else keeps its place.",
        "prompt": "Make it night, with the street lamp and the windows lit.",
        "inputs": "one daytime photo",
        "posts": [("bfl_ai", "https://x.com/bfl_ai/status/2128552192361763083", "5.8k views")],
        "image": S3 + "file_d462796a9175.jpg",
        "alt": "A European side street relit from golden hour to night by FLUX 3.1, the street lamp and windows lit",
        "result": "$0.03 on varg. The shutters, bicycle and lemon tree stayed where they were.",
        "tips": ["Name the light sources you want on.", "A relight changes every pixel; make it the last edit in a chain."],
        "guide": HOWTO + "edit-a-photo-without-changing-the-rest",
    },
    {
        "id": "ten-references",
        "q": "How do I combine several reference images into one FLUX 3.1 picture?",
        "title": "Your pets, product or cast in one scene",
        "why": "Up to 10 reference photos in one call at no extra cost. Five separate pet photos became one card with every coat and marking kept and the script spelled right.",
        "prompt": "A cozy holiday card photo: the ginger cat from image 1, the brindle French bulldog puppy from image 2, the lop-eared rabbit from image 3, the golden retriever from image 4 and the green budgie from image 5 sit together on a rug in front of a decorated Christmas tree and a fireplace, each wearing a tiny red knitted scarf. Keep each animal's face, coat and markings exactly as in its photo. At the top, elegant gold script reads \"Happy Holidays from all of us\".",
        "inputs": "five photos, one pet each, in this order",
        "posts": [("xeveryframe", "https://x.com/xeveryframe/status/2128934783908819189", "ten pets, one holiday card (a platform post)")],
        "image": S3 + "file_d606b2c17df3.jpg",
        "alt": "Five separate pet photos combined by FLUX 3.1 into one holiday card in front of a fireplace and a Christmas tree",
        "result": "$0.03 for the card on varg (the five pet photos were $0.02 each in Fast).",
        "tips": ["One subject per reference, large and clean.", "Call them image 1, image 2… in the order you pass them.", "Repeat the details that must match, in words."],
        "guide": HOWTO + "combine-reference-images-into-one-ai-image",
    },
    {
        "id": "person-product-pet",
        "q": "Can FLUX 3.1 keep the same person, product and pet in a new scene?",
        "title": "One person, one product, one pet",
        "why": "Three studio references in, one street photo out, with the face, the sweater, the stripe on the sneaker and the puppy's markings kept.",
        "prompt": "The young man from image 1 (same face, copper curls, freckles and mustard knit sweater) wears the white sneakers with the orange stripe from image 2 and walks the border collie puppy from image 3 on a leash along a sunny city sidewalk, full body, candid street photo, 35mm.",
        "inputs": "a portrait, a packshot on white, a pet on white",
        "posts": [("bfl_ai", "https://x.com/bfl_ai/status/2128552187861385409", "\"Combine up to 10 reference images to put a product or character in a new setting.\"")],
        "image": S3 + "file_81f218b62863.jpg",
        "alt": "Three references (a man, a sneaker, a puppy) and the street scene FLUX 3.1 and GPT Image 2.6 made from them",
        "result": "$0.03, 12.7 s on FLUX 3.1; GPT Image 2.6 kept them too for $0.09. Nano Banana 2.1 was refused by varg's moderation (a false positive).",
        "tips": ["Use Quality, not Fast, when a face must match.", "If a harmless prompt is refused, reword the action; a refused job costs nothing."],
        "guide": HOWTO + "combine-reference-images-into-one-ai-image",
    },
    {
        "id": "palette-restyle",
        "q": "How do I restyle a room from a palette or mood board with FLUX 3.1?",
        "title": "Restyle a room from a palette",
        "why": "BFL's thread showed an attic bedroom in a new palette from a second image. The room keeps its layout; only colours and materials change.",
        "prompt": "Restyle the living room in image 1 with the colours and materials of image 2: hot magenta lacquered walls, a cobalt blue velvet sofa, mustard bouclé cushions, a terracotta tile floor and a brushed brass floor lamp. Keep the room's layout, the window and the snowy trees, the furniture shapes and the camera exactly the same.",
        "inputs": "the room first, the swatch card second",
        "posts": [("bfl_ai", "https://x.com/bfl_ai/status/2128552187861385409", "multi-reference interior restyle")],
        "image": S3 + "file_91a01e53127b.jpg",
        "alt": "A Scandinavian living room restyled by FLUX 3.1 with magenta walls, a cobalt velvet sofa and a terracotta floor, the window and layout unchanged",
        "result": "$0.03 on varg. Layout, window, trees and furniture shapes stayed.",
        "tips": ["Put the scene first so it keeps its framing.", "Say what the palette image supplies: colours and materials, not objects."],
        "guide": HOWTO + "combine-reference-images-into-one-ai-image",
    },
    {
        "id": "add-a-person",
        "q": "How do I add someone who missed the group photo with FLUX 3.1?",
        "title": "Add a person to a group photo",
        "why": "@morphedai posted the prompt pattern (their example shows real people, so we ran it on made-up ones). Only with the person's consent.",
        "prompt": "Add the man from the second image to the right end of the group in the first image, sitting on the boat with his arm around his friend, laughing. Keep his face, ginger hair, freckles, green sweater and the lanyard exactly as in the selfie. Match the sunlight, colour and camera of the first image. Keep the other four people, the boat and the harbour unchanged.",
        "inputs": "the group photo first, the selfie second",
        "posts": [("morphedai", "https://x.com/morphedai/status/2129128596019253680", "the prompt pattern, in the author's reply")],
        "image": S3 + "file_eb15e32e56ea.jpg",
        "alt": "Four friends on a sailboat with a fifth man in a green sweater added at the right end by FLUX 3.1",
        "result": "$0.03 on varg. He joins with his face, hair and lanyard; the group shifts left a little to make room (24% of the pixels changed).",
        "tips": ["Check the faces at the edge of the group: they move to make room.", "Match the light of the group photo in words."],
        "guide": HOWTO + "combine-reference-images-into-one-ai-image",
    },
    {
        "id": "landing-page",
        "q": "Can FLUX 3.1 design a website mockup from one line?",
        "title": "A landing page from one line",
        "why": "Nine words gave Adam Holter a full landing page with nav, product cards and prices. Our re-run came back with the same brand name, KOKO & CO.",
        "prompt": "Beautiful website design for a coconut milk company.",
        "inputs": "",
        "posts": [("AdamHoltererer", "https://x.com/AdamHoltererer/status/2128555369081581573", "2.4k views")],
        "image": S3 + "file_dc35b34d348b.jpg",
        "alt": "A coconut milk landing page mockup by FLUX 3.1 with the brand KOKO & CO., a hero, product cards and prices",
        "result": "$0.03 on varg, 16:9.",
        "tips": ["Zoom in before you use it: small UI text can slip (the author found an error in another layout)."],
        "guide": HOWTO + "use-flux-3-1-image",
    },
    {
        "id": "comic-cover",
        "q": "Does FLUX 3.1 spell text right on posters and covers?",
        "title": "A vintage comic cover with every word right",
        "why": "@abhinavflac's vintage comic covers had \"every word spelled right\". Our version uses no real publisher marks.",
        "prompt": "Aged 1950s horror comic book cover, worn paper, halftone print. Masthead at the top: \"MIDNIGHT FEATURE\". Issue box top left: \"No. 13\" and \"10¢\". A lone night-shift projectionist looks up in terror as a shadowy creature crawls out of the cinema screen behind him. Tagline in a yellow banner at the bottom: \"THE FILM THAT WATCHED BACK!\". Every word spelled exactly as written, no other text.",
        "inputs": "",
        "posts": [("abhinavflac", "https://x.com/abhinavflac/status/2128565213578584390", "vintage comic covers")],
        "image": S3 + "file_2445cbc825e2.jpg",
        "alt": "A 1950s horror comic cover titled MIDNIGHT FEATURE made by FLUX 3.1, every word spelled right",
        "result": "$0.03 on varg, 3:4. Every word came out as written.",
        "tips": ["Quote every word you want printed and add \"no other text\".", "Counting is weaker than spelling: say the number and check it."],
        "guide": HOWTO + "use-flux-3-1-image",
    },
    {
        "id": "photo-to-object",
        "q": "How do I turn my own photo into an object with FLUX 3.1?",
        "title": "Your photo, knitted",
        "why": "@thomasthecosmic turned 236 minutes of his own telescope exposure into a knitted blanket on launch day: \"this image edit was ready in 3s!\"",
        "prompt": "Turn this astrophoto into a chunky hand-knitted wool blanket that carries the same nebula pattern and colours in its stitches, draped over a grey sofa in a cozy living room, soft daylight",
        "inputs": "one photo of your own",
        "posts": [("thomasthecosmic", "https://x.com/thomasthecosmic/status/2128553280339169753", "astrophoto to blanket")],
        "image": S3 + "file_ef23e1bd8967.jpg",
        "alt": "A nebula photograph turned by FLUX 3.1 into a chunky knitted blanket on a grey sofa",
        "result": "$0.03 on varg.",
        "tips": ["Say which part of the photo carries over (\"the same pattern and colours\")."],
        "guide": HOWTO + "use-flux-3-1-image",
    },
    {
        "id": "bounding-boxes",
        "q": "How do I place elements exactly with FLUX 3.1 bounding boxes?",
        "title": "A poster laid out box by box",
        "why": "Each element goes in the box you draw and is tied to a word in the prompt. On varg use fal's shape: label, box with x_min/y_min/x_max/y_max, description.",
        "prompt": "Minimalist exhibition poster on warm textured bone paper. Large bold deep-charcoal grotesque headline reading \"MONOLITH\" <title_1> spans the top, a sculpted fluted terracotta arch <arch_1> stands in the center, a date block reading \"DEC 03 - FEB 18\" <dates_1> at lower left and a venue credit reading \"BASEL PAVILION\" <venue_1> at lower right.",
        "inputs": "provider_options.fal.bounding_boxes (see the skill for the full call)",
        "posts": [("Scenario_gg", "https://x.com/Scenario_gg/status/2128900080694395063", "\"FLUX 3.1 put five objects into the five boxes we drew.\"")],
        "image": S3 + "file_7b1d4c27e3a4.jpg",
        "alt": "The MONOLITH exhibition poster by FLUX 3.1, headline, arch, date and venue each inside its bounding box",
        "result": "$0.03 on varg, 4:5. All four elements landed inside their boxes. The prompt is BFL's own example; BFL's native box shape is rejected by fal (422).",
        "tips": ["Give every line of text its own box.", "Send the aspect ratio the boxes were drawn for."],
        "guide": "https://github.com/vargHQ/skills/blob/main/flux-3-1-image/SKILL.md",
    },
    {
        "id": "side-by-side",
        "q": "Is FLUX 3.1 better than Nano Banana 2.1 and GPT Image 2.6?",
        "title": "Same prompt, several models",
        "why": "The creator format people saved most in launch week (79 bookmarks over six posts), and not all of them crown FLUX: Seedream 5.5 won one adherence test.",
        "prompt": "Vintage travel poster for a ski town, flat screen-print style, three inks (navy #1B2A4A, cream #F3EADB, tomato red #E8492E). A lone skier carving down a steep slope under a big setting sun. Headline at the top in bold condensed letters: \"ALPENGLOW\". Small line at the bottom: \"LAST LIFT 4:30 PM\". No other text.",
        "inputs": "",
        "posts": [
            ("TomLikesRobots", "https://x.com/TomLikesRobots/status/2128902661189558390", "about 30 scenes on five models, 51 bookmarks"),
            ("ai_artworkgen", "https://x.com/ai_artworkgen/status/2129336972258705622", "a first-roll adherence test FLUX lost"),
        ],
        "image": S3 + "file_cdbc7b1dd905.jpg",
        "alt": "The same three-ink ski poster prompt on FLUX 3.1 Image, FLUX 3.1 Fast, Nano Banana 2.1 and GPT Image 2.6 with prices and times",
        "result": "FLUX 3.1 $0.03 in 6.8 s, Fast $0.02 in 5.6 s, Nano Banana 2.1 $0.05 in 19.3 s, GPT Image 2.6 $0.06 in 8.6 s. All four spelled both lines right.",
        "tips": ["One varg key runs all of them: three calls, about $0.14."],
        "guide": HOWTO + "flux-3-1-vs-nano-banana",
    },
    {
        "id": "stress-test",
        "q": "Where does FLUX 3.1 still go wrong?",
        "title": "Stress test: watermelon basketball and a centaur",
        "why": "The most-seen creator post of launch day (7.5k views). The author named the misses: \"the centaur is wrong, and it's weird that there's a second watermelon in the hoop, but not a bad model at all\".",
        "prompt": "Two guys playing basketball with a watermelon, while a centaur hard as a handstand in the background.",
        "inputs": "",
        "posts": [("AdamHoltererer", "https://x.com/AdamHoltererer/status/2128554360959619172", "under 5 s, $0.03; prompt verbatim from the author's reply (\"hard as\" meant \"does a\")")],
        "image": None,
        "alt": "",
        "result": "Other limits testers found: weaker at anime than at photoreal (@studio_yebisu), \"over stylizing\" on a charcoal drawing (@rapp_dore_), object counts \"a coin flip\" (@prompt48), and 5-10 s at 1K in practice, not 3 (@DanBochman, @Frknsrdrgl).",
        "tips": ["Check anatomy and counts before you ship.", "For anime and flat cartoon looks, try another model."],
        "guide": HOWTO + "flux-3-1-vs-nano-banana",
    },
]

FAQ = [
    ("What is FLUX 3.1 Image?", "Black Forest Labs' image model released on 2026-12-03, in Quality and Fast modes: text to image and edits from up to 10 reference images, up to 4K. Artificial Analysis ranked it #7 in text to image and #8 in image editing on launch day."),
    ("How much does FLUX 3.1 cost?", "On varg $0.03 an image at 1K, $0.06 at 2K and $0.28 at 4K in Quality; $0.02, $0.04 and $0.11 in Fast. That is what fal bills, with no markup. Reference images do not change the price."),
    ("Is FLUX 3.1 really 3 seconds?", "That is the time on BFL's side. On varg a 1K image took 5.6-7.7 s from request to file and an edit 9.6-12.6 s. Testers on X measured 5-10 s at 1K and about 20 s at 2K, still 2-4 times faster than Nano Banana 2.1."),
    ("Does FLUX 3.1 change the rest of the photo when I edit one thing?", "Not in our runs: a sofa recolour changed 18% of the pixels, all inside the sofa, and adding a cat 3%. GPT Image 2.6 and Nano Banana 2.1 changed 98-99% of the pixels for the same edit."),
    ("How do I get 2K or 4K from FLUX 3.1 on varg?", "Put it in provider_options.fal.resolution (\"2k\" or \"4k\"). A top-level resolution field is dropped by the image tool today, so the image comes back at 1K."),
    ("Can I use these prompts?", "Yes. Each prompt is credited to the person who posted it, with a link to the post. The images here were made by varg with FLUX 3.1 and show made-up people and brands."),
]

RUN = """Every prompt here runs on [varg](https://varg.ai): one key for FLUX 3.1 and every other image, video, voice and music model, at the provider's price.

**In Claude, ChatGPT, Cursor or any MCP client:** add the varg MCP server `https://mcp.varg.ai/mcp` (sign in, no key) and paste a prompt with "on FLUX 3.1". It shows the price before each image.

**In Claude Code, Codex or Grok:** install the FLUX 3.1 skill, then ask in plain words.

```bash
npx skills add vargHQ/skills --skill flux-3-1-image --skill varg-ai
```

**From the API:**

```bash
curl -s -X POST https://api.varg.ai/v2/tools/image/call \\
  -H "Authorization: Bearer $VARG_API_KEY" -H "Content-Type: application/json" \\
  -d '{"model":"flux_3_1_image","prompt":"Make it night, with the street lamp and the windows lit.","files":[{"url":"https://…/street.jpg"}]}'
```

With `files` the call goes to the edit route; without, to text to image. `flux_3_1_image_fast` is the Fast mode. A new varg account gets $2.00 free, about sixty FLUX 3.1 images."""

LINKS = [
    ("How to use FLUX 3.1 Image: edits, references and prompts", HOWTO + "use-flux-3-1-image"),
    ("How to edit a photo with AI without changing the rest", HOWTO + "edit-a-photo-without-changing-the-rest"),
    ("How to combine reference images into one AI image", HOWTO + "combine-reference-images-into-one-ai-image"),
    ("Best AI image models in 2026: FLUX 3.1 vs Nano Banana", HOWTO + "flux-3-1-vs-nano-banana"),
    ("The flux-3-1-image agent skill (calls, sizes, bounding boxes, recipes)", "https://github.com/vargHQ/skills/blob/main/flux-3-1-image/SKILL.md"),
    ("FLUX 3.1 Image on varg: model spec", "https://varg.ai/models/flux_3_1_image.md"),
]

SOURCES = [
    ("Black Forest Labs launch post, 2026-12-03", "https://x.com/bfl_ai/status/2128552176729694556"),
    ("BFL docs: FLUX 3.1 Image", "https://docs.bfl.ml/flux_3_1/flux31_image_overview.md"),
    ("BFL docs: edit and control", "https://docs.bfl.ml/flux_3_1/flux31_image_edit.md"),
    ("BFL docs: bounding boxes", "https://docs.bfl.ml/flux_3_1/flux31_image_bounding_boxes.md"),
    ("Artificial Analysis rankings, 2026-12-03", "https://x.com/ArtificialAnlys/status/2128584872960888950"),
    ("fal model page and prices", "https://fal.ai/models/blackforestlabs/flux-3.1/text-to-image"),
]

DESCRIPTION = "FLUX 3.1 Image prompts, edits and 10-reference recipes from X, each re-run and measured: price, seconds, pixels changed."
INTRO = (
    "**Awesome FLUX 3.1 prompts** is a curated list of the prompts people shared in the first week of Black Forest Labs' "
    "FLUX 3.1 Image (released 2026-12-03), each credited and linked, and each re-run by us on FLUX 3.1 with its price and time. "
    "The short version: FLUX 3.1 is the image model to use when an edit must leave the rest of the photo alone (18% of the "
    "pixels changed for one sofa recolour, against 98-99% on GPT Image 2.6 and Nano Banana 2.1) and when one picture needs "
    "up to 10 references, at $0.02-0.03 an image."
)


def md_readme():
    out = [f"# Awesome FLUX 3.1 prompts", "", f"> {DESCRIPTION}", "",
           f"![Awesome FLUX 3.1 prompts: edits that keep every other pixel, one scene from 10 references, every prompt re-run and measured]({SITE}og.jpg)", "",
           INTRO, "",
           f"Updated {UPDATED} from 85 launch-week posts on X (about 420k views). Website: [{SITE}]({SITE}). Guides: [varg how to]({HOWTO}use-flux-3-1-image).", "",
           "## FLUX 3.1 in numbers", "", "| | |", "|---|---|"]
    out += [f"| {k} | {v} |" for k, v in FACTS]
    out += ["", "Measured on varg's production API on 2026-12-05/06, except where a source is named.", "", "## Contents", ""]
    out += [f"- [{it['title']}](#{it['id']})" for it in ITEMS]
    out += ["- [Run these prompts](#run-these-prompts)", "- [Questions](#questions)", "- [Sources](#sources)", ""]
    for it in ITEMS:
        out += [f'<a id="{it["id"]}"></a>', "", f"## {it['title']}", "", f"**{it['q']}** {it['why']}", ""]
        if it["image"]:
            out += [f"![{it['alt']}]({it['image']})", ""]
        out += ["```text", it["prompt"], "```", ""]
        if it["inputs"]:
            out += [f"**Inputs:** {it['inputs']}.", ""]
        out += [f"**Our run:** {it['result']}", ""]
        out += ["**Seen on X:** " + "; ".join(f"[@{a}]({u}) ({n})" for a, u, n in it["posts"]), ""]
        out += ["**Tips:**", ""] + [f"- {t}" for t in it["tips"]] + ["", f"Full guide: {it['guide']}", ""]
    out += ["## Run these prompts", "", RUN, "", "Guides with every step:", ""]
    out += [f"- [{t}]({u})" for t, u in LINKS]
    out += ["", "## Questions", ""]
    for q, a in FAQ:
        out += [f"### {q}", "", a, ""]
    out += ["## Sources", ""] + [f"- [{t}]({u})" for t, u in SOURCES]
    out += ["", "## Add a prompt", "",
            "Open a pull request that adds an entry to `ITEMS` in `build.py`: a FLUX 3.1 prompt you or someone else posted, the link to the post, and what it made. Then run `python3 build.py`. Prompts made on FLUX 3.1 only, no real people's faces without their consent, no other brands' logos.", "",
            "## Credits and license", "",
            "Prompts are quoted word for word and belong to their authors, linked next to each one. Every image in this repo was made by varg with FLUX 3.1 and shows made-up people and brands. Text and code: MIT.", "",
            f"Made by [varg](https://varg.ai): one API, MCP and CLI for AI image, video, voice and music models. Browse more at [varg how to]({HOWTO}).", ""]
    return "\n".join(out)


def prompts_json():
    return json.dumps({"name": "Awesome FLUX 3.1 prompts", "updated": UPDATED, "model": "flux_3_1_image", "site": SITE,
                       "items": [{k: it[k] for k in ("id", "title", "q", "prompt", "inputs", "result", "image", "guide")} | {"posts": [{"author": a, "url": u, "note": n} for a, u, n in it["posts"]]} for it in ITEMS]},
                      indent=2, ensure_ascii=False) + "\n"


def llms():
    out = ["# Awesome FLUX 3.1 prompts", "", f"> {DESCRIPTION}", "", INTRO.replace("**", ""), "",
           "## Facts", ""] + [f"- {k}: {v}" for k, v in FACTS] + ["", "## Prompts", ""]
    for it in ITEMS:
        out += [f"- {it['title']}: `{it['prompt'][:160]}{'…' if len(it['prompt']) > 160 else ''}` Result: {it['result']} Guide: {it['guide']}"]
    out += ["", "## Run", "", "- varg MCP: https://mcp.varg.ai/mcp (OAuth, no key); model ids flux_3_1_image, flux_3_1_image_fast",
            "- Agent skill: npx skills add vargHQ/skills --skill flux-3-1-image --skill varg-ai",
            "- Model spec: https://varg.ai/models/flux_3_1_image.md", "", "## Guides", ""] + [f"- [{t}]({u})" for t, u in LINKS]
    out += ["", f"Full list as JSON: https://raw.githubusercontent.com/{REPO}/main/prompts.json", ""]
    return "\n".join(out)


def esc(s):
    return html.escape(s, quote=True)


def site():
    cards = []
    for it in ITEMS:
        img = f'<img src="{esc(it["image"])}" alt="{esc(it["alt"])}" loading="lazy">' if it["image"] else ""
        posts = " · ".join(f'<a href="{esc(u)}">@{esc(a)}</a> <span>{esc(n)}</span>' for a, u, n in it["posts"])
        tips = "".join(f"<li>{esc(t)}</li>" for t in it["tips"])
        cards.append(f'''<article id="{it["id"]}">
<h2>{esc(it["title"])}</h2>
<p class="q"><strong>{esc(it["q"])}</strong> {esc(it["why"])}</p>
{img}
<div class="prompt"><button data-copy>Copy</button><pre>{esc(it["prompt"])}</pre></div>
{f'<p><b>Inputs:</b> {esc(it["inputs"])}.</p>' if it["inputs"] else ''}
<p><b>Our run:</b> {esc(it["result"])}</p>
<p class="src"><b>Seen on X:</b> {posts}</p>
<ul>{tips}</ul>
<p><a class="guide" href="{esc(it["guide"])}">Full guide →</a></p>
</article>''')
    facts = "".join(f"<tr><th>{esc(k)}</th><td>{esc(v)}</td></tr>" for k, v in FACTS)
    faq = "".join(f"<h3>{esc(q)}</h3><p>{esc(a)}</p>" for q, a in FAQ)
    links = "".join(f'<li><a href="{esc(u)}">{esc(t)}</a></li>' for t, u in LINKS)
    sources = "".join(f'<li><a href="{esc(u)}">{esc(t)}</a></li>' for t, u in SOURCES)
    ld = [
        {"@context": "https://schema.org", "@type": "WebPage", "name": "Awesome FLUX 3.1 prompts", "url": SITE, "description": DESCRIPTION,
         "dateModified": UPDATED, "image": SITE + "og.jpg", "publisher": {"@type": "Organization", "name": "varg", "url": "https://varg.ai"},
         "about": {"@type": "SoftwareApplication", "name": "FLUX 3.1 Image", "applicationCategory": "MultimediaApplication", "creator": {"@type": "Organization", "name": "Black Forest Labs"}}},
        {"@context": "https://schema.org", "@type": "ItemList", "name": "FLUX 3.1 prompts, re-run and measured", "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "url": SITE + "#" + it["id"], "name": it["title"]} for i, it in enumerate(ITEMS)]},
        {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]},
    ]
    ld_html = "\n".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in ld)
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Awesome FLUX 3.1 prompts: edits, references, tested</title>
<meta name="description" content="{esc(DESCRIPTION)}">
<link rel="canonical" href="{SITE}">
<meta property="og:type" content="website">
<meta property="og:title" content="Awesome FLUX 3.1 prompts">
<meta property="og:description" content="{esc(DESCRIPTION)}">
<meta property="og:url" content="{SITE}">
<meta property="og:image" content="{SITE}og.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="alternate" type="text/plain" href="{SITE}llms.txt" title="llms.txt">
{ld_html}
<style>
:root{{--bg:#070708;--panel:#0e0e0f;--line:rgba(255,255,255,.1);--text:#f2f2f3;--muted:rgba(255,255,255,.62);--accent:#ff5315}}
*{{box-sizing:border-box}}
body{{margin:0;background:var(--bg);color:var(--text);font:16px/1.6 -apple-system,BlinkMacSystemFont,"Segoe UI",Inter,Roboto,sans-serif}}
main{{max-width:880px;margin:0 auto;padding:40px 16px 80px}}
a{{color:var(--accent)}}
.kicker{{font:600 12px/1 ui-monospace,Menlo,monospace;letter-spacing:.16em;text-transform:uppercase;color:var(--accent)}}
h1{{font-size:clamp(34px,7vw,56px);line-height:1.05;letter-spacing:-.03em;margin:12px 0 16px}}
.lead{{font-size:18px;color:var(--muted)}}
table{{width:100%;border-collapse:collapse;margin:24px 0;font-size:14px}}
th,td{{text-align:left;vertical-align:top;padding:10px 12px;border-top:1px solid var(--line)}}
th{{width:34%;color:var(--muted);font-weight:500}}
nav ol{{columns:2;padding-left:20px;color:var(--muted)}}
article{{background:var(--panel);border:1px solid var(--line);border-radius:20px;padding:24px;margin:28px 0}}
article h2{{margin:0 0 8px;font-size:26px;letter-spacing:-.02em}}
article img{{width:100%;border-radius:12px;margin:12px 0;display:block}}
.q{{color:var(--muted)}} .q strong{{color:var(--text)}}
.prompt{{position:relative;background:#000;border:1px solid var(--line);border-radius:12px;margin:12px 0}}
.prompt pre{{margin:0;padding:16px 16px 16px;white-space:pre-wrap;word-break:break-word;font:13px/1.55 ui-monospace,Menlo,monospace}}
.prompt button{{position:absolute;top:8px;right:8px;background:var(--accent);color:#fff;border:0;border-radius:8px;padding:6px 10px;font:600 12px sans-serif;cursor:pointer}}
.src span{{color:var(--muted)}}
.guide{{font-weight:600}}
section{{margin-top:48px}}
footer{{margin-top:56px;color:var(--muted);font-size:14px}}
@media (max-width:600px){{nav ol{{columns:1}} th{{width:40%}}}}
</style>
</head>
<body>
<main>
<div class="kicker">FLUX 3.1 Image · updated {UPDATED}</div>
<h1>Awesome FLUX 3.1 prompts</h1>
<p class="lead">{esc(INTRO.replace("**", ""))}</p>
<p>From 85 launch-week posts on X. Source and JSON on <a href="https://github.com/{REPO}">GitHub</a>; step-by-step guides on <a href="{HOWTO}use-flux-3-1-image">varg how to</a>.</p>
<table>{facts}</table>
<nav><ol>{"".join(f'<li><a href="#{it["id"]}">{esc(it["title"])}</a></li>' for it in ITEMS)}</ol></nav>
{"".join(cards)}
<section id="run"><h2>Run these prompts</h2>
<p>Every prompt runs on <a href="https://varg.ai">varg</a>: one key for FLUX 3.1 and every other image, video, voice and music model, at the provider's price. Add the varg MCP server <code>https://mcp.varg.ai/mcp</code> to Claude, ChatGPT or Cursor (sign in, no key), or install the agent skill: <code>npx skills add vargHQ/skills --skill flux-3-1-image --skill varg-ai</code>. A new account gets $2.00 free, about sixty FLUX 3.1 images.</p>
<ul>{links}</ul></section>
<section id="questions"><h2>Questions</h2>{faq}</section>
<section id="sources"><h2>Sources</h2><ul>{sources}</ul></section>
<footer>Prompts are quoted word for word and belong to their authors, linked next to each one. Every image here was made by varg with FLUX 3.1 and shows made-up people and brands. Made by <a href="https://varg.ai">varg</a>.</footer>
</main>
<script>
document.querySelectorAll("[data-copy]").forEach(function(b){{b.addEventListener("click",function(){{var t=b.parentNode.querySelector("pre").textContent;try{{navigator.clipboard.writeText(t);b.textContent="Copied";setTimeout(function(){{b.textContent="Copy"}},1500)}}catch(e){{}}}})}});
</script>
</body>
</html>
'''


def sitemap():
    return f'''<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
  <url><loc>{SITE}</loc><lastmod>{UPDATED}</lastmod></url>
  <url><loc>{SITE}llms.txt</loc><lastmod>{UPDATED}</lastmod></url>
</urlset>
'''


FILES = {
    "README.md": md_readme,
    "prompts.json": prompts_json,
    "llms.txt": llms,
    "docs/index.html": site,
    "docs/llms.txt": llms,
    "docs/sitemap.xml": sitemap,
    "docs/robots.txt": lambda: f"User-agent: *\nAllow: /\nSitemap: {SITE}sitemap.xml\n",
}

if __name__ == "__main__":
    check = "--check" in sys.argv
    stale = []
    for name, fn in FILES.items():
        p = ROOT / name
        text = fn()
        if check:
            if not p.exists() or p.read_text() != text:
                stale.append(name)
        else:
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(text)
    if check and stale:
        sys.exit("out of date: " + ", ".join(stale) + " (run python3 build.py)")
    print("ok" if check else f"wrote {len(FILES)} files")
