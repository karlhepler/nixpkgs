# The website, and following a click to a sale

Researched 2026-12-27. **[P]** the platform's own page. **[V]** vendor. **[J]** judgment. If the repo has its own website or release skill, it knows how to
build and deploy: use it, and bring only the marketing.

## Contents
1. The page · 2. Before launch · 3. Search engines · 4. The chain, and where it breaks · 5. Names for links · 6. Google Analytics · 7. Search Console ·
8. Privacy, and sites children might use · 9. Email lists

## 1. The page
No controlled tests of small app sites were found: these are sensible defaults, not proven levers.
1. One sentence: what it is, who it's for. In **text**, not only a logo. *[What you do] + [the feeling or result] + [devices]*.
2. The app working: a real picture or a silent 5 to 15 second loop, with a still for people who prefer less motion.
3. One App Store badge, devices and how it's paid for beside it. All of 1 to 3 on the first screen (people spend about 57% of their time there [NN/g, 2018]).
4. Three or four benefits, each with a real screenshot. 5. Doubts answered (ads, accounts, offline, privacy). 6. Honest proof: who made it, a tester's quote with
permission. Never invented. 7. The badge again. 8. Support, privacy, press.
- **Badge**: Apple's own art, unaltered, 40 px or taller, one a layout ([rules](https://developer.apple.com/app-store/marketing/guidelines/) [P]). Mac apps have their own.
- **Computers can't buy iPhone apps**: show a QR code beside the badge on wide screens.
- **Safari banner** in `<head>`: `<meta name="apple-itunes-app" content="app-id=APPID">`. A campaign can be added as `affiliate-data=pt=…&ct=site-banner&mt=8`, a form
  from developer forums, not Apple's reference; some report no data.
- Link previews (`og:title`, `og:image`) matter as much as the page: that picture is what a shared link shows.

## 2. Before launch
App Store pre-order beats a waitlist for a paid app [J]: it captures the purchase. A waitlist only if someone will write to it. "Coming soon" alone captures nothing.

## 3. Search engines
- Expect to win the app's own name and a few very specific phrases. In one study 1.74% of new pages reached Google's top 10 within a year [V].
- Pages in order: home; press; support that answers real questions; one or two honest pages on a particular use; one guide only the owner could write. A tool gains more from
  these than a game: people search for problems.
- **Never mass-produce pages.** "Would I publish this if Google didn't exist?" ([spam policy](https://developers.google.com/search/docs/essentials/spam-policies) [P])
- Each page: its own title and description, one `<h1>` in words, alt text, canonical link, sitemap.
- Structured data: `"@type": ["VideoGame","MobileApplication"]` for games (`VideoGame` alone earns nothing), `SoftwareApplication` for tools, with `offers`. Google's stars need a rating or
  review collected on your own site: **App Store ratings may not be copied in** [P].
- `llms.txt`: Google ignores it [P]. Skip. Normal, clear pages are what AI answers use too.

## 4. The chain, and where it breaks
```
post, ad, email --utm--> website (Analytics: a visit)
   --badge--> app_store_click (Analytics' last sight of them)
   --pt + ct--> App Store page --> App Store Connect: views, downloads, sales for that campaign
```
Nothing follows one person across. Use the same word on both sides and compare **totals**. Breaks: cookie refusals and blockers (Brave hides Analytics, the owner's own visits included);
the 24-hour limit; a computer visitor who buys on the phone; people who hear of it and search later (counted as App Store search).

**Campaign link** ([Apple](https://developer.apple.com/help/app-store-connect-analytics/acquisition/campaign-links/) [P]):
`https://apps.apple.com/app/apple-store/id<APPID>?pt=<PROVIDER>&ct=<CAMPAIGN>&mt=8`
- `pt` is the developer's account, the same for all their apps; found by making one link in App Store Connect. The first can't be made until an app has data, but one made for an earlier app
  should work for a new one (from Apple's wording; test it).
- `ct` up to 30 characters. Credit goes to the last campaign link used within 24 hours before a first download.
- **Nothing shows until 5 people download.** At 1.6% buying that is about 312 visitors. An empty campaign means "under 5", not zero.
- **Tag every badge**, not only ads: on iPhone, a visit from Chrome is otherwise credited to Chrome, not the site.
- Shorteners and link-in-bio pages hide the source.

## 5. Names for links
One word list for `utm_campaign` and `ct`: `channel-what-yymm`, lowercase, 30 characters at most. `utm_source` is the place, `utm_medium` the kind (`organic_social`, `referral`, `email`, `cpc`).
Examples: `reddit-launch-2701`, `press-9to5mac-2701`, `site-badge`, `site-qr`. **Five to eight names in all**: ten sales over ten names teach nothing. Keep the list in `marketing/app.md`. The site may carry
a visitor's campaign into the badge's `ct`, from a fixed list only.

## 6. Google Analytics (GA4)
- Outbound clicks are recorded already (`click`). In Admin ▸ Events create `app_store_click` where `event_name` equals `click` and `link_domain` equals `apps.apple.com`; mark it a key event [P]. **A click is not a sale.**
- Data retention 14 months; Google signals off; data sharing off; link Search Console. Use it for proportions and trends, never a count of people.
- Lighter: Cloudflare Web Analytics (free, no cookies, no click events), Plausible (paid), or the site's own `/get` redirect that counts taps on the server, with no cookie and nothing a blocker can hide.

## 7. Search Console, fifteen minutes a month
1. Searches with the app's name apart from the rest. 2. Many impressions, few clicks: rewrite that page's title. 3. Is each page indexed? 4. AI features' impressions. 5. Act on warnings only.
Rare searches are hidden, data is about two days late, history is 16 months.

## 8. Privacy, and sites children might use
Not legal advice; say when a lawyer is needed.
- Europe and the UK: ask before analytics cookies. The privacy page says what is collected, the same day it changes.
- **US children's law (COPPA), amended, in force since 2026-04-22.** A site can count as aimed at children from its look, characters, words and activities, even if adults buy. An ID in a cookie that can follow a person
  over time and across sites is personal information there; one used *only* to keep the site running or see how it works is allowed without a parent's consent, if nothing else is done with it
  ([definitions](https://www.law.cornell.edu/cfr/text/16/312.2)). Whether Google Analytics fits inside that is a lawyer's question. A consent banner a small child can tap is not a parent's consent. The FTC published warning-letter wording on 2026-12-22 about missing notice and data-retention statements.
- For a children's app's site, therefore: **no Google Analytics, ads tags or email form** on pages a child would enjoy; count taps on the server with no identifiers. If the owner wants analytics there, it needs a lawyer. No remarketing, ever.

## 9. Email lists
Only if someone will write every month or two. One list for all the owner's apps. A provider's hosted form, address only, confirmed by email. Every message carries a postal address (PO box is fine) and a way out.
