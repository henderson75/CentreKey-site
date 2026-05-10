"""Build all 19 resource articles across the 5 categories.
Each article uses the same template as ontario-rta-guide.html but with unique content."""
import sys, os, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _shared import page_shell, write_page

ARTICLE_STYLES = '''.breadcrumb { font-size: 0.8125rem; color: var(--ash); letter-spacing: 0.04em; margin-bottom: 1.5rem; }
    .breadcrumb a { color: var(--graphite); }
    .breadcrumb a:hover { color: var(--accent); }
    .breadcrumb-sep { margin: 0 0.5rem; color: var(--mist); }
    .article-hero-image { width: 100%; max-height: 520px; object-fit: cover; }
    .key-takeaways { background: var(--paper); border-left: 3px solid var(--accent); padding: 2rem 2rem; margin-block: 2.5rem; max-width: 68ch !important; }
    .key-takeaways h4 { font-family: var(--font-ui); font-size: 0.75rem; letter-spacing: 0.18em; text-transform: uppercase; color: var(--accent); margin-bottom: 1rem; }
    .key-takeaways ul { list-style: none; padding: 0; margin: 0 !important; max-width: none !important; }
    .key-takeaways li { padding: 0.625rem 0; border-top: 1px solid var(--fog); font-size: 0.9375rem !important; line-height: 1.55; }
    .key-takeaways li:first-child { border-top: none; padding-top: 0; }
    .article-cta { background: var(--ink); color: var(--white); padding: 3rem 2.5rem; margin-block: 3rem; max-width: 68ch !important; text-align: center; }
    .article-cta h3 { color: var(--white); font-size: 1.75rem; font-weight: 400; margin-bottom: 1rem; max-width: none !important; text-align: center; }
    .article-cta p { color: rgba(255,255,255,0.75) !important; margin-bottom: 1.5rem !important; font-size: 1rem !important; }
    .related-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(260px, 1fr)); gap: 1px; background: var(--fog); border: 1px solid var(--fog); margin-top: 3rem; }
    .related-card { background: var(--white); padding: 1.75rem 1.5rem; transition: background 0.25s; }
    .related-card:hover { background: var(--paper); }
    .related-card-cat { font-size: 0.6875rem; letter-spacing: 0.1em; text-transform: uppercase; color: var(--accent); margin-bottom: 0.5rem; }
    .related-card h4 { font-family: var(--font-display); font-size: 1.125rem; font-weight: 400; color: var(--ink); line-height: 1.25; }'''

# === ARTICLE DATA ===
# Concise but substantive content. Each article ~700-1000 words.

ARTICLES = [
    # ===== LEGAL & COMPLIANCE =====
    {
        'slug': 'rent-increase-guidelines-2026',
        'category_id': 'legal',
        'category': 'Legal & Compliance',
        'title': '2025\u20132026 Ontario rent increase guidelines.',
        'description': "How Ontario's rent increase guideline works in 2026, the buildings that are exempt, and the N1 form rules that determine whether your increase is valid.",
        'read_time': '8 min',
        'image_seed': 501,
        'image_kw': 'Ontario%20Toronto%20landlord%20paperwork%20rent%20increase%20calculator%20on%20wooden%20desk%20warm%20natural%20daylight%20editorial%20still%20life',
        'lead': "The 2026 Ontario rent increase guideline is 2.5%. That's the headline most condo owners know. The detail most don't know is which buildings are exempt, when the 2.5% is the wrong cap to use, and what makes an N1 notice valid versus invalid.",
        'sections': [
            ('1. What the guideline is', [
                "Ontario's rent increase guideline is the maximum percentage by which a landlord can raise rent on a non-exempt unit each calendar year. It's set annually by the Ministry of Municipal Affairs and Housing and reflects the Ontario Consumer Price Index, capped under the <em>Residential Tenancies Act</em> at 2.5%.",
                "For 2026, the guideline is 2.5%. For 2025, it was 2.5% as well. Year-over-year continuity in the cap reflects the legislative ceiling \u2014 the actual CPI input has been higher in some recent years, but the statutory cap holds the guideline at 2.5% maximum."
            ]),
            ('2. When the guideline applies', [
                "The guideline applies to most residential rental units in Ontario, including condominium units that are rented out. To raise rent under the guideline, three conditions must all be met:",
            ], ['The notice must be in writing on the proper form (Form N1)',
                'The notice must be given at least 90 days before the increase takes effect',
                'At least 12 months must have passed since the start of the tenancy or the last rent increase']),
            ('3. Buildings exempt from the guideline', [
                "Units in buildings <strong>first occupied on or after November 15, 2018</strong> are exempt from the rent increase guideline. For these units, you can raise rent by any amount \u2014 but the 90-day N1 notice rule and the 12-month timing rule still apply.",
                "This exemption matters enormously in downtown Toronto, where a meaningful share of the post-2018 condo inventory is exempt. If you're not certain about your building's first-occupancy date, check with your condo corporation or a paralegal before pricing a renewal."
            ]),
            ('4. The N1 form mechanics', [
                "Form N1 is the official notice for guideline rent increases. The form is short, but the rules around its service are unforgiving. Common mistakes that void an N1:",
            ], ['Notice given fewer than 90 days before the increase date',
                'Increase percentage exceeds the guideline (without an AGI order)',
                'Notice served by a method not permitted by the RTA',
                'Math errors on the new rent amount']),
            ('5. When the guideline isn\u2019t enough', [
                "In specific situations \u2014 large capital expenses, extraordinary utility increases, security upgrades \u2014 a landlord can apply for an Above-Guideline Increase ('AGI') through the Landlord and Tenant Board. AGI applications require detailed documentation, can take months to adjudicate, and aren't worth filing for trivial expenses.",
                "AGI strategy is one of the situations where in-house paralegal expertise materially changes outcomes. The application must be filed correctly, the supporting documentation must be airtight, and the hearing testimony must align with the paperwork."
            ]),
            ('6. Strategic considerations beyond compliance', [
                "Compliance is the floor. The strategic question is whether to take any increase at all in a given year. Holding rent flat for a strong tenant who's likely to stay another two or three years often beats a 2.5% bump that triggers vacancy and a re-leasing cycle.",
                "We model this for every CentreKey owner at renewal time \u2014 the actual cash-flow math, not just the headline rent number. Sometimes the right answer is the full 2.5%. Sometimes it's zero. The data tells us which."
            ]),
        ],
        'key_takeaways': [
            '2026 Ontario rent increase guideline: <strong>2.5%</strong>',
            'Buildings first occupied on or after <strong>November 15, 2018</strong> are exempt',
            'Notice must be on Form N1, in writing, at least <strong>90 days</strong> before the increase',
            'At least <strong>12 months</strong> must pass between increases',
            "Above-Guideline Increases (AGI) are possible for major capital expenses \u2014 but require LTB application"
        ],
        'related': [
            ('ontario-rta-guide', "Ontario RTA: A condo owner's complete guide", 'Legal & Compliance'),
            ('how-to-evict-tenant-ontario', "How to evict a tenant in Ontario", 'Legal & Compliance'),
            ('ltb-notice-forms-guide', "Ontario LTB notice forms guide", 'Legal & Compliance'),
        ]
    },
    {
        'slug': 'how-to-evict-tenant-ontario',
        'category_id': 'legal',
        'category': 'Legal & Compliance',
        'title': "How to evict a tenant in Ontario.",
        'description': "The N4, N12, and L1 process for condo landlords \u2014 including the documentation that determines whether you win or lose at the LTB.",
        'read_time': '14 min',
        'image_seed': 502,
        'image_kw': 'Ontario%20legal%20notice%20documents%20tenancy%20paperwork%20on%20wooden%20desk%20with%20pen%20warm%20daylight%20editorial%20still%20life%20premium',
        'lead': "Most landlord losses at the Landlord and Tenant Board come from procedural errors, not bad facts. This is a working guide to the eviction process for Ontario condo owners \u2014 the notices, the timelines, the documentation, and the mistakes that quietly determine outcomes.",
        'sections': [
            ('1. The legal framework', [
                "Ontario tenants can only be evicted for specific reasons set out in the <em>Residential Tenancies Act</em>. The most common: non-payment of rent (N4), persistently late rent payment (N8), substantial interference (N5), illegal acts (N6), or the landlord's own personal use of the unit (N12).",
                "Self-help evictions are illegal. Changing locks, removing belongings, or shutting off services to force a tenant out can result in significant fines and damages awarded to the tenant. Every eviction must go through the LTB."
            ]),
            ('2. Non-payment of rent (N4 \u2192 L1)', [
                "If rent is unpaid by the day after due date, you can serve an N4 notice giving the tenant 14 days to pay or vacate. Most leases set rent due on the 1st of the month. Day 1 rent unpaid means N4 service from day 2.",
                "If the tenant doesn't pay or move out by day 14, you can file an L1 application with the LTB on day 15. Filing fees apply. The LTB schedules a hearing; current wait times vary but have improved in 2025."
            ]),
            ('3. Personal use eviction (N12)', [
                "If you, an immediate family member, or a purchaser intends to occupy the unit, you can serve an N12. The notice requires <strong>60 days</strong>, must end on the last day of a rental period, and must be paired with <strong>one month's compensation</strong> to the tenant.",
                "N12 evictions face heavy LTB scrutiny since the regulatory tightening. Bad-faith findings carry significant penalties \u2014 fines, lifetime bans on rent increases, and orders to allow the tenant to return."
            ]),
            ('4. Documentation that wins at the LTB', [
                "Owners who win at the LTB share one trait: clean documentation. That means:",
            ], [
                'Correctly drafted notices, on the right form, served by a permitted method',
                'Dated communications with the tenant (text, email, written notice) preserved in chronological order',
                'Photo-documented inspections at move-in, periodic visits, and move-out',
                'A rent ledger showing every payment, late charge, and balance over time',
                'Building incident reports if condo board complaints contributed to the situation'
            ]),
            ('5. Common procedural mistakes', [
                "An incorrectly calculated arrears amount on an N4 voids the notice. A 90-day rent-increase notice served on day 89 voids the increase. Email service of a notice the tenant hasn't agreed to receive electronically is invalid. Each of these is recoverable \u2014 but each costs weeks of timeline.",
                "The cost of these mistakes is procedural delay. The LTB's wait times mean a voided notice can mean two to four additional months before the matter is heard. For an owner facing a non-paying tenant, that's real money."
            ]),
            ('6. The hearing and order', [
                "At the hearing, the LTB will consider whether the notice was valid, whether the underlying facts support eviction, and whether any factors mitigate (tenant hardship, partial payment, etc.). The LTB may issue an order for payment, an order of eviction, or both.",
                "Even when an order issues, the Sheriff handles physical eviction. From order to physical removal can be additional weeks. Plan accordingly."
            ]),
            ('7. When to involve a paralegal', [
                "For non-payment matters with clean facts, owners can self-represent at the LTB and often succeed. For N12 matters, contested arrears, or anything involving disputed facts, paralegal involvement substantially improves outcomes. CentreKey owners get direct in-house paralegal access as part of the standard service."
            ]),
        ],
        'key_takeaways': [
            'Self-help evictions are illegal \u2014 every eviction must go through the LTB',
            'N4 (non-payment) gives the tenant <strong>14 days</strong> to pay or vacate',
            'N12 (personal use) requires <strong>60 days notice</strong> + <strong>one month compensation</strong>',
            'Documentation \u2014 dated communications, photos, ledgers \u2014 wins at the LTB',
            'Procedural mistakes restart timelines and compound costs significantly',
        ],
        'related': [
            ('ontario-rta-guide', "Ontario RTA: A condo owner's complete guide", 'Legal & Compliance'),
            ('rent-increase-guidelines-2026', "2025\u20132026 rent increase guidelines", 'Legal & Compliance'),
            ('non-payment-of-rent', "Tenant not paying rent: step-by-step", 'Legal & Compliance'),
        ]
    },
    {
        'slug': 'ltb-notice-forms-guide',
        'category_id': 'legal',
        'category': 'Legal & Compliance',
        'title': "Ontario LTB notice forms guide.",
        'description': "Entry, termination, rent change \u2014 the LTB notice forms condo landlords actually use, and the most common mistakes that void them.",
        'read_time': '10 min',
        'image_seed': 503,
        'image_kw': 'Ontario%20landlord%20tenant%20board%20legal%20forms%20documents%20on%20desk%20with%20pen%20warm%20natural%20daylight%20editorial%20still%20life',
        'lead': "Ontario's Landlord and Tenant Board uses a system of numbered forms for almost every formal action a landlord can take. Knowing which form to use \u2014 and how to fill it out without voiding it \u2014 is one of the highest-leverage skills for condo investors.",
        'sections': [
            ('1. Form N1 \u2014 Notice of rent increase', [
                "Used for guideline rent increases on non-exempt units. Required: 90 days written notice, accurate math, served by a permitted method. The new rent amount must be calculated correctly to the dollar; an error voids the notice.",
            ]),
            ('2. Form N4 \u2014 Notice for non-payment', [
                "Used to demand payment of arrears, with 14 days to pay or vacate. The arrears amount must be accurate as of the date of the notice. Subsequent rent that becomes due during the 14-day period creates a new arrears situation requiring a separate process."
            ]),
            ('3. Form N5 \u2014 Substantial interference / damage', [
                "Used when the tenant or their guests cause significant damage, persistent disturbance, or interference with other occupants. Two-strike system: a first N5 with a 7-day correction window; a second N5 within six months can support eviction without a correction window."
            ]),
            ('4. Form N6 \u2014 Illegal act or misrepresentation', [
                "Used when the tenant has committed an illegal act in the unit or knowingly misrepresented their income on the application. Less commonly used than N4/N5/N12 but powerful when applicable."
            ]),
            ('5. Form N12 \u2014 Personal use', [
                "Used when the landlord, an immediate family member, or a purchaser intends to occupy the unit. Requires 60 days notice ending on the last day of a rental period, plus one month's rent in compensation paid to the tenant. Bad-faith N12s are heavily penalized."
            ]),
            ('6. Form N13 \u2014 Major repairs / demolition / conversion', [
                "Used when the unit will be demolished, converted to non-residential use, or undergo repairs that require vacancy. Requires 120 days notice and meaningful compensation. Less common in condo settings; mostly used in apartment buildings undergoing major work."
            ]),
            ('7. Service: how to deliver a notice', [
                "Permitted service methods for most LTB notices include: hand delivery, mail, leaving with an adult on the premises, sliding under the door, or email if the tenant has agreed to electronic service in writing.",
                "Verbal notice is never sufficient. Service by a method not permitted invalidates the notice. Document service with a photograph, witness, or receipt."
            ]),
            ('8. Common voiding mistakes', [
                "Incorrect math on an N4 (off by even one dollar). Calendar miscount on an N1 (notice given 89 days before instead of 90). Service before the form is fully completed. Paragraph references that don't match the form's section numbers. Each is recoverable \u2014 but each costs weeks."
            ]),
        ],
        'key_takeaways': [
            'N1 (rent increase): 90 days, must use exact form, math accurate to the dollar',
            'N4 (non-payment): 14 days, arrears amount must be accurate at notice date',
            'N5 (interference): 7-day correction window first, then second-strike termination',
            'N12 (personal use): 60 days + one month compensation, bad-faith penalties severe',
            'Service by an impermissible method voids any notice'
        ],
        'related': [
            ('how-to-evict-tenant-ontario', "How to evict a tenant in Ontario", 'Legal & Compliance'),
            ('ontario-rta-guide', "Ontario RTA: A condo owner's complete guide", 'Legal & Compliance'),
            ('rent-increase-guidelines-2026', "2025\u20132026 rent increase guidelines", 'Legal & Compliance'),
        ]
    },
    {
        'slug': 'non-payment-of-rent',
        'category_id': 'legal',
        'category': 'Legal & Compliance',
        'title': "Tenant not paying rent: step-by-step.",
        'description': "What you can do today, what you must wait to do, and the photo-and-paper trail that determines whether you win at the LTB.",
        'read_time': '9 min',
        'image_seed': 504,
        'image_kw': 'Ontario%20property%20landlord%20bank%20statement%20bills%20on%20wooden%20desk%20with%20coffee%20warm%20daylight%20editorial%20still%20life%20muted%20palette',
        'lead': "A tenant missing rent triggers a clock that runs in your favour \u2014 if you handle it correctly. Mishandled, the same situation can cost you four additional months of arrears and a much worse outcome at the LTB. Here's the step-by-step.",
        'sections': [
            ('Day 1 \u2014 rent is due, rent is not paid', [
                "Most leases set rent due on the 1st. If rent isn't received by end-of-day on the due date, the tenant is technically in breach. Don't act yet \u2014 banking delays, weekends, and holidays sometimes account for a one-day gap.",
                "Send a polite 'just checking in' message on day 1 or 2. Many missed rents are honest oversights and resolve immediately."
            ]),
            ('Day 2\u20133 \u2014 issue the N4', [
                "If the rent still hasn't arrived, serve an N4 notice. This gives the tenant <strong>14 days</strong> to either pay the full arrears or vacate the unit. The N4 must specify the exact amount owed and the period it covers.",
                "Calculate carefully. An incorrectly calculated N4 \u2014 even by a single dollar \u2014 is invalid, and you'll have to start over with a new notice."
            ]),
            ('During the 14-day window', [
                "Maintain communication. Document every conversation in writing. If the tenant offers a partial payment, accept it (the law usually requires you to) but understand it doesn't void the N4 \u2014 you can still proceed if the full balance isn't paid by day 14."
            ]),
            ('Day 15 \u2014 file the L1', [
                "If the tenant hasn't paid in full by day 14, file an L1 application with the LTB. Filing fees apply (~$201 as of 2026). The LTB will schedule a hearing.",
                "Wait times for LTB hearings have improved meaningfully in 2025\u20132026 but still vary. Plan on six to twelve weeks from filing to hearing."
            ]),
            ('Hearing day', [
                "At the hearing, the adjudicator will consider whether the notice was valid, whether the arrears are correct, and whether any factors mitigate. Bring: the lease, the N4, payment ledger, photo documentation if relevant, and any communication with the tenant.",
                "If the tenant has paid the full arrears before the hearing, the LTB may still issue an order based on persistent late payment. The 'pay-and-stay' window closes after multiple incidents."
            ]),
            ('After the order', [
                "If the LTB orders eviction, the tenant has up to 11 days to pay the arrears in full (the 'void by payment' rule). After that, you can request the Sheriff to enforce the eviction order.",
                "Sheriff enforcement adds weeks more. From day 1 of missed rent to physical eviction in a contested matter is typically 10\u201316 weeks."
            ]),
            ('Documentation throughout', [
                "Every text, email, voicemail, and written communication with the tenant should be preserved chronologically. Every payment (or partial payment) should hit a ledger. Every visit to the unit during this period should be photo-documented if there's any concern about condition or occupancy.",
                "The owners who win these matters at the LTB are the ones whose paperwork tells a clean, dated story. The owners who lose are usually the ones whose communication records have gaps."
            ]),
        ],
        'key_takeaways': [
            'Day 2\u20133 after missed rent: serve the N4 (14-day notice)',
            'Day 15: if unpaid, file the L1 application with the LTB',
            'Calculate arrears precisely \u2014 a one-dollar error voids the N4',
            'Document every communication, every payment, every visit',
            'Total timeline from day 1 to physical eviction: ~10\u201316 weeks',
        ],
        'related': [
            ('how-to-evict-tenant-ontario', "How to evict a tenant in Ontario", 'Legal & Compliance'),
            ('ltb-notice-forms-guide', "Ontario LTB notice forms guide", 'Legal & Compliance'),
            ('tenant-screening-best-practices', "Tenant screening best practices", 'Tenant Management'),
        ]
    },

    # ===== FINANCIAL & TAX =====
    {
        'slug': 'rental-income-tax-guide',
        'category_id': 'financial',
        'category': 'Financial & Tax',
        'title': "Rental income tax & deductions: 2026 CRA guide.",
        'description': "Every deductible expense Ontario condo owners commonly miss \u2014 with a one-page worksheet you can take to your accountant.",
        'read_time': '11 min',
        'image_seed': 511,
        'image_kw': 'Toronto%20Canadian%20accountant%20receipts%20tax%20documents%20calculator%20on%20wooden%20desk%20warm%20daylight%20editorial%20still%20life%20muted%20palette',
        'lead': "Ontario condo owners systematically under-claim rental expenses on their tax returns. Some of the misses are large \u2014 condo fees, professional management fees, mortgage interest. Some are small but compound \u2014 advertising, screening fees, banking charges. This is the working list.",
        'sections': [
            ('1. Rental income reporting basics', [
                "Rental income from your condo is reported on Form T776 (Statement of Real Estate Rentals) and flows through to your personal return. You report gross rent received in the year, then subtract eligible expenses to arrive at net rental income (or loss).",
                "Ontario condo rentals are typically considered <em>rental income</em> rather than <em>business income</em> \u2014 the distinction matters for tax treatment but rarely for individual condo investors."
            ]),
            ('2. The deductions most owners miss', [
            ], [
                '<strong>Condo fees</strong> \u2014 fully deductible (maintenance + reserve fund portion)',
                '<strong>Mortgage interest</strong> \u2014 the interest portion only (not principal)',
                '<strong>Property taxes</strong> \u2014 the full amount paid in the year',
                '<strong>Insurance</strong> \u2014 your landlord/condo unit policy premiums',
                '<strong>Utilities you pay</strong> \u2014 if any are owner-paid by lease design',
                '<strong>Professional management fees</strong> \u2014 fully deductible',
                '<strong>Repairs and maintenance</strong> \u2014 immediate deduction if not capital in nature',
                '<strong>Advertising and tenant screening</strong> \u2014 small but real',
                '<strong>Legal and accounting fees</strong> \u2014 including paralegal fees for tenant matters',
                '<strong>Travel</strong> \u2014 to the unit for inspections, showings, or repairs',
                '<strong>Capital cost allowance (CCA)</strong> \u2014 optional, with implications discussed below',
            ]),
            ('3. Capital cost allowance: the optional deduction', [
                "CCA lets you deduct depreciation on the building (not the land) at 4% per year on a declining-balance basis. It's optional and worth thinking carefully about \u2014 claiming CCA can reduce current-year tax but recapture rules mean some of it is added back when you sell.",
                "For owners planning to hold long-term, CCA may make sense. For owners likely to sell within 5\u20137 years, the recapture often eliminates the benefit. Talk to your accountant before claiming."
            ]),
            ('4. Repairs vs. improvements', [
                "Routine repairs (replacing a broken faucet, patching drywall, fixing an appliance) are immediately deductible in the year incurred. Capital improvements (renovating the kitchen, installing new flooring throughout, replacing the HVAC) are capitalized and depreciated over time.",
                "The CRA's distinction is roughly: does the work restore the property to its previous condition (repair) or improve it beyond that condition (capital)? Document accordingly."
            ]),
            ('5. Vacant period implications', [
                "Periods of vacancy are not automatically a problem for tax purposes \u2014 expenses during reasonable vacancy between tenants remain deductible. But extended vacancies, especially if the unit is not actively listed, can trigger CRA scrutiny over whether the property is actually held for rent or for personal use.",
                "Document active marketing during vacancy: MLS listings, online ads, showings. The paper trail justifies the deduction."
            ]),
            ('6. Year-end documentation', [
                "Owners who claim cleanly at year-end have organized records: a rent ledger, condo fee statements, mortgage interest statements (T5008-equivalent), property tax bills, insurance invoices, and an itemized list of repairs and capital expenditures.",
                "CentreKey owners receive a year-end statement bundle that compiles most of this automatically. The remaining items \u2014 mortgage interest, property tax \u2014 you provide. The whole package goes straight to your accountant."
            ]),
        ],
        'key_takeaways': [
            'Report rental income on Form T776, flowing to your personal return',
            'Condo fees, mortgage interest, professional management are commonly under-claimed',
            'CCA is optional \u2014 think carefully before claiming if you might sell within 5\u20137 years',
            'Repairs deduct immediately; capital improvements depreciate over time',
            'Document active marketing during vacancies to preserve deductibility',
        ],
        'related': [
            ('condo-fees-reserve-funds', "Condo fees, reserve funds & cash flow", 'Financial & Tax'),
            ('above-guideline-increases', "Above-guideline increases (AGI) in Ontario", 'Financial & Tax'),
            ('vacant-home-tax-toronto', "Toronto Vacant Home Tax: what condo owners need to know", 'Financial & Tax'),
        ]
    },
    {
        'slug': 'condo-fees-reserve-funds',
        'category_id': 'financial',
        'category': 'Financial & Tax',
        'title': "Condo fees, reserve funds & cash flow.",
        'description': "How rising condo fees and reserve fund special assessments affect your real profit \u2014 and what to watch for.",
        'read_time': '7 min',
        'image_seed': 512,
        'image_kw': 'Toronto%20Canadian%20condo%20building%20financial%20budget%20spreadsheet%20on%20laptop%20editorial%20product%20photography%20warm%20natural%20light%20premium',
        'lead': "Condo fees are the silent variable in your rental cash flow. Most owners look at the headline fee at purchase and assume it stays roughly stable. It doesn't \u2014 and the buildings where it doesn't stay stable can quietly destroy a unit's net yield.",
        'sections': [
            ('What condo fees pay for', [
                "Your monthly condo fee covers two things: (1) the operating budget (utilities, building maintenance, security, amenities, management, insurance) and (2) reserve fund contributions (long-term capital reserves for major repairs and replacements).",
                "The split between operating and reserve varies by building \u2014 typically 70/30 or 80/20. Buildings with weaker reserve fund positions tend to have higher special-assessment risk."
            ]),
            ('The reserve fund and special assessments', [
                "Ontario condo corporations are required to maintain a reserve fund and conduct a Reserve Fund Study every three years. The study projects future major repairs and recommends contribution levels.",
                "When the reserve fund is underfunded relative to upcoming work, the corporation has three choices: increase regular fees, levy a special assessment, or borrow. Special assessments \u2014 lump-sum payments by every owner \u2014 are the most painful for landlords because they hit cash flow immediately."
            ]),
            ('Buildings to watch carefully', [
                "Buildings registered between 2014 and 2018 are now hitting their first major mechanical and finish replacement cycles. Many were registered with insufficient reserve contributions \u2014 a known historical issue \u2014 and are now catching up.",
                "Older buildings (pre-2010) have generally caught up on reserves but face larger ongoing capital projects. The reserve fund study tells the truth; the marketing brochure doesn't."
            ]),
            ('Cash flow modeling that accounts for fee growth', [
                "Realistic cash flow models project condo fees growing at 4\u20136% annually for stable buildings, faster for buildings with reserve fund issues. Modeling fees as flat is a recipe for surprise.",
                "We model fee growth conservatively for every CentreKey owner. Special assessment risk gets flagged when a unit is in a building with a known reserve issue."
            ]),
            ('What to ask before buying', [
                "If you're considering acquiring another unit, the questions worth asking before closing:",
            ], [
                'What is the most recent Reserve Fund Study\u2019s recommended funding level vs. current funding?',
                'Have any special assessments been levied in the past 5 years?',
                'Are any major capital projects (roof, mechanical, fa\u00e7ade) planned in the next 3 years?',
                'How much have monthly fees increased in each of the past 3 years?',
                'What percentage of units in the building are owner-occupied vs. rented?'
            ]),
        ],
        'key_takeaways': [
            'Condo fees split into operating budget and reserve fund contributions',
            'Underfunded reserves can trigger special assessments \u2014 the silent landlord killer',
            'Buildings registered 2014\u20132018 are now catching up on historical under-funding',
            'Model fee growth at 4\u20136% annually \u2014 not flat',
            'The Reserve Fund Study tells the truth; ask for it before buying',
        ],
        'related': [
            ('rental-income-tax-guide', "Rental income tax & deductions: 2026 CRA guide", 'Financial & Tax'),
            ('above-guideline-increases', "Above-guideline increases (AGI) in Ontario", 'Financial & Tax'),
            ('why-deductibles-matter', "Why deductibles matter: a hidden cost", 'Risk Management'),
        ]
    },
    {
        'slug': 'above-guideline-increases',
        'category_id': 'financial',
        'category': 'Financial & Tax',
        'title': "Above-guideline increases (AGI) in Ontario.",
        'description': "When you can apply for more than 2.5%, what gets approved, and the documentation that makes the difference.",
        'read_time': '9 min',
        'image_seed': 513,
        'image_kw': 'Toronto%20property%20renovation%20major%20repair%20documents%20receipts%20on%20wooden%20desk%20editorial%20still%20life%20warm%20daylight%20premium',
        'lead': "Ontario's 2.5% guideline rent increase isn't always the ceiling. In specific situations, landlords can apply to the Landlord and Tenant Board for an Above-Guideline Increase (AGI) of more than 2.5%. The categories are narrow, the documentation is heavy, and the timing matters.",
        'sections': [
            ('What qualifies for AGI', [
                "An AGI application can succeed when the landlord has incurred:",
            ], [
                'Extraordinary increases in operating costs for utilities (gas, electricity)',
                'Capital expenditures for major repairs, renovations, or replacements that benefit the rental unit',
                'Security services, where the cost has risen substantially',
                'Specific other categories listed in the RTA'
            ]),
            ('Capital expenditures: the most common path', [
                "Most successful AGI applications involve capital expenditures. The work must be more than ordinary repairs \u2014 think roof replacement, full mechanical overhaul, fa\u00e7ade restoration, building-wide window replacement.",
                "Importantly, the AGI must reflect the rental unit's <em>share</em> of the capital expense, not the whole bill. The LTB allocates costs by unit and amortizes them over the useful life of the improvement."
            ]),
            ('What the LTB requires for documentation', [
                "AGI applications stand or fall on documentation. Required for a credible application:",
            ], [
                'Detailed invoices for the work performed',
                'Proof of payment',
                'Engineer or contractor reports describing the work and its necessity',
                'Reserve fund study identifying the work as needed',
                'Photographic before/after evidence',
                'Cost allocation methodology showing how the unit\u2019s share was calculated'
            ]),
            ('Process and timing', [
                "AGI applications are filed with the LTB on Form A1. Filing fees apply. The LTB schedules a hearing; tenant objections are common. Approved AGIs typically take 4\u20139 months from filing to order.",
                "Once approved, the AGI percentage can be applied <em>in addition to</em> the guideline increase, subject to caps (typically the AGI is amortized over 12 months in 3% chunks)."
            ]),
            ('Tenant objections and what defeats them', [
                "The most common tenant objections: the work was ordinary maintenance not capital, the unit didn't actually benefit, the cost was unreasonable, the documentation is incomplete. Strong applications anticipate each and address them with documentation.",
                "Tenants can also raise unrelated arguments \u2014 maintenance complaints, harassment claims \u2014 that the LTB may consider in awarding the AGI. Landlords with clean tenant relationships fare better."
            ]),
            ('When AGI is worth filing', [
                "AGI is generally not worth filing for capital projects under ~$100,000 of building-wide cost. The legal and administrative effort outweighs the recovery for individual landlords. For larger projects, especially in buildings managed by an active condo board pursuing them, the math often works.",
                "CentreKey owners considering AGI get an honest read on whether the application is worth filing, including expected recovery, timeline, and tenant-relationship cost."
            ]),
        ],
        'key_takeaways': [
            'AGI requires LTB application on Form A1, not unilateral landlord action',
            'Capital expenditures are the most common qualifying category',
            'Documentation \u2014 invoices, engineer reports, reserve fund studies \u2014 wins applications',
            'AGI applications take 4\u20139 months and require careful preparation',
            'Often not worth filing for projects under ~$100,000 of building-wide cost',
        ],
        'related': [
            ('rent-increase-guidelines-2026', "2025\u20132026 rent increase guidelines", 'Legal & Compliance'),
            ('condo-fees-reserve-funds', "Condo fees, reserve funds & cash flow", 'Financial & Tax'),
            ('rental-income-tax-guide', "Rental income tax & deductions", 'Financial & Tax'),
        ]
    },
    {
        'slug': 'vacant-home-tax-toronto',
        'category_id': 'financial',
        'category': 'Financial & Tax',
        'title': "Toronto Vacant Home Tax: what condo owners need to know.",
        'description': "Toronto's annual vacant home tax \u2014 declaration deadlines, exemptions, and how to stay on the right side as a condo investor.",
        'read_time': '6 min',
        'image_seed': 514,
        'image_kw': 'Toronto%20property%20paperwork%20mail%20notice%20on%20wooden%20desk%20with%20laptop%20warm%20daylight%20editorial%20still%20life%20muted%20palette',
        'lead': "Toronto's Vacant Home Tax (VHT) catches more condo investors off guard than almost any other municipal levy. The tax applies even if your unit is technically rented \u2014 but unoccupied for too much of the year. The declaration is annual, the deadlines are firm, and the consequences for missing them are real.",
        'sections': [
            ('What the VHT is', [
                "Toronto's Vacant Home Tax applies to residential properties that are vacant for more than six months in the year. The tax rate has been climbing \u2014 originally 1% of CVA (current value assessment), it has been increased in recent budget cycles. Check the current rate annually.",
                "The tax is in addition to your normal property tax bill. For a typical downtown Toronto condo, the VHT can amount to several thousand dollars per year."
            ]),
            ('Who has to declare', [
                "Every owner of a residential property in Toronto must file an annual declaration of occupancy status, regardless of whether the unit is occupied or vacant. Failure to declare automatically deems the unit vacant for tax purposes \u2014 you'll be billed even if the unit was fully occupied."
            ]),
            ('What counts as occupied', [
                "A unit is considered occupied if used as the principal residence of an owner, an authorized occupant, or a tenant for at least six months of the year. Occasional use \u2014 weekends, occasional visits \u2014 doesn't qualify.",
                "For investor-owned condo rentals, this normally means having a tenant in place for at least six months of the year. Pre-construction units between closing and first lease, units between tenants for extended periods, and units used as second homes can fall into the vacant category."
            ]),
            ('Exemptions', [
                "Specific situations are exempt: deceased owner, owner in long-term care, court order preventing occupancy, major renovations, and a few others. Each exemption requires supporting documentation in the declaration."
            ]),
            ('Deadlines and consequences', [
                "The annual declaration deadline is typically end of February for the prior year. Missing the deadline triggers a deemed-vacant assessment, plus a fine. Disputing the assessment after the fact requires a complaint of decision process \u2014 winnable but time-consuming.",
                "CentreKey clients receive an annual reminder to file the VHT declaration on time. The unit's occupancy status is straightforward when there's been a continuous tenancy."
            ]),
            ('Other municipalities', [
                "Toronto isn't alone. Mississauga and other GTA municipalities have begun considering or implementing similar levies. Check the rules for your specific municipality annually \u2014 they're moving."
            ]),
        ],
        'key_takeaways': [
            'Toronto requires an annual occupancy declaration from every residential property owner',
            'Failure to declare = automatically deemed vacant = tax owed',
            'Occupied means at least six months of principal residence or tenancy',
            'Annual declaration deadline is typically end of February',
            'Other GTA municipalities have begun implementing similar taxes \u2014 check yours',
        ],
        'related': [
            ('rental-income-tax-guide', "Rental income tax & deductions", 'Financial & Tax'),
            ('condo-fees-reserve-funds', "Condo fees, reserve funds & cash flow", 'Financial & Tax'),
            ('interim-occupancy', "Leasing during interim occupancy", 'Tenant Management'),
        ]
    },

    # ===== TENANT MANAGEMENT & LEASING =====
    {
        'slug': 'tenant-screening-best-practices',
        'category_id': 'tenant',
        'category': 'Tenant Management',
        'title': "Tenant screening in Ontario: best practices.",
        'description': "Multi-bureau credit, employment verification, prior-landlord references \u2014 and the Human Rights Code rules you have to navigate.",
        'read_time': '9 min',
        'image_seed': 521,
        'image_kw': 'Toronto%20Canadian%20business%20professional%20reviewing%20application%20documents%20at%20laptop%20warm%20natural%20light%20editorial%20business%20photography',
        'lead': "The tenant in your unit determines almost everything that happens next. Bad tenants compound \u2014 missed rent, property damage, condo board complaints, LTB filings can erase years of returns. Good screening doesn't guarantee a good outcome, but it tilts the odds dramatically.",
        'sections': [
            ('What you can ask for', [
                "Ontario landlords can lawfully request: a completed rental application, government-issued identification, employment information, income verification, prior-landlord references, and consent to a credit check. SingleKey-grade screening tools also offer reference scoring and ID verification.",
                "What you can also do: ask follow-up questions during showings, observe how applicants treat your time and the unit, and follow your gut when something doesn't add up."
            ]),
            ('What you cannot consider', [
                "Ontario's Human Rights Code prohibits discrimination based on race, ancestry, place of origin, colour, ethnic origin, citizenship, creed, sex, sexual orientation, gender identity, gender expression, age, marital status, family status, disability, or receipt of public assistance.",
                "You also cannot impose a higher rent or different terms based on these factors. The fair-housing rules are robust and the Human Rights Tribunal of Ontario takes complaints seriously."
            ]),
            ('Income and rent ratios', [
                "A common rule of thumb: total household income should be at least 3x the monthly rent. This is a guideline, not a rule \u2014 some applicants with strong reference histories and substantial savings can comfortably afford rents at higher ratios.",
                "Document your decision-making criteria consistently. Applying a 3x rule to one applicant but waiving it for another is the kind of inconsistency that can attract Human Rights Tribunal scrutiny."
            ]),
            ('Credit check interpretation', [
                "A credit score is one data point. A 720+ score with a thin file is worse than a 660 score with a long, clean payment history. Look for: payment history, total debt load, recent credit-seeking behaviour, and any collections or bankruptcies.",
                "Don't reject based on score alone. Combine credit data with income verification and references to form a holistic picture."
            ]),
            ('Reference checks that work', [
                "Prior-landlord references are the most valuable single data source. Useful questions:",
            ], [
                "Was rent paid on time and in full each month?",
                "Were there any complaints from neighbours or the building?",
                "Were there any property damage issues at move-out?",
                "Would you rent to this tenant again?",
                "Was the proper notice given when they left?"
            ]),
            ('Standardized rejection letters', [
                "When you reject an application, send a brief written rejection that doesn't speculate about the applicant's protected characteristics. Standard language: 'Thank you for your application. After review, we are not able to proceed with your tenancy at this time.' Document your decision criteria internally.",
                "If asked for reasons, you can specify objective criteria (income below 3x, recent collections on credit report, negative reference) without elaborating beyond what's true and verifiable."
            ]),
            ('How CentreKey screens', [
                "Every CentreKey applicant goes through: multi-bureau credit and identity verification, employment and income verification, prior-landlord references with reference scoring, and a structured interview during showing. Decision criteria are consistent across applicants and documented for every rejection."
            ]),
        ],
        'key_takeaways': [
            'You can request: ID, employment, income, references, credit check (with consent)',
            'You cannot consider: protected grounds under the Human Rights Code',
            "3x rent income is a useful guideline \u2014 apply it consistently",
            'Prior-landlord references are the highest-signal data source',
            'Standardize rejection language to avoid Human Rights Tribunal exposure',
        ],
        'related': [
            ('standard-lease-ontario', "Ontario standard lease: fixed-term vs month-to-month", 'Tenant Management'),
            ('maintenance-responsibilities', "Maintenance & repairs: owner vs tenant", 'Tenant Management'),
            ('non-payment-of-rent', "Tenant not paying rent: step-by-step", 'Legal & Compliance'),
        ]
    },
    {
        'slug': 'standard-lease-ontario',
        'category_id': 'tenant',
        'category': 'Tenant Management',
        'title': "Ontario standard lease: fixed-term vs month-to-month.",
        'description': "The Ontario Standard Lease, what's negotiable and what isn't, renewal mechanics, and end-of-lease defaults.",
        'read_time': '8 min',
        'image_seed': 522,
        'image_kw': 'Ontario%20lease%20agreement%20document%20with%20pen%20on%20wooden%20desk%20warm%20natural%20daylight%20editorial%20still%20life%20premium%20professional',
        'lead': "Since April 30, 2018, almost every Ontario residential lease must use the government-issued Ontario Standard Lease. The form is short, but the choices you make on it \u2014 fixed-term vs. month-to-month, addendum content, deposit handling \u2014 shape your rights and obligations for years.",
        'sections': [
            ('The Standard Lease form', [
                "The Ontario Standard Lease (Form 2229) covers the essentials: parties, premises, term, rent, included services and utilities, last month's rent deposit, and signatures. It's a fillable PDF available free from the Ministry of Municipal Affairs and Housing.",
                "If the tenant requests the Standard Lease and the landlord fails to provide it within 21 days, the tenant may withhold one month's rent. Use the Standard Lease."
            ]),
            ('Fixed-term vs. month-to-month', [
                "A fixed-term lease (typically one year) commits both parties to the term. After expiry, if no new lease is signed, the tenancy automatically continues on a month-to-month basis under the same terms. The tenant doesn't have to sign anything to stay; they just keep paying.",
                "Month-to-month tenancies have no fixed end date. Either party can terminate with proper notice (60 days from the tenant; specific cause-based notices from the landlord)."
            ]),
            ('Addendum: what you can add', [
                "The Standard Lease addendum allows additional terms that don't conflict with the RTA. Common, enforceable additions:",
            ], [
                'Pet rules and any pet deposit (note: Ontario doesn\u2019t allow refundable pet deposits in most cases)',
                'Smoking restrictions',
                'Tenant insurance requirement',
                'Building rules and condo by-laws by reference',
                'Parking and locker assignments',
                'Internet/cable handling specifics',
                'Move-in / move-out condition documentation requirements',
                'Quiet enjoyment clauses (within RTA limits)'
            ]),
            ('What you cannot add', [
                "Clauses that conflict with the RTA are unenforceable, even if signed. Examples:",
            ], [
                "Bans on children, marriage, or gender expression",
                "Excessive penalty fees",
                "Right to enter without notice (24 hours minimum, 8am\u20138pm)",
                "Late payment penalties beyond the prescribed limits",
                "Forced electronic service of legal notices without explicit written consent"
            ]),
            ('Deposits: last month\u2019s rent only', [
                "Ontario law allows landlords to collect a last month's rent deposit (LMR), and only that. Damage deposits, security deposits, key deposits beyond actual cost \u2014 all are unlawful. The LMR must be held for the tenant and returned with interest at lease end.",
                "Interest on the LMR accrues at the annual rent increase guideline rate (2.5% for 2026). Owners often forget to credit this interest \u2014 a small but compounding compliance risk."
            ]),
            ('Renewals', [
                "Renewals don't require a new Standard Lease. The tenant can stay on month-to-month indefinitely after the fixed term expires, on the same terms. If you want to formalize a new fixed term, prepare a fresh Standard Lease; the tenant must agree to sign \u2014 they can't be compelled.",
                "Most CentreKey owners default to year-one fixed-term then month-to-month, with rent guideline increases applied annually via N1. It's clean, low-friction, and aligns with how most tenants want to operate."
            ]),
        ],
        'key_takeaways': [
            'Use the Ontario Standard Lease (Form 2229) \u2014 it\u2019s required for almost every residential lease',
            'Fixed-term automatically continues on month-to-month after expiry',
            'Addendum can include enforceable additional terms; conflicts with RTA are unenforceable',
            'Only the last month\u2019s rent deposit is allowed \u2014 other deposits are unlawful',
            'LMR earns interest at the rent guideline rate; remember to credit it'
        ],
        'related': [
            ('tenant-screening-best-practices', "Tenant screening best practices", 'Tenant Management'),
            ('maintenance-responsibilities', "Maintenance & repairs: owner vs tenant", 'Tenant Management'),
            ('ontario-rta-guide', "Ontario RTA: A condo owner's complete guide", 'Legal & Compliance'),
        ]
    },
    {
        'slug': 'maintenance-responsibilities',
        'category_id': 'tenant',
        'category': 'Tenant Management',
        'title': "Maintenance & repairs: owner vs tenant.",
        'description': "The lines that get confused most often \u2014 and the photo documentation that protects both sides at the LTB.",
        'read_time': '7 min',
        'image_seed': 523,
        'image_kw': 'Maintenance%20technician%20repairing%20kitchen%20appliance%20in%20bright%20modern%20Toronto%20condo%20editorial%20documentary%20photography%20warm%20daylight',
        'lead': "Most maintenance disputes between landlords and tenants come from genuine confusion about who's responsible for what. Ontario's RTA has clear rules \u2014 but the rules don't cover every scenario, and the gaps fall to the lease and to common sense.",
        'sections': [
            ('What the landlord must maintain', [
                "Section 20 of the RTA requires landlords to maintain rental units in a good state of repair, fit for habitation, and compliant with health, safety, housing, and maintenance standards. This applies regardless of what the lease says or whether the tenant agrees.",
                "Specifically: structural integrity, plumbing, heating, electrical, appliances provided with the unit, locks and keys, smoke and CO detectors, and any common-element issues that affect habitability."
            ]),
            ('What the tenant must maintain', [
                "Tenants are responsible for ordinary cleanliness of the unit, repair of damage caused by the tenant or their guests, and replacement of consumables (light bulbs, batteries in detectors, air filters where lease-specified).",
                "Damage caused by negligence or wilful act \u2014 a hole punched in drywall, a broken window from misuse, water damage from a left-running tap \u2014 is the tenant's responsibility, regardless of the lease."
            ]),
            ('The grey areas', [
                "Several scenarios fall in between:",
            ], [
                "<strong>Clogged drains</strong>: tenant\u2019s responsibility if caused by tenant use; landlord\u2019s if caused by building plumbing issues. Investigate before billing.",
                "<strong>Pest control</strong>: typically landlord\u2019s responsibility unless caused by tenant cleanliness issues.",
                "<strong>Appliance breakdowns</strong>: landlord\u2019s if appliance was provided with the unit; tenant\u2019s if their own appliance.",
                "<strong>Snow and ice on balcony</strong>: usually condo corp\u2019s, but may flow to tenant via lease for unit-specific spaces.",
                "<strong>Damage during break-and-enter</strong>: tenant\u2019s loss for personal property; landlord\u2019s for structural repair."
            ]),
            ('Photo documentation: the universal protection', [
                "Move-in inspections, periodic inspections (every 6\u201312 months), and move-out inspections should be photo-documented in detail. The photos serve as the baseline for any future damage assessment.",
                "Without photo documentation, damage disputes at the LTB are she-said/he-said, and the LTB tends to side with the tenant in the absence of clear evidence."
            ]),
            ('Repair authorization workflow', [
                "When something needs fixing, the workflow that minimizes friction:",
            ], [
                "Tenant submits request via portal or designated channel",
                "Landlord (or property manager) acknowledges within 24 hours",
                "Landlord assesses urgency (emergency / urgent / routine)",
                "If under pre-approved threshold, work proceeds and the tenant is notified",
                "If over threshold, owner is consulted with quote and recommendation",
                "Work performed; before/after photos documented; invoice closed in records"
            ]),
            ('Emergency repairs', [
                "Emergencies \u2014 active leaks, no heat in winter, electrical safety \u2014 require immediate response regardless of pre-approval thresholds. CentreKey owners have a 24/7 emergency line that handles tenant calls; owners are notified of resolution rather than disturbed during the issue.",
                "What constitutes an emergency is sometimes disputed. Photo-document, fix first, debate later. The cost of a wrongly-classified emergency is minor; the cost of a delayed real emergency can be significant."
            ]),
        ],
        'key_takeaways': [
            'Landlord must maintain habitability \u2014 RTA section 20',
            'Tenant must maintain cleanliness and repair tenant-caused damage',
            'Grey areas (clogs, pests) often turn on cause investigation',
            'Photo-document every inspection \u2014 the universal LTB protection',
            'Emergency repairs proceed first; classification disputes resolved after'
        ],
        'related': [
            ('tenant-screening-best-practices', "Tenant screening best practices", 'Tenant Management'),
            ('standard-lease-ontario', "Ontario standard lease", 'Tenant Management'),
            ('landlord-insurance', "Landlord insurance for Ontario condos", 'Risk Management'),
        ]
    },
    {
        'slug': 'interim-occupancy',
        'category_id': 'tenant',
        'category': 'Tenant Management',
        'title': "Leasing during interim occupancy.",
        'description': "The pre-registration period that confuses most new condo owners \u2014 what's allowed, what isn't, and how to plan around it.",
        'read_time': '8 min',
        'image_seed': 524,
        'image_kw': 'New%20condo%20construction%20Toronto%20with%20building%20cranes%20and%20glass%20towers%20golden%20hour%20editorial%20architectural%20photography%20warm%20amber',
        'lead': "Interim occupancy is one of the most confusing parts of buying a pre-construction condo. Your unit is occupiable, but the building isn't yet registered. You owe occupancy fees but don't yet own the unit. Whether you can rent it depends on the rules of <em>your specific developer</em> \u2014 not the law alone.",
        'sections': [
            ('What interim occupancy is', [
                "Pre-construction condos have two key dates: <strong>occupancy</strong> (when the building is finished enough that owners can move in) and <strong>registration</strong> (when the condo corporation is formally created and titles are transferred).",
                "Between these dates \u2014 the interim occupancy period \u2014 you can occupy your unit but you don't yet hold legal title. You pay 'occupancy fees' to the developer instead of mortgage payments. The period typically runs 4\u201318 months."
            ]),
            ('Can you rent during interim occupancy?', [
                "The legal answer: yes, generally, unless your purchase agreement prohibits it. The practical answer: it depends on what your purchase agreement says, and many Toronto-area developers prohibit or restrict it.",
                "Read your Agreement of Purchase and Sale carefully, specifically for clauses on occupancy assignment, leasing during interim occupancy, and prior consent requirements. Some agreements require written developer consent; some prohibit leasing entirely until registration."
            ]),
            ('Occupancy fees vs. rent', [
                "Occupancy fees are calculated as: estimated property tax + estimated condo fees + interest on the unpaid balance of the purchase price. They typically approximate market rent or fall slightly below.",
                "If you lease during interim occupancy, your tenant pays you market rent; you continue paying occupancy fees. The spread (or shortfall) is your interim cash flow."
            ]),
            ('Tax treatment of interim occupancy', [
                "The tax treatment of occupancy fees, mortgage interest during the period, and rental income is nuanced. Some elements are deductible; some are capitalized. Talk to your accountant before lease-up \u2014 the right treatment is fact-specific."
            ]),
            ('Practical leasing considerations', [
                "Beyond legal permission, several practical issues:",
            ], [
                "<strong>Building amenities</strong> may not yet be open during interim occupancy, affecting marketing position",
                "<strong>Unit finishes</strong> may need warranty corrections during the lease, requiring entry coordination with tenant",
                "<strong>Move-in elevators</strong> and shared loading bays are often restricted in early occupancy phases",
                "<strong>Parking and locker</strong> assignments may not yet be confirmed",
                "<strong>Mailing address</strong> issues affect tenant utility setups and ID documents"
            ]),
            ('Registration: the transition', [
                "When the condo corporation registers, your title transfers from the developer, your mortgage funds (if any), and you stop paying occupancy fees. Any tenant in place during interim occupancy continues under their lease, with you as the new landlord of record.",
                "Closing-day administrative work: notify the tenant of the change of landlord, confirm rent direction, transfer deposits to your account, and update lease records. Most CentreKey owners have us coordinate this seamlessly."
            ]),
            ('When CentreKey gets involved', [
                "We work with pre-construction owners from the moment of closing through the first full lease cycle \u2014 sometimes earlier, when developer rules permit. The earliest decisions disproportionately shape first-year outcomes; the cost of early advice is minimal compared to the value of getting it right."
            ]),
        ],
        'key_takeaways': [
            'Interim occupancy = occupancy without legal title; you pay occupancy fees instead of mortgage',
            'Whether you can rent depends on your Agreement of Purchase and Sale',
            'Occupancy fees typically approximate market rent',
            'Tax treatment of occupancy fees and interest is nuanced \u2014 consult an accountant',
            'Plan for amenity, finish, and parking issues that affect marketing'
        ],
        'related': [
            ('rental-income-tax-guide', "Rental income tax & deductions", 'Financial & Tax'),
            ('vacant-home-tax-toronto', "Toronto Vacant Home Tax", 'Financial & Tax'),
            ('standard-lease-ontario', "Ontario standard lease", 'Tenant Management'),
        ]
    },

    # ===== CONDO-SPECIFIC & INVESTMENT =====
    {
        'slug': 'condo-bylaws-landlord-rules',
        'category_id': 'condo',
        'category': 'Condo & Investment',
        'title': "Condo bylaws & landlord rules in Ontario.",
        'description': "Dealing with boards, short-term rental restrictions, owner rights, and how to prevent issues before they escalate.",
        'read_time': '10 min',
        'image_seed': 531,
        'image_kw': 'Modern%20Toronto%20condominium%20board%20meeting%20room%20with%20bylaws%20documents%20editorial%20business%20photography%20warm%20natural%20light%20premium',
        'lead': "When you buy a Toronto condo, you're not just acquiring real estate \u2014 you're entering a corporation with bylaws, declarations, and rules that govern almost everything you can do with the unit. As a landlord, you're bound by all of it, and so are your tenants.",
        'sections': [
            ('The three governing documents', [
                "Every Ontario condo corporation operates under three documents:",
            ], [
                '<strong>Declaration</strong> \u2014 the constitutional document; defines unit boundaries, common elements, and basic governance',
                '<strong>By-laws</strong> \u2014 procedural rules for the corporation (board elections, meetings, voting)',
                '<strong>Rules</strong> \u2014 day-to-day operating rules (pet policy, noise hours, move-in restrictions, short-term rental bans, etc.)'
            ]),
            ('Why landlords must understand all three', [
                "Your tenant must comply with the corporation's rules. If they don't, complaints come to you \u2014 not to them \u2014 and the corporation can take action against you as the unit owner. Persistent rule violations can trigger fines, legal action, and even forced sale of the unit in extreme cases.",
                "Read the rules before you buy. If they're incompatible with your investment thesis (e.g., short-term rentals banned), you need to know before closing."
            ]),
            ('Short-term rental restrictions', [
                "An overwhelming majority of GTA condo corporations now prohibit or significantly restrict short-term rentals (Airbnb-style, typically defined as stays under 30 days). Many also restrict mid-term rentals.",
                "Toronto's municipal short-term rental rules add another layer: registration, a 'principal residence only' requirement for hosts, and meaningful penalties for non-compliance. Most investor-owned condo units in Toronto cannot legally operate as Airbnb-style rentals."
            ]),
            ('Tenant disclosure obligations', [
                "When you lease your unit, you must provide your tenant with copies of the declaration, by-laws, and rules \u2014 or at minimum, a meaningful summary. Most well-drafted leases incorporate these by reference.",
                "Failure to inform the tenant doesn't free them from compliance, but it does affect your standing if disputes arise about whether they 'knew' the rules."
            ]),
            ('Common landlord-board friction points', [
                "The recurring sources of conflict between condo landlords and boards:",
            ], [
                "Pet violations \u2014 unauthorized pets or breed restrictions",
                "Move-in/move-out coordination failures",
                "Short-term rental violations",
                "Visitor parking abuse",
                "Smoking violations (especially balcony smoking)",
                "Noise complaints from tenants without regular contact with the unit owner",
                "Failure to provide updated tenant contact information to the corporation"
            ]),
            ('Building a good board relationship', [
                "Active CentreKey owners have us register with the condo corporation as the management contact for their unit. The condo manager calls us instead of the owner; we resolve issues before they escalate; the board sees the unit as well-managed and stops calling owners on weekends.",
                "It's a small administrative step that pays back many times over."
            ]),
        ],
        'key_takeaways': [
            'Three governing documents: declaration, by-laws, and rules \u2014 all binding on tenants',
            'Tenant rule violations create exposure for the unit owner',
            'Most GTA condos prohibit short-term rentals; Toronto adds municipal restrictions',
            'Disclose declaration, by-laws, and rules to your tenant at lease signing',
            'Register a property manager as the corporation\'s contact for your unit'
        ],
        'related': [
            ('short-term-rentals-condos', "Short-term rentals (Airbnb) in GTA condos", 'Condo & Investment'),
            ('maximizing-rental-yield-2026', "Maximizing rental yield in the 2026 GTA market", 'Condo & Investment'),
            ('ontario-rta-guide', "Ontario RTA: A condo owner's complete guide", 'Legal & Compliance'),
        ]
    },
    {
        'slug': 'short-term-rentals-condos',
        'category_id': 'condo',
        'category': 'Condo & Investment',
        'title': "Short-term rentals (Airbnb) in GTA condos.",
        'description': "Bylaws, municipal rules, the practical investor risks, and the rare situations where short-term still makes sense.",
        'read_time': '9 min',
        'image_seed': 532,
        'image_kw': 'Modern%20Toronto%20condo%20interior%20with%20suitcase%20and%20travel%20accessories%20editorial%20lifestyle%20photography%20warm%20natural%20light%20premium%20muted%20palette',
        'lead': "Short-term rental income looks attractive on a spreadsheet \u2014 weekly nightly rates can be 2\u20133x equivalent monthly rents. The reality for most GTA condo investors is that the regulatory restrictions, condo board friction, operational overhead, and risk profile rarely justify the spread.",
        'sections': [
            ('Toronto municipal rules', [
                "Toronto's short-term rental regulations require that the unit be the operator's principal residence. Investor-owned units, where the owner doesn't live there, generally cannot operate as Airbnb-style rentals legally within the City of Toronto.",
                "Operators must register with the city, collect and remit Municipal Accommodation Tax, and comply with detailed reporting. Non-compliant rentals face significant fines and platform de-listing."
            ]),
            ('Other GTA municipalities', [
                "Mississauga, Brampton, Vaughan, and other GTA municipalities have varying rules \u2014 some restrictive, some still developing. The trend across the GTA is toward more restriction, not less."
            ]),
            ('Condo corporation restrictions', [
                "Most GTA condo corporations have rules prohibiting or significantly restricting short-term rentals. Many prohibit any rental under 30 days; some prohibit any rental under six months.",
                "Violation triggers fines from the corporation (escalating per occurrence), legal action, and in some cases compliance orders that can force you to sell. The corporation's enforcement powers are real and increasingly used."
            ]),
            ('Practical operational reality', [
                "Beyond the legal layer, short-term rentals carry meaningful operational overhead:",
            ], [
                'Daily/weekly turnover cleaning costs of $80\u2013$200 per turn',
                'Linen, supplies, and amenity replacement',
                'Guest-communication labour (24/7 expectation)',
                'Damage and theft risk on a different scale than long-term tenancy',
                'Building neighbour friction \u2014 condo neighbours notice and complain about high-turnover units',
                'Insurance complications \u2014 most landlord policies exclude short-term rental use'
            ]),
            ('When short-term might still make sense', [
                "Narrow situations where short-term rental can still work for a GTA condo:",
            ], [
                "Owner-occupied units rented during specific travel windows (the principal residence rule is met)",
                "Mid-term furnished rentals (30\u201390 days) targeting business travelers, where some condos permit it",
                "Specific buildings with investor-friendly hospitality programs"
            ]),
            ('The mid-term alternative', [
                "Some condo boards permit furnished mid-term rentals (30 days minimum) even where short-term is banned. This category targets relocating professionals, insurance-temporary-housing tenants, and traveling executives.",
                "Mid-term yields typically run 30\u201360% above unfurnished long-term rents, with materially less operational overhead than short-term. For owners willing to invest in furnishing, it can be a real option."
            ]),
            ('The recommendation', [
                "For most GTA condo investors, traditional 12-month-plus residential leasing produces a better risk-adjusted return than short-term hospitality. The yield premium of short-term doesn't survive realistic accounting for vacancy, operational overhead, regulatory exposure, and condo board friction.",
                "The exception is the narrow set of buildings and owners where the legal layer aligns and the owner is willing to operate hospitality professionally."
            ]),
        ],
        'key_takeaways': [
            'Toronto requires principal-residence status \u2014 most investor units can\u2019t legally operate Airbnb',
            'Most GTA condo corporations prohibit or restrict short-term rentals',
            'Operational overhead, risk, and neighbour friction often eliminate the yield premium',
            'Mid-term (30+ day) furnished rentals are a real alternative in some buildings',
            'Standard residential leasing usually produces better risk-adjusted returns',
        ],
        'related': [
            ('condo-bylaws-landlord-rules', "Condo bylaws & landlord rules in Ontario", 'Condo & Investment'),
            ('maximizing-rental-yield-2026', "Maximizing rental yield in the 2026 GTA market", 'Condo & Investment'),
            ('landlord-insurance', "Landlord insurance for Ontario condos", 'Risk Management'),
        ]
    },
    {
        'slug': 'maximizing-rental-yield-2026',
        'category_id': 'condo',
        'category': 'Condo & Investment',
        'title': "Maximizing rental yield in the 2026 GTA market.",
        'description': "Pricing, incentive economics, and what's actually working in downtown Toronto post-rent-cap.",
        'read_time': '11 min',
        'image_seed': 533,
        'image_kw': 'Toronto%20property%20investment%20charts%20graphs%20on%20laptop%20screen%20with%20coffee%20and%20notebook%20editorial%20business%20photography%20warm%20natural%20light',
        'lead': "Headline rent is vanity. Net cash-on-cash return is the actual investment metric. The 2026 GTA market is rewarding owners who optimize the second number, not the first \u2014 and that requires a different playbook than the one most investors learned during the 2020\u20132023 cycle.",
        'sections': [
            ('What changed in 2024\u20132025', [
                "Three structural shifts that matter:",
            ], [
                "Vacancy rates ticked up across most submarkets, creating real bargaining power for tenants",
                "Pre-construction supply caught the post-pandemic cycle and created concentrated supply waves in select buildings",
                "Incentive economics returned \u2014 free rent, parking concessions, included utilities are increasingly common in select submarkets",
                "Rent guideline (2.5%) tightened ahead of operating cost inflation, compressing real returns"
            ]),
            ('Pricing discipline beats pricing optimism', [
                "The single highest-leverage decision for most owners: don't price your unit above the live submarket comp. Optimistic pricing produces vacancy days, and vacancy days are the most expensive form of rent loss.",
                "We benchmark every CentreKey unit against current MLS comps, recent comparable lease-ups, and live demand signals. The right price isn't the most flattering number \u2014 it's the one that produces the highest annual cash flow after vacancy."
            ]),
            ('Incentive economics', [
                "When vacancy stretches, the temptation is to drop rent. Sometimes that's right. Often, a one-time incentive (one month free, parking included for the term) produces a better outcome:",
            ], [
                'A one-month rent incentive on a 12-month lease costs ~8.3% of headline rent',
                'But the headline rent stays at the higher level \u2014 important for renewal pricing and re-leasing',
                'Effective rent (the math the tenant actually pays) is what matters; nominal rent (what the lease says) anchors future negotiations'
            ]),
            ('Lease structure as a yield variable', [
                "Lease term affects yield. Longer initial terms (24 months) reduce vacancy churn, lock in your tenant, and often justify a slightly lower rent. Shorter terms (12 months, then month-to-month) preserve flexibility but mean periodic re-leasing exposure.",
                "Most strong tenants prefer the security of a 12-month fixed term. Most investors prefer the stability of a longer commitment. The right balance depends on your specific market and tenant pool."
            ]),
            ('Renewal strategy', [
                "Renewal time is the single most important annual decision in your unit's economics. Every year, you choose:",
            ], [
                "Hold rent flat to retain a strong tenant",
                "Apply the 2.5% guideline increase",
                "Apply less than 2.5% to reduce risk of turnover",
                "Apply above-guideline (where building is exempt)"
            ]),
            ('The hidden costs of turnover', [
                "Most owners underestimate the true cost of tenant turnover:",
            ], [
                'Vacancy days (often 3\u20136 weeks of lost rent)',
                'Re-marketing costs (photography, listings, showings)',
                'Make-ready expenses (touch-up paint, deep clean, possibly minor repairs)',
                'Tenant placement fees if leased through a manager',
                'Opportunity cost of management time'
            ]),
            ('The strategic owners win quietly', [
                "The investors who outperform over a 5\u20137 year hold period typically share habits: they price disciplined, they retain strong tenants over rent-chasing, they document and invest in their units between tenancies, and they pay attention to the building they own in.",
                "None of these are flashy. All of them compound."
            ]),
        ],
        'key_takeaways': [
            'Net cash-on-cash return matters; headline rent is vanity',
            'Pricing above market produces vacancy days that exceed the headline benefit',
            'Incentive economics: one month free preserves headline rent for future negotiations',
            'Tenant retention often beats rent-chasing on multi-year horizon',
            'True turnover costs (vacancy + re-marketing + make-ready) often exceed 1.5 months of rent'
        ],
        'related': [
            ('condo-bylaws-landlord-rules', "Condo bylaws & landlord rules", 'Condo & Investment'),
            ('rent-increase-guidelines-2026', "2025\u20132026 rent increase guidelines", 'Legal & Compliance'),
            ('professional-management', "Why GTA condo owners choose professional management", 'Risk Management'),
        ]
    },

    # ===== RISK MANAGEMENT =====
    {
        'slug': 'landlord-insurance',
        'category_id': 'risk',
        'category': 'Risk Management',
        'title': "Landlord insurance for Ontario condos.",
        'description': "What your condo corporation's master policy covers, what it doesn't, and the gaps that catch unit owners off guard.",
        'read_time': '9 min',
        'image_seed': 541,
        'image_kw': 'Insurance%20policy%20documents%20on%20wooden%20desk%20with%20pen%20and%20coffee%20editorial%20still%20life%20photography%20warm%20natural%20daylight%20premium%20professional',
        'lead': "Most condo investors believe \u2014 incorrectly \u2014 that the corporation's master insurance policy covers their unit. It doesn't. The master policy covers common elements and the building's standard structure. Your unit's interior, your fixtures, your liability, and your rental-specific exposures are all on you.",
        'sections': [
            ('What the master policy covers', [
                "The condo corporation's master insurance policy typically covers:",
            ], [
                "Common elements (lobby, hallways, amenities, roof, mechanical systems)",
                "The building structure as built (the original developer-installed finishes and fixtures)",
                "Liability for incidents in common areas",
                "Property damage from named perils up to the building's coverage limit"
            ]),
            ('What the master policy doesn\u2019t cover', [
                "Your standard unit insurance must cover:",
            ], [
                "Interior improvements and betterments (your renovated kitchen, hardwood floors, upgraded fixtures)",
                "Personal property in the unit (appliances if owner-supplied, window coverings)",
                "Loss of rental income if the unit is uninhabitable",
                "Personal liability if a tenant or guest is injured in your unit",
                "Deductibles \u2014 the master policy's deductible can be substantial, and it's the unit owner's responsibility when the loss originates from your unit"
            ]),
            ('Rental-specific coverage you must add', [
                "Standard owner-occupied condo unit insurance typically excludes rental use. As a landlord, you need a policy explicitly for rented condo units. Required additions:",
            ], [
                "Loss-of-rents coverage \u2014 covers your rental income during repair periods",
                "Tenant-caused damage rider \u2014 covers damage caused by your tenant or their guests",
                "Higher liability limits \u2014 typical owner-occupied policies cap at $1M; landlord policies often need $2M+",
                "Vacancy permission \u2014 standard policies may exclude coverage during extended vacancies"
            ]),
            ('The deductible problem', [
                "Modern condo corporations carry large master policy deductibles \u2014 often $25,000\u2013$100,000 per claim. When a loss originates in your unit (a burst pipe, a fire) and damages other units or common elements, the corporation's deductible falls back to you as the unit owner.",
                "A 'deductible insurance' rider \u2014 also called 'unit owner's deductible coverage' \u2014 protects you against this exposure for a small annual premium. Almost every landlord should have it."
            ]),
            ('Tenant insurance: not legally required, often lease-required', [
                "Ontario doesn't require tenants to carry insurance. But your lease can require it \u2014 and we strongly recommend it. Tenant insurance protects:",
            ], [
                "The tenant's personal property",
                "The tenant's liability if they cause damage",
                "Reduces your exposure to your own deductible if the tenant\u2019s actions caused the loss"
            ]),
            ('What CentreKey verifies', [
                "Every CentreKey lease requires tenant insurance with minimum $1\u2013$2M liability coverage. We verify the certificate of insurance at move-in and request renewal proof annually. Owners can see the verified status in their portal.",
                "It's a small process step that materially reduces owner exposure when something goes wrong \u2014 because something will, eventually."
            ]),
        ],
        'key_takeaways': [
            'The corporation\'s master policy doesn\'t cover your unit\'s interior, contents, or rental risks',
            'Standard owner-occupied policies usually exclude rental use \u2014 you need a landlord-specific policy',
            'Add deductible coverage to protect against the corporation\'s large master deductible',
            'Loss-of-rents and rental liability are the rental-specific coverages most often missed',
            'Require tenant insurance in your lease and verify it annually',
        ],
        'related': [
            ('why-deductibles-matter', "Why deductibles matter: a hidden cost", 'Risk Management'),
            ('tenant-insurance-checklist', "Tenant insurance verification checklist", 'Risk Management'),
            ('professional-management', "Why GTA condo owners choose professional management", 'Risk Management'),
        ]
    },
    {
        'slug': 'professional-management',
        'category_id': 'risk',
        'category': 'Risk Management',
        'title': "Why GTA condo owners choose professional management.",
        'description': "The math on time saved vs fees paid, and the situations where self-managing a condo unit is genuinely the wrong call.",
        'read_time': '7 min',
        'image_seed': 542,
        'image_kw': 'Professional%20property%20manager%20with%20laptop%20at%20desk%20in%20bright%20modern%20office%20with%20Toronto%20skyline%20view%20editorial%20business%20photography%20warm%20natural%20light',
        'lead': "Self-managing a condo rental can work \u2014 for the right owner, the right unit, the right life situation. For everyone else, professional management isn't a luxury, it's a financial decision that protects the asset's actual return.",
        'sections': [
            ('The honest case for self-management', [
                "Self-managing makes sense when:",
            ], [
                'You have time and operational interest in the work',
                'You live near the unit and can respond quickly',
                'You\u2019re experienced enough to handle compliance, screening, and maintenance issues',
                'You enjoy the work or are willing to invest in learning'
            ]),
            ('The honest case for professional management', [
                "Professional management generally makes sense when:",
            ], [
                'You have limited time or live far from the unit',
                'You don\'t want to handle tenant calls personally',
                'You\'re not confident on Ontario regulatory compliance',
                'You\'ve had a bad experience self-managing in the past',
                'Your portfolio includes more than one unit',
                'You want clean year-end reporting for tax purposes'
            ]),
            ('The fee math', [
                "Professional condo management typically costs 7\u201310% of collected rent for full service, plus separate one-time fees for new lease placement (often one month's rent) and renewals (smaller flat fee).",
                "On a $2,500/month unit, full management is roughly $175\u2013$250/month. The break-even comparison should be against:",
            ], [
                'Time saved (the value of your hours per month)',
                'Avoided vacancy days from professional pricing',
                'Avoided LTB losses from procedural mistakes',
                'Avoided major maintenance disasters from inexperienced contractor selection',
                'Cleaner taxes from automated record-keeping'
            ]),
            ('The hidden costs of self-management', [
                "Most self-managers don't accurately track their actual operating cost. Real costs include:",
            ], [
                'Time on tenant calls, maintenance coordination, lease drafting, inspections',
                'Legal fees when situations escalate (a bad LTB outcome can cost months of rent)',
                'Vacancy from imperfect pricing or marketing',
                'Maintenance overpayment from non-vetted contractors',
                'Tax preparation complexity from unstructured records'
            ]),
            ('Owner profile that benefits most', [
                "The owners who get the most value from professional management share traits: they earn more per hour at their primary work than the management fee costs, they live more than ~20 minutes from the unit, they own one unit and don't want to become operationally fluent, or they have multiple units and need someone to make the portfolio function as a portfolio.",
                "The unifying factor: they treat property as an investment, not a side business."
            ]),
            ('What good professional management looks like', [
                "The market for property management is uneven \u2014 some firms are excellent, many are passable, some are actively bad. Signs of a firm worth working with:",
            ], [
                'Transparent reporting and a real owner portal',
                'A dedicated specialist, not a shared queue',
                'In-house paralegal or compliance access',
                'Clear pricing without hidden markups on maintenance',
                'Strong tenant screening process documented',
                'Quarterly reviews where they actually call you'
            ]),
        ],
        'key_takeaways': [
            'Self-management works when you have time, proximity, and operational interest',
            'Full-service management typically costs 7\u201310% of collected rent',
            'Real self-management costs include time, legal exposure, vacancy, and tax overhead',
            'The financial break-even depends on your hourly value and your error rate',
            'Quality of management firms varies dramatically \u2014 evaluate carefully',
        ],
        'related': [
            ('maximizing-rental-yield-2026', "Maximizing rental yield in the 2026 GTA market", 'Condo & Investment'),
            ('landlord-insurance', "Landlord insurance for Ontario condos", 'Risk Management'),
            ('tenant-screening-best-practices', "Tenant screening best practices", 'Tenant Management'),
        ]
    },
    {
        'slug': 'why-deductibles-matter',
        'category_id': 'risk',
        'category': 'Risk Management',
        'title': "Why deductibles matter: a hidden cost.",
        'description': "The deductible math that turns a small claim into a real expense \u2014 and how owners unknowingly pay double.",
        'read_time': '5 min',
        'image_seed': 543,
        'image_kw': 'Insurance%20claim%20paperwork%20with%20calculator%20on%20wooden%20desk%20warm%20daylight%20editorial%20still%20life%20photography%20muted%20palette%20premium',
        'lead': "Most condo owners think of insurance as a binary \u2014 you have it, you're covered. The reality is more nuanced. The deductible \u2014 the amount you pay before insurance kicks in \u2014 can turn a manageable loss into a significant out-of-pocket expense.",
        'sections': [
            ('How condo deductibles stack', [
                "When a loss originates in your unit and damages other units or common elements, three deductibles can come into play: the master policy deductible (corporation), your unit policy deductible (you), and potentially the affected neighbours' deductibles (also you, as the originating unit).",
                "Master policy deductibles in modern condos run from $25,000 to $100,000 per claim. That deductible falls back to the originating unit's owner."
            ]),
            ('The classic example', [
                "A washing machine hose fails overnight. Water damages your unit, the unit below, and the unit two floors down. Total damage: $35,000. Master policy deductible: $50,000.",
                "Without deductible coverage on your own policy, you owe the full $35,000 out of pocket. With deductible coverage \u2014 typically $50\u2013$200/year \u2014 your insurer pays the deductible and your own policy handles the recovery. Same outcome, vastly different impact on your cash flow."
            ]),
            ('What deductible coverage costs', [
                "Annual deductible coverage premiums on a typical Toronto condo unit landlord policy run $50\u2013$200/year. Coverage limits vary; most owners need at least $50,000 to match the master policy deductible.",
                "Compared to the potential exposure, it's one of the lowest-cost, highest-value insurance riders available. Almost every condo landlord should have it."
            ]),
            ('When the master policy deductible doesn\u2019t apply', [
                "Some losses don't fall back to the unit owner \u2014 a roof failure, an exterior wall issue, a building-wide mechanical failure are corporation-borne. The deductible-back-to-owner rule applies primarily when the loss originates in or is caused by the specific unit.",
                "But landlords aren't always in a position to know whether the loss originated in their unit until after investigation. Carry the coverage; don't bet on classification."
            ]),
            ('The annual review', [
                "Insurance premiums and deductibles change \u2014 sometimes meaningfully \u2014 between policy years. Review your master policy deductible annually (the corporation will provide it on request) and confirm your own coverage matches or exceeds it.",
                "Many CentreKey owners discover, in their annual review, that their master deductible has risen and their own coverage hasn't kept pace. We catch this before the loss \u2014 not after."
            ]),
        ],
        'key_takeaways': [
            'Master policy deductibles can run $25,000\u2013$100,000 per claim',
            'When loss originates in your unit, the master deductible falls to you',
            'Deductible coverage rider costs $50\u2013$200/year for substantial protection',
            'Review master policy deductible annually \u2014 it changes',
            'Don\u2019t classify the loss before you have coverage; carry the protection'
        ],
        'related': [
            ('landlord-insurance', "Landlord insurance for Ontario condos", 'Risk Management'),
            ('tenant-insurance-checklist', "Tenant insurance verification checklist", 'Risk Management'),
            ('condo-fees-reserve-funds', "Condo fees, reserve funds & cash flow", 'Financial & Tax'),
        ]
    },
    {
        'slug': 'tenant-insurance-checklist',
        'category_id': 'risk',
        'category': 'Risk Management',
        'title': "The tenant insurance verification checklist.",
        'description': "What CentreKey verifies before move-in, what owners should review at renewal, and the red flags worth catching early.",
        'read_time': '6 min',
        'image_seed': 544,
        'image_kw': 'Insurance%20certificate%20documents%20with%20checklist%20on%20wooden%20desk%20editorial%20still%20life%20photography%20warm%20daylight%20muted%20palette%20premium',
        'lead': "Tenant insurance protects the tenant's belongings, the tenant's liability, and \u2014 indirectly but importantly \u2014 the unit owner. Most landlord losses where the tenant caused damage become tractable when tenant insurance is in place. Verifying it correctly is a small process that pays back many times over.",
        'sections': [
            ('Why tenant insurance protects you', [
                "When your tenant or their guest causes damage to your unit (or to other units originating from yours), tenant liability insurance steps in to cover the damage. Without it, your only recourse is to pursue the tenant personally \u2014 which often means the cost is borne by you and your insurer.",
                "Tenant liability also protects you from claims where guests are injured in your unit \u2014 the kind of claim that, in your absence as resident, you have no direct knowledge of and no ability to defend."
            ]),
            ('What to verify', [
                "Before move-in, every tenant should provide a Certificate of Insurance showing:",
            ], [
                "<strong>Personal liability coverage</strong> of at least $1M (we recommend $2M)",
                "<strong>Contents coverage</strong> for the tenant\u2019s belongings (their interest, but the existence of coverage matters)",
                "<strong>Additional living expenses</strong> if the unit becomes uninhabitable",
                "<strong>Policy effective dates</strong> covering the tenancy period",
                "<strong>Reputable Canadian insurer</strong> as the underwriter"
            ]),
            ('Red flags', [
                "Watch for:",
            ], [
                "Policy from an unknown or non-Canadian insurer",
                "Liability coverage below $1M",
                "Effective dates that don\u2019t cover the move-in date",
                "Policy document that doesn\u2019t name the unit address",
                "Tenant resisting providing the certificate after agreeing in the lease"
            ]),
            ('Annual renewal verification', [
                "Tenant insurance is annual. Set a calendar reminder 30\u201360 days before policy expiry to request updated proof. CentreKey handles this automatically; self-managers should track manually.",
                "When updated proof isn't provided, follow up in writing. A tenant who lets their insurance lapse is a real risk \u2014 to them, to you, and to the corporation."
            ]),
            ('What to do if the tenant doesn\u2019t comply', [
                "If your lease requires tenant insurance and the tenant doesn't provide proof, you have a contractual breach. Options:",
            ], [
                "Send a written N5-equivalent notice to comply",
                "Treat as a substantial interference with reasonable enjoyment if it persists",
                "Document the breach for any future LTB matter",
                "In most cases, polite written follow-up resolves it \u2014 most tenants do have insurance, they just haven\u2019t proven it"
            ]),
            ('The CentreKey workflow', [
                "Every CentreKey tenant provides a Certificate of Insurance before move-in. We verify the carrier, coverage limits, and effective dates. We request renewal proof annually with a 60-day lead. Status appears in the owner portal.",
                "It's the kind of small operational discipline that produces meaningful loss reduction over a portfolio."
            ]),
        ],
        'key_takeaways': [
            'Tenant liability insurance protects you when the tenant causes damage',
            'Verify Certificate of Insurance before move-in \u2014 don\u2019t accept verbal confirmation',
            'Minimum $1M liability \u2014 recommended $2M',
            'Set a 60-day reminder before annual renewal to request updated proof',
            'Lapsed tenant insurance creates exposure for you, the tenant, and the corporation',
        ],
        'related': [
            ('landlord-insurance', "Landlord insurance for Ontario condos", 'Risk Management'),
            ('why-deductibles-matter', "Why deductibles matter: a hidden cost", 'Risk Management'),
            ('tenant-screening-best-practices', "Tenant screening best practices", 'Tenant Management'),
        ]
    },
]


def render_section(section_tuple):
    """Render a section: (heading, [paragraphs]) or (heading, [paragraphs], [list_items])"""
    heading = section_tuple[0]
    paras = section_tuple[1]
    list_items = section_tuple[2] if len(section_tuple) > 2 else None

    h2_id = re.sub(r'[^a-z0-9-]+', '-', heading.lower()).strip('-')
    html = f'<h2 id="{h2_id}">{heading}</h2>\n'
    for p in paras:
        html += f'<p>{p}</p>\n'
    if list_items:
        html += '<ul>\n'
        for item in list_items:
            html += f'  <li>{item}</li>\n'
        html += '</ul>\n'
    return html


def render_article(a):
    sections_html = '\n'.join(render_section(s) for s in a['sections'])
    takeaways_html = '\n'.join(f'  <li>{t}</li>' for t in a['key_takeaways'])
    related_html = '\n'.join(
        f'''<a href="{slug}.html" class="related-card" style="text-decoration: none;">
          <div class="related-card-cat">{cat}</div>
          <h4>{title}</h4>
        </a>'''
        for slug, title, cat in a['related']
    )

    body = f'''
    <article>
      <header class="article-header">
        <div class="container-prose">
          <div class="breadcrumb reveal">
            <a href="../index.html">CentreKey</a>
            <span class="breadcrumb-sep">/</span>
            <a href="index.html">Resources</a>
            <span class="breadcrumb-sep">/</span>
            <span>{a['category']}</span>
          </div>
          <div class="article-meta reveal reveal-delay-1">
            <span>{a['category']}</span>
            <span>·</span>
            <span>Guide</span>
            <span>·</span>
            <span>{a['read_time']} read</span>
          </div>
          <h1 class="article-title reveal reveal-delay-2">{a['title']}</h1>
          <p class="lead reveal reveal-delay-3" style="max-width: 56ch;">{a['lead']}</p>
        </div>
      </header>

      <img class="article-hero-image" src="https://image.pollinations.ai/prompt/{a['image_kw']}?width=2000&height=900&nologo=true&seed={a['image_seed']}" alt="{a['title'].rstrip('.')}">

      <div class="article-body">
        <div class="container-prose">
          {sections_html}

          <div class="key-takeaways">
            <h4>Key takeaways</h4>
            <ul>
{takeaways_html}
            </ul>
          </div>

          <div class="article-cta">
            <h3>Need help applying any of this?</h3>
            <p>CentreKey owners get direct access to in-house paralegal expertise and a dedicated specialist who handles the procedural compliance so you don't have to.</p>
            <a href="../owners.html#evaluation" class="btn btn--accent">Talk to a Specialist <span class="btn-arrow" aria-hidden="true">→</span></a>
          </div>

          <p style="font-size: 0.8125rem; color: var(--ash); margin-top: 3rem; text-align: center;"><em>This article is general information for GTA condo owners and is not legal, tax, or investment advice. For matters involving an active dispute or transaction, a qualified professional should review your specific circumstances.</em></p>
        </div>
      </div>
    </article>

    <section style="padding-bottom: 6rem;">
      <div class="container-narrow">
        <div class="section-head reveal">
          <span class="eyebrow">Continue reading</span>
          <h2 class="display-sm">Related guides for condo owners.</h2>
        </div>
        <div class="related-grid reveal">
          {related_html}
        </div>
      </div>
    </section>
'''
    return body


def main():
    for a in ARTICLES:
        body = render_article(a)
        title = a['title'].rstrip('.')
        page_path = f"resources/{a['slug']}.html"
        html = page_shell(title, a['description'], page_path, body, active='resources', extra_styles=ARTICLE_STYLES)
        write_page(page_path, html)
        print(f'  ✓ {page_path}')

if __name__ == '__main__':
    main()
