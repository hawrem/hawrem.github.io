# Personal academic site — Harem Abdalla Majeed

Static site. No build step, no dependencies, no tracking. Plain HTML and one stylesheet.

## Files

| File | Page |
|---|---|
| `index.html` | Home — carries the `Person` structured data |
| `profile.html` | Academic profile |
| `publications.html` | Publications — carries `ScholarlyArticle` / `Thesis` structured data for all six items |
| `teaching.html` | Teaching |
| `cv.html` | Curriculum vitae |
| `contact.html` | Contact |
| `style.css` | Stylesheet for all pages |

## Publishing on GitHub Pages

1. Create a GitHub account.
2. Create a **public** repository named exactly `USERNAME.github.io`, where `USERNAME` is your GitHub username.
3. On the repository page, choose **Add file → Upload files**, drag in all seven files, and commit.
4. Go to **Settings → Pages** and confirm the source is the `main` branch, root folder.
5. The site goes live at `https://USERNAME.github.io` within a few minutes.

## Two edits to make once the site is live

1. In `index.html`, add your site URL to the `sameAs` list in the structured data:

   ```json
   "sameAs": [
     "https://USERNAME.github.io",
     "https://orcid.org/0009-0004-3205-1440",
     ...
   ]
   ```

2. Add a canonical link inside `<head>` on every page, with that page's own URL:

   ```html
   <link rel="canonical" href="https://USERNAME.github.io/publications.html">
   ```

## Checking the structured data

Paste a page URL into Google's Rich Results Test or validator.schema.org. Both read the
`application/ld+json` blocks and report what they parse.

## Outstanding content

Search the HTML for `TODO` — four comments mark the places where information is missing:

- a definition of the "deontological zone" concept (`profile.html`)
- the years you taught Translation and Technology, and whether the coursebook rebuild is
  finished (`teaching.html`)
- your role in 2017–2019, before the 2020 appointment (`cv.html`)
- the rest of your conference presentations (`cv.html`)

These comments are invisible to visitors but will show to anyone reading the page source,
so remove them once filled.
