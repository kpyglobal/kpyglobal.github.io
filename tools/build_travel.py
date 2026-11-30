ASSET_V = '63a38f95'
"""Builds the Travel & Chef pages in draft/: travel.html, travel/<region>.html, travel/recipes.html, chef.html (redirect).
Data: draft/chef/recipes.json (dishes + simplified recipes) and REGIONS below
(facts from refs/facebook/travel-history.md, recipes-raw.md, fanpage/index.md).
Run: python3 build_travel.py"""
import json, os, html
from string import Template
import csv
from travel_extra import PINS, ALL_PINS, DISH_PIN, PLACES, LOCAL

HERE = os.path.dirname(os.path.abspath(__file__))
_root = os.path.join(HERE, "..")
# Workspace layout keeps the site in ../draft; in the repo the site is the parent of tools/.
D = os.path.join(_root, "draft") if os.path.isdir(os.path.join(_root, "draft")) else _root
FB = "https://www.facebook.com/kristenyangnutritionaltravel"
RECIPES = {r["slug"]: r for r in json.load(open(os.path.join(D, "chef", "recipes.json")))}
e = html.escape

# ---------- Region data ----------
# place: id, name, years, lon, lat, iso, icon, detail
REGIONS = [
 dict(slug="taiwan", en="Taiwan", icon="bowl", preview="lu-rou-fan",
  lon=121, lat=23.7, iso="TWN", visited="TWN",
  overview="My home base before the US. I have been around the whole island, up its highest peaks and out to the outer islands. Far from home, I cook its street food from memory.",
  thoughts=[("Back in Taiwan I could just go downstairs to the street corner and buy a NT$35 bowl of braised pork rice. Now in the US I have to make it all myself!", "Braised pork rice"),
            ("Every foreign friend who has been to Taiwan praises how good braised pork rice is, so I'll use this pot for a little people-to-people diplomacy!", "Braised pork rice"),
            ("Once I was in the US, a bowl was hard to come by, so I pieced a recipe together and made it myself.", "Pork thick soup")],
  places=[
   dict(id="tw-north", name="Taipei and the north", years="Home · 2010s", lon=121.5, lat=25.05, iso="TWN", icon="city",
        detail="Taipei and New Taipei (home) · Yangmingshan 2018 · Keelung 2015 · Jiufen 2015, 2018 · Yilan 2010, 2016 · Taoyuan · Hsinchu 2015 · Miaoli strawberry farm 2018"),
   dict(id="tw-central", name="Central mountains", years="2015 – 2021", lon=120.95, lat=23.47, iso="TWN", icon="mountain",
        detail="Taichung 2015, 2017, 2021 · Sun Moon Lake 2017 · Yushan main peak, Nov 2017 · Xueshan 2015"),
   dict(id="tw-south", name="Tainan and the south", years="2015 – 2022", lon=120.2, lat=23.0, iso="TWN", icon="city",
        detail="Tainan 2015, 2017, 2018, 2021, and a cheongsam photo about 2022 · Kaohsiung 2015, 2017, 2018 · Kenting, Hengchun, Baishawan 2015, 2018"),
   dict(id="tw-east", name="Hualien and Taitung", years="2018, 2023", lon=121.6, lat=24.16, iso="TWN", icon="mountain",
        detail="Taroko in Hualien 2023 · Chiaming Lake in Taitung 2018"),
   dict(id="tw-islands", name="Outer islands", years="2017 – 2026", lon=121.55, lat=22.05, iso="TWN", icon="island",
        detail="Kinmen 2017 · Green Island 2021 · Orchid Island 2026"),
  ],
  kitchen_place=dict(id="tw-kitchen", name="Taiwan kitchen", lon=121, lat=23.7, iso="TWN"),
  dishes=["lu-rou-fan", "pork-thick-soup", "scallion-flatbread-egg", "taiwanese-popcorn-chicken", "mei-gan-kou-rou", "bamboo-shoot-braised-pork"],
  notes=["Braised pork rice: back in Taiwan you could get it at a street corner for NT$35.",
         "Pork thick soup: in Taiwan, every street has pork, squid, or shrimp geng, and you can add wheat noodles, rice noodles, rice, or mung-bean vermicelli.",
         "Braised pork belly with pickled mustard greens: legend has it that Su Dongpo had a cook adapt Dongpo pork into this famous Huizhou, Guangdong dish; this version uses pickled mustard greens from Taiwan's Hakka villages.",
         "Scallion flatbread with egg: to keep the calories a bit lower, I swapped the cream cheese for egg and grated cheese."]),

 dict(slug="japan-korea", en="Japan and Korea", icon="sushi", preview="japchae",
  lon=133, lat=36, iso="JPN", visited="JPN KOR",
  overview="Japan many times since 2010, from Hokkaido down to Okinawa, and Korea in summer and in ski season. At home, Korean dishes became a weeknight habit.",
  thoughts=[("I can't travel to Korea, so I'll try this healthy Korean-style japchae at home.", "Japchae"),
            ("I can't go out to see the cherry blossoms, so I'll try this pretty sakura sushi instead.", "Sakura sushi"),
            ("Korean grocery stores in the US are excellent — they have every Korean ingredient you could need.", "Tteokbokki")],
  places=[
   dict(id="jp-kansai", name="Kansai", years="2010, 2015", lon=135.5, lat=34.7, iso="JPN", icon="city",
        detail="Osaka and Kyoto at Christmas 2010 · Kyoto, Osaka, Nara and Wakayama, Apr 2015"),
   dict(id="jp-tokyo", name="Tokyo", years="2013, 2017", lon=139.7, lat=35.7, iso="JPN", icon="city",
        detail="Family tour 2013 · Tokyo and Hokkaido 2017"),
   dict(id="jp-kyushu", name="Kyushu", years="2014", lon=130.7, lat=33.0, iso="JPN", icon="mountain",
        detail="Northern Kyushu by rail, with onsen"),
   dict(id="jp-hokkaido", name="Hokkaido", years="2017, 2018", lon=141.6, lat=43.0, iso="JPN", icon="mountain",
        detail="Hokkaido 2017 · Tomakomai 2018"),
   dict(id="jp-okinawa", name="Okinawa", years="Spring 2018", lon=127.9, lat=26.6, iso="JPN", icon="island",
        detail="Nago, Kouri Island, Yomitan, Motobu"),
   dict(id="kr-busan", name="Busan", years="2013", lon=129.07, lat=35.18, iso="KOR", icon="city",
        detail="Busan 2013"),
   dict(id="kr-seoul", name="Seoul", years="2016, 2018", lon=126.98, lat=37.57, iso="KOR", icon="mountain",
        detail="Seoul, Bucheon and Vivaldi Park ski resort, Dec 2016 and Jan 2018"),
  ],
  dish_place={"sakura-sushi": "jp-tokyo"}, default_dish_place="kr-seoul",
  dishes=["japchae", "tteokbokki", "cucumber-kimchi", "doenjang-soup", "sakura-sushi"],
  notes=["Japchae: tradition says that in the Joseon era, Yi Chung made japchae for King Gwanghaegun and was appointed Minister of Taxation.",
         "Japchae: very low in calories and packed with vegetables.",
         "Doenjang soup: by my count, one bowl has as much as 2.5 servings of vegetables.",
         "Cucumber kimchi: full of lactic acid bacteria, good for gut health.",
         "Sakura sushi: colored with spinach juice and red yeast powder."]),

 dict(slug="southeast-asia", en="Southeast Asia, Hong Kong and India", icon="glass", preview="mango-pomelo-sago",
  lon=105, lat=12, iso="THA", visited="HKG THA SGP MYS IND",
  overview="Street food in Hong Kong, a cooking school in Bangkok, and field research in Bengaluru. This is where food and my research meet.",
  thoughts=[("I made this classic, refreshing mango pomelo sago for the first time, to remember the days of eating my way through the streets of Hong Kong.", "Mango pomelo sago")],
  places=[
   dict(id="hong-kong", name="Hong Kong", years="2011, 2013, 2014", lon=114.17, lat=22.3, iso="HKG", icon="city",
        detail="Christmas 2014: Disneyland, Ocean Park and a cha chaan teng food crawl"),
   dict(id="thailand", name="Thailand", years="2015, 2016", lon=100.5, lat=13.75, iso="THA", icon="bowl",
        detail="Bangkok, Amphawa Floating Market and Silom Thai Cooking School, Nov 2015 · Koh Samui for a wedding, Apr 2016"),
   dict(id="singapore", name="Singapore", years="2015, 2018", lon=103.82, lat=1.35, iso="SGP", icon="city",
        detail=None),
   dict(id="malaysia", name="Malaysia", years="Aug 2018", lon=102.25, lat=2.2, iso="MYS", icon="city",
        detail="Putrajaya, Melaka"),
   dict(id="india", name="India", years="Apr and Nov 2022", lon=77.6, lat=12.97, iso="IND", icon="book",
        detail='Bengaluru, during my PhD research on protein-enriched meals. <a href="../research-india.html">Research in India</a>', raw=True),
  ],
  dish_place={"mango-pomelo-sago": "hong-kong"},
  dishes=["mango-pomelo-sago"],
  notes=["Mango pomelo sago: off the charts in vitamin C; if you want a lighter version, you can use a sugar substitute or the fruit's own sweetness.",
         "Thailand: I took a class at Silom Thai Cooking School in 2015.",
         "India: my PhD research was on protein-enriched meals in India."]),

 dict(slug="europe", en="Europe and the Mediterranean kitchen", icon="pan", preview="paella",
  lon=5, lat=48, iso="CHE", visited="CHE GBR ISL",
  overview="Alps, lavender fields and Iceland on the road. Spain and Italy so far only in my kitchen, through paella, risotto and a lazy frittata.",
  thoughts=[("If I can't go abroad, come see how to make this classic Spanish dish.", "Paella"),
            ("Oregon has a truffle forage every year — I got some from a farmer at a quarter of the market price.", "Truffle risotto with scallops")],
  places=[
   dict(id="switzerland", name="Switzerland", years="Sep 2017", lon=8.3, lat=46.8, iso="CHE", icon="mountain",
        detail="Zurich, Lucerne, Jungfrau"),
   dict(id="united-kingdom", name="United Kingdom", years="Jul 2018", lon=-0.13, lat=51.5, iso="GBR", icon="city",
        detail="London, and Mayfield Lavender in Surrey"),
   dict(id="iceland", name="Iceland", years="Jun 2022", lon=-19, lat=64.9, iso="ISL", icon="mountain",
        detail=None),
  ],
  extra_places=[dict(id="spain-kitchen", name="Spain (kitchen)", lon=-3.7, lat=40.4, iso="ESP"),
                dict(id="italy-kitchen", name="Italy (kitchen)", lon=12.5, lat=42.5, iso="ITA")],
  dish_place={"paella": "spain-kitchen", "truffle-scallop-risotto": "italy-kitchen", "frittata": "italy-kitchen"},
  dishes=["paella", "truffle-scallop-risotto", "frittata"],
  notes=["Saffron: one of the world's most expensive spices, US$10–100 per gram, but this big pan of rice only needs a few threads.",
         "Saffron: research suggests antidepressant and blood-lipid effects, but people who are pregnant, have low blood pressure, or have cardiovascular or psychiatric conditions should avoid high-dose tablets.",
         "Mediterranean diet: seafood and vegetables, finished with a squeeze of fresh lemon.",
         "Frittata: a tasty, healthy lazy breakfast; make a week's worth at once."]),

 dict(slug="north-america", en="North America", icon="pie", preview="rose-apple-pie",
  lon=-110, lat=42, iso="USA", visited="USA CAN",
  overview="Home since 2018: Oregon, then Washington, now Texas. Weekends went to national parks, ski slopes and the coast, and the kitchen ran on Costco, 99 Ranch and Trader Joe's.",
  thoughts=[("I picked a tree's worth of apples from my professor's house and tried an over-the-top apple pie.", "Rose apple pie")],
  places=[
   dict(id="oregon", name="Oregon", years="Home · 2018 – 2023", lon=-123.26, lat=44.56, iso="USA", icon="mountain",
        detail="Corvallis, Portland, Eugene, Bend and Mt Bachelor, Mt Hood, Crater Lake, Smith Rock, the coast"),
   dict(id="washington", name="Washington", years="Home · 2023 – 2024", lon=-122.33, lat=47.6, iso="USA", icon="city",
        detail="Seattle, Bellevue, Olympic NP and Ruby Beach, Snoqualmie, Mt Baker"),
   dict(id="texas", name="Texas", years="Home · 2025 – now", lon=-97.74, lat=30.27, iso="USA", icon="city",
        detail="Austin, San Antonio, Houston"),
   dict(id="california", name="California", years="2011 – 2025", lon=-122.42, lat=37.77, iso="USA", icon="city",
        detail="San Francisco, Los Angeles, San Diego, Napa, Lake Tahoe, Redwood and Lassen NP"),
   dict(id="hawaii", name="Hawaii", years="2019, 2024", lon=-155.5, lat=19.6, iso="USA", icon="island",
        detail="Oahu 2019 · Big Island, graduation trip 2024"),
   dict(id="alaska", name="Alaska", years="Mar 2019", lon=-147.7, lat=64.84, iso="USA", icon="mountain",
        detail="Fairbanks, Chena Hot Springs, North Pole"),
   dict(id="southwest", name="Canyons of the Southwest", years="2018 – 2026", lon=-112.1, lat=36.1, iso="USA", icon="mountain",
        detail="Grand Canyon and Antelope Canyon 2018 · The Wave and White Pocket 2025 · Zion, Bryce Canyon, Park City 2026"),
   dict(id="rockies", name="Rockies", years="2021 – 2026", lon=-110.5, lat=44.6, iso="USA", icon="mountain",
        detail="Yellowstone, Grand Teton, City of Rocks 2021 · Rocky Mountain NP 2023 · Breckenridge, Keystone 2025 – 2026"),
   dict(id="east", name="Chicago to D.C.", years="2017 – 2026", lon=-80, lat=40, iso="USA", icon="city",
        detail="Chicago and Niagara Falls 2017 · Orlando 2025 · Washington, D.C. and Maryland 2026"),
   dict(id="canada", name="Canada", years="2016 – 2022", lon=-123.1, lat=49.3, iso="CAN", icon="mountain",
        detail="Vancouver and Victoria 2016 · Niagara Falls 2017 · Calgary 2019 · Vancouver 2022"),
  ],
  extra_places=[dict(id="us-kitchen", name="US kitchen", lon=-98.5, lat=39.8, iso="USA")],
  default_dish_place="us-kitchen",
  dishes=["rose-apple-pie"],
  notes=["Ingredients: Costco, 99 Ranch, Trader Joe's (Corvallis), and Korean grocery stores.",
         "Rose apple pie: the apples came from my professor's tree."]),

 dict(slug="oceania", en="Oceania", icon="island", preview="sydney", preview_kind="travel",
  lon=150, lat=-25, iso="AUS", visited="AUS NZL PLW",
  overview="Beaches and reefs in Australia, the South Island of New Zealand, and the sea in Palau.",
  thoughts=[("I got so sunburned I was practically crooked — even the boats out on the water were fighting for a spot.", "Sydney, New Year 2012 – 13"),
            ("Jumping nonstop — Palau was unreal.", "Palau album, about 2010")],
  places=[
   dict(id="au-east", name="Sydney to the Gold Coast", years="New Year 2012 – 13", lon=151.2, lat=-30, iso="AUS", icon="city",
        detail="Sydney, Brisbane, Gold Coast"),
   dict(id="cairns", name="Cairns", years="Jul – Aug 2017", lon=145.77, lat=-16.92, iso="AUS", icon="island",
        detail="Cairns"),
   dict(id="new-zealand", name="South Island", years="Mar – May 2023", lon=170.5, lat=-44, iso="NZL", icon="mountain",
        detail="Christchurch, Queenstown, skydiving"),
   dict(id="palau", name="Palau", years="About 2010", lon=134.5, lat=7.5, iso="PLW", icon="island",
        detail="A photo album series from about 2010"),
  ],
  dishes=[], notes=[]),
]

ICONS = '''<svg width="0" height="0" style="position:absolute" aria-hidden="true">
  <defs>
    <symbol id="i-bowl" viewBox="0 0 64 64" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M10 30h44c0 13-10 22-22 22S10 43 10 30z"/><path d="M24 52h16"/><path d="M16 30c2-6 9-9 16-9s14 3 16 9"/><path d="M26 18c-2-4 2-6 0-10M34 18c-2-4 2-6 0-10"/></symbol>
    <symbol id="i-soup" viewBox="0 0 64 64" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M8 32h48c-1 12-11 20-24 20S9 44 8 32z"/><path d="M14 32c4-3 8 0 12-2s8 1 12-1 8 1 12-1"/><path d="M44 30l10-20"/><path d="M50 8l7 4"/></symbol>
    <symbol id="i-plate" viewBox="0 0 64 64" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><ellipse cx="32" cy="38" rx="26" ry="12"/><ellipse cx="32" cy="37" rx="16" ry="6.5"/><path d="M22 34c3-6 17-6 20 0"/><path d="M28 22c-1-3 1-5 0-8M36 22c-1-3 1-5 0-8"/></symbol>
    <symbol id="i-pan" viewBox="0 0 64 64" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><ellipse cx="28" cy="36" rx="20" ry="10"/><path d="M8 36c0 6 9 11 20 11s20-5 20-11"/><path d="M47 33l13-6"/><circle cx="22" cy="35" r="2"/><circle cx="31" cy="38" r="2"/><circle cx="34" cy="32" r="2"/></symbol>
    <symbol id="i-jar" viewBox="0 0 64 64" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M20 14h24v6H20z"/><path d="M22 20c-6 4-8 10-8 18 0 9 6 14 18 14s18-5 18-14c0-8-2-14-8-18"/><path d="M24 34c4-4 12-4 16 0M24 42c4-4 12-4 16 0"/></symbol>
    <symbol id="i-sushi" viewBox="0 0 64 64" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><ellipse cx="22" cy="28" rx="10" ry="5"/><path d="M12 28v12c0 3 4 5 10 5s10-2 10-5V28"/><ellipse cx="44" cy="34" rx="10" ry="5"/><path d="M34 34v10c0 3 4 5 10 5s10-2 10-5V34"/><path d="M19 27c2-1 4-1 6 0M41 33c2-1 4-1 6 0"/><path d="M46 14l2 4 4 1-4 1-2 4-2-4-4-1 4-1z"/></symbol>
    <symbol id="i-glass" viewBox="0 0 64 64" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M18 18h28l-4 34H22z"/><path d="M19 28h26"/><circle cx="27" cy="40" r="2"/><circle cx="35" cy="44" r="2"/><circle cx="33" cy="36" r="2"/><path d="M36 18l6-10"/></symbol>
    <symbol id="i-pie" viewBox="0 0 64 64" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M8 36h48l-4 10H12z"/><path d="M10 36c2-12 12-18 22-18s20 6 22 18"/><path d="M32 30c-4 0-6-3-4-6 3 0 5 2 4 6zM32 30c4 0 6-3 4-6-3 0-5 2-4 6z"/><path d="M22 30c-3 0-4-2-3-4 2 0 4 2 3 4zM42 30c3 0 4-2 3-4-2 0-4 2-3 4z"/></symbol>
    <symbol id="i-mountain" viewBox="0 0 64 64" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 50l18-28 10 14 8-10 20 24z"/><path d="M17 30l5 4 5-5"/><circle cx="48" cy="14" r="5"/></symbol>
    <symbol id="i-city" viewBox="0 0 64 64" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M6 52h52"/><path d="M10 52V30h12v22M22 52V16h14v36M36 52V26h16v26"/><path d="M27 22h4M27 30h4M27 38h4M14 36h4M14 44h4M41 32h6M41 40h6"/></symbol>
    <symbol id="i-island" viewBox="0 0 64 64" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M6 50c6-4 12-4 18 0s12 4 18 0 10-4 16 0"/><path d="M14 44c6-6 30-6 36 0"/><path d="M32 42c0-10 2-18 6-24"/><path d="M38 18c-6-4-14-2-16 2M38 18c4-6 12-6 16-2M38 18c0-6-4-10-8-10"/></symbol>
    <symbol id="i-book" viewBox="0 0 64 64" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M32 16c-6-4-16-5-24-3v36c8-2 18-1 24 3 6-4 16-5 24-3V13c-8-2-18-1-24 3z"/><path d="M32 16v36"/></symbol>
    <symbol id="i-flip" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 12a8 8 0 0 1 14-5l2 2"/><path d="M20 4v5h-5"/><path d="M20 12a8 8 0 0 1-14 5l-2-2"/><path d="M4 20v-5h5"/></symbol>
  </defs>
</svg>'''

def header(pre, current=True):
    cur = ' aria-current="page"' if current else ''
    return f'''<header class="site-header">
  <div class="header-in">
    <a class="brand" href="{pre}index.html">
      Kristen Yang
      <svg class="brand-swoosh" viewBox="0 0 140 10" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round">
        <path d="M2 6.5c18-3.5 36 3 54 1 20-2.2 40-3.8 62 1.2 8 1.8 16 1 22 .2"/>
      </svg>
    </a>

    <input type="checkbox" id="nav-on" class="nav-on" tabindex="-1">
    <label for="nav-on" class="nav-toggle">
      <span class="nav-toggle-bars" aria-hidden="true"></span>
      <span class="visually-hidden">Menu</span>
    </label>
    <nav class="nav" aria-label="Main">
      <a href="{pre}index.html">Home</a>
      <a href="{pre}about.html">About</a>
      <a href="{pre}research.html">Research &amp; Education</a>
      <a href="{pre}travel.html"{cur}>Travel &amp; Chef</a>
    </nav>
  </div>
</header>'''

def page(pre, title, desc, body_class, main, scripts, path):
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} | Kristen Pin-Chun Yang</title>
<meta name="description" content="{e(desc)}">
<meta property="og:title" content="{title} | Kristen Pin-Chun Yang">
<meta property="og:description" content="{e(desc)}">
<meta property="og:image" content="https://kristenyang.com/images/og.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Kristen Pin-Chun Yang, global nutrition scientist">
<meta property="og:url" content="https://kristenyang.com/{path}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Kristen Pin-Chun Yang">
<meta property="og:locale" content="en_US">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title} | Kristen Pin-Chun Yang">
<meta name="twitter:description" content="{e(desc)}">
<meta name="twitter:image" content="https://kristenyang.com/images/og.jpg">
<meta name="theme-color" content="#F7F7F6">
<link rel="icon" href="{pre}favicon.svg" type="image/svg+xml">
<link rel="preload" href="{pre}styles.css?v={ASSET_V}" as="style">
<link rel="preload" href="{pre}fonts/inter-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{pre}fonts/source-serif-4-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{pre}fonts/fonts.css">
<link rel="stylesheet" href="{pre}styles.css?v={ASSET_V}">
<script type="speculationrules">
{{"prerender":[{{"where":{{"and":[{{"href_matches":"/*"}},{{"not":{{"href_matches":"*.pdf"}}}}]}},"eagerness":"moderate"}}],"prefetch":[{{"where":{{"and":[{{"href_matches":"/*"}},{{"not":{{"href_matches":"*.pdf"}}}}]}},"eagerness":"moderate"}}]}}
</script>
<script src="{pre}js/vt.js?v={ASSET_V}"></script>
</head>
<body class="{body_class}">
<a class="skip" href="#main">Skip to content</a>

{header(pre)}

<main id="main">
{ICONS}
  <div class="wrap">
{main}
  </div>
</main>

<footer class="site-footer">
  <div class="wrap">
    <span>© 2026 Kristen Pin-Chun Yang</span>
    <span>Austin, Texas · kristenyang.com</span>
  </div>
</footer>

{scripts}
</body>
</html>
'''

def art(icon, img_slug, pre, cls="card-art", kind="chef"):
    """Icon now; travel.js swaps in the watercolor if images/<kind>/<kind>_<slug>.webp loads."""
    data = f' data-img="{pre}images/{kind}/{kind}_{img_slug}.webp"' if img_slug else ''
    return f'<span class="{cls}"{data}><svg aria-hidden="true"><use href="#i-{icon}"/></svg></span>'

def preview_src(r, pre):
    kind = r.get("preview_kind", "chef")
    return f'{pre}images/{kind}/{kind}_{r["preview"]}.webp'

def vt_img(r, pre, cls, eager=False):
    """Static preview image with a view-transition name shared by card, hero and pager thumbnail."""
    pri = ' fetchpriority="high"' if eager else ""
    lazy = "" if eager else ' loading="lazy"'
    return (f'<span class="{cls} has-img vt-art" style="view-transition-name: art-{r["slug"]}">'
            f'<img src="{preview_src(r, pre)}" alt="" width="800" height="800" decoding="async"{lazy}{pri}></span>')

def pager_link(r, pre, label, side):
    art_html = vt_img(r, pre, "pn-art")
    text = f'<span class="pn-text"><small>{label}</small><b>{e(r["en"])}</b></span>'
    inner = art_html + text if side == "prev" else text + art_html
    return f'<a class="pn pn-{side}" href="{r["slug"]}.html" data-hub-place="{r["slug"]}">{inner}</a>'

def globe_block(r, places, pre):
    nav = "\n".join(
        f'          <a href="#{p.get("card", p["id"])}" data-place="{p["id"]}" data-lon="{p["lon"]}" data-lat="{p["lat"]}" data-iso="{p["iso"]}" tabindex="-1">{e(p["name"])}</a>'
        for p in places)
    sibs = []
    for s in REGIONS:
        if s["slug"] == r["slug"]:
            sibs.append(f'          <li><span aria-current="page">{e(HUB[s["slug"]]["button"])}</span></li>')
        else:
            sibs.append(
                f'          <li><a href="{s["slug"]}.html" data-hub-place="{s["slug"]}">{e(HUB[s["slug"]]["button"])}</a></li>'
            )
    return f"""      <aside class="journal-globe">
        <div class="globe-block globe-block--mini" data-globe data-intro data-current="{places[0]["id"] if places else ""}" data-lon="{r["lon"]}" data-lat="{r["lat"]}" data-visited="{r["visited"]}">
          <div class="globe-ui" hidden>
            <div class="globe-stage">
              <canvas class="globe-canvas" role="img" aria-label="Small globe. Swipe a card to turn it, or pick a region below."></canvas>
              <div class="globe-pins"></div>
            </div>
            <p class="map-credit">Map data: Natural Earth</p>
          </div>
          <nav class="globe-nav visually-hidden" aria-label="Places on this page">
{nav}
          </nav>
        </div>
        <ul class="globe-siblings" aria-label="Travel regions">
{chr(10).join(sibs)}
        </ul>
      </aside>"""

def place_card(p, pre):
    over, feel, feel_src = p["over"], p["feel"], p["feel_src"]
    detail = (p["detail"] if p.get("raw") else e(p["detail"])) if p["detail"] else '<span class="placeholder-line">Details to come.</span>'
    feel_html = f'<p class="card-feel">“{e(feel)}”<span>{e(feel_src)}</span></p>' if feel else ''
    return f"""          <li class="deck-card" id="{p["id"]}-card" data-globe-place="{p["pin"]}">
            {art(p["icon"], p["id"] if p["ref"] else None, pre, kind="travel")}
            <h4>{e(p["name"])}</h4>
            <p class="card-years">{e(p["years"])}</p>
            <p class="card-over">{e(over)}</p>
            {feel_html}
            <p class="card-detail">{detail}</p>
          </li>"""

def rep_card(d, pre):
    return f"""          <li class="deck-card deck-card--dish" id="dish-{d["slug"]}" data-globe-place="{d["pin"]}">
            {art(d["icon"], d["slug"], pre, kind="travel")}
            <h4>{e(d["en"])}</h4>
            <p class="dish-tag dish-tag--local">Local taste</p>
            <p class="card-years">{e(d["place"])} · {e(d["year"])}</p>
            <p class="card-note">{e(d["line"])}</p>
            <p class="placeholder-line">From her trip, not her recipe.</p>
          </li>"""

def dish_card(r, place_id, pre):
    tag = f'<p class="dish-tag">{e(r["tag"])}</p>' if r.get("tag") else ''
    if r["status"] == "none":
        extra = '<p class="placeholder-line">No recipe in her post.</p>'
        btn = ''
    elif r.get("video"):
        extra = f'<p class="card-note">{e(r["note"])}</p><p>The full method is in the fan-page video.</p>'
        btn = f'<a class="recipe-btn" href="{r["source"]}">Video post</a>'
    else:
        ing = ", ".join(r["ingredients"][:8]) + ("…" if len(r["ingredients"]) > 8 else "")
        extra = (f'<p class="card-note">{e(r["note"])}</p>' if r.get("note") else '') + f'<p class="card-ing">{e(ing)}</p>'
        if r.get("nutrition"):
            extra += f'<p class="card-nutri">{e(r["nutrition"])}</p>'
        btn = f'<a class="recipe-btn" href="#recipe-{r["slug"]}" data-recipe="recipe-{r["slug"]}">Recipe</a>'
    return f"""          <li class="deck-card deck-card--dish" id="dish-{r["slug"]}" data-globe-place="{place_id}">
            {art(r["icon"], r["slug"], pre)}
            <h4>{e(r["en"])}</h4>
            {tag}
            {extra}
            {btn}
          </li>"""

def deck(label, items, n, extra=""):
    """A swipe deck when there are 2+ cards; travel.js turns it into a page-turn stack."""
    if n < 2:
        return f'          <ul class="flip-grid {extra}">\n{items}\n          </ul>'
    dots = "".join("<i></i>" for _ in range(n))
    return f'''          <div class="deck" data-deck tabindex="0" role="group" aria-roledescription="card stack" aria-label="{label}">
            <ul class="flip-grid deck-track {extra}">
{items}
            </ul>
            <div class="deck-ctrl">
              <button type="button" class="deck-prev" aria-label="Previous card">‹</button>
              <span class="deck-dots" aria-hidden="true">{dots}</span>
              <span class="deck-count" aria-live="polite">1 / {n}</span>
              <button type="button" class="deck-next" aria-label="Next card">›</button>
            </div>
          </div>'''

def recipe_article(r):
    if r["status"] == "none" or r.get("video"):
        return ""
    ing = "".join(f"<li>{e(x)}</li>" for x in r["ingredients"])
    steps = "".join(f"<li>{e(x)}</li>" for x in r["steps"])
    tips = f'<h4>Tips</h4><p>{e(r["tips"])}</p>' if r.get("tips") else ''
    nut = f'<div class="recipe-nutri"><h4>Nutrition note</h4><p>{e(r["nutrition"])}</p></div>' if r.get("nutrition") else ''
    return f'''        <article class="recipe" id="recipe-{r["slug"]}">
          <h3>{e(r["en"])}</h3>
          <div>
          <h4>Ingredients</h4><ul class="recipe-ing">{ing}</ul>
          <h4>Steps</h4><ol class="recipe-steps">{steps}</ol>
          {tips}{nut}
          </div>
          <p class="recipe-src"><a href="{r["source"]}">See original post</a></p>
        </article>'''

def subpage(i, r):
    pre = "../"
    places = list(r["places"])
    dishes = [RECIPES[s] for s in r["dishes"]]
    reps = LOCAL.get(r["slug"], [])
    # One pin per country (US: 3). Each pin links to the first card that uses it.
    allp, seen = [], set()
    for pid, card in [(p["pin"], p["id"] + "-card") for p in places] + \
                     [(DISH_PIN[d["slug"]], "dish-" + d["slug"]) for d in dishes] + \
                     [(d["pin"], "dish-" + d["slug"]) for d in reps]:
        if pid in seen: continue
        seen.add(pid)
        n, lon, lat, iso, _ = ALL_PINS[pid]
        allp.append(dict(id=pid, name=n, lon=lon, lat=lat, iso=iso, card=card))
    thoughts = "".join(f'<blockquote><p>“{e(q)}”</p><cite>— {e(src)}</cite></blockquote>' for q, src in r["thoughts"]) \
        or '<p class="placeholder-line">Her own words for this region: to come.</p>'
    notes = "".join(f"<li>{e(n)}</li>" for n in r["notes"]) or '<li class="placeholder-line">Culture and nutrition notes: to come.</li>'
    dish_html = "\n".join([dish_card(d, DISH_PIN[d["slug"]], pre) for d in dishes] + [rep_card(d, pre) for d in reps]) \
        or '          <li class="placeholder-line">No dishes from this region on the fan page yet.</li>'
    recipes = "\n".join(x for x in (recipe_article(d) for d in dishes) if x)
    prev_r = REGIONS[i - 1]; next_r = REGIONS[(i + 1) % len(REGIONS)]
    main = f'''
    <p class="hub-back"><a href="../travel.html" data-hub-place="{r["slug"]}">← Travel &amp; Chef</a><span class="hub-here">{e(r["en"])}</span></p>
    <div class="journal">
      <div class="journal-main">
        <section class="journal-hero">
          {vt_img(r, pre, "hero-art", True)}
          <h1>{e(r["en"])}</h1>
          <p class="lede">{e(r["overview"])}</p>
        </section>

        <section class="journal-thoughts" aria-labelledby="thoughts-h">
          <h2 id="thoughts-h" class="journal-h">From her posts</h2>
          {thoughts}
        </section>

        <div class="decks">
        <section aria-labelledby="places-h">
          <h2 id="places-h" class="journal-h">Places</h2>
{deck("Places", "\n".join(place_card(p, pre) for p in places), len(places))}
        </section>

        <section id="kitchen" aria-labelledby="kitchen-h">
          <h2 id="kitchen-h" class="journal-h">Kitchen</h2>
{deck("Kitchen", dish_html, len(dishes) + len(reps), "flip-grid--dish")}
        </section>
        <p class="note"><a href="recipes.html">All recipes</a></p>
        </div>

        <section aria-labelledby="notes-h">
          <h2 id="notes-h" class="journal-h">Culture and nutrition</h2>
          <ul class="journal-notes">{notes}</ul>
        </section>

        <section class="recipes" id="recipes" aria-labelledby="recipes-h">
          <h2 id="recipes-h" class="journal-h">Recipes</h2>
{recipes or '          <p class="placeholder-line">No recipes yet.</p>'}
        </section>

        <nav class="pn-wrap" aria-label="Other regions">
          {pager_link(prev_r, pre, "← Previous", "prev")}
          {pager_link(next_r, pre, "Next →", "next")}
          <a class="pn-back" href="../travel.html" data-hub-place="{r["slug"]}">Back to all regions</a>
        </nav>
      </div>
{globe_block(r, allp, pre)}
    </div>

    <dialog class="recipe-dialog" aria-label="Recipe">
      <div class="dialog-in">
        <form method="dialog"><button class="dialog-close" aria-label="Close">×</button></form>
        <div class="dialog-body"></div>
      </div>
    </dialog>
'''
    return page(pre, f'{r["en"]} · Travel &amp; Chef', r["overview"], "page-travel page-journal", main,
                f'<script src="{pre}js/nav.js?v={ASSET_V}" defer></script>\n<script src="{pre}js/globe.js?v={ASSET_V}" defer></script>\n<script src="{pre}js/travel.js?v={ASSET_V}" defer></script>',
                f'travel/{r["slug"]}.html')

HUB = {
    "taiwan": dict(
        button="Taiwan",
        title="Home cooking from the island",
        line="Far from home, I cook its street food from memory.",
    ),
    "japan-korea": dict(
        button="Japan & Korea",
        title="From Hokkaido to Seoul, then weeknight Korean dishes",
        line="Japan many times since 2010, and Korea in summer and in ski season.",
    ),
    "southeast-asia": dict(
        button="Southeast Asia",
        title="Street food, a cooking school, and field research",
        line="Hong Kong, a Bangkok cooking school, and field research in Bengaluru.",
    ),
    "europe": dict(
        button="Europe",
        title="Alps, Iceland, and a Mediterranean kitchen",
        line="Spain and Italy so far only in my kitchen, through paella, risotto and a lazy frittata.",
    ),
    "north-america": dict(
        button="North America",
        title="Home since 2018",
        line="Oregon, then Washington, now Texas, with weekends in parks, ski slopes and the coast.",
    ),
    "oceania": dict(
        button="Oceania",
        title="Beaches, reefs, and the South Island",
        line="Australia, the South Island of New Zealand, and the sea in Palau.",
    ),
}

def region_of_dish(slug):
    for r in REGIONS:
        if slug in r["dishes"]:
            return r
    return None

def region_stat(r):
    ncountry = len(r["visited"].split())
    nd = len(r["dishes"])
    unit = "places" if r["slug"] == "southeast-asia" and ncountry != 1 else (
        "country" if ncountry == 1 else "countries")
    stat = f'{ncountry} {unit}'
    if nd:
        stat += f' · {nd} {"dish" if nd == 1 else "dishes"}'
    return stat

def mainpage():
    allv = " ".join(r["visited"] for r in REGIONS)
    preview_cards = []
    buttons = []
    pins = []
    for r in REGIONS:
        h = HUB[r["slug"]]
        preview_cards.append(
            '        <a class="region-card" id="{slug}" href="travel/{slug}.html" data-goto="{slug}" data-hub-place="{slug}" hidden>\n'
            '          {art}\n'
            '          <span class="cue" aria-hidden="true">Open →</span>\n'
            '          <span class="region-name">{name}</span>\n'
            '          <span class="region-stat">{stat}</span>\n'
            '        </a>'.format(
                slug=r["slug"],
                art=vt_img(r, "", "region-art"),
                name=e(r["en"]),
                stat=e(region_stat(r)),
            )
        )
        buttons.append(
            '        <a class="hub-btn" href="travel/{slug}.html" data-pin="none" data-place="{slug}" data-hub-place="{slug}" data-lon="{lon}" data-lat="{lat}" data-iso="{iso}">{button}</a>'.format(
                slug=r["slug"], lon=r["lon"], lat=r["lat"], iso=r["iso"], button=e(h["button"])
            )
        )
    for pid, (n, lon, lat, iso, reg) in PINS.items():
        pins.append(
            '        <a class="visually-hidden" href="travel/{reg}.html" data-place="pin-{pid}" data-hub-place="{reg}" tabindex="-1" data-lon="{lon}" data-lat="{lat}" data-iso="{iso}">{name}</a>'.format(
                reg=reg, pid=pid, lon=lon, lat=lat, iso=iso, name=e(n)
            )
        )
    main = (
        '\n  <div class="globe-block globe-block--travel" data-globe data-layout="split" data-hub data-lon="121" data-lat="23.7" data-duration="250" data-visited="{allv}">\n'
        '    <div class="hub-col">\n'
        '      <div class="hub-head">\n'
        '        <p class="kicker">Travel &amp; Chef</p>\n'
        '        <h1>Travel &amp; Chef <span class="tc-sub">See the world through nutrition</span></h1>\n'
        '        <p class="lede">16 countries and regions, and the dishes I cook from them.</p>\n'
        '        <p class="tc-links"><a href="{fb}">Fan page</a></p>\n'
        '      </div>\n'
        '      <nav class="globe-nav hub-places hub-places--grid" aria-label="Regions">\n'
        '{buttons}\n'
        '{pins}\n'
        '      </nav>\n'
        '      <p class="hub-extra"><a class="hub-btn hub-btn--recipes" href="travel/recipes.html">Recipes</a></p>\n'
        '      <div class="hub-card-slot" aria-live="polite">\n'
        '{cards}\n'
        '      </div>\n'
        '    </div>\n'
        '    <div class="globe-pane">\n'
        '      <figure class="map-hero globe-fallback">\n'
        '        <div class="map-frame">\n'
        '          <img src="images/travel-map.svg" width="640" height="640" alt="Countries Kristen has visited, shown on a globe">\n'
        '        </div>\n'
        '        <figcaption class="map-credit">Map data: Natural Earth</figcaption>\n'
        '      </figure>\n'
        '      <div class="globe-ui" hidden>\n'
        '        <div class="globe-stage">\n'
        '          <canvas class="globe-canvas" role="img" aria-label="Globe of places I have visited. Hover a region, or drag to turn."></canvas>\n'
        '          <div class="globe-pins"></div>\n'
        '        </div>\n'
        '        <p class="map-credit">Map data: Natural Earth</p>\n'
        '      </div>\n'
        '    </div>\n'
        '  </div>\n'
        ).format(allv=allv, fb=FB, cards="\n".join(preview_cards), buttons="\n".join(buttons), pins="\n".join(pins))
    return page("", "Travel &amp; Chef", "Travel and kitchen: see the world through nutrition.", "page-travel page-hub", main,
                f'<script src="js/nav.js?v={ASSET_V}" defer></script>\n<script src="js/globe.js?v={ASSET_V}" defer></script>\n<script src="js/hub.js?v={ASSET_V}" defer></script>',
                "travel.html")

def recipe_index_card(r, region):
    img = "images/chef/chef_{}.webp".format(r["slug"])
    kicker = e(HUB[region["slug"]]["button"]) if region else e((r.get("group") or "Recipe").upper())
    note = r.get("note") or ""
    if r["status"] in ("full", "partial") and not r.get("video"):
        attr = ' href="#recipe-{slug}" data-recipe="recipe-{slug}"'.format(slug=r["slug"])
        cue = "Recipe \u2192"
    elif r.get("video") or r.get("source"):
        attr = ' href="{}"'.format(e(r["source"]))
        cue = "Video \u2192" if r.get("video") else "Open \u2192"
    else:
        attr = ' href="{}.html#kitchen"'.format(region["slug"]) if region else ' href="#"'
        cue = "Open \u2192"
    return (
        '        <li>\n'
        '          <a class="place-card"{attr}>\n'
        '            <span class="pc-art has-img"><img src="../{img}" alt="" width="80" height="80" decoding="async" loading="lazy"></span>\n'
        '            <span class="pc-body">\n'
        '              <span class="kicker">{kicker}</span>\n'
        '              <span class="pc-title">{title}</span>\n'
        '              <span class="pc-text">{note}</span>\n'
        '            </span>\n'
        '            <span class="cue" aria-hidden="true">{cue}</span>\n'
        '          </a>\n'
        '        </li>'
    ).format(attr=attr, img=img, kicker=kicker, title=e(r["en"]), note=e(note), cue=cue)

def recipes_page():
    pre = "../"
    cards = []
    articles = []
    for r in REGIONS:
        for slug in r["dishes"]:
            d = RECIPES[slug]
            cards.append(recipe_index_card(d, r))
            art = recipe_article(d)
            if art:
                articles.append(art)
    main = (
        '\n    <p class="hub-back"><a href="../travel.html">← Travel &amp; Chef</a><span class="hub-here">Recipes</span></p>\n'
        '    <section class="recipe-index">\n'
        '      <p class="kicker">Travel &amp; Chef</p>\n'
        '      <h1>Recipes</h1>\n'
        '      <p class="lede">Dishes I cook at home, from the places in Travel &amp; Chef. Open a card for the ingredients and steps.</p>\n'
        '      <p class="note">2010 \u2013 2012: I also led group study tours as a tour manager. <a href="{fb}">Fan page</a></p>\n'
        '      <ul class="recipe-grid">\n'
        '{cards}\n'
        '      </ul>\n'
        '      <section class="recipes" id="recipes">\n'
        '{articles}\n'
        '      </section>\n'
        '    </section>\n'
        '\n'
        '    <dialog class="recipe-dialog" aria-label="Recipe">\n'
        '      <div class="dialog-in">\n'
        '        <form method="dialog"><button class="dialog-close" aria-label="Close">\u00d7</button></form>\n'
        '        <div class="dialog-body"></div>\n'
        '      </div>\n'
        '    </dialog>\n'
    ).format(fb=FB, cards="\n".join(cards), articles="\n".join(articles))
    return page(pre, "Recipes \u00b7 Travel &amp; Chef", "Recipes from Travel &amp; Chef.", "page-travel page-recipes", main,
                f'<script src="{pre}js/nav.js?v={ASSET_V}" defer></script>\n<script src="{pre}js/travel.js?v={ASSET_V}" defer></script>',
                "travel/recipes.html")


def manifest():
    """One row per card that gets art. Cards without a real photo keep their icon and get no row."""
    os.makedirs(os.path.join(D, "images", "travel"), exist_ok=True)
    rows = []
    for r in REGIONS:
        for p in r["places"]:
            if p["ref"]:
                rows.append([p["id"], r["slug"], "place", p["name"], p["name"], p["ref"], p["brief"]])
        for d in LOCAL.get(r["slug"], []):
            rows.append([d["slug"], r["slug"], "rep-dish", d["en"], d["en"], d["ref"],
                         d["brief"] + "; from her trip photo, not her recipe; scene only, remove/omit people"])
    with open(os.path.join(D, "images", "travel", "manifest.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["slug", "region", "card_type", "title_zh", "title_en", "reference_photo", "art_brief"])
        w.writerows(rows)
    return rows

for r in REGIONS:
    r["places"] = PLACES[r["slug"]]
rows = manifest()
open(os.path.join(D, "travel.html"), "w").write(mainpage())
os.makedirs(os.path.join(D, "travel"), exist_ok=True)
for i, r in enumerate(REGIONS):
    open(os.path.join(D, "travel", r["slug"] + ".html"), "w").write(subpage(i, r))
open(os.path.join(D, "travel", "recipes.html"), "w").write(recipes_page())
open(os.path.join(D, "chef.html"), "w").write('''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Travel &amp; Chef | Kristen Pin-Chun Yang</title>
<meta http-equiv="refresh" content="0; url=travel.html">
<link rel="canonical" href="travel.html">
</head>
<body>
<p>The kitchen is now part of <a href="travel.html">Travel &amp; Chef</a>.</p>
</body>
</html>
''')
print("ok", [r["slug"] for r in REGIONS])
