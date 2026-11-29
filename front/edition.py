"""What the page says: Saturday 28 November 2026, story by story.

Each entry happened, or was first reported, on 28 November 2026. Fields:
key region, place label, lon/lat for the map pin, how sure we are, beat,
headline, one-line detail, who reported it, the link we checked, and for
pictured stories the picture name, its corner badge and (leads only) why
it matters.
"""

DAY = "Saturday"
DATE_TEXT = "Saturday 28 November 2026"

# region key -> (label, colour)
REGION = {
    "asia_e": ("EAST ASIA", "#c62828"),
    "asia_s": ("SOUTH ASIA", "#c0306a"),
    "rus_ukr": ("RUSSIA/UKRAINE", "#5a3f9a"),
    "europe": ("EUROPE", "#1f4e96"),
    "mideast": ("MIDDLE EAST", "#b4441c"),
    "asia_se": ("SE ASIA", "#00838f"),
    "oceania": ("OCEANIA", "#1565c0"),
    "n_am": ("N. AMERICA", "#6d4c41"),
    "lat_am": ("LATIN AMERICA", "#d17a00"),
    "africa": ("AFRICA", "#2f7d32"),
    "space": ("SPACE", "#37474f"),
}

SURE = {
    "official": "an authority's own record or count",
    "reported": "carried by named news outlets",
    "on record": "a named person said it",
    "claim": "one side's account, unverified",
}

LEADS = [
    dict(region="asia_e", place="TAIPEI", lon=121.56, lat=25.03, sure="reported", beat="LOCAL ELECTIONS",
         head="KMT holds Taipei as Taiwan votes; DPP gains",
         detail="Mayor Chiang Wan-an wins again; the ruling DPP takes 10 of 22 races.",
         by="Al Jazeera · Reuters · The Guardian",
         link="https://www.aljazeera.com/news/2026/11/28/taiwan-opposition-party-wins-re-election-in-taipei-mayoral-race",
         picture="taiwan_vote", badge="DPP 10 OF 22", why="Watched closely by China"),
    dict(region="asia_s", place="KUNAR, AFGHANISTAN", lon=71.15, lat=34.87, sure="official", beat="DISASTER",
         head="Blast beside a school kills 10 students",
         detail="Mining dynamite stored next to a school in Asadabad exploded; 110 hurt.",
         by="Interior Ministry · AP · BBC",
         link="https://www.aljazeera.com/news/2026/11/28/students-killed-injured-in-school-explosion-in-afghanistans-kunar-region",
         picture="school_blast", badge="10 DEAD · 110 HURT", why="Officials blame negligence"),
    dict(region="rus_ukr", place="MOSCOW", lon=37.6, lat=55.75, sure="claim", beat="WAR",
         head="Russia says it downed 1,246 Ukrainian drones",
         detail="A near-record one-night claim. Russian drones killed 10 in Ukraine.",
         by="Russian MoD · Reuters · AJ",
         link="https://www.aljazeera.com/news/2026/11/28/russia-and-ukraine-strike-energy-infrastructure-as-attacks-kill-10",
         picture="drone_night", badge="1,246 CLAIMED", why="Both sides hit energy sites"),
]

CARDS = [
    dict(region="oceania", place="MELBOURNE", lon=144.96, lat=-37.81, sure="reported", beat="ELECTION",
         head="Victoria's Labor loses power after 12 years",
         detail="Jess Wilson's Coalition wins; Carroll concedes.",
         by="ABC News", link="https://www.abc.net.au/news/2026-11-28/jess-wilson-victorian-liberals-form-government-state-election/107438320",
         picture="victoria_vote", badge="NEW PREMIER"),
    dict(region="mideast", place="JERUSALEM", lon=35.21, lat=31.77, sure="on record", beat="POLITICS",
         head="Netanyahu offers rival first PM turn",
         detail="Gadi Eisenkot would serve first in a rotation.",
         by="Netanyahu on X", link="https://www.aljazeera.com/news/2026/11/28/israels-eisenkot-offers-immediate-talks-with-netanyahu-to-test-seriousness",
         picture="pm_rotation", badge="UNITY OFFER"),
    dict(region="asia_se", place="MOE BYE, MYANMAR", lon=97.0, lat=19.75, sure="reported", beat="WAR",
         head="Air strike on a wedding kills 21",
         detail="Five children among the dead, an aid group says.",
         by="AFP", link="https://www.aljazeera.com/news/2026/11/28/dozens-reported-killed-in-series-of-myanmar-air-attacks",
         picture="wedding_strike", badge="21 DEAD"),
    dict(region="mideast", place="GAZA CITY", lon=34.45, lat=31.5, sure="reported", beat="WAR",
         head="Strike on a Gaza clinic kills 2 MSF guards",
         detail="MSF says staff; Israel says Hamas members.",
         by="The Guardian", link="https://www.aljazeera.com/news/2026/11/28/israeli-strike-on-doctors-without-borders-clinic-in-gaza-kills-two-staff",
         picture="gaza_clinic", badge="CLINIC HIT"),
    dict(region="lat_am", place="FALKLANDS", lon=-59.5, lat=-51.0, sure="official", beat="LAW OF THE SEA",
         head="UN sea court rejects Argentina's oil bid",
         detail="UK-backed Sea Lion drilling can go on.",
         by="ITLOS", link="https://www.aljazeera.com/news/2026/11/28/court-rejects-argentinas-request-to-stop-uk-oil-activity-near-falklands",
         picture="oil_ruling", badge="BID REJECTED"),
    dict(region="lat_am", place="MONTEVIDEO", lon=-56.16, lat=-34.9, sure="reported", beat="FOOTBALL",
         head="Palmeiras win the Libertadores final",
         detail="1-0 over Estudiantes; the club's fourth title.",
         by="FIFA", link="https://www.fifa.com/en/tournaments/mens/intercontinentalcup/2026/articles/libertadores-final-review",
         picture="cup_final", badge="CHAMPIONS"),
    dict(region="n_am", place="LOS ANGELES", lon=-118.4, lat=33.88, sure="official", beat="EARTHQUAKE",
         head="M5.0 quake shakes Los Angeles",
         detail="Off Manhattan Beach; no major damage.",
         by="USGS", link="https://earthquake.usgs.gov/earthquakes/map/",
         picture="la_quake", badge="MAGNITUDE 5.0"),
    dict(region="n_am", place="UNITED STATES", lon=-95.0, lat=39.0, sure="reported", beat="RETAIL",
         head="Black Friday online sales hit $13.1bn",
         detail="A record, up 11.1% on last year, Adobe says.",
         by="Adobe · Reuters", link="https://www.usnews.com/news/world/articles/2026-11-28/black-friday-online-shopping-rises-to-13-1-billion-in-the-us-adobe-analytics-data-shows",
         picture="shopping", badge="$13.1BN"),
    dict(region="europe", place="CRETE, GREECE", lon=24.8, lat=35.2, sure="official", beat="MIGRATION",
         head="About 1,000 migrants reach Crete",
         detail="Two found dead on Gavdos; boats left Libya.",
         by="Coastguard", link="https://www.aljazeera.com/news/2026/11/28/two-people-die-as-hundreds-of-migrants-reach-greek-islands-in-48-hours",
         picture="sea_rescue", badge="~1,000 RESCUED"),
    dict(region="space", place="TIANGONG", lon=None, lat=None, sure="official", beat="SPACE",
         head="China's station crews hand over in orbit",
         detail="Pakistan's Zeeshan Ali to fly home next.",
         by="CMSA", link="https://www.globaltimes.cn/page/202611/1375229.shtml",
         picture="orbit_handover", badge="KEYS HANDED OVER"),
]

# One-liners: place, words, sure, lon, lat, region, beat, link
BRIEFS = [
    ("Tirana", "Protest clashes; 35 hurt", "official", 19.82, 41.33, "europe", "PROTEST",
     "https://www.aljazeera.com/news/2026/11/28/albania-police-protesters-clash-as-thousands-rally-against-the-government"),
    ("Rostov", "Refinery hit", "claim", 39.7, 47.23, "rus_ukr", "WAR",
     "https://www.aljazeera.com/news/2026/11/28/russia-and-ukraine-strike-energy-infrastructure-as-attacks-kill-10"),
    ("Bryansk", "Bus hit; 9 hurt", "claim", 34.36, 53.25, "rus_ukr", "WAR",
     "https://www.rte.ie/news/ukraine/2026/1128/1600998-ukraine-russia/"),
    ("Kyiv", "Strike on key facility", "on record", 30.52, 50.45, "rus_ukr", "WAR",
     "https://www.aljazeera.com/news/2026/11/28/russia-and-ukraine-strike-energy-infrastructure-as-attacks-kill-10"),
    ("Khartoum", "Rubbish clean-up drive", "reported", 32.53, 15.5, "africa", "CITIES",
     "https://www.aljazeera.com/news/2026/11/28/sudanese-launch-clean-up-drive-as-garbage-overwhelms-khartoum-streets"),
    ("Manchester", "Brentford win 4-0", "official", -2.29, 53.46, "europe", "FOOTBALL",
     "https://www.aljazeera.com/sports/2026/11/28/brentford-beat-manchester-united-4-0-as-pochettino-has-horror-home-debut"),
    ("Stockholm", "Neo-Nazi march", "reported", 18.07, 59.33, "europe", "EXTREMISM",
     "https://www.aljazeera.com/video/newsfeed/2026/11/28/neo-nazi-organisation-marches-through-swedens-capital"),
    ("Sanaa", "Strikes on Houthis, 13 hurt", "reported", 44.21, 15.35, "mideast", "WAR",
     "https://www.aljazeera.com/news/2026/11/28/yemen-governmen-forces-hit-houthi-positions-as-un-warns-of-hunger-crisis"),
    ("Kuwait", "Italy: drone was Iranian", "on record", 47.98, 29.37, "mideast", "WAR",
     "https://www.aljazeera.com/news/2026/11/28/iran-points-to-europes-war-role-after-italians-killed-in-kuwait-strike"),
    ("Iran", "Bad alcohol kills 20+", "reported", 52.53, 29.6, "mideast", "HEALTH",
     "https://www.aljazeera.com/news/2026/11/28/bootleg-alcohol-poisonings-in-iran-see-dozens-dead-and-badly-injured"),
    ("Ramallah", "Settlers hurt 6", "reported", 35.2, 31.9, "mideast", "CONFLICT",
     "https://www.aa.com.tr/en/middle-east/israeli-occupiers-shoot-3-palestinians-seize-homes-in-west-bank-attacks/4141726"),
    ("Rakhine", "Market strike kills 9", "reported", 93.2, 20.6, "asia_se", "WAR",
     "https://www.aljazeera.com/news/2026/11/28/dozens-reported-killed-in-series-of-myanmar-air-attacks"),
    ("Christchurch", "NZ 356, India 116-6", "official", 172.64, -43.53, "oceania", "CRICKET",
     "https://www.aljazeera.com/sports/2026/11/28/india-fumble-chances-as-new-zealand-finish-day-two-on-top-in-christchurch"),
    ("Comilla", "Bangladesh road clash", "reported", 91.18, 23.46, "asia_s", "UNREST",
     "https://www.dhakatribune.com/bangladesh/nation/426033/vehicles-vandalised-in-blockade-attempt-on"),
    ("Kamchatka", "Deep M6.7 quake", "official", 158.4, 53.8, "rus_ukr", "EARTHQUAKE",
     "https://earthquake.usgs.gov/earthquakes/map/"),
    ("New York", "Macy's parade held", "reported", -73.98, 40.76, "n_am", "PARADE",
     "https://www.hollywoodreporter.com/tv/tv-news/macys-thanksgiving-day-parade-2026-returns-highlights-1236764378/"),
    ("Iowa", "EPA: water is safe", "official", -91.0, 40.8, "n_am", "ENVIRONMENT",
     "https://www.aljazeera.com/news/2026/11/28/us-environmental-agency-says-no-rise-in-contamination-after-iowa-detonation"),
    ("Piura", "Peru floods, 400 rescued", "official", -80.63, -5.19, "lat_am", "FLOODS",
     "https://www.aljazeera.com/news/2026/11/28/el-nino-floods-hit-peru-and-ecuador-forcing-rescues-and-evacuations"),
    ("San José", "UN's Albanese leaves", "reported", -84.2, 10.0, "lat_am", "RIGHTS",
     "https://www.aljazeera.com/news/2026/11/28/uns-albanese-leaves-costa-rica-airport-after-constitutional-court-verdict"),
    ("Taichung", "DPP wins it back", "reported", 120.68, 24.15, "asia_e", "ELECTION",
     "https://www.aljazeera.com/news/2026/11/28/taiwan-opposition-party-wins-re-election-in-taipei-mayoral-race"),
    ("Niddrie", "Premier loses own seat", "reported", 144.88, -37.73, "oceania", "ELECTION",
     "https://www.abc.net.au/news/2026-11-29/vic-election-results-jess-wilson-liberal-victory-one-nation/107438988"),
]

FIGURES = [
    ("1,246", "drones, Russia's claim"),
    ("10 dead", "Kunar school blast"),
    ("$13.1bn", "US Black Friday online"),
    ("M6.7", "Kamchatka quake, Russia"),
]

CLOCK = [
    ("05:30", "Kunar blast"), ("07:00", "Victoria polls shut"), ("08:00", "Taiwan polls shut"),
    ("11:00", "Falklands ruling"), ("13:15", "Kamchatka M6.7"), ("17:30", "LA M5.0 quake"),
]

TOP_LINE = ["Taiwan and Victoria vote", "a blast beside an Afghan school kills 10", "Russia claims 1,246 drones"]

NOT_TODAY = [
    ("US bank failure", "Fri 27"), ("Uganda Ebola trial", "Fri 27"),
    ("Norse Atlantic collapse", "Fri 27"), ("Kuwait drone deaths", "Thu 26"), ("Spain votes", "Sun 29"),
]
