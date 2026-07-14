#!/usr/bin/env python3
"""Generate the full Hurleys Skip Hire mockup — 18 pages."""
import os

OUT = os.path.dirname(os.path.abspath(__file__))
PHONE = "0800 883 0426"
PHONE2 = "01707 643 066"

HEAD = """<!DOCTYPE html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@500;600;700&family=Barlow:wght@400;500;600&family=Saira+Stencil+One&display=swap" rel="stylesheet">
<link rel="stylesheet" href="css/style.css">
</head>
<body>
<a class="skip-link" href="#main">Skip to content</a>

<div class="topbar">
  <div class="wrap">
    <span>We service Barnet, Enfield, Potters Bar, North London &amp; Hertfordshire</span>
    <span class="postcodes">28 postcode districts covered</span>
  </div>
</div>
<header class="site-header">
  <div class="wrap">
    <a class="logo" href="index.html">
      <img src="images/logo-white.png" alt="Hurleys Skip Hire logo">
    </a>
    <button class="nav-toggle" aria-label="Menu" aria-expanded="false"><span></span></button>
    <nav class="nav" aria-label="Main">
      <a href="skip-hire.html">Skip Hire</a>
      <a href="locations.html">Locations</a>
      <a href="waste-transfer-station.html">Transfer Station</a>
      <a href="pricing.html">Pricing</a>
      <a href="faqs.html">FAQs</a>
      <a href="about.html">About</a>
      <a href="contact.html">Contact</a>
      <a class="nav-phone" href="tel:08008830426">{phone}</a>
    </nav>
  </div>
</header>
""".replace("{phone}", PHONE)

CTA = """
  <section class="section cta-band">
    <div class="wrap">
      <span class="eyebrow" style="color:var(--yellow)">Ready when you are</span>
      <h2>Skip on your drive as soon as tomorrow — often today.</h2>
      <div class="cta-phone"><span class="plate plate-lg">{phone}</span></div>
      <div class="cta-actions">
        <a class="btn btn-yellow" href="index.html#price-checker">Check prices by postcode</a>
        <a class="btn btn-ink" href="contact.html">Send an enquiry</a>
      </div>
    </div>
    <div class="watermark" aria-hidden="true">SKIP</div>
  </section>

</main>
""".replace("{phone}", PHONE)

FOOTER = """
<footer class="site-footer">
  <div class="wrap">
    <div class="footer-main">
      <div class="footer-brand">
        <img src="images/logo-white.png" alt="Hurleys Skip Hire logo">
        <p>Family-run skip hire &amp; waste management since 1984. Licensed waste carrier and transfer station — up to 90% of waste recycled.</p>
      </div>
      <div>
        <h4>Skip Hire</h4>
        <ul>
          <li><a href="skip-hire.html">Domestic Skip Hire</a></li>
          <li><a href="skip-hire.html#garden">Garden Waste</a></li>
          <li><a href="waste-transfer-station.html">Waste Transfer Station</a></li>
          <li><a href="waste-transfer-station.html#aggregates">Aggregates</a></li>
          <li><a href="pricing.html">Pricing &amp; Charges</a></li>
          <li><a href="permits.html">Skip Permits</a></li>
        </ul>
      </div>
      <div>
        <h4>Areas</h4>
        <ul>
          <li><a href="skip-hire-potters-bar.html">Potters Bar</a></li>
          <li><a href="skip-hire-enfield.html">Enfield</a></li>
          <li><a href="skip-hire-st-albans.html">St Albans</a></li>
          <li><a href="skip-hire-borehamwood.html">Borehamwood</a></li>
          <li><a href="locations.html">All areas →</a></li>
        </ul>
      </div>
      <div>
        <h4>Get in touch</h4>
        <ul>
          <li>Unit 24, Cranborne Road Industrial Estate, Potters Bar EN6 3JN</li>
          <li><a href="tel:08008830426">0800 883 0426</a> · <a href="tel:01707643066">01707 643 066</a></li>
          <li><a href="contact.html">Contact form</a></li>
          <li style="padding-top:0.6rem">Licensed with the Environment Agency · Waste carrier &amp; transfer station</li>
        </ul>
      </div>
    </div>
    <div class="footer-legal">
      <span>© 2026 Hurleys Waste Management. Redesign concept by AMP London Group. Prices shown are illustrative.</span>
      <ul>
        <li><a href="contact.html">Privacy</a></li>
        <li><a href="contact.html">Terms</a></li>
        <li><a href="faqs.html">FAQs</a></li>
      </ul>
    </div>
  </div>
</footer>

<script src="js/main.js"></script>
</body>
</html>
"""

CHECKER = """
      <div class="checker" data-checker id="price-checker">
        <h3>Instant skip prices</h3>
        <p class="checker-sub">Enter your postcode — prices include delivery, collection &amp; disposal.</p>
        <div class="checker-row">
          <input type="text" placeholder="E.G. EN6 3JN" aria-label="Your postcode">
          <button class="btn btn-ink" type="button">Get prices</button>
        </div>
        <div style="margin-top:0.8rem">
          <label style="font-family:var(--display);font-weight:600;text-transform:uppercase;font-size:0.85rem;letter-spacing:0.06em">Where will the skip go?
            <select style="margin-left:0.5rem;padding:0.4rem;border:2px solid var(--ink);border-radius:4px;font-family:var(--body)">
              <option value="drive">My driveway / private land</option>
              <option value="road">On the road</option>
            </select>
          </label>
        </div>
        <div class="checker-results" aria-live="polite">
          <div class="cr-head"></div>
          <div class="cr-grid">
            <div class="cr-item"><div class="cr-size">Midi 4yd</div><div class="cr-price" data-price="midi"></div></div>
            <div class="cr-item"><div class="cr-size">Builders 7yd</div><div class="cr-price" data-price="builders"></div></div>
            <div class="cr-item"><div class="cr-size">Maxi 12yd</div><div class="cr-price" data-price="maxi"></div></div>
          </div>
        </div>
        <div class="permit-flag">⚠ On-road skips need a council permit — we arrange it for you. See <a href="permits.html" style="color:var(--yellow)">permit costs</a>.</div>
        <p class="checker-note">Demonstration prices for this design concept — Hurleys will always confirm your exact quote. Same-day delivery: call {phone}.</p>
      </div>
""".replace("{phone}", PHONE)

PICKER = """
      <div class="picker" id="skip-picker">
        <h3>Which skip do I need?</h3>
        <p class="picker-sub">Three quick questions — no email address required.</p>
        <div class="picker-step" data-step="job">
          <div class="picker-q">1. What's the job?</div>
          <div class="picker-opts">
            <button data-val="small">Small clear-out, bathroom refit or garden tidy</button>
            <button data-val="medium">Kitchen refit, renovation or big declutter</button>
            <button data-val="big">Full house clearance or major project</button>
          </div>
        </div>
        <div class="picker-step" data-step="heavy">
          <div class="picker-q">2. Mostly heavy waste (soil, rubble, hardcore)?</div>
          <div class="picker-opts">
            <button data-val="yes">Yes — mostly heavy stuff</button>
            <button data-val="no">No — mixed or light waste</button>
          </div>
        </div>
        <div class="picker-step" data-step="volume">
          <div class="picker-q">3. How much is there?</div>
          <div class="picker-opts">
            <button data-val="little">A boot-load or two more than the bins can take</button>
            <button data-val="some">A small van's worth</button>
            <button data-val="lots">A whole room or more</button>
          </div>
        </div>
        <div class="picker-step picker-result">
          <h4></h4>
          <img src="images/skip-builders.png" alt="Recommended skip">
          <p class="pr-blurb"></p>
          <p class="pr-note" style="color:var(--steel);font-size:0.9rem;margin-top:0.5rem"></p>
          <a class="btn btn-green" href="index.html#price-checker">Check the price for my postcode</a><br>
          <button class="picker-restart" type="button">Start again</button>
        </div>
      </div>
"""

SKIPS = [
    ("midi", "Midi Skip", "4 yards", "1.0m H × 2.6m L × 1.5m W", "40–45 bin bags", "£235",
     "Small clear-outs, bathroom refits, garden tidy-ups."),
    ("builders", "Builders Skip", "7 yards", "1.15m H × 3.3m L × 1.75m W", "60–65 bin bags", "£285",
     "Our most popular — kitchen refits, renovations, bulky furniture."),
    ("maxi", "Maxi Skip", "12 yards", "1.8m H × 3.8m L × 1.78m W", "~120 bin bags", "£355",
     "House clearances and big, light-bulky loads."),
]


def skip_cards(link=True):
    out = '<div class="skip-grid reveal">\n'
    for key, name, yards, dims, bags, price, use in SKIPS:
        out += f"""        <div class="skip-card">
          <div class="skip-img"><img src="images/skip-{key}.png" alt="{name} — Hurleys coloured skip" loading="lazy"></div>
          <div class="skip-body">
            <h3>{name} <span class="plate">{price}<small> from</small></span></h3>
            <table class="skip-spec">
              <tr><td>Size</td><td>{yards}</td></tr>
              <tr><td>Dimensions</td><td>{dims}</td></tr>
              <tr><td>Holds</td><td>{bags}</td></tr>
            </table>
            <p class="skip-for">{use}</p>
            <a class="btn btn-green" href="index.html#price-checker">Price for my postcode</a>
          </div>
        </div>\n"""
    out += "      </div>"
    return out


LOCATIONS = {
    "potters-bar": ("Potters Bar", ["EN6"], "Our home town — the yard and transfer station are on Cranborne Road Industrial Estate, so Potters Bar deliveries are often same-day."),
    "enfield": ("Enfield", ["EN1", "EN2", "EN3"], "From Enfield Town to Ponders End, our lorries are in the borough every working day."),
    "st-albans": ("St Albans", ["AL1", "AL2", "AL3", "AL4"], "Serving the city and villages around it, with permits for on-road skips arranged through the council on your behalf."),
    "borehamwood": ("Borehamwood", ["WD6"], "Quick runs down the A1 make Borehamwood and Elstree one of our fastest delivery areas."),
    "hatfield": ("Hatfield", ["AL9", "AL10"], "Household clear-outs to business park refits — Hatfield is covered five days a week."),
    "hertford": ("Hertford", ["SG13", "SG14"], "County-town deliveries with the same family service we've offered since 1984."),
    "london-colney": ("London Colney", ["AL2"], "Just off the M25, London Colney deliveries slot in throughout the day."),
    "radlett": ("Radlett", ["WD7"], "Home renovations and landscaping projects across Radlett and Shenley."),
    "welwyn": ("Welwyn", ["AL6", "AL7", "AL8"], "Welwyn village and Welwyn Garden City both sit comfortably inside our patch."),
}


def esc(s):
    return s.replace("&", "&amp;").replace("&amp;amp;", "&amp;")


def page_hero(crumb, title, lede, watermark="SKIP", chips=None):
    chips_html = ""
    if chips:
        chips_html = '<div class="postcode-chips">' + "".join(f"<span>{c}</span>" for c in chips) + "</div>"
    return f"""
<main id="main">
  <section class="page-hero">
    <div class="wrap">
      <p class="breadcrumb"><a href="index.html">Home</a> / {crumb}</p>
      <h1>{title}</h1>
      <p class="lede">{lede}</p>
      {chips_html}
    </div>
    <div class="watermark" aria-hidden="true">{watermark}</div>
  </section>
"""


pages = {}

# ================= HOMEPAGE =================
pages["index.html"] = HEAD.format(
    title="Hurleys Skip Hire — Family-Run Skip Hire in Barnet, Enfield, Potters Bar, North London & Hertfordshire",
    desc="Skip hire from a family firm established 1984. Instant postcode prices, permits arranged, up to 90% of waste recycled at our own transfer station. Call 0800 883 0426.",
) + f"""
<main id="main">

  <section class="hero">
    <div class="hero-bg" style="background-image:url('images/hero-skips.webp')"></div>
    <div class="wrap">
      <div>
        <h1>Skip hire, <span class="hl">sorted in one call</span></h1>
        <p class="hero-sub">Family-run since 1984. Our own lorries, our own transfer station, and up to 90% of your waste recycled — across Barnet, Enfield, Potters Bar, North London and Hertfordshire.</p>
        <ul class="hero-points">
          <li>Delivery at a time that suits you — same-day often possible by phone</li>
          <li>On-road permits arranged for you</li>
          <li>Licensed waste carrier &amp; Environment Agency regulated</li>
        </ul>
      </div>
      {CHECKER}
    </div>
  </section>
  <div class="hazard" aria-hidden="true"></div>

  <section class="section">
    <div class="wrap">
      <div class="section-head reveal">
        <span class="eyebrow">Three sizes, one price up front</span>
        <h2>Pick your skip — prices include delivery, collection &amp; disposal</h2>
      </div>
      {skip_cards()}
    </div>
  </section>

  <section class="section section-concrete">
    <div class="wrap split reveal">
      <div>
        <span class="eyebrow">Not sure which size?</span>
        <h2>Get it right first time</h2>
        <p>Ordering too small means a second skip; too big wastes money. Answer three questions and we'll point you at the right one — the same advice our office gives on the phone every day.</p>
        <p>Heavy waste like soil and rubble has weight limits, so bigger isn't always better. The picker knows that too.</p>
      </div>
      {PICKER}
    </div>
  </section>

  <section class="section section-green">
    <div class="wrap">
      <div class="section-head reveal">
        <span class="eyebrow">Second-generation family firm</span>
        <h2>Est. 1984 — and still answering the phone ourselves</h2>
      </div>
      <div class="stats reveal">
        <div class="stat"><span class="plate plate-lg">1984</span><div class="stat-label">Established — 40+ years in waste</div></div>
        <div class="stat"><span class="plate plate-lg">90%</span><div class="stat-label">Of waste recycled at our own station</div></div>
        <div class="stat"><span class="plate plate-lg">28</span><div class="stat-label">Postcode districts covered</div></div>
        <div class="stat"><span class="plate plate-lg">24H</span><div class="stat-label">Enquiry response on business days</div></div>
      </div>
    </div>
  </section>

  <section class="section">
    <div class="wrap split reveal">
      <div class="split-img"><img src="images/yard-lorries.jpg" alt="Hurleys lorry fleet at the Potters Bar yard" loading="lazy"></div>
      <div>
        <span class="eyebrow">Where your waste goes</span>
        <h2>Our own waste transfer station</h2>
        <p>Everything we collect comes back to our licensed transfer station in Potters Bar, where it's sorted and separated in line with the waste hierarchy — up to 90% is recycled rather than landfilled.</p>
        <p>Got your own waste carrier's licence? You're welcome to tip at our station too. We also supply recycled aggregates — MOT Type 1, crushed concrete and road planings.</p>
        <a class="btn btn-green" href="waste-transfer-station.html">Visit the transfer station page</a>
      </div>
    </div>
  </section>

  <section class="section section-concrete">
    <div class="wrap">
      <div class="section-head reveal">
        <span class="eyebrow">Trust the licences, not the promises</span>
        <h2>Fully licensed &amp; accredited</h2>
      </div>
      <div class="trust reveal">
        <div class="trust-item"><div class="t-icon"><img src="images/icon-recycling.png" alt=""></div><div><strong>Environment Agency</strong><span>Licensed waste carrier &amp; registered transfer station</span></div></div>
        <div class="trust-item"><div class="t-icon">F</div><div><strong>FORS</strong><span>Fleet Operator Recognition Scheme accredited</span></div></div>
        <div class="trust-item"><div class="t-icon">ISO</div><div><strong>ISO Certified</strong><span>Audited quality &amp; environmental management</span></div></div>
        <div class="trust-item"><div class="t-icon">RHA</div><div><strong>RHA Member</strong><span>Road Haulage Association member</span></div></div>
      </div>
    </div>
  </section>

  <section class="section">
    <div class="wrap">
      <div class="section-head reveal">
        <span class="eyebrow">Local knowledge included</span>
        <h2>Where we deliver</h2>
        <p class="lede">Nine local hubs, 28 postcode districts, one yard in the middle of them all.</p>
      </div>
      <div class="insights-grid reveal">
""" + "".join(
    f'        <a class="insight-card" href="skip-hire-{slug}.html"><span class="i-date">{" · ".join(data[1])}</span><h3>Skip hire in {data[0]}</h3><p>{data[2]}</p><span class="i-tag">Local prices &amp; permits →</span></a>\n'
    for slug, data in LOCATIONS.items()
) + f"""      </div>
    </div>
  </section>

  <section class="section section-concrete">
    <div class="wrap">
      <div class="section-head reveal">
        <span class="eyebrow">Straight answers</span>
        <h2>Asked every day</h2>
      </div>
      <div class="faq reveal">
        <details>
          <summary>Can I book same-day delivery?</summary>
          <div class="faq-a">Yes — call {PHONE} and if a lorry's free we'll get a skip to you the same day. Online bookings need 48 hours' notice.</div>
        </details>
        <details>
          <summary>Do I need a permit for my skip?</summary>
          <div class="faq-a">Only if it goes on the public highway. We arrange the permit for you — costs vary by council (Enfield £97, Barnet from £83.30, Hertsmere £48 for two weeks). Driveway skips need no permit.</div>
        </details>
        <details>
          <summary>How is my waste processed?</summary>
          <div class="faq-a">Everything returns to our licensed Waste Transfer Station in Potters Bar, where it's sorted and separated — up to 90% is recycled in line with the waste hierarchy.</div>
        </details>
      </div>
      <p style="margin-top:1.6rem"><a class="btn btn-ink" href="faqs.html">All FAQs</a></p>
    </div>
  </section>
{CTA}{FOOTER}"""

# ================= SKIP HIRE HUB =================
pages["skip-hire.html"] = HEAD.format(
    title="Skip Hire — Sizes, Prices & Garden Waste | Hurleys Skip Hire",
    desc="Midi, Builders and Maxi skips with prices up front. Domestic, commercial and garden waste skip hire across North London and Hertfordshire.",
) + page_hero("Skip Hire", "Skips for every job — domestic, commercial &amp; garden",
              "Three sizes, honest advice on which one you actually need, and prices that include delivery, collection and disposal.") + f"""
  <section class="section">
    <div class="wrap">
      {skip_cards()}
    </div>
  </section>

  <section class="section section-concrete" id="garden">
    <div class="wrap split reveal">
      <div>
        <span class="eyebrow">Garden waste</span>
        <h2>Green waste? Even greener disposal.</h2>
        <p>Grass, hedge trimmings, branches, soil and turf can all go in our skips — and because garden waste sorts cleanly at our transfer station, it's some of the most recyclable material we handle.</p>
        <p>For soil-heavy jobs remember the weight limits: a level-filled Midi or Builders skip is usually the right call. Ask the picker, or just ring us.</p>
        <a class="btn btn-green" href="index.html#price-checker">Check garden skip prices</a>
      </div>
      {PICKER}
    </div>
  </section>

  <section class="section">
    <div class="wrap">
      <div class="section-head reveal">
        <span class="eyebrow">No room for a skip?</span>
        <h2>Wait &amp; load service</h2>
        <p class="lede">On a red route or tight street? Our driver waits while you load — typically up to 30 minutes — then takes the waste straight back to the transfer station. No permit needed.</p>
      </div>
      <p class="reveal"><a class="btn btn-green" href="contact.html">Ask about wait &amp; load</a>&nbsp;&nbsp;<a class="btn btn-ink" href="tel:08008830426">{PHONE}</a></p>
    </div>
  </section>
{CTA}{FOOTER}"""

# ================= LOCATIONS INDEX =================
pages["locations.html"] = HEAD.format(
    title="Areas We Cover — Skip Hire Locations | Hurleys Skip Hire",
    desc="Hurleys deliver skips across Barnet, Enfield, Potters Bar, North London and Hertfordshire — 28 postcode districts from our Potters Bar yard.",
) + page_hero("Locations", "One yard, 28 postcode districts",
              "Every delivery starts from Cranborne Road, Potters Bar — which keeps us fast everywhere from Enfield to St Albans.",
              watermark="EN6",
              chips=["AL1–10", "EN1–8", "N11–21", "NW7", "SG3–14", "WD6/7/17/23–25"]) + """
  <section class="section">
    <div class="wrap">
      <div class="insights-grid reveal">
""" + "".join(
    f'        <a class="insight-card" href="skip-hire-{slug}.html"><span class="i-date">{" · ".join(data[1])}</span><h3>Skip hire in {data[0]}</h3><p>{data[2]}</p><span class="i-tag">Local page →</span></a>\n'
    for slug, data in LOCATIONS.items()
) + f"""      </div>
      <p style="margin-top:2rem" class="reveal">Not listed? We cover 28 postcode districts — put your postcode in the <a href="index.html#price-checker" style="color:var(--green);font-weight:600">price checker</a> or call {PHONE}.</p>
    </div>
  </section>
{CTA}{FOOTER}"""

# ================= LOCATION PAGES =================
for slug, (town, pcs, intro) in LOCATIONS.items():
    pages[f"skip-hire-{slug}.html"] = HEAD.format(
        title=f"Skip Hire in {town} — Prices & Permits | Hurleys Skip Hire",
        desc=f"Skip hire in {town} ({', '.join(pcs)}) from family-run Hurleys — est. 1984. Midi, Builders and Maxi skips, permits arranged, up to 90% recycled.",
    ) + page_hero(f'<a href="locations.html">Locations</a> / {town}',
                  f"Skip hire in {town}",
                  esc(intro), watermark=pcs[0], chips=pcs) + f"""
  <section class="section">
    <div class="wrap">
      <div class="section-head reveal">
        <span class="eyebrow">{town} prices</span>
        <h2>Same skips, same family service</h2>
        <p class="lede">Prices below include delivery to {town}, collection and disposal at our own transfer station.</p>
      </div>
      {skip_cards()}
    </div>
  </section>

  <section class="section section-concrete">
    <div class="wrap split reveal">
      <div class="split-img"><img src="images/lorry-photo.jpg" alt="Hurleys skip lorry out on delivery" loading="lazy"></div>
      <div>
        <span class="eyebrow">Permits in {town}</span>
        <h2>On the road? We handle the paperwork.</h2>
        <p>If your skip needs to sit on the public highway in {town}, a council permit is required — and we arrange it for you as part of the booking. Driveway placements need no permit at all.</p>
        <p>Costs and lead times vary by council; see our <a href="permits.html" style="color:var(--green);font-weight:600">permits page</a> for the current fee tables.</p>
        <a class="btn btn-green" href="index.html#price-checker">Check {town} prices</a>
      </div>
    </div>
  </section>
{CTA}{FOOTER}"""

# ================= WASTE TRANSFER STATION =================
pages["waste-transfer-station.html"] = HEAD.format(
    title="Waste Transfer Station & Aggregates — Potters Bar | Hurleys",
    desc="Hurleys' licensed waste transfer station in Potters Bar recycles up to 90% of incoming waste. Trade tipping welcome with a waste carrier's licence. Recycled aggregates supplied.",
) + page_hero("Waste Transfer Station", "Where 90% beats the tip",
              "Everything we collect is sorted and separated at our own licensed station in Potters Bar — up to 90% recycled, in line with the waste hierarchy.",
              watermark="90%") + f"""
  <section class="section">
    <div class="wrap split reveal">
      <div class="split-img"><img src="images/transfer-station.jpg" alt="Sorting waste at the Hurleys transfer station" loading="lazy"></div>
      <div>
        <span class="eyebrow">How it works</span>
        <h2>Sorted, separated, recycled</h2>
        <p>Skips come back to Cranborne Road where wood, metal, hardcore, green waste and recyclables are separated out. Only what genuinely can't be recovered goes to landfill.</p>
        <p>We're fully licensed with the Environment Agency as both a waste carrier and a transfer station — our Certificate of Registration under the Waste (England and Wales) Regulations 2011 is available on request.</p>
      </div>
    </div>
  </section>

  <section class="section section-concrete">
    <div class="wrap split reveal">
      <div>
        <span class="eyebrow">Trade customers</span>
        <h2>Tip with us</h2>
        <p>If your company holds its own Waste Carriers' Licence, you're welcome to bring waste directly to our station — quick turnaround, honest weighbridge, and it all feeds the same 90% recycling target.</p>
        <p>Need a licence? Apply through the Government's Waste Carriers portal — or ask us and we'll point you the right way.</p>
        <a class="btn btn-green" href="contact.html">Arrange trade tipping</a>
      </div>
      <div class="split-img"><img src="images/yard-banner.jpg" alt="Hurleys yard at Cranborne Road Industrial Estate" loading="lazy"></div>
    </div>
  </section>

  <section class="section" id="aggregates">
    <div class="wrap">
      <div class="section-head reveal">
        <span class="eyebrow">Aggregates</span>
        <h2>Recycled aggregates, supplied back out</h2>
        <p class="lede">The other half of the recycling story — crushed and screened materials ready for your next job.</p>
      </div>
      <div class="insights-grid reveal">
        <div class="insight-card"><img src="images/aggregates-mot1.jpg" alt="MOT Type 1 aggregate" style="border-radius:4px;margin-bottom:0.6rem" loading="lazy"><h3>MOT Type 1</h3><p>Sub-base for driveways, paths and hardstandings.</p></div>
        <div class="insight-card"><img src="images/aggregates-concrete.jpg" alt="Crushed concrete" style="border-radius:4px;margin-bottom:0.6rem" loading="lazy"><h3>Crushed Concrete</h3><p>Recycled 6F2 for fill and levelling projects.</p></div>
        <div class="insight-card"><img src="images/road-planings.jpg" alt="Road planings" style="border-radius:4px;margin-bottom:0.6rem" loading="lazy"><h3>Road Planings</h3><p>A budget-friendly surface for tracks and farm roads.</p></div>
      </div>
      <p style="margin-top:1.6rem" class="reveal"><a class="btn btn-green" href="contact.html">Ask about aggregate supply</a></p>
    </div>
  </section>
{CTA}{FOOTER}"""

# ================= PERMITS =================
pages["permits.html"] = HEAD.format(
    title="Skip Permits — Council Fees & How It Works | Hurleys Skip Hire",
    desc="On-road skips need a council permit — Hurleys arrange it for you. Current fees for Enfield, Barnet and Hertsmere councils.",
) + page_hero('<a href="pricing.html">Pricing</a> / Permits', "Skip permits, handled for you",
              "A permit is required when your skip sits on the public highway. We arrange most permits on your behalf — these are the current council fees.",
              watermark="£97") + """
  <section class="section">
    <div class="wrap reveal">
      <table class="data-table">
        <caption>Enfield</caption>
        <tr><th>Item</th><th>Fee</th></tr>
        <tr><td>14-day initial licence</td><td>£97.00</td></tr>
        <tr><td>14-day extension licence</td><td>£97.00</td></tr>
        <tr><td>Inspection fee — skip placed off the highway</td><td>£97.00</td></tr>
        <tr><td>Unlit skip call-out (charged to skip company, passed to hirer per T&amp;Cs)</td><td>£148.00</td></tr>
        <tr><td>Off-road deposit — skip on a driveway (against pavement damage)</td><td>£500–£1,000</td></tr>
      </table>
      <table class="data-table">
        <caption>Barnet</caption>
        <tr><th>Item</th><th>Fee</th></tr>
        <tr><td>2-week licence (subject to customer suspending parking bay)</td><td>£83.30</td></tr>
        <tr><td>4-week licence (subject to customer suspending parking bay)</td><td>£166.60</td></tr>
        <tr><td>Unlicensed skip found on highway</td><td>£312.70</td></tr>
        <tr><td>Traffic-sensitive site inspection (per skip)</td><td>£74.05</td></tr>
      </table>
      <p style="max-width:70ch;margin-bottom:1.5rem">To suspend a parking bay in Barnet, the householder contacts the council directly — Hurleys can't do this part for you.</p>
      <table class="data-table">
        <caption>Hertsmere</caption>
        <tr><th>Item</th><th>Fee</th></tr>
        <tr><td>2-week licence</td><td>£48.00</td></tr>
      </table>
      <table class="data-table">
        <caption>Broxbourne</caption>
        <tr><th>Item</th><th>Fee</th></tr>
        <tr><td>On-road skip licences</td><td>Not available — council does not issue them</td></tr>
      </table>
      <p style="max-width:70ch">Local authorities can decline a permit, and additional inspection fees sometimes apply. If in doubt, call the office — it's quicker than the council's hold music.</p>
    </div>
  </section>
""" + CTA + FOOTER

# ================= PRICING =================
pages["pricing.html"] = HEAD.format(
    title="Pricing & Additional Charges | Hurleys Skip Hire",
    desc="Transparent skip hire pricing: instant postcode prices, permit fees and the additional charges that other firms hide in the small print.",
) + page_hero("Pricing", "Prices you can see before you call",
              "Skip prices by postcode, permit fees by council, and the extras spelled out — because surprises belong in birthdays, not invoices.",
              watermark="£") + f"""
  <section class="section">
    <div class="wrap" style="max-width:760px">
      {CHECKER}
    </div>
  </section>

  <section class="section section-concrete">
    <div class="wrap reveal">
      <div class="section-head">
        <span class="eyebrow">The small print, printed large</span>
        <h2>Additional charges</h2>
        <p class="lede">Some items cost more to process because they need specialist handling. Typical examples:</p>
      </div>
      <table class="data-table">
        <tr><th>Item</th><th>Why</th><th>Typical charge</th></tr>
        <tr><td>Fridges &amp; freezers</td><td>Specialist degassing required</td><td>from £35 each</td></tr>
        <tr><td>Mattresses</td><td>Manual dismantling for recycling</td><td>from £25 each</td></tr>
        <tr><td>Plasterboard</td><td>Must be separated from mixed waste by law</td><td>from £30</td></tr>
        <tr><td>Overloaded skip</td><td>Can't be transported safely above level fill</td><td>quoted on collection</td></tr>
        <tr><td>Permit &amp; parking-bay costs</td><td>Set by each council</td><td>see <a href="permits.html">permits</a></td></tr>
      </table>
      <p style="max-width:70ch">Charges shown are illustrative for this design concept — Hurleys confirm all fees when you book. Never allowed in any skip: tyres, wet paint, batteries, asbestos and gas bottles. Ask the assistant (bottom right) if you're unsure.</p>
    </div>
  </section>
{CTA}{FOOTER}"""

# ================= FAQS =================
FAQS = [
    ("Can I book my skip online?", f"Yes — online booking needs 48 hours' notice. For same-day or next-day delivery, call {PHONE} and we'll do our best."),
    ("Can I book same-day delivery?", f"Often, yes — call {PHONE} in the morning and if a lorry is free we'll deliver the same day."),
    ("What is a wait and load service?", "The driver waits (typically up to 30 minutes) while you load the skip, then takes it straight away. Ideal for red routes and streets where a skip can't be left — and no permit is needed."),
    ("How much space is required for delivery?", "Our lorries need roughly the width of two parked cars and clearance overhead — no low branches or cables. If you're unsure, send us a photo of the spot and we'll confirm."),
    ("Where do you deliver to?", "Barnet, Enfield, Potters Bar, North London and Hertfordshire — 28 postcode districts across AL, EN, N, NW7, SG and WD. Use the postcode checker on the homepage."),
    ("Do I need a permit for my skip?", "Only if it's placed on the public highway (including some parking bays). We arrange permits on your behalf — see the permits page for each council's fees. Driveway skips need no permit."),
    ("Can you put garden waste into a skip?", "Yes — grass, trimmings, branches, soil and turf are all fine, and garden waste recycles particularly well at our transfer station."),
    ("What size skip is best for garden waste?", "Soil and turf are heavy, so a level-filled Midi (4yd) or Builders (7yd) skip is usually right. For light green waste a Maxi gives the most room."),
    ("Will the skip damage my driveway?", "We position skips carefully, and boards can be used to spread the load on block paving or delicate surfaces. Mention your surface when booking."),
    ("How high can I fill the skip?", "Level with the top rail — that's the legal limit for safe transport. Overfilled skips can't be collected until they're levelled."),
    ("What size skip should I get?", "Use the \"Which skip do I need?\" picker on the skip hire page — or call and describe the job. Too small means a second skip; too big wastes money."),
    ("Do I need a driveway to hire a skip?", "No — with a council permit the skip can sit on the road, or use our wait &amp; load service where a permit isn't practical."),
    ("What can't I put in a skip?", "Tyres, wet paint, batteries (fire risk!), fridges and freezers, asbestos, gas bottles, and plasterboard mixed with other waste. Some carry surcharges instead — see pricing."),
    ("What can I put in a skip?", "Most household, garden and building waste: furniture, wood, metal, rubble, soil, packaging and general clear-out contents."),
    ("How is my waste processed?", "Everything returns to our licensed Waste Transfer Station in Potters Bar, where it's sorted and separated in line with the waste hierarchy — up to 90% is recycled."),
]
faq_html = "".join(
    f'        <details>\n          <summary>{q}</summary>\n          <div class="faq-a">{a}</div>\n        </details>\n'
    for q, a in FAQS
)
pages["faqs.html"] = HEAD.format(
    title="FAQs — Skip Hire Questions Answered | Hurleys Skip Hire",
    desc="Every question we get asked about skip hire: sizes, permits, garden waste, what can and can't go in, and how your waste is processed.",
) + page_hero("FAQs", "Asked every day, answered honestly",
              "Forty years of the same questions — here are the straight answers.", watermark="?") + f"""
  <section class="section">
    <div class="wrap reveal">
      <div class="faq">
{faq_html}      </div>
    </div>
  </section>
{CTA}{FOOTER}"""

# ================= ABOUT =================
pages["about.html"] = HEAD.format(
    title="About Hurleys — Family-Run Since 1984 | Hurleys Skip Hire",
    desc="Hurleys Waste Management is a second-generation family skip hire business established in 1984, fully licensed with the Environment Agency.",
) + page_hero("About", "Second generation. Same standards.",
              "Hurleys Waste Management, established 1984 — a family skip hire and waste business with over 40 years of industry knowledge.",
              watermark="1984") + f"""
  <section class="section">
    <div class="wrap split reveal">
      <div class="split-img"><img src="images/yard-lorries.jpg" alt="The Hurleys fleet lined up at the Potters Bar yard" loading="lazy"></div>
      <div>
        <span class="eyebrow">The firm</span>
        <h2>Built on repeat customers</h2>
        <p>Hurleys is a second-generation skip hire and waste management business. The people who answer the phone are the people who run the firm — which is why help and advice come before the sales pitch.</p>
        <p>All waste is transported to our own Waste Transfer Station for sorting and recycling, and we constantly review our processes against current environmental regulations.</p>
        <p>We hold a Certificate of Registration under the Waste (England and Wales) Regulations 2011, and our transfer station licence is available to view — ask and we'll send both.</p>
      </div>
    </div>
  </section>

  <section class="section section-green">
    <div class="wrap">
      <div class="section-head reveal">
        <span class="eyebrow">Accountability</span>
        <h2>Licensed, accredited &amp; inspected</h2>
      </div>
      <div class="trust reveal">
        <div class="trust-item"><div class="t-icon"><img src="images/icon-recycling.png" alt=""></div><div><strong>Environment Agency</strong><span>Waste carrier &amp; transfer station licences</span></div></div>
        <div class="trust-item"><div class="t-icon">F</div><div><strong>FORS</strong><span>Fleet Operator Recognition Scheme</span></div></div>
        <div class="trust-item"><div class="t-icon">ISO</div><div><strong>ISO Certified</strong><span>Quality &amp; environmental management</span></div></div>
        <div class="trust-item"><div class="t-icon">RHA</div><div><strong>RHA Member</strong><span>Road Haulage Association</span></div></div>
      </div>
    </div>
  </section>

  <section class="section">
    <div class="wrap">
      <div class="section-head reveal">
        <span class="eyebrow">Join us</span>
        <h2>Jobs at Hurleys</h2>
        <p class="lede">HGV drivers, yard operatives and office staff — when we're hiring, it's listed here. Fancy working for a firm where the boss knows your name?</p>
      </div>
      <p class="reveal"><a class="btn btn-green" href="contact.html">Ask about current vacancies</a></p>
    </div>
  </section>
{CTA}{FOOTER}"""

# ================= BLOG =================
POSTS = [
    ("March 2026", "What is the waste management hierarchy?", "Recycling", "Reduce, reuse, recycle, recover — the legal framework that decides what happens to every skip we empty."),
    ("March 2026", "What happens to skip waste?", "Recycling", "Follow one skip from your driveway through the transfer station — and see where the 90% goes."),
    ("November 2025", "How to dispose of lithium batteries safely", "Safety", "The fastest-growing fire risk in the waste industry — and why batteries must never go in a skip."),
    ("November 2025", "How high can you fill a skip?", "How-to", "Level with the top rail — here's why that rule exists and what happens if you ignore it."),
    ("October 2025", "How to hire a skip with Hurleys", "How-to", "Postcode, size, permit if you need one — the whole process in five minutes."),
    ("October 2025", "Can you put paint in a skip?", "Waste rules", "Wet paint no, dried paint usually yes — the simple trick that makes tins skip-safe."),
    ("September 2025", "Do you need a permit for a skip?", "Permits", "Driveway or highway? The one question that decides it, plus current council fees."),
    ("September 2025", "Can you put tyres in a skip?", "Waste rules", "No — and here's why, plus the cheapest legal way to get rid of them."),
]
posts_html = "".join(
    f'        <a class="insight-card" href="blog.html"><span class="i-date">{d}</span><h3>{esc(t)}</h3><p>{esc(x)}</p><span class="i-tag">{tag} →</span></a>\n'
    for d, t, tag, x in POSTS
)
pages["blog.html"] = HEAD.format(
    title="Blog — Skip Hire Advice & Waste News | Hurleys Skip Hire",
    desc="Plain-English advice on skip sizes, permits, waste rules and recycling from the Hurleys team.",
) + page_hero("Blog", "Advice from the yard",
              "What can go in, what can't, and what happens to it after — written by people who actually sort the stuff.", watermark="NEWS") + f"""
  <section class="section">
    <div class="wrap">
      <div class="insights-grid reveal">
{posts_html}      </div>
    </div>
  </section>
{CTA}{FOOTER}"""

# ================= CONTACT =================
pages["contact.html"] = HEAD.format(
    title="Contact Hurleys Skip Hire — Potters Bar | 0800 883 0426",
    desc="Call 0800 883 0426 or 01707 643 066, or send the form. Unit 24 Cranborne Road Industrial Estate, Potters Bar EN6 3JN. Enquiries answered within 24 hours on business days.",
) + page_hero("Contact", "Talk to a human, not a hold queue",
              "We respond to enquiries within 24 hours on business days — and the phone is always faster.", watermark="EN6") + f"""
  <section class="section">
    <div class="wrap">
      <div class="office-grid reveal">
        <div class="office-card">
          <h3>Call us</h3>
          <div class="office-line">Freephone: <a href="tel:08008830426">{PHONE}</a></div>
          <div class="office-line">Local: <a href="tel:01707643066">{PHONE2}</a></div>
          <div class="office-line" style="margin-top:0.8rem;color:var(--steel)">Same-day skips are phone-only — if you need it today, ring us.</div>
        </div>
        <div class="office-card">
          <h3>Find us</h3>
          <address>Unit 24, Cranborne Road Industrial Estate<br>Potters Bar, Hertfordshire EN6 3JN</address>
          <div class="office-line" style="color:var(--steel)">Trade tipping by arrangement — bring your waste carrier's licence.</div>
        </div>
        <div class="office-card">
          <h3>Email</h3>
          <div class="office-line"><a href="mailto:info@skiphire4london.co.uk">info@skiphire4london.co.uk</a></div>
          <div class="office-line" style="margin-top:0.8rem;color:var(--steel)">We reply within 24 hours on business days — call if you've not heard back.</div>
        </div>
      </div>
    </div>
  </section>

  <section class="section section-concrete">
    <div class="wrap">
      <div class="section-head reveal">
        <span class="eyebrow">Or send the form</span>
        <h2>Tell us about the job</h2>
      </div>
      <form class="contact-form reveal" onsubmit="event.preventDefault(); this.innerHTML='<p class=\\'lede\\'>Thanks — enquiry received. We\\'ll come back to you within one business day. <em>(Demonstration only — no message has been sent.)</em></p>';">
        <div><label for="cf-name">Your name</label><input id="cf-name" type="text" required></div>
        <div><label for="cf-contact">Phone or email</label><input id="cf-contact" type="text" required></div>
        <div><label for="cf-pc">Postcode</label><input id="cf-pc" type="text" placeholder="e.g. EN6 3JN"></div>
        <div><label for="cf-need">What do you need?</label>
          <select id="cf-need">
            <option>Skip hire — home</option>
            <option>Skip hire — trade / commercial</option>
            <option>Wait &amp; load</option>
            <option>Trade tipping at the transfer station</option>
            <option>Aggregates</option>
            <option>Something else</option>
          </select>
        </div>
        <div><label for="cf-msg">Anything else we should know?</label><textarea id="cf-msg" rows="4" placeholder="Skip on road or driveway? When do you need it?"></textarea></div>
        <p class="form-note">Demonstration form for this design concept — nothing is sent.</p>
        <div><button class="btn btn-green" type="submit">Send enquiry</button></div>
      </form>
    </div>
  </section>
{CTA}{FOOTER}"""

for name, html in pages.items():
    with open(os.path.join(OUT, name), "w") as f:
        f.write(html)
    print("wrote", name)
print(f"\n{len(pages)} pages generated.")
