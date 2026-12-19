# brannstrom.org

Personal research site for Åke Brännström. One HTML file, no build step, no
JavaScript and no web fonts.

## Files

| File | What it is |
| --- | --- |
| `index.html` | The whole site, styling included. |
| `images/ake-portrait.jpg` | Portrait from the Umeå University staff page. |
| `favicon.svg` | Small branching symbol for the browser tab. |
| `figure-branching.py` | Draws the branching figure on the page. Not needed to run the site. |
| `CNAME` | Custom domain for GitHub Pages (brannstrom.org). |

## Publishing with GitHub Pages

1. Settings, Pages: deploy from branch `main`, folder `/ (root)`.
2. Custom domain: `brannstrom.org`, then tick Enforce HTTPS once the certificate is issued.
3. DNS at TierraNet (the domain's registrar and name servers): four A records for
   `brannstrom.org` pointing to GitHub Pages' addresses, and a CNAME record for `www`
   pointing to `brnstrom.github.io`. GitHub's help page "Managing a custom domain for
   your GitHub Pages site" lists the current addresses.

## Updating the figure

`python3 figure-branching.py > figure.svg`, then replace the `<svg>` inside
`<figure class="fig">` in `index.html`.

## Before going live

- The People lists have names and years but no links or current positions.
- Check Henrik Sjödin's year. The CVs disagree, 2013 or 2014.
- Two research-group links point at Swedish pages on umu.se.
- The files from the first draft (`styles.css`, `script.js`, the `*.svg` theme
  images and `download`) are no longer used and can be deleted.
