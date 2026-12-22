# Case Notes on Recommendation: blog starter

A Quarto website for the *Who shares your name?* series. Long-form serif typography,
sidenotes in the margin, and tap-to-open **case notes** that explain terms without
interrupting the text.

## Run it

1. Install Quarto: <https://quarto.org/docs/get-started/> (or `pip install quarto-cli`).
2. In this folder: `quarto preview`. It opens the site and reloads as you edit.

## Write

| What | How |
|---|---|
| New post | Copy `posts/part-1-whats-in-a-name/` to a new folder and edit `index.qmd` |
| Case note | `{{< note big-o >}}` or `{{< note big-o "$O(\|V\|d)$" >}}` for custom wording |
| New term | Add an entry to `glossary.yml` (`term`, optional `label`, `def`, optional `more`) |
| Sidenote | Ordinary Markdown footnote `[^1]`: it appears in the right margin on desktop |
| Verdict box | `::: {.verdict grade="B"}` … `:::` |
| Chapter tag | `[Chapter 2]{.chapter-label}` on the line above a `##` heading |
| Cold open | `::: {.cold-open}` … `:::` |

Definitions are Markdown, so `$maths$`, *italics* and links work inside a card.
A missing glossary key renders with a red dashed underline and a warning in the console.

## How the case notes behave

* Desktop: click a dotted-underlined term and a card opens next to it, pointing at the word.
* Phones: tap it and the card slides up from the bottom of the screen.
* Close with ×, a tap outside, or Escape. Keyboard users can Tab to a term and press Enter.
* Avatar: by default an original magnifying-glass emblem (`_extensions/casenote/avatar.svg`).
  To use your own picture, put it in `assets/` and add this under `format: html:` in `_quarto.yml`:

  ```yaml
  include-in-header:
    text: '<meta name="casenote-avatar" content="https://YOUR-SITE/assets/your-avatar.png">'
  ```

## Design choices

* **Body:** Literata, a serif drawn for long reading on screens, at 19px with 1.65 line height
  and a ~70-character column.
* **Headings and card titles:** Fraunces, a warm old-style display serif.
* **Code:** JetBrains Mono. **Maths:** KaTeX.
* **Palette:** parchment `#FBF6EC`, ink brown `#2B2118`, umber `#4A3222`, burnt orange `#C2652A`, rust `#8C3B1E`.
* Everything is self-hosted (fonts in `assets/fonts`, KaTeX in `assets/katex`):
  no requests to Google or a CDN, and nothing breaks if a CDN goes down.
  All fonts are under the SIL Open Font License; KaTeX is MIT.

Colours live at the top of `styles/theme.scss`; card colours at the top of
`_extensions/casenote/casenote.css`.

## Publish (free, GitHub Pages)

1. Create a GitHub repository and push this folder.
2. Set `site-url` in `_quarto.yml` to your address.
3. Run `quarto publish gh-pages`. Quarto builds the site and pushes it to a `gh-pages` branch.

Then post the cold open and a link on Substack, so subscribers get the email and the
interactive version lives on your site.
