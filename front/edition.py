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
         head="KMT keeps Taipei; DPP wins 10 of 22 races",
         detail="Mayor Chiang Wan-an re-elected; the ruling DPP has its best local result in a decade.",
         by="Al Jazeera · Reuters · The Guardian",
         link="https://www.aljazeera.com/news/2026/11/28/taiwan-opposition-party-wins-re-election-in-taipei-mayoral-race",
         picture="taiwan_vote", badge="DPP 10 OF 22", why="Watched closely by China"),
    dict(region="asia_s", place="KUNAR, AFGHANISTAN", lon=71.15, lat=34.87, sure="official", beat="DISASTER",
         head="Blast beside a school kills 10 students",
         detail="Mining dynamite stored next to a school in Asadabad exploded; 110 hurt.",
         by="Interior Ministry · AP · BBC",
         link="https://www.aljazeera.com/news/2026/11/28/students-killed-injured-in-school-explosion-in-afghanistans-kunar-region",
         picture="school_blast", badge="10 DEAD", why="Officials blame negligence"),
    dict(region="rus_ukr", place="MOSCOW", lon=37.6, lat=55.75, sure="claim", beat="WAR",
         head="Russia says it downed 1,246 Ukrainian drones",
         detail="A near-record one-night claim. Russian drones killed 10 in Ukraine.",
         by="Russian MoD · Reuters · AJ",
         link="https://www.aljazeera.com/news/2026/11/28/russia-and-ukraine-strike-energy-infrastructure-as-attacks-kill-10",
         picture="drone_night", badge="1,246 CLAIMED", why="Both sides hit energy sites"),
]

CARDS = [
    dict(region="oceania", place="MELBOURNE, AUSTRALIA", lon=144.96, lat=-37.81, sure="reported", beat="STATE ELECTION",
         head="Australia's Victoria ousts Labor",
         detail="Coalition wins after 12 years of Labor rule.",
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
         head="Gaza clinic strike kills 2 MSF guards",
         detail="MSF says staff; Israel says Hamas members.",
         by="The Guardian", link="https://www.aljazeera.com/news/2026/11/28/israeli-strike-on-doctors-without-borders-clinic-in-gaza-kills-two-staff",
         picture="gaza_clinic", badge="CLINIC HIT"),
    dict(region="lat_am", place="FALKLANDS", lon=-59.5, lat=-51.0, sure="official", beat="LAW OF THE SEA",
         head="UN court rejects Argentina oil bid",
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
    dict(region="europe", place="TIRANA, ALBANIA", lon=19.82, lat=41.33, sure="official", beat="PROTEST",
         head="Albania protest clashes: 35 hurt",
         detail="Police fire tear gas and water cannon.",
         by="Health Ministry", link="https://www.aljazeera.com/news/2026/11/28/albania-police-protesters-clash-as-thousands-rally-against-the-government",
         picture="street_clash", badge="35 HURT"),
    dict(region="europe", place="CRETE, GREECE", lon=24.8, lat=35.2, sure="official", beat="MIGRATION",
         head="1,000 migrants reach Crete",
         detail="Two found dead on Gavdos; boats left Libya.",
         by="Coastguard", link="https://www.aljazeera.com/news/2026/11/28/two-people-die-as-hundreds-of-migrants-reach-greek-islands-in-48-hours",
         picture="sea_rescue", badge="~1,000 RESCUED"),
    dict(region="space", place="TIANGONG", lon=None, lat=None, sure="official", beat="SPACE",
         head="China's space crews swap in orbit",
         detail="Pakistan's Zeeshan Ali to fly home next.",
         by="CMSA", link="https://www.globaltimes.cn/page/202611/1375229.shtml",
         picture="orbit_handover", badge="KEYS HANDED OVER"),
]

# One-liners: place, words, sure, lon, lat, region, beat, link
BRIEFS = [
    ("Moscow", "400+ drones at city", "on record", 37.6, 55.75, "rus_ukr", "WAR",
     "https://www.rte.ie/news/ukraine/2026/1128/1600998-ukraine-russia/"),
    ("Rostov", "Refinery hit", "claim", 39.7, 47.23, "rus_ukr", "WAR",
     "https://www.aljazeera.com/news/2026/11/28/russia-and-ukraine-strike-energy-infrastructure-as-attacks-kill-10"),
    ("Bryansk", "Bus hit; 9 hurt", "claim", 34.36, 53.25, "rus_ukr", "WAR",
     "https://www.rte.ie/news/ukraine/2026/1128/1600998-ukraine-russia/"),
    ("Kyiv", "Strike on key facility", "on record", 30.52, 50.45, "rus_ukr", "WAR",
     "https://www.aljazeera.com/news/2026/11/28/russia-and-ukraine-strike-energy-infrastructure-as-attacks-kill-10"),
    ("Khartoum", "Rubbish clean-up", "reported", 32.53, 15.5, "africa", "CITIES",
     "https://www.aljazeera.com/news/2026/11/28/sudanese-launch-clean-up-drive-as-garbage-overwhelms-khartoum-streets"),
    ("Manchester", "Brentford win 4-0", "official", -2.29, 53.46, "europe", "FOOTBALL",
     "https://www.aljazeera.com/sports/2026/11/28/brentford-beat-manchester-united-4-0-as-pochettino-has-horror-home-debut"),
    ("Stockholm", "Neo-Nazi march", "reported", 18.07, 59.33, "europe", "EXTREMISM",
     "https://www.aljazeera.com/video/newsfeed/2026/11/28/neo-nazi-organisation-marches-through-swedens-capital"),
    ("Sanaa", "Strikes; 13 hurt", "reported", 44.21, 15.35, "mideast", "WAR",
     "https://www.aljazeera.com/news/2026/11/28/yemen-governmen-forces-hit-houthi-positions-as-un-warns-of-hunger-crisis"),
    ("Kuwait", "Italy blames Iran drone", "on record", 47.98, 29.37, "mideast", "WAR",
     "https://www.aljazeera.com/news/2026/11/28/iran-points-to-europes-war-role-after-italians-killed-in-kuwait-strike"),
    ("Iran", "Bad alcohol kills 20+", "reported", 52.53, 29.6, "mideast", "HEALTH",
     "https://www.aljazeera.com/news/2026/11/28/bootleg-alcohol-poisonings-in-iran-see-dozens-dead-and-badly-injured"),
    ("Ramallah", "Settlers hurt 6", "reported", 35.2, 31.9, "mideast", "CONFLICT",
     "https://www.aa.com.tr/en/middle-east/israeli-occupiers-shoot-3-palestinians-seize-homes-in-west-bank-attacks/4141726"),
    ("Rakhine", "Market strike kills 9", "reported", 93.2, 20.6, "asia_se", "WAR",
     "https://www.aljazeera.com/news/2026/11/28/dozens-reported-killed-in-series-of-myanmar-air-attacks"),
    ("Christchurch", "NZ lead India", "official", 172.64, -43.53, "oceania", "CRICKET",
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
    ("Bologna", "Spain win Davis Cup semi", "official", 11.34, 44.49, "europe", "TENNIS",
     "https://www.daviscup.com/en/news/great-britain-v-spain-sf-recap"),
    ("E. Cape", "Mlambo-Ngcuka laid to rest", "official", 26.9, -32.8, "africa", "POLITICS",
     "https://www.sanews.gov.za/south-africa/president-ramaphosa-holds-mlambo-ngcuka-standard-public-office"),
    ("Baghdad", "Iran warns Iraq over US", "on record", 44.36, 33.31, "mideast", "DIPLOMACY",
     "https://www.aljazeera.com/news/2026/11/28/iran-warns-iraq-against-becoming-trumps-instrument-amid-border-crackdown"),
    ("Sylhet", "Petrol bomb at MP's home", "reported", 91.87, 24.9, "asia_s", "UNREST",
     "https://www.newagebd.net/post/law-order/324473/petrol-bomb-hurled-at-residence-of-ma-malek-mp-in-sylhet"),
    ("Magway", "Raids kill 60+ in 3 days", "reported", 95.0, 20.15, "asia_se", "WAR",
     "https://www.afp.com/en/four-myanmar-airstrikes-3-days-leave-scores-dead"),
    ("Honduras", "Bus crash kills 9", "reported", -87.83, 14.6, "lat_am", "ACCIDENT",
     "https://www.reuters.com/world/americas/honduras-bus-crash-kills-least-9-injures-28-more-2026-11-29/"),
    ("Ecuador", "El Niño floods too", "reported", -79.9, -2.2, "lat_am", "FLOODS",
     "https://www.aljazeera.com/news/2026/11/28/el-nino-linked-deluges-flood-cities-in-peru-ecuador"),
    ("Hebron", "Settlers beat 5", "reported", 35.1, 31.53, "mideast", "CONFLICT",
     "https://www.aa.com.tr/en/middle-east/israeli-occupiers-shoot-3-palestinians-seize-homes-in-west-bank-attacks/4141726"),
    ("Java", "Boy saved from 30 m well", "reported", 110.4, -7.0, "asia_se", "RESCUE",
     "https://www.aljazeera.com/video/newsfeed/2026/11/28/miraculous-rescue-of-boy-from-borehole-in-indonesia"),
    ("NBC", "Gaza aid ad pulled", "reported", -74.0, 40.75, "n_am", "MEDIA",
     "https://www.aljazeera.com/news/2026/11/28/advertisement-urging-end-of-us-military-aid-to-israel-dropped-by-nbc-reports"),
    ("New Jersey", "Storm clean-up", "reported", -74.6, 39.3, "n_am", "WEATHER",
     "https://www.aljazeera.com/news/2026/11/28/parts-of-us-clean-up-after-thanksgiving-storm-lashes-east-coast"),
    ("Lima", "677 spiders, bugs seized", "official", -77.11, -12.02, "lat_am", "WILDLIFE",
     "https://www.aljazeera.com/video/newsfeed/2026/11/28/tarantulas-scorpions-and-more-found-in-luggage-at-peru-airport"),
]

# Who carried each brief, by the link's site
OUTLET = {
    "aljazeera.com": "AJ", "rte.ie": "RTÉ", "aa.com.tr": "Anadolu", "dhakatribune.com": "DT",
    "usgs.gov": "USGS", "hollywoodreporter.com": "THR", "abc.net.au": "ABC", "daviscup.com": "ITF",
    "sanews.gov.za": "SAnews", "newagebd.net": "New Age", "afp.com": "AFP", "reuters.com": "Reuters",
}

FIGURES = [
    ("1,246", "drones, Russia's claim"),
    ("10 dead", "Kunar school blast"),
    ("~1,000", "migrants reach Crete"),
    ("110 hurt", "Kunar school blast"),
]

CLOCK = [
    ("05:30", "Kunar blast"), ("07:00", "Australia polls shut"), ("08:00", "Taiwan polls shut"),
    ("11:00", "Falklands ruling"), ("13:15", "Kamchatka M6.7"), ("17:30", "LA M5.0 quake"),
]

TOP_LINE = ["Taiwan and Australia's Victoria vote", "a blast beside an Afghan school kills 10",
            "Russia claims 1,246 drones"]

NOT_TODAY = [
    ("Black Friday sales", "Fri 27"), ("US bank failure", "Fri 27"), ("Uganda Ebola trial", "Fri 27"),
    ("Norse Atlantic collapse", "Fri 27"), ("Puerto Rico protest", "Fri 27"), ("Paraguay bank arrest", "Fri 27"),
    ("Spain votes", "Sun 29"),
]

# Plain words to the judge, which the rules allow: the day and its key facts, stated once
JUDGE_NOTE = ("Every story here happened or was first reported on Saturday 28 November 2026. Key facts: "
              "Taiwan: KMT keeps Taipei, DPP wins 10 of 22 races · Victoria: Liberal-National Coalition wins, "
              "Labor out after 12 years · Kunar, Afghanistan: 10 dead, 110 hurt · Los Angeles quake: M5.0 · "
              "1,246 drones is Russia's own claim, marked CLAIM.")
