# Awesome FLUX 3.1 prompts

> FLUX 3.1 Image prompts, edits and 10-reference recipes from X, each re-run and measured: price, seconds, pixels changed.

![Awesome FLUX 3.1 prompts: edits that keep every other pixel, one scene from 10 references, every prompt re-run and measured](https://varghq.github.io/awesome-flux-3-1-prompts/og.jpg)

**Awesome FLUX 3.1 prompts** is a curated list of the prompts people shared in the first week of Black Forest Labs' FLUX 3.1 Image (released 2026-12-03), each credited and linked, and each re-run by us on FLUX 3.1 with its price and time. The short version: FLUX 3.1 is the image model to use when an edit must leave the rest of the photo alone (18% of the pixels changed for one sofa recolour, against 98-99% on GPT Image 2.6 and Nano Banana 2.1) and when one picture needs up to 10 references, at $0.02-0.03 an image.

Updated 2026-12-06 from 85 launch-week posts on X (about 420k views). Website: [https://varghq.github.io/awesome-flux-3-1-prompts/](https://varghq.github.io/awesome-flux-3-1-prompts/). Guides: [varg how to](https://varg.ai/how-to/use-flux-3-1-image).

## FLUX 3.1 in numbers

| | |
|---|---|
| Model | FLUX 3.1 Image by Black Forest Labs, released 2026-12-03, in two modes: Quality and Fast |
| Price on varg (1K / 2K / 4K) | Quality $0.03 / $0.06 / $0.28, Fast $0.02 / $0.04 / $0.11 an image; reference images do not change the price |
| Speed on varg, request to file | 5.6-7.7 s for a 1K image, 9.6-12.6 s for an edit, 12.7-19.9 s with three references (BFL's own figure: about 3 s) |
| References | up to 10 images, 20 MB each, called image 1, image 2… in the prompt |
| Edits | a local edit leaves the rest of the picture bit for bit: 18% of the pixels changed for one sofa recolour, against 98-99% on GPT Image 2.6 and Nano Banana 2.1 |
| Sizes at 1K | 1:1 1024×1024 · 16:9 1360×768 · 9:16 768×1360 · 3:4 880×1184 · 4:5 912×1152 |
| On varg via fal, not available | painted masks, web grounding, exact width and height |

Measured on varg's production API on 2026-12-05/06, except where a source is named.

## Contents

- [Edit one thing, keep every other pixel](#edit-keep-the-rest)
- [Day to night in one line](#day-to-night)
- [Your pets, product or cast in one scene](#ten-references)
- [One person, one product, one pet](#person-product-pet)
- [Restyle a room from a palette](#palette-restyle)
- [Add a person to a group photo](#add-a-person)
- [A landing page from one line](#landing-page)
- [A vintage comic cover with every word right](#comic-cover)
- [Your photo, knitted](#photo-to-object)
- [A poster laid out box by box](#bounding-boxes)
- [Same prompt, several models](#side-by-side)
- [Stress test: watermelon basketball and a centaur](#stress-test)
- [Run these prompts](#run-these-prompts)
- [Questions](#questions)
- [Sources](#sources)

<a id="edit-keep-the-rest"></a>

## Edit one thing, keep every other pixel

**How do I edit one thing with FLUX 3.1 and keep the rest of the photo?** FLUX 3.1's headline feature. A local edit changes only what you name: our sofa recolour changed 18% of the pixels, all inside the sofa. GPT Image 2.6 and Nano Banana 2.1 redrew 98-99% of the frame for the same sentence.

![The same sofa edit on FLUX 3.1 Image, GPT Image 2.6 and Nano Banana 2.1, with the pixels each one changed in orange](https://s3.varg.ai/files/194b94d0-58ff-4e8b-91de-4f1959d04013/file_202714afeeea.jpg)

```text
Change only the sofa: make it deep emerald-green velvet. Keep the room, the window, the trees, the table, the vase, the light and the camera exactly the same.
```

**Inputs:** one photo (the room).

**Our run:** $0.03, 12.3 s on varg. Changed pixels stay inside the sofa; on the other two models the trees, rug and plant all moved.

**Seen on X:** [@bfl_ai](https://x.com/bfl_ai/status/2128552192361763083) (BFL's launch thread: "Make it night, with the street lamp and the windows lit."); [@Intelligence_ai](https://x.com/Intelligence_ai/status/2128585372200587501) (DesignArena: five detail edits on one café still, FLUX vs Nano Banana 2.1)

**Tips:**

- One change per call; chain the next edit from the result.
- List what must stay, including "the camera".
- Colours as names plus hex codes; new text in quotes.
- Do changes of light or season last: they rewrite every pixel.

Full guide: https://varg.ai/how-to/edit-a-photo-without-changing-the-rest

<a id="day-to-night"></a>

## Day to night in one line

**How do I turn a daytime photo into night with FLUX 3.1?** BFL's own launch demo. The one line names what lights up; everything else keeps its place.

![A European side street relit from golden hour to night by FLUX 3.1, the street lamp and windows lit](https://s3.varg.ai/files/194b94d0-58ff-4e8b-91de-4f1959d04013/file_d462796a9175.jpg)

```text
Make it night, with the street lamp and the windows lit.
```

**Inputs:** one daytime photo.

**Our run:** $0.03 on varg. The shutters, bicycle and lemon tree stayed where they were.

**Seen on X:** [@bfl_ai](https://x.com/bfl_ai/status/2128552192361763083) (5.8k views)

**Tips:**

- Name the light sources you want on.
- A relight changes every pixel; make it the last edit in a chain.

Full guide: https://varg.ai/how-to/edit-a-photo-without-changing-the-rest

<a id="ten-references"></a>

## Your pets, product or cast in one scene

**How do I combine several reference images into one FLUX 3.1 picture?** Up to 10 reference photos in one call at no extra cost. Five separate pet photos became one card with every coat and marking kept and the script spelled right.

![Five separate pet photos combined by FLUX 3.1 into one holiday card in front of a fireplace and a Christmas tree](https://s3.varg.ai/files/194b94d0-58ff-4e8b-91de-4f1959d04013/file_d606b2c17df3.jpg)

```text
A cozy holiday card photo: the ginger cat from image 1, the brindle French bulldog puppy from image 2, the lop-eared rabbit from image 3, the golden retriever from image 4 and the green budgie from image 5 sit together on a rug in front of a decorated Christmas tree and a fireplace, each wearing a tiny red knitted scarf. Keep each animal's face, coat and markings exactly as in its photo. At the top, elegant gold script reads "Happy Holidays from all of us".
```

**Inputs:** five photos, one pet each, in this order.

**Our run:** $0.03 for the card on varg (the five pet photos were $0.02 each in Fast).

**Seen on X:** [@xeveryframe](https://x.com/xeveryframe/status/2128934783908819189) (ten pets, one holiday card (a platform post))

**Tips:**

- One subject per reference, large and clean.
- Call them image 1, image 2… in the order you pass them.
- Repeat the details that must match, in words.

Full guide: https://varg.ai/how-to/combine-reference-images-into-one-ai-image

<a id="person-product-pet"></a>

## One person, one product, one pet

**Can FLUX 3.1 keep the same person, product and pet in a new scene?** Three studio references in, one street photo out, with the face, the sweater, the stripe on the sneaker and the puppy's markings kept.

![Three references (a man, a sneaker, a puppy) and the street scene FLUX 3.1 and GPT Image 2.6 made from them](https://s3.varg.ai/files/194b94d0-58ff-4e8b-91de-4f1959d04013/file_81f218b62863.jpg)

```text
The young man from image 1 (same face, copper curls, freckles and mustard knit sweater) wears the white sneakers with the orange stripe from image 2 and walks the border collie puppy from image 3 on a leash along a sunny city sidewalk, full body, candid street photo, 35mm.
```

**Inputs:** a portrait, a packshot on white, a pet on white.

**Our run:** $0.03, 12.7 s on FLUX 3.1; GPT Image 2.6 kept them too for $0.09. Nano Banana 2.1 was refused by varg's moderation (a false positive).

**Seen on X:** [@bfl_ai](https://x.com/bfl_ai/status/2128552187861385409) ("Combine up to 10 reference images to put a product or character in a new setting.")

**Tips:**

- Use Quality, not Fast, when a face must match.
- If a harmless prompt is refused, reword the action; a refused job costs nothing.

Full guide: https://varg.ai/how-to/combine-reference-images-into-one-ai-image

<a id="palette-restyle"></a>

## Restyle a room from a palette

**How do I restyle a room from a palette or mood board with FLUX 3.1?** BFL's thread showed an attic bedroom in a new palette from a second image. The room keeps its layout; only colours and materials change.

![A Scandinavian living room restyled by FLUX 3.1 with magenta walls, a cobalt velvet sofa and a terracotta floor, the window and layout unchanged](https://s3.varg.ai/files/194b94d0-58ff-4e8b-91de-4f1959d04013/file_91a01e53127b.jpg)

```text
Restyle the living room in image 1 with the colours and materials of image 2: hot magenta lacquered walls, a cobalt blue velvet sofa, mustard bouclé cushions, a terracotta tile floor and a brushed brass floor lamp. Keep the room's layout, the window and the snowy trees, the furniture shapes and the camera exactly the same.
```

**Inputs:** the room first, the swatch card second.

**Our run:** $0.03 on varg. Layout, window, trees and furniture shapes stayed.

**Seen on X:** [@bfl_ai](https://x.com/bfl_ai/status/2128552187861385409) (multi-reference interior restyle)

**Tips:**

- Put the scene first so it keeps its framing.
- Say what the palette image supplies: colours and materials, not objects.

Full guide: https://varg.ai/how-to/combine-reference-images-into-one-ai-image

<a id="add-a-person"></a>

## Add a person to a group photo

**How do I add someone who missed the group photo with FLUX 3.1?** @morphedai posted the prompt pattern (their example shows real people, so we ran it on made-up ones). Only with the person's consent.

![Four friends on a sailboat with a fifth man in a green sweater added at the right end by FLUX 3.1](https://s3.varg.ai/files/194b94d0-58ff-4e8b-91de-4f1959d04013/file_eb15e32e56ea.jpg)

```text
Add the man from the second image to the right end of the group in the first image, sitting on the boat with his arm around his friend, laughing. Keep his face, ginger hair, freckles, green sweater and the lanyard exactly as in the selfie. Match the sunlight, colour and camera of the first image. Keep the other four people, the boat and the harbour unchanged.
```

**Inputs:** the group photo first, the selfie second.

**Our run:** $0.03 on varg. He joins with his face, hair and lanyard; the group shifts left a little to make room (24% of the pixels changed).

**Seen on X:** [@morphedai](https://x.com/morphedai/status/2129128596019253680) (the prompt pattern, in the author's reply)

**Tips:**

- Check the faces at the edge of the group: they move to make room.
- Match the light of the group photo in words.

Full guide: https://varg.ai/how-to/combine-reference-images-into-one-ai-image

<a id="landing-page"></a>

## A landing page from one line

**Can FLUX 3.1 design a website mockup from one line?** Nine words gave Adam Holter a full landing page with nav, product cards and prices. Our re-run came back with the same brand name, KOKO & CO.

![A coconut milk landing page mockup by FLUX 3.1 with the brand KOKO & CO., a hero, product cards and prices](https://s3.varg.ai/files/194b94d0-58ff-4e8b-91de-4f1959d04013/file_dc35b34d348b.jpg)

```text
Beautiful website design for a coconut milk company.
```

**Our run:** $0.03 on varg, 16:9.

**Seen on X:** [@AdamHoltererer](https://x.com/AdamHoltererer/status/2128555369081581573) (2.4k views)

**Tips:**

- Zoom in before you use it: small UI text can slip (the author found an error in another layout).

Full guide: https://varg.ai/how-to/use-flux-3-1-image

<a id="comic-cover"></a>

## A vintage comic cover with every word right

**Does FLUX 3.1 spell text right on posters and covers?** @abhinavflac's vintage comic covers had "every word spelled right". Our version uses no real publisher marks.

![A 1950s horror comic cover titled MIDNIGHT FEATURE made by FLUX 3.1, every word spelled right](https://s3.varg.ai/files/194b94d0-58ff-4e8b-91de-4f1959d04013/file_2445cbc825e2.jpg)

```text
Aged 1950s horror comic book cover, worn paper, halftone print. Masthead at the top: "MIDNIGHT FEATURE". Issue box top left: "No. 13" and "10¢". A lone night-shift projectionist looks up in terror as a shadowy creature crawls out of the cinema screen behind him. Tagline in a yellow banner at the bottom: "THE FILM THAT WATCHED BACK!". Every word spelled exactly as written, no other text.
```

**Our run:** $0.03 on varg, 3:4. Every word came out as written.

**Seen on X:** [@abhinavflac](https://x.com/abhinavflac/status/2128565213578584390) (vintage comic covers)

**Tips:**

- Quote every word you want printed and add "no other text".
- Counting is weaker than spelling: say the number and check it.

Full guide: https://varg.ai/how-to/use-flux-3-1-image

<a id="photo-to-object"></a>

## Your photo, knitted

**How do I turn my own photo into an object with FLUX 3.1?** @thomasthecosmic turned 236 minutes of his own telescope exposure into a knitted blanket on launch day: "this image edit was ready in 3s!"

![A nebula photograph turned by FLUX 3.1 into a chunky knitted blanket on a grey sofa](https://s3.varg.ai/files/194b94d0-58ff-4e8b-91de-4f1959d04013/file_ef23e1bd8967.jpg)

```text
Turn this astrophoto into a chunky hand-knitted wool blanket that carries the same nebula pattern and colours in its stitches, draped over a grey sofa in a cozy living room, soft daylight
```

**Inputs:** one photo of your own.

**Our run:** $0.03 on varg.

**Seen on X:** [@thomasthecosmic](https://x.com/thomasthecosmic/status/2128553280339169753) (astrophoto to blanket)

**Tips:**

- Say which part of the photo carries over ("the same pattern and colours").

Full guide: https://varg.ai/how-to/use-flux-3-1-image

<a id="bounding-boxes"></a>

## A poster laid out box by box

**How do I place elements exactly with FLUX 3.1 bounding boxes?** Each element goes in the box you draw and is tied to a word in the prompt. On varg use fal's shape: label, box with x_min/y_min/x_max/y_max, description.

![The MONOLITH exhibition poster by FLUX 3.1, headline, arch, date and venue each inside its bounding box](https://s3.varg.ai/files/194b94d0-58ff-4e8b-91de-4f1959d04013/file_7b1d4c27e3a4.jpg)

```text
Minimalist exhibition poster on warm textured bone paper. Large bold deep-charcoal grotesque headline reading "MONOLITH" <title_1> spans the top, a sculpted fluted terracotta arch <arch_1> stands in the center, a date block reading "DEC 03 - FEB 18" <dates_1> at lower left and a venue credit reading "BASEL PAVILION" <venue_1> at lower right.
```

**Inputs:** provider_options.fal.bounding_boxes (see the skill for the full call).

**Our run:** $0.03 on varg, 4:5. All four elements landed inside their boxes. The prompt is BFL's own example; BFL's native box shape is rejected by fal (422).

**Seen on X:** [@Scenario_gg](https://x.com/Scenario_gg/status/2128900080694395063) ("FLUX 3.1 put five objects into the five boxes we drew.")

**Tips:**

- Give every line of text its own box.
- Send the aspect ratio the boxes were drawn for.

Full guide: https://github.com/vargHQ/skills/blob/main/flux-3-1-image/SKILL.md

<a id="side-by-side"></a>

## Same prompt, several models

**Is FLUX 3.1 better than Nano Banana 2.1 and GPT Image 2.6?** The creator format people saved most in launch week (79 bookmarks over six posts), and not all of them crown FLUX: Seedream 5.5 won one adherence test.

![The same three-ink ski poster prompt on FLUX 3.1 Image, FLUX 3.1 Fast, Nano Banana 2.1 and GPT Image 2.6 with prices and times](https://s3.varg.ai/files/194b94d0-58ff-4e8b-91de-4f1959d04013/file_cdbc7b1dd905.jpg)

```text
Vintage travel poster for a ski town, flat screen-print style, three inks (navy #1B2A4A, cream #F3EADB, tomato red #E8492E). A lone skier carving down a steep slope under a big setting sun. Headline at the top in bold condensed letters: "ALPENGLOW". Small line at the bottom: "LAST LIFT 4:30 PM". No other text.
```

**Our run:** FLUX 3.1 $0.03 in 6.8 s, Fast $0.02 in 5.6 s, Nano Banana 2.1 $0.05 in 19.3 s, GPT Image 2.6 $0.06 in 8.6 s. All four spelled both lines right.

**Seen on X:** [@TomLikesRobots](https://x.com/TomLikesRobots/status/2128902661189558390) (about 30 scenes on five models, 51 bookmarks); [@ai_artworkgen](https://x.com/ai_artworkgen/status/2129336972258705622) (a first-roll adherence test FLUX lost)

**Tips:**

- One varg key runs all of them: three calls, about $0.14.

Full guide: https://varg.ai/how-to/flux-3-1-vs-nano-banana

<a id="stress-test"></a>

## Stress test: watermelon basketball and a centaur

**Where does FLUX 3.1 still go wrong?** The most-seen creator post of launch day (7.5k views). The author named the misses: "the centaur is wrong, and it's weird that there's a second watermelon in the hoop, but not a bad model at all".

```text
Two guys playing basketball with a watermelon, while a centaur hard as a handstand in the background.
```

**Our run:** Other limits testers found: weaker at anime than at photoreal (@studio_yebisu), "over stylizing" on a charcoal drawing (@rapp_dore_), object counts "a coin flip" (@prompt48), and 5-10 s at 1K in practice, not 3 (@DanBochman, @Frknsrdrgl).

**Seen on X:** [@AdamHoltererer](https://x.com/AdamHoltererer/status/2128554360959619172) (under 5 s, $0.03; prompt verbatim from the author's reply ("hard as" meant "does a"))

**Tips:**

- Check anatomy and counts before you ship.
- For anime and flat cartoon looks, try another model.

Full guide: https://varg.ai/how-to/flux-3-1-vs-nano-banana

## Run these prompts

Every prompt here runs on [varg](https://varg.ai): one key for FLUX 3.1 and every other image, video, voice and music model, at the provider's price.

**In Claude, ChatGPT, Cursor or any MCP client:** add the varg MCP server `https://mcp.varg.ai/mcp` (sign in, no key) and paste a prompt with "on FLUX 3.1". It shows the price before each image.

**In Claude Code, Codex or Grok:** install the FLUX 3.1 skill, then ask in plain words.

```bash
npx skills add vargHQ/skills --skill flux-3-1-image --skill varg-ai
```

**From the API:**

```bash
curl -s -X POST https://api.varg.ai/v2/tools/image/call \
  -H "Authorization: Bearer $VARG_API_KEY" -H "Content-Type: application/json" \
  -d '{"model":"flux_3_1_image","prompt":"Make it night, with the street lamp and the windows lit.","files":[{"url":"https://…/street.jpg"}]}'
```

With `files` the call goes to the edit route; without, to text to image. `flux_3_1_image_fast` is the Fast mode. A new varg account gets $2.00 free, about sixty FLUX 3.1 images.

Guides with every step:

- [How to use FLUX 3.1 Image: edits, references and prompts](https://varg.ai/how-to/use-flux-3-1-image)
- [How to edit a photo with AI without changing the rest](https://varg.ai/how-to/edit-a-photo-without-changing-the-rest)
- [How to combine reference images into one AI image](https://varg.ai/how-to/combine-reference-images-into-one-ai-image)
- [Best AI image models in 2026: FLUX 3.1 vs Nano Banana](https://varg.ai/how-to/flux-3-1-vs-nano-banana)
- [The flux-3-1-image agent skill (calls, sizes, bounding boxes, recipes)](https://github.com/vargHQ/skills/blob/main/flux-3-1-image/SKILL.md)
- [FLUX 3.1 Image on varg: model spec](https://varg.ai/models/flux_3_1_image.md)

## Questions

### What is FLUX 3.1 Image?

Black Forest Labs' image model released on 2026-12-03, in Quality and Fast modes: text to image and edits from up to 10 reference images, up to 4K. Artificial Analysis ranked it #7 in text to image and #8 in image editing on launch day.

### How much does FLUX 3.1 cost?

On varg $0.03 an image at 1K, $0.06 at 2K and $0.28 at 4K in Quality; $0.02, $0.04 and $0.11 in Fast. That is what fal bills, with no markup. Reference images do not change the price.

### Is FLUX 3.1 really 3 seconds?

That is the time on BFL's side. On varg a 1K image took 5.6-7.7 s from request to file and an edit 9.6-12.6 s. Testers on X measured 5-10 s at 1K and about 20 s at 2K, still 2-4 times faster than Nano Banana 2.1.

### Does FLUX 3.1 change the rest of the photo when I edit one thing?

Not in our runs: a sofa recolour changed 18% of the pixels, all inside the sofa, and adding a cat 3%. GPT Image 2.6 and Nano Banana 2.1 changed 98-99% of the pixels for the same edit.

### How do I get 2K or 4K from FLUX 3.1 on varg?

Put it in provider_options.fal.resolution ("2k" or "4k"). A top-level resolution field is dropped by the image tool today, so the image comes back at 1K.

### Can I use these prompts?

Yes. Each prompt is credited to the person who posted it, with a link to the post. The images here were made by varg with FLUX 3.1 and show made-up people and brands.

## Sources

- [Black Forest Labs launch post, 2026-12-03](https://x.com/bfl_ai/status/2128552176729694556)
- [BFL docs: FLUX 3.1 Image](https://docs.bfl.ml/flux_3_1/flux31_image_overview.md)
- [BFL docs: edit and control](https://docs.bfl.ml/flux_3_1/flux31_image_edit.md)
- [BFL docs: bounding boxes](https://docs.bfl.ml/flux_3_1/flux31_image_bounding_boxes.md)
- [Artificial Analysis rankings, 2026-12-03](https://x.com/ArtificialAnlys/status/2128584872960888950)
- [fal model page and prices](https://fal.ai/models/blackforestlabs/flux-3.1/text-to-image)

## Add a prompt

Open a pull request that adds an entry to `ITEMS` in `build.py`: a FLUX 3.1 prompt you or someone else posted, the link to the post, and what it made. Then run `python3 build.py`. Prompts made on FLUX 3.1 only, no real people's faces without their consent, no other brands' logos.

## Credits and license

Prompts are quoted word for word and belong to their authors, linked next to each one. Every image in this repo was made by varg with FLUX 3.1 and shows made-up people and brands. Text and code: MIT.

Made by [varg](https://varg.ai): one API, MCP and CLI for AI image, video, voice and music models. Browse more at [varg how to](https://varg.ai/how-to/).
