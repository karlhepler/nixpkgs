# The website

Every game has one: Apple asks for a privacy page and a support page before a game can be sold, and the home page's job is to get people to the App Store. **Start it early**: a "Coming soon" page can be found in search months before the launch.

**Don't write it from nothing.** Take the newest sibling that has a site (`siblings` in `~/.config/new-game/settings.json`; the one with `AppStore/worker.js`), and copy the *machinery*, never the look or the words:

| Copy and adapt | What it is |
|---|---|
| `scripts/site.py` | makes the pages, the sitemap, the facts for search engines; `APP_ID` turns every "Coming soon" into Apple's button |
| `scripts/deploy-site.sh` | puts it up |
| `AppStore/worker.js`, `worker.test.mjs`, `wrangler.jsonc` | the server's few lines: always the secure address, no `www` |
| `AppStore/site/visits.js` | asks first, and loads nothing from Google before a yes |
| `AppStore/privacy.md` | the policy: read every sentence against *this* game |
| `flake.nix`, `.envrc` | give the repo `wrangler` |

After copying, search the new repo for the sibling's name, domain, Analytics id (`G-…`) and Search Console tag. One left behind counts this game's visits as the other's. Read the sibling's `notes/` on its website first: the traps are there.

## Who does what

| Step | Who |
|---|---|
| Domain: find free ones (`whois`), short, the game's name or name + "game" | Claude finds, **owner** picks and buys |
| Its DNS at Cloudflare; `wrangler` signed in | **Owner** signs in, in the browser. No token needed |
| `hello@` forwarding to the owner (Cloudflare Email Routing; receiving only) | **Owner** confirms the address, Claude the rest |
| The pages | Claude; new claims are shown to the owner first |
| Putting it up the first time | Claude, with the owner's yes |
| A new Analytics property and Search Console property | in the owner's browser, with their yes; they accept any terms |

## The pages
- **Home**: the real game first, big; one sentence; the button. How a page sells: skill `marketing`, `website-and-tracking.md`.
- **Support** and **privacy** (Apple gets both addresses), a 404 that leads home. Add a page only when it answers something people ask.
- Each has its own title, description, `canonical`, and a sharing picture of 1200 by 630. Also `robots.txt`, `sitemap.xml`, and schema.org facts (`VideoGame` with `MobileApplication`). Never copy the App Store's stars into them.
- Titles and headings use the words people really type: `marketing/search-terms.md`.

## Counting, from a visit to the App Store
1. **Google Analytics (GA4)**: a new property for each game, in the account the siblings use. Tag Manager isn't needed: one tag on the page does it all.
2. **Clicks to the store**: an event `app_store_click`, made from Google's own `click` where `link_domain` contains `apps.apple.com`, marked as a key event. Set it up before launch; see one arrive after.
3. **The rest of the way**: Google can't see inside the App Store. Every App Store link carries Apple's campaign label (`pt`, `ct`), and App Store Connect then shows downloads and sales for each `ct`. The link is made in App Store Connect, once the app has its number.
4. **Search Console**: a property for the site, proven by a tag in the home page (leave it in for good). Send the sitemap; ask for the home page to be read. From then on it shows what people typed to find the game.
5. Consent before counting. A site children may use: ask everybody, and see `marketing`'s section on it. Test with ad blockers off.

## Before saying it's up
- Open every page and file on the live address, again a few minutes later: new files can answer 404 while they spread.
- Look at 390, 820 and 1440 wide, and in **the newest iPhone Safari in the simulator**. A sibling's page was right in every other browser and broken there.
- A yes to counting: a visit shows in Analytics. A no: nothing is loaded from Google.

## The day it's on sale
Set `APP_ID`, put it up, tap the button on a phone, see the click arrive. Turn on Safari's banner (`apple-itunes-app`). Ask Search Console to read the home page again.
