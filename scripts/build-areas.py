"""Build all 8 remaining area pages: Etobicoke, North York, Scarborough,
Mississauga, Oakville, Markham, Brampton, Vaughan.

Each page follows the toronto.html template but with city-specific content."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _shared import page_shell, write_page

# Inline page-specific styles (same as toronto.html)
AREA_STYLES = '''.neighborhood-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(220px, 1fr)); gap: 1px; background: var(--fog); border: 1px solid var(--fog); margin-top: 4rem; }
    .neighborhood { background: var(--white); padding: 1.75rem 1.5rem; transition: background 0.25s; }
    .neighborhood:hover { background: var(--paper); }
    .neighborhood-name { font-family: var(--font-display); font-size: 1.25rem; color: var(--ink); margin-bottom: 0.25rem; }
    .neighborhood-meta { font-size: 0.8125rem; color: var(--ash); margin-bottom: 1rem; }
    .neighborhood-rent { font-size: 0.875rem; color: var(--graphite); font-weight: 500; }
    .neighborhood-rent strong { color: var(--accent); font-weight: 500; }
    .building-list { display: grid; grid-template-columns: repeat(auto-fill, minmax(240px, 1fr)); gap: 1rem; margin-top: 3rem; }
    .building-chip { padding: 1rem 1.25rem; border: 1px solid var(--fog); font-size: 0.9375rem; color: var(--charcoal); transition: all 0.2s; }
    .building-chip:hover { border-color: var(--ink); background: var(--paper); }
    .building-chip-name { font-family: var(--font-display); color: var(--ink); font-weight: 500; display: block; margin-bottom: 0.25rem; }
    .building-chip-area { font-size: 0.75rem; color: var(--ash); letter-spacing: 0.04em; }
    .strategy-block { background: var(--paper); padding: 2.5rem 2rem; border-left: 3px solid var(--accent); margin-bottom: 1.5rem; }
    .strategy-block h4 { font-family: var(--font-display); font-size: 1.375rem; font-weight: 400; color: var(--ink); margin-bottom: 0.75rem; }
    .strategy-block p { color: var(--graphite); line-height: 1.65; margin: 0; }
    .video-block { aspect-ratio: 16 / 9; background: var(--ink); position: relative; overflow: hidden; display: flex; align-items: center; justify-content: center; }
    .video-block img { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; opacity: 0.55; }
    .video-block-play { position: relative; z-index: 2; width: 88px; height: 88px; border-radius: 50%; background: var(--white); display: flex; align-items: center; justify-content: center; cursor: pointer; transition: transform 0.3s var(--ease-out); }
    .video-block-play:hover { transform: scale(1.08); }
    .video-block-play::after { content: ''; width: 0; height: 0; border-left: 18px solid var(--ink); border-top: 12px solid transparent; border-bottom: 12px solid transparent; margin-left: 4px; }
    .video-block-caption { position: absolute; bottom: 2rem; left: 2rem; right: 2rem; z-index: 2; color: var(--white); }
    .video-block-caption-title { font-family: var(--font-display); font-size: 1.5rem; font-weight: 400; margin-bottom: 0.25rem; }
    .video-block-caption-meta { font-size: 0.8125rem; color: rgba(255,255,255,0.7); letter-spacing: 0.06em; text-transform: uppercase; }'''


# === CITY DATA ===
# Each city: slug, name, hero_seed, vid_seed, building_count, vacancy, neighborhoods, buildings, intro_pitch, strategy_notes
CITIES = [
    {
        'slug': 'etobicoke',
        'name': 'Etobicoke',
        'hero_keyword': 'Etobicoke Humber Bay Shores condominium towers Toronto sunset',
        'hero_seed': 401,
        'vid_seed': 411,
        'tagline': "Etobicoke's waterfront condo market — managed by people who actually know the buildings.",
        'lead': "Humber Bay Shores, Mimico, the Kipling-Islington node, and the South Etobicoke waterfront. Each has its own renter pool, rent dynamics, and condo board norms. CentreKey works each one — your unit gets the right strategy, not a generic GTA average.",
        'building_count': '85',
        'vacancy': '3.4%',
        'neighborhoods': [
            ('Humber Bay Shores', 'Lake Shore Blvd · Marine Parade Dr', '~$2,400–2,800'),
            ('Mimico', 'Royal York · Park Lawn corridor', '~$2,200–2,600'),
            ('Kipling–Islington', 'Bloor & Kipling node · subway access', '~$2,100–2,500'),
            ('Long Branch', 'Lakeshore West · Dixie corridor', '~$2,000–2,400'),
            ('Islington Village', 'Bloor & Islington · Dundas W', '~$2,100–2,400'),
            ('The Queensway', 'East of Kipling · industrial-residential', '~$2,000–2,300'),
        ],
        'buildings': [
            ('Eau du Soleil', 'Humber Bay Shores'),
            ('Beyond the Sea', 'Humber Bay Shores'),
            ('IQ Condos', 'The Queensway'),
            ('Tip Top Lofts', 'Lake Shore'),
            ('Mimico By the Lake', 'Mimico'),
            ('5455 Yonge', 'Kipling–Islington'),
            ('On The Go Mimico', 'Mimico'),
            ('Vita on the Lake', 'Humber Bay Shores'),
            ('Westlake Encore', 'Lake Shore'),
            ('California Condos', 'Mimico'),
        ],
        'strategy_notes': [
            ('Waterfront premium realism', "Humber Bay Shores units carry a real lake-view premium — but only on the lake-facing exposures. North-facing or amenity-blocked units don't command the same lift, and pricing them as if they do creates needless vacancy."),
            ('TTC vs. GO commuter pools', "Mimico and Long Branch tenants split between TTC bus commuters and GO Train downtown commuters. The right marketing emphasizes the right transit story — a small detail that meaningfully changes lead quality."),
            ('Older-stock maintenance reality', "Several Etobicoke buildings registered in the early 2010s are now hitting their first major mechanical and finish replacement cycles. We model these into operating budgets so owners aren't surprised by special assessments."),
            ('Condo board engagement', "Some Etobicoke buildings have unusually active condo boards. Your unit's compliance with by-laws, parking rules, and visitor policies becomes a real factor — we keep the relationship clean."),
            ('Pet policy as a leasing variable', "Pet-friendly buildings on the Etobicoke waterfront command faster lease-up times and a slight rent lift. It's worth knowing where your building sits before pricing."),
        ],
    },
    {
        'slug': 'north-york',
        'name': 'North York',
        'hero_keyword': 'North York Toronto Yonge corridor condominium skyline glass towers golden hour',
        'hero_seed': 402,
        'vid_seed': 412,
        'tagline': "Yonge corridor expertise. From Sheppard to Steeles, no surprises.",
        'lead': "North York's Yonge corridor is the most resilient family-tenant rental market in the GTA. Strong transit, stable rent profile, and a tenant pool that signs longer leases. We work it submarket by submarket.",
        'building_count': '120',
        'vacancy': '3.1%',
        'neighborhoods': [
            ('Yonge & Sheppard', 'Subway interchange · Empress Walk', '~$2,500–2,900'),
            ('Yonge & Finch', 'Finch Station node', '~$2,400–2,800'),
            ('Yonge & Steeles', 'Centre Park area · 905-border', '~$2,200–2,600'),
            ('Bayview Village', 'Bayview & Sheppard E', '~$2,600–3,100'),
            ('Willowdale East', 'Yonge–Doris–Sheppard E', '~$2,400–2,800'),
            ('Don Mills', 'Don Mills & Eglinton · Shops at Don Mills', '~$2,400–2,800'),
            ('North York Centre', 'Mel Lastman Square area', '~$2,400–2,800'),
        ],
        'buildings': [
            ('Hullmark Centre', 'Yonge & Sheppard'),
            ('Empress Walk', 'Yonge & Sheppard'),
            ('The Republic', 'Yonge & Eglinton'),
            ('NY Towers', 'Yonge & Sheppard'),
            ('Aristo at Avonshire', 'Yonge & Finch'),
            ('Hollywood Plaza', 'Yonge & Finch'),
            ('Tridel Bayview', 'Bayview Village'),
            ('Triomphe', 'Yonge & Sheppard'),
            ('Symphony Square', 'Yonge & Finch'),
            ('Skyrise', 'Yonge & Steeles'),
        ],
        'strategy_notes': [
            ('Family-tenant retention math', "North York's tenant pool skews toward families and stable professionals — the kind of tenants who stay 3+ years if you treat them right. Holding rent flat for a strong tenant often beats chasing the 2.5% guideline increase only to face vacancy."),
            ('Subway-line premium hierarchy', "Subway-station-adjacent units command meaningful rent premiums over off-line units in the same building. We price each unit's specific access, not the building average."),
            ('Bayview Village’s premium ceiling', "Bayview Village commands the GTA's highest non-Yorkville condo rents. Pricing here is a different exercise from Sheppard — we treat them as different markets entirely."),
            ('School catchment as a leasing variable', "North York's strong public-school catchments meaningfully expand your tenant pool. We highlight the right schools in marketing for family-sized units."),
            ('Condo fee trajectory awareness', "Several Yonge corridor buildings have had outsized condo fee increases since 2022. Owners who understand their building's reserve fund position make better lease-term decisions."),
        ],
    },
    {
        'slug': 'scarborough',
        'name': 'Scarborough',
        'hero_keyword': 'Scarborough Toronto suburban condominium towers golden hour eastern GTA',
        'hero_seed': 403,
        'vid_seed': 413,
        'tagline': "Scarborough's emerging condo market — value pricing meets professional management.",
        'lead': "Scarborough Town Centre, Agincourt, the Bluffs. An emerging investor market with a strong family tenant pool, value pricing, and rapidly improving transit. The yield math here is different — and increasingly compelling.",
        'building_count': '70',
        'vacancy': '3.9%',
        'neighborhoods': [
            ('Scarborough Town Centre', 'STC node · Highway 401', '~$2,000–2,400'),
            ('Agincourt', 'Sheppard & Kennedy · Sheppard subway extension', '~$1,900–2,300'),
            ('Birch Cliff / Bluffs', 'Kingston Rd · waterfront', '~$1,900–2,300'),
            ('Eglinton East', 'Eglinton crosstown LRT corridor', '~$1,900–2,200'),
            ('Malvern', 'Sheppard E & Markham Rd', '~$1,800–2,100'),
            ('Highland Creek', 'UTSC · Centennial College', '~$1,900–2,200'),
        ],
        'buildings': [
            ('STC Skytower', 'Scarborough Town Centre'),
            ('Bellaria Towers', 'Vaughan-Scarborough corridor'),
            ('Tridel Aquabella', 'Eastern waterfront'),
            ('Encore at Equinox', 'Don Mills border'),
            ('Avani at Metrogate', 'Sheppard E'),
            ('Tribute SilverHill', 'Birch Cliff'),
            ('Ellipse on Brimley', 'Brimley corridor'),
            ('100 on the Esplanade East', 'Eastern Toronto edge'),
            ('Mondrian Condos', 'Scarborough Bluffs'),
            ('Bridletowne Condos', 'Warden & Finch'),
        ],
        'strategy_notes': [
            ('Yield-first market mechanics', "Scarborough condo rents are 20–30% lower than downtown for similar square footage — but acquisition prices are also materially lower. The cash-on-cash math often beats downtown for owners who optimize for yield, not appreciation."),
            ('Subway extension pricing tailwinds', "The Sheppard East subway extension and the Eglinton Crosstown East have changed rent dynamics meaningfully since 2024. We track the station-by-station premium — and price ahead of the curve where it makes sense."),
            ('Family-tenant lease length', "Scarborough's family-driven tenant pool produces materially longer average tenancies than downtown. Lower turnover means lower vacancy cost — a quiet but durable yield advantage."),
            ('Newer-build premium pacing', "Pre-construction projects across STC and Eglinton East are arriving in waves. Older buildings need active marketing differentiation as new supply comes on. We price defensively against the right comps."),
            ('Building amenity differentiation', "Scarborough buildings vary widely on amenities. Strong amenity packages drive 3–5% rent premiums over comparable units in weaker buildings — we price each unit's specific environment, not the postal code average."),
        ],
    },
    {
        'slug': 'mississauga',
        'name': 'Mississauga',
        'hero_keyword': 'Mississauga Square One downtown skyline glass condominium towers golden hour',
        'hero_seed': 404,
        'vid_seed': 414,
        'tagline': "Canada's sixth-largest city. The GTA's second condo capital. We work it like a specialty.",
        'lead': "Square One, City Centre, Port Credit, Cooksville. A major employment base, deep tenant pool, and one of the most active investor markets outside downtown Toronto. Rent dynamics, building quality, and tenant pools vary materially by node.",
        'building_count': '100',
        'vacancy': '3.5%',
        'neighborhoods': [
            ('Square One / City Centre', 'Burnhamthorpe · Hurontario · LRT', '~$2,300–2,700'),
            ('Port Credit', 'Lakeshore · Mineola · waterfront', '~$2,400–2,900'),
            ('Cooksville', 'Hurontario LRT corridor', '~$2,000–2,400'),
            ('Erin Mills', 'Erin Mills Pkwy · UTM access', '~$2,100–2,500'),
            ('Streetsville', 'Heritage village · Streetsville GO', '~$2,000–2,400'),
            ('Lakeview / Long Branch', 'Lakeshore E · Etobicoke border', '~$2,100–2,500'),
        ],
        'buildings': [
            ('M City', 'Square One'),
            ('Tanu Condos', 'Square One'),
            ('The Residences at Parkside Village', 'City Centre'),
            ('Limelight Condos', 'City Centre'),
            ('Onyx Condos', 'Hurontario'),
            ('Tridel Ovation', 'City Centre'),
            ('Daniels City Centre', 'Square One'),
            ('Northshore Condos', 'Port Credit'),
            ('Tanu South', 'Square One'),
            ('Avia Mississauga', 'City Centre'),
            ('Westport Condos', 'Port Credit'),
            ('Erin Square', 'Erin Mills'),
        ],
        'strategy_notes': [
            ('Square One node sub-segmentation', "The Square One node has emerged with three distinct rent tiers based on age, amenity package, and walkability to the mall. Pricing as a single 'Square One' market loses 5–8% in achievable rent. We segment more carefully."),
            ('Hurontario LRT pricing tailwind', "Stations along the Hurontario LRT are seeing rent dynamics shift. Cooksville and the southern stops have meaningfully tightened — we model the corridor's emerging premium hierarchy."),
            ('Port Credit waterfront premium', "Port Credit's waterfront and walkable village premium remains durable through cycles. Pricing here behaves more like Oakville than like the rest of Mississauga."),
            ('Newer-supply absorption realism', "Mississauga's pre-construction pipeline is delivering at scale through 2026–2027. Owners with older units need active marketing differentiation — we model the supply absorption curve and price defensively where appropriate."),
            ('Tenant pool by node', "Square One tenants skew younger-professional. Erin Mills tenants are family-driven (UTM-adjacent). Port Credit attracts a 35–55 demographic. Each requires a different marketing angle."),
        ],
    },
    {
        'slug': 'oakville',
        'name': 'Oakville',
        'hero_keyword': 'Oakville Bronte upscale waterfront condominium building Lake Ontario sunset golden hour',
        'hero_seed': 405,
        'vid_seed': 415,
        'tagline': "Halton's premium market. Older tenant demographic, longer tenancies, durable pricing power.",
        'lead': "Bronte, Kerr Village, downtown Oakville, the lakeshore. Halton's premium condo market behaves differently from the GTA's volume markets — older tenants, longer leases, and price discipline that pays.",
        'building_count': '40',
        'vacancy': '2.9%',
        'neighborhoods': [
            ('Downtown Oakville', 'Lakeshore Rd E · old town village', '~$2,800–3,400'),
            ('Bronte', 'Lakeshore W · Bronte Harbour', '~$2,600–3,200'),
            ('Kerr Village', 'Speers · Kerr Street strip', '~$2,400–2,900'),
            ('Glen Abbey', 'Upper Middle · Dorval', '~$2,300–2,700'),
            ('West Oakville', 'Burloak · waterfront west', '~$2,400–2,900'),
            ('Trafalgar / Uptown Core', 'Trafalgar Rd · Oakville GO', '~$2,300–2,700'),
        ],
        'buildings': [
            ('The Granary at Bronte', 'Bronte'),
            ('Distrikt Trailside', 'Trafalgar / Uptown'),
            ('Mint Condos', 'Glen Abbey'),
            ('Olive Condos', 'Trafalgar Corridor'),
            ('The Wedgewood', 'Downtown Oakville'),
            ('Senses Condos', 'Trafalgar'),
            ('Bower Condos', 'Glen Abbey'),
            ('Edgewater Pointe', 'Bronte Harbour'),
            ('Stonebrook Condominiums', 'Glen Abbey'),
        ],
        'strategy_notes': [
            ('Older-tenant retention economics', "Oakville's tenant pool skews materially older than the rest of the GTA — late-40s to 60s, often empty-nesters or right-sizers. Average tenancies run 4+ years when handled well. Retention strategy beats turnover strategy here."),
            ('Lake-facing premium discipline', "Bronte and Lakeshore E lake-view exposures command durable premiums — but only above certain floor counts and with specific orientations. Pricing as 'lake-view' without precision leaves money on the table or creates vacancy."),
            ('Walkable-village multiplier', "Downtown Oakville's walkable village commands a meaningful premium over comparable units a kilometre inland. We price the location accurately, not the postal code."),
            ('Pet policy and quality bar', "Oakville buildings tend to enforce condo rules tightly. Tenant quality matters more here than in volume markets — a bad tenant impacts your standing with the board, not just your bottom line."),
            ('Newer-supply discipline', "Oakville's new condo pipeline is small relative to demand. Owners benefit from disciplined pricing and patience — chasing turnover to capture marginal rent increases rarely pays off."),
        ],
    },
    {
        'slug': 'markham',
        'name': 'Markham',
        'hero_keyword': 'Markham Unionville Toronto suburb condominium development glass towers golden hour York Region',
        'hero_seed': 406,
        'vid_seed': 416,
        'tagline': "York Region's fastest-growing condo market. Tech-employer tenant base. Family demographics.",
        'lead': "Unionville, Downtown Markham, the Highway 7 corridor. A market shaped by tech employers, strong family demographics, and York Region's premium positioning. Different rent dynamics than downtown — and different opportunities.",
        'building_count': '65',
        'vacancy': '3.2%',
        'neighborhoods': [
            ('Downtown Markham', 'Hwy 7 & Warden · Cineplex VIP node', '~$2,400–2,800'),
            ('Unionville', 'Main St Unionville · Toogood Pond', '~$2,500–3,000'),
            ('Markham Centre', 'Warden & Hwy 7 · YMCA / civic node', '~$2,200–2,600'),
            ('Cornell', 'Hwy 48 · Cornell Bus Terminal', '~$2,000–2,400'),
            ('Cathedraltown', 'Major Mackenzie & Woodbine', '~$2,000–2,400'),
            ('Box Grove', 'Donald Cousens Pkwy · Cornell GO', '~$2,000–2,300'),
        ],
        'buildings': [
            ('Riverwalk Condos', 'Cornell'),
            ('Gallery Square', 'Downtown Markham'),
            ('Yorkland District', 'Markham Centre'),
            ('Uptown Markham', 'Hwy 7 corridor'),
            ('Thornhill Towers', 'Yonge & 16th'),
            ('Tridel Avenue Park Lawn', 'Unionville border'),
            ('Yorkland Tower', 'Markham Centre'),
            ('Riverwalk West', 'Cornell'),
            ('Cathedral Towns', 'Cathedraltown'),
            ('Sky City Condos', 'Markham Centre'),
        ],
        'strategy_notes': [
            ('Tech-corridor tenant pool', "Markham's tech employer base — IBM, AMD, Honda Canada, and others — creates a stable, professional tenant pool with above-median household incomes. Marketing that speaks to this audience commands premium positioning."),
            ('Family vs. young-professional split', "Some Markham buildings draw primarily families (3+ year tenancies); others draw young professionals (12-18 month tenancies). Knowing which one your building attracts changes everything about lease structure and pricing."),
            ('Downtown Markham’s emerging premium', "The Hwy 7 / Warden node has matured into a real urban submarket — Cineplex VIP, restaurants, walkability. Rent dynamics here have decoupled from greater Markham averages."),
            ('Cultural-community marketing', "Markham's diverse cultural communities create marketing opportunities most generic GTA strategies miss. The right cultural-language ad placement can dramatically expand your qualified-tenant pool."),
            ('GO Transit access pricing', "Stations along Stouffville GO and the Hwy 407 line have meaningful rent premiums over off-line buildings. We price transit access precisely, not as a binary."),
        ],
    },
    {
        'slug': 'brampton',
        'name': 'Brampton',
        'hero_keyword': 'Brampton Toronto suburb modern condominium development glass towers golden hour Peel Region',
        'hero_seed': 407,
        'vid_seed': 417,
        'tagline': "Peel's growing condo market — strong yields, family demand, underserved by professional management.",
        'lead': "Brampton's condo market is younger than Toronto's and structurally different. Strong family tenant demand, meaningful yield profile, and a professional-management gap that creates opportunity for owners who understand the local mechanics.",
        'building_count': '35',
        'vacancy': '3.6%',
        'neighborhoods': [
            ('Downtown Brampton', 'Queen St · Brampton GO', '~$1,900–2,300'),
            ('Mount Pleasant', 'Mount Pleasant GO · master-planned community', '~$2,000–2,400'),
            ('Bramalea', 'Bramalea & Steeles · Bramalea City Centre', '~$1,800–2,200'),
            ('Mississauga Rd / Heart Lake', 'Hwy 410 corridor', '~$1,900–2,200'),
            ('Springdale', 'Hwy 410 & Sandalwood', '~$1,900–2,200'),
        ],
        'buildings': [
            ('Mount Pleasant Village', 'Mount Pleasant'),
            ('Park Place', 'Downtown Brampton'),
            ('Duo Condos', 'Bramalea'),
            ('Gore Meadows', 'Northeast Brampton'),
            ('Vellore Park Place', 'Heart Lake'),
            ('Oasis Condos', 'Bramalea'),
            ('Duo South Tower', 'Bramalea'),
            ('Mosaic Condos', 'Mount Pleasant'),
            ('Goreway Towers', 'Goreway corridor'),
        ],
        'strategy_notes': [
            ('Family-driven tenant economics', "Brampton's tenant pool is heavily family-driven. Two- and three-bedroom units lease faster and at better effective rates than studio/one-bed — the opposite dynamic from downtown."),
            ('GO Transit hierarchy', "Brampton GO and Mount Pleasant GO command real premiums over off-line buildings. The premium has steepened post-2024 as commute volumes recovered."),
            ('Yield-first investor reality', "Brampton purchase prices are 30–40% below downtown for comparable square footage. Cash-on-cash returns are materially higher for owners who price discipline matters more than headline rent."),
            ('Cultural-community fit', "Brampton's South Asian community is one of Canada's largest. Marketing in Punjabi and Hindi where appropriate dramatically expands qualified-tenant pools — most managers miss this entirely."),
            ('Newer-build absorption pacing', "Brampton's pre-construction pipeline is more measured than Mississauga or Toronto. Owners benefit from less compression on rent — but also need more marketing patience on lease-up."),
        ],
    },
    {
        'slug': 'vaughan',
        'name': 'Vaughan',
        'hero_keyword': 'Vaughan Metropolitan Centre VMC skyline glass condominium towers subway station golden hour',
        'hero_seed': 408,
        'vid_seed': 418,
        'tagline': "Vaughan Metropolitan Centre. One of North America's most ambitious urban builds.",
        'lead': "VMC is the GTA's most aggressive new-urban project — subway access, employment growth, deep new-build inventory. The market is young, the dynamics are still settling, and the opportunities are real for owners with the right strategy.",
        'building_count': '50',
        'vacancy': '3.8%',
        'neighborhoods': [
            ('Vaughan Metropolitan Centre', 'VMC subway · Hwy 7 & Jane', '~$2,200–2,600'),
            ('Thornhill', 'Yonge & Centre · 7-line border', '~$2,500–3,000'),
            ('Maple', 'Major Mackenzie · Hwy 400', '~$2,100–2,500'),
            ('Woodbridge', 'Hwy 27 & Hwy 7 · Italian community', '~$2,100–2,500'),
            ('Concord', 'North of Hwy 7 · industrial-residential', '~$2,000–2,400'),
        ],
        'buildings': [
            ('Charisma Condos', 'VMC'),
            ('Mobilio Condos', 'VMC'),
            ('Festival Condos', 'VMC'),
            ('Transit City', 'VMC'),
            ('CG Tower', 'VMC'),
            ('Park Avenue Place', 'VMC'),
            ('Promenade Park Towers', 'Thornhill'),
            ('Liberty Towers', 'VMC'),
            ('Centro Square', 'VMC'),
            ('Expo City', 'VMC'),
        ],
        'strategy_notes': [
            ('VMC’s young-market dynamics', "VMC has been delivering inventory faster than tenant absorption in select cycles. Pricing has to be defensive at certain times of year and aggressive at others. We model the supply-absorption curve quarterly."),
            ('Subway-access premium', "Vaughan Metropolitan Centre subway is the only TTC subway station outside Toronto. The premium for VMC over off-line nodes (Maple, Concord) is real and durable."),
            ('Tenant pool mix', "VMC tenants split between downtown commuters (using the subway), 905-employer tenants, and York University students/faculty. Each requires a different marketing approach."),
            ('Newer-build amenity arbitrage', "VMC buildings have unusually rich amenity packages because they're competing for tenants in a fast-supply market. Owners with strong amenity buildings can command real premiums — if they market them clearly."),
            ('Hwy 7 corridor maturation', "The Hwy 7 corridor between VMC and Yonge & 7 is maturing rapidly. Rent dynamics in 2026 are different from 2024 — and the trajectory continues. Active pricing matters here more than in mature markets."),
        ],
    },
]


def render_neighborhoods(items):
    return '\n        '.join(
        f'<div class="neighborhood">\n          <div class="neighborhood-name">{name}</div>\n          <div class="neighborhood-meta">{meta}</div>\n          <div class="neighborhood-rent">Avg. 1BR rent: <strong>{rent}</strong></div>\n        </div>'
        for name, meta, rent in items
    )


def render_buildings(items):
    return '\n        '.join(
        f'<div class="building-chip"><span class="building-chip-name">{name}</span><span class="building-chip-area">{area}</span></div>'
        for name, area in items
    )


def render_strategy(items):
    return '\n        '.join(
        f'<div class="strategy-block">\n          <h4>— {i+1:02d} / {title}</h4>\n          <p>{body}</p>\n        </div>'
        for i, (title, body) in enumerate(items)
    )


def render_area(c):
    """Build full area page HTML for a city dict."""
    hero_kw_safe = c['hero_keyword'].replace(' ', '%20')
    body = f'''
    <section class="hero">
      <div class="hero-bg">
        <img src="https://image.pollinations.ai/prompt/{hero_kw_safe}%20cinematic%20editorial%20architectural%20photography%20warm%20amber%20light%20premium%20real%20estate%20marketing%20moody%20deep%20shadows?width=2400&height=1400&nologo=true&seed={c['hero_seed']}"
             alt="{c['name']} skyline">
      </div>
      <div class="hero-overlay"></div>
      <div class="hero-content">
        <span class="eyebrow reveal">{c['name']} • The GTA</span>
        <h1 class="display-lg reveal reveal-delay-1">
          {c['name']} condo management,<br>
          <em>navigated by people</em><br>
          who actually live the market.
        </h1>
        <p class="hero-sub reveal reveal-delay-2">{c['tagline']}</p>
        <div class="hero-actions reveal reveal-delay-3">
          <a href="#evaluation" class="btn btn--accent btn--lg">Get Your Free {c['name']} Evaluation <span class="btn-arrow" aria-hidden="true">→</span></a>
          <a href="#strategy" class="btn btn--outline btn--lg" style="border-color: rgba(255,255,255,0.4); color: #fff;">2026 {c['name']} Strategy</a>
        </div>
      </div>
      <div class="hero-stats reveal reveal-delay-4">
        <div class="hero-stats-inner">
          <div class="hero-stat"><span class="hero-stat-num">{c['building_count']}+</span><span class="hero-stat-label">{c['name']} Buildings Tracked</span></div>
          <div class="hero-stat"><span class="hero-stat-num">2.5%</span><span class="hero-stat-label">2026 Rent Guideline</span></div>
          <div class="hero-stat"><span class="hero-stat-num">{c['vacancy']}</span><span class="hero-stat-label">Q4 2025 Vacancy Rate</span></div>
          <div class="hero-stat"><span class="hero-stat-num">&lt; 24h</span><span class="hero-stat-label">{c['name']} Owner Response</span></div>
        </div>
      </div>
    </section>

    <section>
      <div class="container">
        <div class="section-head reveal">
          <span class="eyebrow">{c['name']} submarkets</span>
          <h2 class="display-md">Every neighbourhood<br>has its own playbook.</h2>
          <p class="lead">{c['lead']}</p>
        </div>
        <div class="neighborhood-grid reveal">
        {render_neighborhoods(c['neighborhoods'])}
        </div>
        <p style="margin-top: 1.5rem; font-size: 0.8125rem; color: var(--ash);" class="reveal">
          — Indicative ranges based on Q1 2026 GTA market data. Your unit's specific rent potential depends on building, view, finish level, and timing. Get a precise evaluation below.
        </p>
      </div>
    </section>

    <section class="bg-paper">
      <div class="container">
        <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 5rem;">
          <div class="reveal">
            <span class="eyebrow">Dedicated {c['name']} support</span>
            <h2 class="display-md" style="margin-top: 1rem;">Your specialist<br>actually <em>knows</em> {c['name']}.</h2>
          </div>
          <div class="reveal reveal-delay-1">
            <p class="lead" style="margin-bottom: 1.5rem;">No call centres. No generic ticket queue. Every CentreKey owner in {c['name']} is assigned a Client Experience Specialist who knows the building, the board, the seasonal rent dynamics, and the specific frustrations of self-managing in this market.</p>
            <p>From rent strategy tweaks to compliance questions, your specialist is always one message or call away. Specialization done properly.</p>
            <a href="../contact.html" class="btn btn--ghost" style="margin-top: 1.5rem;">Talk to a {c['name']} Specialist</a>
          </div>
        </div>
      </div>
    </section>

    <section id="strategy">
      <div class="container">
        <div class="section-head reveal">
          <span class="eyebrow">2026 {c['name']} rent strategy</span>
          <h2 class="display-md">Managing your existing condo rental<br>in {c['name']}: 2026 playbook.</h2>
          <p class="lead">The {c['name']} market changed materially in 2025. Here's how CentreKey approaches units in this submarket today.</p>
        </div>
        <div class="container-narrow reveal" style="padding: 0;">
        {render_strategy(c['strategy_notes'])}
        </div>
      </div>
    </section>

    <section class="bg-paper">
      <div class="container">
        <div class="section-head reveal">
          <span class="eyebrow">Selected buildings we manage in</span>
          <h2 class="display-md">A small sample<br>of the {c['name']} buildings we work in.</h2>
          <p class="lead">CentreKey specialists track over {c['building_count']} {c['name']} buildings — pricing trends, board patterns, amenity changes, building-specific tenant pools. A few representative examples:</p>
        </div>
        <div class="building-list reveal">
        {render_buildings(c['buildings'])}
        </div>
        <p style="margin-top: 2.5rem; font-size: 0.875rem; color: var(--ash);" class="reveal">
          — Building names shown are representative. CentreKey works in most major {c['name']} residential condo buildings.
        </p>
      </div>
    </section>

    <section>
      <div class="container">
        <div class="section-head section-head--center reveal">
          <span class="eyebrow">From {c['name']} owners</span>
          <h2 class="display-md">Real stories from real units.</h2>
        </div>
        <div class="video-block reveal">
          <img src="https://image.pollinations.ai/prompt/{c['name'].replace(' ', '%20')}%20condo%20owner%20smiling%20interview%20bright%20modern%20condo%20skyline%20view%20cinematic%20documentary%20portrait%20warm%20daylight%20premium?width=1920&height=1080&nologo=true&seed={c['vid_seed']}" alt="{c['name']} owner testimonial">
          <div class="video-block-play" aria-label="Play testimonial video"></div>
          <div class="video-block-caption">
            <div class="video-block-caption-title">"After eight years, switching was the easiest decision I made this year."</div>
            <div class="video-block-caption-meta">{c['name']} owner · 2:48</div>
          </div>
        </div>
        <p style="margin-top: 2rem; text-align: center; font-size: 0.875rem; color: var(--ash);" class="reveal">— Video coming Q2 2026.</p>
      </div>
    </section>

    <section id="evaluation" style="background: var(--ink); color: var(--white);">
      <div class="container">
        <div class="cta-panel-inner">
          <div>
            <span class="eyebrow">{c['name']}-specific evaluation</span>
            <h2 style="color: var(--white); font-size: clamp(2rem, 4vw, 3.5rem); font-weight: 300; letter-spacing: -0.025em; margin-top: 1rem;">See what your<br>{c['name']} unit could earn.</h2>
            <p style="color: rgba(255,255,255,0.75); font-size: 1.125rem; line-height: 1.55; max-width: 56ch; margin-top: 1.5rem;">Building, square footage, view, finish — we model rent against the live submarket comparables and return a precise range within one business day. Free. No obligation.</p>
          </div>
          <div class="cta-panel-actions">
            <a href="../owners.html#evaluation" class="btn btn--accent btn--lg">Request {c['name']} Evaluation <span class="btn-arrow" aria-hidden="true">→</span></a>
            <a href="../contact.html" class="btn btn--outline btn--lg" style="border-color: rgba(255,255,255,0.4); color: #fff;">Talk to a {c['name']} Specialist</a>
          </div>
        </div>
      </div>
    </section>
'''
    return body


def main():
    for c in CITIES:
        body = render_area(c)
        title = f"{c['name']} Condo Property Management"
        desc = f"Expert condo property management in {c['name']}. Local specialists, transparent reporting, dedicated support across the GTA's {c['name']} submarket."
        page_path = f"areas/{c['slug']}.html"
        html = page_shell(title, desc, page_path, body, active='areas', extra_styles=AREA_STYLES)
        write_page(page_path, html)
        print(f'  ✓ {page_path}')

if __name__ == '__main__':
    main()
