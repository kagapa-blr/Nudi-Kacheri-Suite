---
layout: default
title: Writing User Guides
permalink: /developer/en/writing-user-guides.html
lang: en
---

# Writing User Guides

User guides are published in Kannada and English. Developer documentation, including this page, is in English only.

## Where the files are

| File | Purpose |
| --- | --- |
| `docs/user/en/<guide>/index.md` | English guide |
| `docs/user/kn/<guide>/index.md` | Kannada guide |
| `docs/_data/user_guides.yml` | Left menu and the cards on the overview page, in both languages |
| `docs/_layouts/guide.html` | Page layout with the menu and the "On this page" list |

The guide folders are `kannada-tools`, `document-editor`, `spreadsheet-editor`, `presentation-editor`, `pdf-editor`, `form-creator`, `diagram-viewer` and `plugins`.

## Fill in a placeholder

1. Open the guide in both languages. Each list item is a planned topic.
2. Replace the list under a heading with the instructions, or add a page for a long topic (see below).
3. Use the same headings in the same order in both languages. The language button opens the same page in the other language.
4. When the guide is ready in both languages, delete the "being written" note from both pages and the `status: planned` line from `docs/_data/user_guides.yml`.

## Add a page for one topic

Create the file with the same name in both languages, for example `docs/user/en/document-editor/page-numbers.md` and `docs/user/kn/document-editor/page-numbers.md`:

```markdown
---
layout: guide
title: Inserting page numbers
permalink: /user/en/document-editor/page-numbers.html
lang: en
---

# Inserting page numbers
```

In the Kannada file, use `/user/kn/` in `permalink` and `lang: kn`. Then turn the topic in the guide's list into a link: `[Inserting page numbers](page-numbers.html)`.

## Writing rules

- Test every step in Nudi Kacheri Suite before you publish it.
- Use the names shown in the application. In the Kannada guide, use the names from the Kannada interface.
- Take screenshots from Nudi Kacheri Suite and store them in `docs/assets/img/`.
- Prefer your own wording. If you adapt text from the ONLYOFFICE help, keep the attribution and the CC BY-SA 4.0 licence. See the [License page](../../license.html).
