"""Edition data for Saturday 28 November 2026.

Every item happened, or was first reported, on 28 November 2026. Each one
records its place, how sure the page is about it, and the reporting behind it.
"""
from dataclasses import dataclass

DATE = "Saturday 28 November 2026"

REGIONS = {
    "ea": ("EAST ASIA", "#c62828"),
    "sa": ("SOUTH ASIA", "#c0306a"),
    "ee": ("RUSSIA/UKRAINE", "#5a3f9a"),
    "eu": ("EUROPE", "#1f4e96"),
    "me": ("MIDDLE EAST", "#b4441c"),
    "se": ("SE ASIA", "#00838f"),
    "oc": ("OCEANIA", "#1565c0"),
    "na": ("N. AMERICA", "#6d4c41"),
    "la": ("LATIN AMERICA", "#d17a00"),
    "af": ("AFRICA", "#2f7d32"),
    "sp": ("SPACE", "#37474f"),
}

OFFICIAL, REPORTED, ON_RECORD, CLAIM = "OFFICIAL", "REPORTED", "ON RECORD", "CLAIM"


@dataclass(frozen=True)
class Story:
    region: str
    place: str
    lon: float
    lat: float
    status: str
    field: str
    headline: str
    dek: str
    credit: str
    url: str
    art: str = ""
    badge: str = ""
    why: str = ""


HEROES = [
    Story("ea", "TAIPEI", 121.56, 25.03, REPORTED, "LOCAL ELECTIONS",
          "KMT holds Taipei as Taiwan votes; DPP gains",
          "Mayor Chiang Wan-an is re-elected; the ruling DPP wins 10 of 22 races.",
          "Al Jazeera · Reuters",
          "https://www.aljazeera.com/news/2026/11/28/taiwan-opposition-party-wins-re-election-in-taipei-mayoral-race",
          "vote", "DPP 10 OF 22", "Closely watched by China"),
    Story("sa", "KUNAR, AFGHANISTAN", 71.15, 34.87, OFFICIAL, "DISASTER",
          "Blast beside a school kills 10 students",
          "Mining dynamite stored next to a school in Asadabad blew up; 110 hurt.",
          "Interior Ministry · AP",
          "https://www.aljazeera.com/news/2026/11/28/students-killed-injured-in-school-explosion-in-afghanistans-kunar-region",
          "blast", "10 DEAD · 110 HURT", "Officials blame negligence"),
    Story("ee", "MOSCOW", 37.6, 55.75, CLAIM, "WAR",
          "Russia says it downed 1,246 Ukrainian drones",
          "A near-record one-night claim. Russian drones killed 10 in Ukraine.",
          "Defence Ministry · Reuters",
          "https://www.aljazeera.com/news/2026/11/28/russia-and-ukraine-strike-energy-infrastructure-as-attacks-kill-10",
          "drones", "1,246 CLAIMED", "Both sides hit energy sites"),
]

FEATURES = [
    Story("oc", "MELBOURNE", 144.96, -37.81, REPORTED, "ELECTION",
          "Victoria's Labor loses power after 12 years",
          "Jess Wilson's Coalition wins; Carroll concedes.",
          "ABC News Australia",
          "https://www.abc.net.au/news/2026-11-28/jess-wilson-victorian-liberals-form-government-state-election/107438320",
          "ballot", "NEW PREMIER"),
    Story("me", "JERUSALEM", 35.21, 31.77, ON_RECORD, "POLITICS",
          "Netanyahu offers Eisenkot first turn",
          "A rotating premiership; talks begin.",
          "Netanyahu on X · Al Jazeera",
          "https://www.aljazeera.com/news/2026/11/28/israels-eisenkot-offers-immediate-talks-with-netanyahu-to-test-seriousness",
          "rotation", "UNITY OFFER"),
    Story("se", "MOE BYE, MYANMAR", 97.0, 19.75, REPORTED, "WAR",
          "Air strike on a wedding kills 21",
          "Five children among the dead, an aid group says.",
          "Aid group · AFP · Al Jazeera",
          "https://www.aljazeera.com/news/2026/11/28/dozens-reported-killed-in-series-of-myanmar-air-attacks",
          "wedding", "21 DEAD"),
    Story("me", "GAZA CITY", 34.45, 31.5, REPORTED, "WAR",
          "Gaza clinic strike kills 2 MSF guards",
          "MSF calls them staff; Israel says they were Hamas.",
          "MSF · The Guardian · Al Jazeera",
          "https://www.aljazeera.com/news/2026/11/28/israeli-strike-on-doctors-without-borders-clinic-in-gaza-kills-two-staff",
          "clinic", "CLINIC HIT"),
    Story("la", "FALKLANDS", -59.5, -51.0, OFFICIAL, "LAW OF THE SEA",
          "UN sea court rejects Argentina's oil bid",
          "UN-backed tribunal in Hamburg lets Sea Lion go on.",
          "ITLOS · AFP · Reuters",
          "https://www.aljazeera.com/news/2026/11/28/court-rejects-argentinas-request-to-stop-uk-oil-activity-near-falklands",
          "rig", "BID REJECTED"),
    Story("la", "MONTEVIDEO", -56.16, -34.9, REPORTED, "FOOTBALL",
          "Palmeiras win the Libertadores 1-0",
          "Beat Estudiantes in Montevideo; a fourth title.",
          "FIFA · CONMEBOL",
          "https://www.fifa.com/en/tournaments/mens/intercontinentalcup/2026/articles/libertadores-final-review",
          "cup", "CHAMPIONS"),
    Story("na", "LOS ANGELES", -118.4, 33.88, OFFICIAL, "EARTHQUAKE",
          "M5.0 quake shakes Los Angeles",
          "Off Manhattan Beach; no major damage.",
          "USGS · CBS Los Angeles",
          "https://earthquake.usgs.gov/earthquakes/map/",
          "quake", "MAGNITUDE 5.0"),
    Story("na", "NEW YORK", -73.98, 40.76, REPORTED, "PARADE",
          "Macy's 100th parade marches",
          "Two days late after a storm, a first.",
          "AP · NBC · Hollywood Reporter",
          "https://www.hollywoodreporter.com/tv/tv-news/macys-thanksgiving-day-parade-2026-returns-highlights-1236764378/",
          "parade", "100TH PARADE"),
    Story("eu", "CRETE, GREECE", 24.8, 35.2, OFFICIAL, "MIGRATION",
          "About 1,000 migrants reach Crete",
          "Two bodies found on Gavdos; boats sailed from Libya.",
          "Greek coastguard · AFP · AP",
          "https://www.aljazeera.com/news/2026/11/28/two-people-die-as-hundreds-of-migrants-reach-greek-islands-in-48-hours",
          "boat", "~1,000 RESCUED"),
    Story("sp", "TIANGONG", 116.0, 41.0, OFFICIAL, "SPACE",
          "China's station crews hand over in orbit",
          "Pakistan's Zeeshan Ali to fly home on Shenzhou-23.",
          "CMSA · Global Times",
          "https://www.globaltimes.cn/page/202611/1375229.shtml",
          "station", "KEYS HANDED OVER"),
]

BRIEFS = [
    Story("eu", "Tirana", 19.82, 41.33, OFFICIAL, "PROTEST",
          "Anti-government protest turns violent; 35 hurt", "Police fire tear gas and water cannon.",
          "Health Ministry · AFP · AP", "https://www.aljazeera.com/news/2026/11/28/albania-police-protesters-clash-as-thousands-rally-against-the-government"),
    Story("ee", "Rostov", 39.7, 47.23, CLAIM, "WAR",
          "Kyiv says it hit Novoshakhtinsk refinery", "Second strike in five days.",
          "Ukrainian Defence Ministry · Al Jazeera", "https://www.aljazeera.com/news/2026/11/28/russia-and-ukraine-strike-energy-infrastructure-as-attacks-kill-10"),
    Story("ee", "Bryansk", 34.36, 53.25, CLAIM, "WAR",
          "Drone hits a bus in Klimovo; 9 hurt", "Regional governor's account.",
          "Reuters · RTE", "https://www.rte.ie/news/ukraine/2026/1128/1600998-ukraine-russia/"),
    Story("ee", "Kyiv", 30.52, 50.45, ON_RECORD, "WAR",
          "Russian strike hits a critical facility", "Mayor Klitschko's account.",
          "Interfax-Ukraine · Al Jazeera", "https://www.aljazeera.com/news/2026/11/28/russia-and-ukraine-strike-energy-infrastructure-as-attacks-kill-10"),
    Story("af", "Khartoum", 32.53, 15.5, REPORTED, "CITIES",
          "Sudanese launch a drive to clear rubbish", "Garbage overwhelms the capital's streets.",
          "Al Jazeera", "https://www.aljazeera.com/news/2026/11/28/sudanese-launch-clean-up-drive-as-garbage-overwhelms-khartoum-streets"),
    Story("eu", "Manchester", -2.29, 53.46, OFFICIAL, "FOOTBALL",
          "Brentford thrash Man United 4-0", "Pochettino's first home game.",
          "Premier League · Al Jazeera", "https://www.aljazeera.com/sports/2026/11/28/brentford-beat-manchester-united-4-0-as-pochettino-has-horror-home-debut"),
    Story("eu", "Stockholm", 18.07, 59.33, REPORTED, "EXTREMISM",
          "Neo-Nazi group marches through capital", "Filmed in central Stockholm.",
          "Al Jazeera", "https://www.aljazeera.com/video/newsfeed/2026/11/28/neo-nazi-organisation-marches-through-swedens-capital"),
    Story("me", "Sanaa", 44.21, 15.35, REPORTED, "WAR",
          "Coalition strikes on Houthi areas; 13 hurt", "Gas station hit in Sanaa.",
          "Al Jazeera", "https://www.aljazeera.com/news/2026/11/28/yemen-governmen-forces-hit-houthi-positions-as-un-warns-of-hunger-crisis"),
    Story("me", "Kuwait", 47.98, 29.37, ON_RECORD, "WAR",
          "Italy: drone that killed 2 Italians was Iranian", "Iran denies any role.",
          "Italian govt · Al Jazeera", "https://www.aljazeera.com/news/2026/11/28/iran-points-to-europes-war-role-after-italians-killed-in-kuwait-strike"),
    Story("me", "Iran", 52.53, 29.6, REPORTED, "HEALTH",
          "Bootleg alcohol: 20+ dead, 500+ poisoned", "Methanol cases since mid-November.",
          "Al Jazeera", "https://www.aljazeera.com/news/2026/11/28/bootleg-alcohol-poisonings-in-iran-see-dozens-dead-and-badly-injured"),
    Story("me", "Ramallah", 35.2, 31.9, REPORTED, "CONFLICT",
          "Settlers wound 6 Palestinians, seize homes", "Attacks in al-Mughayyir, Deir Jarir.",
          "Anadolu", "https://www.aa.com.tr/en/middle-east/israeli-occupiers-shoot-3-palestinians-seize-homes-in-west-bank-attacks/4141726"),
    Story("sa", "Christchurch", 172.64, -43.53, OFFICIAL, "CRICKET",
          "India 116-6 after NZ make 356", "Second Test, day two.",
          "Reuters · Al Jazeera", "https://www.aljazeera.com/sports/2026/11/28/india-fumble-chances-as-new-zealand-finish-day-two-on-top-in-christchurch"),
    Story("sa", "Comilla", 91.18, 23.46, REPORTED, "UNREST",
          "Awami League clashes on Dhaka highway", "Police fire tear gas.",
          "Dhaka Tribune", "https://www.dhakatribune.com/bangladesh/nation/426033/vehicles-vandalised-in-blockade-attempt-on"),
    Story("ee", "Kamchatka", 158.4, 53.8, OFFICIAL, "EARTHQUAKE",
          "Deep M6.7 quake, 191 km down", "13:15 UTC near Yelizovo.",
          "USGS", "https://earthquake.usgs.gov/earthquakes/map/"),
    Story("na", "USA", -95.0, 39.0, REPORTED, "RETAIL",
          "Black Friday online spend hits $13.1bn", "Up 11.1%, Adobe says.",
          "Adobe Analytics · Reuters", "https://www.usnews.com/news/world/articles/2026-11-28/black-friday-online-shopping-rises-to-13-1-billion-in-the-us-adobe-analytics-data-shows"),
    Story("na", "Iowa", -91.0, 40.8, OFFICIAL, "ENVIRONMENT",
          "EPA: no lead rise after depot blast", "Lead azide was destroyed on Wednesday.",
          "US EPA · AP", "https://www.aljazeera.com/news/2026/11/28/us-environmental-agency-says-no-rise-in-contamination-after-iowa-detonation"),
    Story("la", "Piura", -80.63, -5.19, OFFICIAL, "FLOODS",
          "El Niño floods; 400 rescued in Peru", "Record 143 mm of rain in a day.",
          "Peru govt · AFP · AP", "https://www.aljazeera.com/news/2026/11/28/el-nino-floods-hit-peru-and-ecuador-forcing-rescues-and-evacuations"),
    Story("la", "San José", -84.2, 10.0, REPORTED, "RIGHTS",
          "UN's Albanese leaves Costa Rica", "Held two nights at the airport.",
          "Al Jazeera · AFP", "https://www.aljazeera.com/news/2026/11/28/uns-albanese-leaves-costa-rica-airport-after-constitutional-court-verdict"),
]

NUMBERS = [
    ("1,246", "drones, Russia's claim"),
    ("10 dead", "Kunar school blast"),
    ("$13.1bn", "US Black Friday online"),
    ("M6.7", "Kamchatka quake, Russia"),
]

TIMELINE = [
    ("05:30", "Kunar blast"),
    ("07:00", "Victoria polls shut"),
    ("08:00", "Taiwan polls shut"),
    ("11:00", "Falklands ruling"),
    ("13:15", "Kamchatka M6.7"),
    ("17:30", "LA M5.0 quake"),
]

# Short forms for the one-line list, so nothing is cut off at thumbnail size.
SHORT = {
    "Tirana": "Protest clashes; 35 hurt",
    "Rostov": "Refinery hit, Kyiv says",
    "Bryansk": "Bus hit, 9 hurt",
    "Kyiv": "Strike hits key facility",
    "Khartoum": "Rubbish clean-up drive",
    "Manchester": "Brentford win 4-0",
    "Stockholm": "Neo-Nazi march",
    "Sanaa": "Strikes on Houthis, 13 hurt",
    "Kuwait": "Italy: drone was Iranian",
    "Iran": "Bad alcohol kills 20+",
    "Ramallah": "Settlers hurt 6",
    "Christchurch": "NZ 356, India 116-6",
    "Comilla": "Bangladesh highway clash",
    "Kamchatka": "Deep M6.7 quake",
    "USA": "Black Friday $13.1bn",
    "Iowa": "EPA: water is safe",
    "Piura": "Peru floods, 400 rescued",
    "San José": "UN's Albanese leaves",
}

SUBHEAD = [
    "Taiwan and Victoria vote",
    "a blast beside an Afghan school kills 10",
    "Russia claims 1,246 drones",
]

LEFT_OUT_EARLIER = [
    ("US bank failure", "Fri 27"),
    ("Uganda Ebola trial", "Fri 27"),
    ("Norse Atlantic collapse", "Fri 27"),
    ("Kuwait drone deaths", "Thu 26"),
]
LEFT_OUT_LATER = [
    ("Spain votes", "Sun 29"),
]
