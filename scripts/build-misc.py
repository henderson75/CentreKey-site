"""Build:
  - 4 B2B audience pages (builders, developers, property-managers, mortgage-agents)
  - tenants.html (tenant FAQ / utility page)
  - careers.html (careers page)
  - testimonials.html (owner testimonials hub)
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _shared import page_shell, write_page


# ============== B2B PAGES ==============

B2B_STYLES = '''.value-prop-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(260px, 1fr)); gap: 1px; background: var(--fog); border: 1px solid var(--fog); margin-top: 4rem; }
    .value-prop { background: var(--white); padding: 2.25rem 1.75rem; }
    .value-prop-num { font-family: var(--font-ui); font-size: 0.75rem; letter-spacing: 0.18em; text-transform: uppercase; color: var(--accent); margin-bottom: 1rem; }
    .value-prop h3 { font-family: var(--font-display); font-size: 1.5rem; font-weight: 400; color: var(--ink); line-height: 1.25; margin-bottom: 0.75rem; }
    .value-prop p { color: var(--graphite); font-size: 0.9375rem; line-height: 1.6; margin: 0; }
    .partner-step { display: flex; gap: 2.5rem; padding: 2.5rem 0; border-top: 1px solid var(--fog); align-items: flex-start; }
    .partner-step:first-child { border-top: none; padding-top: 0; }
    .partner-step-num { font-family: var(--font-display); font-size: 3rem; font-weight: 300; color: var(--accent); line-height: 1; flex-shrink: 0; min-width: 80px; }
    .partner-step-content h3 { font-family: var(--font-display); font-size: 1.625rem; font-weight: 400; color: var(--ink); margin-bottom: 0.5rem; }
    .partner-step-content p { color: var(--graphite); line-height: 1.65; margin: 0; max-width: 60ch; }'''

B2B_PAGES = [
    {
        'slug': 'builders',
        'audience': 'Builders',
        'title': 'For Builders',
        'page_title': 'CentreKey for Builders',
        'description': "CentreKey partners with Toronto-area builders to manage closed-out condo inventory, investor-owned units, and rental programs across new developments.",
        'eyebrow': 'For builders',
        'hero_h1': "Closed inventory, professionally leased.<br><em>From day-one occupancy.</em>",
        'hero_lead': "When your project closes, CentreKey activates rental operations across investor-owned units \u2014 first-lease placement, ongoing management, and unified reporting back to your sales and customer-care teams. Your buyers stay happy. Your closing experience stays clean.",
        'value_props': [
            ('Closing-coordinated lease-up', "We work alongside your closing team. The moment a unit closes, our placement workflow activates — minimizing investor vacancy days that show up as customer-care escalations to your team."),
            ('Builder-grade reporting', "Building-level dashboards: lease-up velocity, average days-on-market, achieved rent vs. comparable, occupant profile mix. Your sales team gets the data they need to refine future positioning."),
            ('Pre-construction owner education', "We host investor education sessions during pre-occupancy to set realistic rent expectations, walk through interim-occupancy mechanics, and reduce the volume of confused-investor calls hitting your customer-care line."),
            ('Warranty coordination', "When tenants raise warranty items, we coordinate directly with your warranty desk on behalf of unit owners. Issues get resolved faster, and the paper trail is clean."),
            ('Bulk-investor servicing', "For large institutional investors holding multiple units in your project, we offer single-relationship servicing — one specialist, one statement, one quarterly review across the portfolio."),
            ('Discreet, professional positioning', "We work behind the scenes. Your project's brand stays front-and-centre with buyers; we handle the operational layer that keeps the investment thesis intact."),
        ],
        'partnership_steps': [
            ('Pre-occupancy briefing', 'Six months before first occupancy, we work with your closing and customer-care teams to understand the project, the buyer mix, and the operational realities of the building.'),
            ('Investor education', 'During the run-up to closings, we offer optional investor sessions covering interim occupancy, lease-up timing, rent expectations, and tax basics — reducing confused-buyer load on your team.'),
            ('Closing-day activation', 'The day a unit closes, we activate placement workflows. Photography, MLS posting, screening pipeline. The first lease is typically signed within 30 days of vacant possession.'),
            ('Ongoing portfolio management', "We continue managing units across your project as long as owners stay engaged. Your customer-care team stops getting weekend calls about leaks; we handle them."),
            ('Quarterly project reviews', 'We deliver quarterly building-level performance data to your sales and customer-care leads — useful for project debriefs, future positioning, and warranty escalation patterns.'),
        ],
        'cta_h2': "Considering a partnership for your next project?",
        'cta_p': "Most builders find that a single conversation makes the operational benefit clear. We're happy to walk through how we work, share references, and discuss what coordination would look like for a specific project.",
    },
    {
        'slug': 'developers',
        'audience': 'Developers',
        'title': 'For Developers',
        'page_title': 'CentreKey for Developers',
        'description': "Strategic partnership for developers selling investor-heavy condo inventory across the GTA. Lease-up coordination, investor servicing, and portfolio-level performance reporting.",
        'eyebrow': 'For developers',
        'hero_h1': "Investor-friendly developments,<br><em>operationally credible.</em>",
        'hero_lead': "Developers who sell to investors face a credibility test the moment closings begin. Will the rental market actually deliver the income your sales materials projected? CentreKey is the operational counterparty that helps the answer be yes — across multiple projects, multiple cycles.",
        'value_props': [
            ('Realistic rent projections', "We work with your sales and marketing teams during pre-launch to provide grounded rental projections by floor plan, exposure, and finish level. Buyers who close on realistic numbers complain less."),
            ('Concentrated lease-up management', "When a tower closes, dozens or hundreds of units hit the rental market simultaneously. We pace the lease-up to avoid building-internal price compression — a coordination advantage individual investors don't have."),
            ('Investor satisfaction = repeat buyers', "Investors who have a clean operational experience after closing buy your next project. We're directly aligned with your repeat-buyer thesis."),
            ('Portfolio-level investor servicing', "For investors holding multiple units across your portfolio, we offer unified servicing — one relationship, consolidated reporting. Major investors often ask for this."),
            ('Building-level analytics', "Live data on rent achieved vs. projected, time-to-lease, tenant profile mix, occupancy rates. Useful for future positioning, sales pitches, and buyer reassurance."),
            ('Confidential, professional partnership', "We don't co-brand. Your developments stay your brand. We handle the rental operations layer in a way that supports your story without competing with it."),
        ],
        'partnership_steps': [
            ('Pre-launch consultation', 'We engage during pre-launch on rental projections, floor-plan-level rent expectations, and the realistic operational story for investor-targeted units.'),
            ('Pre-occupancy investor program', 'Eight to twelve months before first occupancy, we run an optional investor education program for buyers who want operational support post-closing.'),
            ('Coordinated lease-up', 'As units close, we manage placement at a portfolio level — pacing supply to support pricing across the building rather than racing investors against each other.'),
            ('Long-term investor relationship', 'We build relationships with your investor base that span multiple projects. Investors who buy with you again often request CentreKey as the operational partner.'),
            ('Strategic feedback', 'We provide quarterly briefings on what we are seeing across the portfolio — rent dynamics, tenant feedback, building-level operational issues. Inputs for future development decisions.'),
        ],
        'cta_h2': "Let's discuss your portfolio.",
        'cta_p': "We typically engage developers six to twelve months before a project's first occupancy. The earlier we coordinate, the cleaner the lease-up experience for everyone.",
    },
    {
        'slug': 'property-managers',
        'audience': 'Property Managers',
        'title': 'For Property Managers',
        'page_title': 'CentreKey for Property Managers',
        'description': "Coordination between condo property managers and unit-level rental management. CentreKey reduces tenant-related friction at building management and improves owner-of-record compliance.",
        'eyebrow': 'For condo property managers',
        'hero_h1': "Cleaner unit-level operations<br><em>across your buildings.</em>",
        'hero_lead': "Condo property managers spend a disproportionate share of their time on rental units \u2014 chasing tenant contact info, managing move-in coordination, fielding tenant complaints that should reach the owner. CentreKey is the unit-level partner that dramatically reduces this load.",
        'value_props': [
            ('Single point of contact per unit', "We register CentreKey as the unit's management contact with the corporation. Your team calls us instead of the absentee owner. We resolve. You stop chasing."),
            ('Cleaner move-in/move-out coordination', "Tenants moving in and out generate elevator bookings, deposit collection, key card administration, and certificate-of-insurance verification. We handle all of it on the unit owner's behalf."),
            ('Reliable tenant info on file', "Up-to-date tenant contact, vehicle information, pet registrations, insurance certificates. The data your manager actually needs, kept current."),
            ('Building rule compliance', "We ensure tenants understand and follow building rules from day one. Reduced rule violations, reduced board complaints, reduced administrative load."),
            ('Owner accountability', "When the corporation does need an owner-level decision, we ensure it actually gets made — same day or next day. No more chasing absentee investors for weeks."),
            ('Confidential coordination', "We don't compete with you. We don't sell condo property management services to your buildings. We handle the unit level so you can focus on the building level."),
        ],
        'partnership_steps': [
            ('Building registration', 'When we begin managing a unit in your building, we register CentreKey as the unit\'s management contact with the corporation. Your office gets our number on file.'),
            ('Tenant onboarding', "Move-in coordination — elevator bookings, deposits, key cards, insurance certificates — runs through us. Your office stops dealing with last-minute tenant requests."),
            ('Day-to-day operations', 'Building issues affecting our managed units come to us. We handle owner notification, decision-making, and escalation when relevant.'),
            ('Compliance and reporting', "When your office identifies a rule violation or administrative issue, you reach us directly. We handle tenant communication and resolution; you get a clean response."),
            ('Strategic conversations', "We're available for building-level conversations: trends in rental units, tenant pool changes, common operational issues. Useful inputs for your management of the building."),
        ],
        'cta_h2': "Let's talk about coordination.",
        'cta_p': "Most condo property managers find a 15-minute conversation surfaces several specific buildings or units where coordination would meaningfully reduce friction. Happy to set up a call.",
    },
    {
        'slug': 'mortgage-agents',
        'audience': 'Mortgage Agents',
        'title': 'For Mortgage Agents',
        'page_title': 'CentreKey for Mortgage Agents',
        'description': "Partner with CentreKey to support clients buying and refinancing investor-owned condos. Operational expertise that protects your borrower's investment thesis and your relationship.",
        'eyebrow': 'For mortgage agents',
        'hero_h1': "Your investor clients <em>perform better</em><br>after closing.",
        'hero_lead': "Mortgage agents working with condo investors face a quiet challenge: even a great rate doesn't protect a client whose unit underperforms operationally. CentreKey is the operational partner that helps your borrowers achieve the cash flow their pre-funding analysis projected \u2014 and stay your client for the next purchase.",
        'value_props': [
            ('Underwriting-grade rent projections', "When you need realistic rent estimates for purchase financing or refinance applications, we provide them — based on current submarket comparables, not aspirational pricing."),
            ('Closing-coordinated lease-up', "We engage with your client immediately at closing — sometimes earlier in interim occupancy where permitted. Faster lease-up means faster cash flow, which means cleaner debt service from month one."),
            ('Cash flow predictability for refinancing', "Lenders refinancing investor-owned condos want to see clean rent rolls, predictable operations, and minimal vacancy. CentreKey clients refinance more easily because their operations are documented and consistent."),
            ('Year-end documentation', "Your clients\u2019 accountants get organized, complete year-end statements without last-minute scrambling. Better tax outcomes, better B-and-I underwriting on future purchases."),
            ('Repeat-purchase relationship', "Investors whose first unit performs operationally come back for the second, third, fourth. We're directly aligned with your repeat-purchase thesis — the cleaner first-year experience predicts the next financing conversation."),
            ('Confidential referral protection', "Referral relationships are protected. We track introductions, communicate transparently about progress, and don't poach to a different agent for future financing needs."),
        ],
        'partnership_steps': [
            ('Pre-purchase consultation', 'When you have a client considering an investor purchase, we can provide a rental viability read on the specific unit — useful input before submitting financing.'),
            ('Closing-day activation', "When your client closes, we activate. Your client moves from financing to operating cash flow with minimal lag, a clean operational story, and a predictable monthly statement."),
            ('Ongoing performance', 'As your client holds and operates the unit, we manage. Predictable rent collection, transparent reporting, professional tenant management. Your client experiences the investment thesis they were sold.'),
            ('Refinance support', "When your client refinances or pulls equity, we provide the documentation lenders need — clean rent rolls, vacancy history, net operating income — without last-minute reconstruction."),
            ('Repeat purchase facilitation', "When your client is ready for the next property, we provide rental projections for the new candidate, coordinated post-closing operations, and the same trusted partnership across the growing portfolio."),
        ],
        'cta_h2': "Let's protect your client's investment thesis.",
        'cta_p': "Mortgage agents and CentreKey are operationally aligned: we both succeed when your borrower's investment performs as projected. A short conversation usually surfaces specific clients where partnership would matter.",
    },
]


def render_b2b(p):
    vp_html = '\n        '.join(
        f'<div class="value-prop">\n          <div class="value-prop-num">— {i+1:02d}</div>\n          <h3>{title}</h3>\n          <p>{body}</p>\n        </div>'
        for i, (title, body) in enumerate(p['value_props'])
    )
    steps_html = '\n        '.join(
        f'<div class="partner-step">\n          <div class="partner-step-num">{i+1:02d}</div>\n          <div class="partner-step-content">\n            <h3>{title}</h3>\n            <p>{body}</p>\n          </div>\n        </div>'
        for i, (title, body) in enumerate(p['partnership_steps'])
    )

    body = f'''
    <section class="hero hero--light">
      <div class="hero-content">
        <span class="eyebrow reveal" style="color: var(--accent);">{p['eyebrow']}</span>
        <h1 class="display-lg reveal reveal-delay-1" style="color: var(--ink);">{p['hero_h1']}</h1>
        <p class="hero-sub reveal reveal-delay-2" style="color: var(--graphite); max-width: 60ch;">{p['hero_lead']}</p>
        <div class="hero-actions reveal reveal-delay-3">
          <a href="../contact.html" class="btn btn--accent btn--lg">Start a Conversation <span class="btn-arrow" aria-hidden="true">→</span></a>
          <a href="#how-it-works" class="btn btn--ghost btn--lg">How partnership works</a>
        </div>
      </div>
    </section>

    <section>
      <div class="container">
        <div class="section-head reveal">
          <span class="eyebrow">What you get</span>
          <h2 class="display-md">Why {p['audience'].lower()} partner with CentreKey.</h2>
          <p class="lead">Every value proposition below is specific to your work with investor-owned condo units in the GTA — not generic property management talking points.</p>
        </div>
        <div class="value-prop-grid reveal">
        {vp_html}
        </div>
      </div>
    </section>

    <section id="how-it-works" class="bg-paper">
      <div class="container">
        <div class="section-head reveal">
          <span class="eyebrow">How partnership works</span>
          <h2 class="display-md">Five-stage partnership.</h2>
          <p class="lead">A repeatable working model we've refined across years of partnerships with {p['audience'].lower()} across the GTA.</p>
        </div>
        <div class="container-narrow reveal" style="padding: 0;">
        {steps_html}
        </div>
      </div>
    </section>

    <section style="background: var(--ink); color: var(--white);">
      <div class="container">
        <div class="cta-panel-inner">
          <div>
            <span class="eyebrow">Partnership inquiry</span>
            <h2 style="color: var(--white); font-size: clamp(2rem, 4vw, 3.5rem); font-weight: 300; letter-spacing: -0.025em; margin-top: 1rem;">{p['cta_h2']}</h2>
            <p style="color: rgba(255,255,255,0.75); font-size: 1.125rem; line-height: 1.55; max-width: 56ch; margin-top: 1.5rem;">{p['cta_p']}</p>
          </div>
          <div class="cta-panel-actions">
            <a href="../contact.html" class="btn btn--accent btn--lg">Contact CentreKey <span class="btn-arrow" aria-hidden="true">→</span></a>
          </div>
        </div>
      </div>
    </section>
'''
    return body


# ============== TENANTS PAGE ==============

TENANTS_STYLES = '''.faq-list { margin-top: 4rem; max-width: 800px; margin-left: auto; margin-right: auto; }
    .faq-item { border-top: 1px solid var(--fog); padding: 2rem 0; }
    .faq-item:last-child { border-bottom: 1px solid var(--fog); }
    .faq-q { font-family: var(--font-display); font-size: 1.375rem; font-weight: 400; color: var(--ink); margin-bottom: 0.75rem; line-height: 1.3; }
    .faq-a { color: var(--graphite); line-height: 1.7; max-width: 65ch; }
    .faq-a p + p { margin-top: 1rem; }'''

TENANT_FAQ = [
    ('How do I report a maintenance issue?',
     'Send a message via the tenant portal at any time, or email <a href="mailto:tenants@centrekey.com">tenants@centrekey.com</a>. For urgent issues — active leak, no heat, electrical safety, or any after-hours emergency — call our 24/7 line at <a href="tel:+14165550000">(416) 555-0000</a>. We respond to non-urgent maintenance requests within one business day and dispatch for urgent issues immediately.'),
    ('When and how do I pay rent?',
     'Rent is due on the date specified in your lease — typically the 1st of each month. We accept payment by pre-authorized debit (recommended), e-transfer to <a href="mailto:rent@centrekey.com">rent@centrekey.com</a>, or certified cheque. Cash is not accepted. If your lease specifies a different arrangement, follow your lease.'),
    ('I need to give notice that I\'m moving out. What do I do?',
     '<p>For a month-to-month tenancy, Ontario law requires <strong>60 days written notice</strong> ending on the last day of a rental period. Use Form N9 (available from the Landlord and Tenant Board) and email or hand-deliver it to us.</p><p>For a fixed-term lease, your notice can\'t end before the lease term expires — but you can still give notice up to 60 days before the end. We can help walk through your specific situation.</p>'),
    ('Can I have a pet?',
     "Pet policy depends on the building. Ontario law generally protects tenants' right to have pets, but condo corporation rules can apply additional restrictions on type, breed, or weight. Check your lease for the specific pet clause and the building's rules. Inform us before bringing a new pet into the unit so we can confirm compliance and ensure proper documentation."),
    ('My lease is up for renewal — what happens?',
     'In Ontario, when a fixed-term lease expires, the tenancy automatically continues on a month-to-month basis under the same terms — you don\'t need to sign anything to stay. We\'ll typically reach out 60-90 days before lease expiry to discuss whether you\'d like to sign a new fixed-term lease (sometimes with a rent adjustment) or continue month-to-month.'),
    ('What\'s included in my rent?',
     'It depends on your specific lease. In most CentreKey-managed Toronto condos, rent includes water and heat (the condo corporation handles these), but electricity is typically the tenant\'s responsibility. Internet and cable are almost always tenant-arranged. Check your lease for the precise breakdown.'),
    ('I\'ve received a notice from the condo corporation. What should I do?',
     'Forward it to us at <a href="mailto:tenants@centrekey.com">tenants@centrekey.com</a> as soon as possible. Most condo corporation notices (move-in coordination, building access, rule reminders) require a response. We\'ll handle it on your behalf and let you know if any action is required from you directly.'),
    ('Do I need tenant insurance?',
     'Your lease very likely requires it, and we strongly recommend it regardless. Tenant insurance covers your personal belongings, your liability if you accidentally cause damage, and additional living expenses if your unit becomes uninhabitable. Coverage is widely available for $25-40/month from major Canadian insurers. We verify proof of insurance at move-in and annually.'),
    ('My rent is late — what should I do?',
     'Contact us as soon as you know there\'s an issue, ideally before the rent is due. We\'ll work with you to understand the situation and find a workable path. Communication early is significantly better than silence — Ontario\'s formal process for non-payment moves quickly once it starts.'),
    ('I\'d like to break my lease early. Is that possible?',
     "<p>Ending a fixed-term lease early requires either: (1) the landlord's agreement to end the tenancy mutually (Form N11), (2) finding a tenant to assign or sublet your lease to, or (3) using one of the limited cause-based termination grounds in the RTA.</p><p>Talk to us. Most situations have a workable resolution. Sublets and assignments are often possible with our coordination — and we generally don't unreasonably refuse them.</p>"),
    ('How do I update my contact information?',
     "Email us at <a href=\"mailto:tenants@centrekey.com\">tenants@centrekey.com</a> with your updated phone, email, or emergency contact details. Keeping this current matters — when there's a building emergency or scheduled maintenance, we need to be able to reach you."),
    ('Who do I contact for an after-hours emergency?',
     'Call our 24/7 emergency line at <a href="tel:+14165550000">(416) 555-0000</a>. For active life-safety situations (fire, gas leak, medical), call 911 first. For active leaks, no heat in winter, electrical safety issues, or anything else that can\'t wait until business hours, our emergency line is staffed and we will dispatch immediately.'),
]


def render_tenants():
    faq_html = '\n        '.join(
        f'<div class="faq-item">\n          <h3 class="faq-q">{q}</h3>\n          <div class="faq-a">{a if a.startswith("<p>") else f"<p>{a}</p>"}</div>\n        </div>'
        for q, a in TENANT_FAQ
    )
    body = f'''
    <section class="hero hero--light">
      <div class="hero-content">
        <span class="eyebrow reveal" style="color: var(--accent);">For tenants</span>
        <h1 class="display-lg reveal reveal-delay-1" style="color: var(--ink);">Living in a CentreKey-managed unit?<br><em>Here\'s what you need.</em></h1>
        <p class="hero-sub reveal reveal-delay-2" style="color: var(--graphite); max-width: 60ch;">Whether you\'re reporting a repair, planning to renew, or wondering about a building rule — most answers are below. For anything else, we\'re a message or call away.</p>
        <div class="hero-actions reveal reveal-delay-3">
          <a href="mailto:tenants@centrekey.com" class="btn btn--accent btn--lg">Email Us <span class="btn-arrow" aria-hidden="true">→</span></a>
          <a href="tel:+14165550000" class="btn btn--ghost btn--lg">24/7 Emergency Line</a>
        </div>
      </div>
    </section>

    <section>
      <div class="container">
        <div class="section-head section-head--center reveal">
          <span class="eyebrow">Frequently asked</span>
          <h2 class="display-md">Tenant FAQ.</h2>
          <p class="lead">Common questions, with direct answers. If yours isn\'t here, email us at <a href="mailto:tenants@centrekey.com">tenants@centrekey.com</a> — we usually respond within one business day.</p>
        </div>
        <div class="faq-list reveal">
        {faq_html}
        </div>
      </div>
    </section>

    <section class="bg-paper">
      <div class="container">
        <div class="section-head section-head--center reveal">
          <span class="eyebrow">For emergencies</span>
          <h2 class="display-md">When something can\'t wait.</h2>
          <p class="lead" style="margin: 0 auto;">Active leaks, no heat in winter, electrical safety issues, or any other after-hours emergency: call our 24/7 emergency line. For life-safety situations (fire, gas leak, medical), call 911 first.</p>
        </div>
        <div style="text-align: center; margin-top: 3rem;" class="reveal">
          <a href="tel:+14165550000" style="font-family: var(--font-display); font-size: clamp(2rem, 4vw, 3rem); color: var(--accent); font-weight: 300; letter-spacing: -0.02em;">(416) 555-0000</a>
          <p style="font-size: 0.9375rem; color: var(--ash); margin-top: 0.75rem;">Available 24 hours a day, 365 days a year.</p>
        </div>
      </div>
    </section>
'''
    return body


# ============== CAREERS PAGE ==============

CAREERS_STYLES = '''.role-list { margin-top: 3rem; }
    .role-card { padding: 2.5rem 0; border-top: 1px solid var(--fog); display: grid; grid-template-columns: 220px 1fr auto; gap: 2.5rem; align-items: flex-start; }
    .role-card:last-child { border-bottom: 1px solid var(--fog); }
    .role-card-meta { font-size: 0.8125rem; color: var(--ash); letter-spacing: 0.04em; }
    .role-card-meta div { margin-bottom: 0.25rem; }
    .role-card h3 { font-family: var(--font-display); font-size: 1.625rem; font-weight: 400; color: var(--ink); margin-bottom: 0.75rem; }
    .role-card p { color: var(--graphite); line-height: 1.65; margin: 0; max-width: 60ch; }
    .role-card .btn { white-space: nowrap; }
    @media (max-width: 768px) { .role-card { grid-template-columns: 1fr; gap: 1rem; } }
    .culture-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(240px, 1fr)); gap: 1px; background: var(--fog); border: 1px solid var(--fog); margin-top: 4rem; }
    .culture-card { background: var(--white); padding: 2rem 1.75rem; }
    .culture-card-num { font-family: var(--font-ui); font-size: 0.75rem; letter-spacing: 0.18em; text-transform: uppercase; color: var(--accent); margin-bottom: 0.75rem; }
    .culture-card h3 { font-family: var(--font-display); font-size: 1.375rem; font-weight: 400; color: var(--ink); line-height: 1.25; margin-bottom: 0.5rem; }
    .culture-card p { color: var(--graphite); font-size: 0.9375rem; line-height: 1.6; margin: 0; }'''

ROLES = [
    ('Client Experience Specialist', 'Toronto · Full-Time · Hybrid',
     "Own the relationship with a portfolio of CentreKey owners across the GTA. Day-to-day account management, performance reviews, paralegal coordination, escalation handling. The kind of role where being meticulous matters more than being loud."),
    ('Maintenance Coordinator', 'Toronto · Full-Time · Office',
     "Triage and dispatch maintenance requests across the portfolio, manage vendor relationships, handle 24/7 emergency rotation. Strong systems thinking and unflappable customer service required. Property management experience helpful but not essential."),
    ('Senior Property Specialist', 'Toronto · Full-Time · Hybrid',
     "Lead high-touch owner accounts and complex tenant matters. LTB representation experience strongly preferred. The role is about doing operational work at a level most managers don't reach — and being trusted by owners with their largest investments."),
    ('Marketing & Brand Lead', 'Toronto · Full-Time · Hybrid',
     "Build CentreKey's brand presence across the GTA — content, partnerships, agent education, owner acquisition. We're early enough that the right person can shape the function and define what professional property management marketing looks like."),
    ('Bilingual Client Experience Specialist (EN/FR)', 'Toronto · Full-Time · Hybrid',
     "Same scope as our Client Experience Specialist role, with French fluency to support our growing French-speaking owner base. Ontario French at a professional level required; Quebec/European French welcomed."),
]

CULTURE = [
    ('Calm under pressure', "Property management is a 24/7 business. The work rewards people who stay measured when others escalate — and who treat 'urgent' and 'important' as two different things."),
    ('Procedurally exact', "The difference between winning and losing at the LTB is often a date, a form, or a calculation. We respect detail. Sloppy work creates expensive problems for owners."),
    ('Owner-aligned', "We treat every unit as if it were our own investment. When the math points one way and the easy answer points another, we tell owners the truth."),
    ('Continuously learning', "Ontario property law changes. The market changes. Buildings change. We invest in keeping our team current — paralegal training, market briefings, regular case reviews."),
    ('Compensated fairly', "Property management is undervalued labour in many places. We pay market-leading wages for the GTA, plus performance-based bonuses tied to portfolio outcomes. We hire fewer people and pay them better."),
    ('Hybrid-flexible', "Most roles are hybrid — three days in office, two flexible. The work requires real human coordination some of the time and deep focus other times. We design around both."),
]


def render_careers():
    roles_html = '\n        '.join(
        f'<div class="role-card">\n          <div class="role-card-meta">{meta.replace(" · ", "<br>")}</div>\n          <div>\n            <h3>{title}</h3>\n            <p>{desc}</p>\n          </div>\n          <a href="mailto:careers@centrekey.com?subject=Application%3A%20{title.replace(" ", "%20")}" class="btn btn--outline">Apply</a>\n        </div>'
        for title, meta, desc in ROLES
    )
    culture_html = '\n        '.join(
        f'<div class="culture-card">\n          <div class="culture-card-num">— {i+1:02d}</div>\n          <h3>{title}</h3>\n          <p>{desc}</p>\n        </div>'
        for i, (title, desc) in enumerate(CULTURE)
    )

    body = f'''
    <section class="hero hero--light">
      <div class="hero-content">
        <span class="eyebrow reveal" style="color: var(--accent);">Careers at CentreKey</span>
        <h1 class="display-lg reveal reveal-delay-1" style="color: var(--ink);">Help build the GTA\'s most trusted condo property manager.<br><em>From the inside.</em></h1>
        <p class="hero-sub reveal reveal-delay-2" style="color: var(--graphite); max-width: 60ch;">CentreKey is small, focused, and growing. We\'re building the kind of property management firm we wish existed for our own units. If that resonates — if you take pride in operational craft and you want to work with people who do the same — we want to hear from you.</p>
        <div class="hero-actions reveal reveal-delay-3">
          <a href="#openings" class="btn btn--accent btn--lg">Open Roles <span class="btn-arrow" aria-hidden="true">→</span></a>
          <a href="mailto:careers@centrekey.com" class="btn btn--ghost btn--lg">Send your r\u00e9sum\u00e9</a>
        </div>
      </div>
    </section>

    <section id="openings">
      <div class="container">
        <div class="section-head reveal">
          <span class="eyebrow">Open positions</span>
          <h2 class="display-md">Currently hiring.</h2>
          <p class="lead">Five active roles across operations, client services, and brand. We hire selectively — interviews are thorough, decisions take a few weeks, and successful candidates know they joined a team that picked them carefully.</p>
        </div>
        <div class="role-list reveal">
        {roles_html}
        </div>
      </div>
    </section>

    <section class="bg-paper">
      <div class="container">
        <div class="section-head reveal">
          <span class="eyebrow">How we work</span>
          <h2 class="display-md">What it\'s like inside.</h2>
          <p class="lead">Six things that shape day-to-day at CentreKey.</p>
        </div>
        <div class="culture-grid reveal">
        {culture_html}
        </div>
      </div>
    </section>

    <section style="background: var(--ink); color: var(--white);">
      <div class="container">
        <div class="cta-panel-inner">
          <div>
            <span class="eyebrow">Don\'t see the right role?</span>
            <h2 style="color: var(--white); font-size: clamp(2rem, 4vw, 3.5rem); font-weight: 300; letter-spacing: -0.025em; margin-top: 1rem;">We\'re always interested in talented people.</h2>
            <p style="color: rgba(255,255,255,0.75); font-size: 1.125rem; line-height: 1.55; max-width: 56ch; margin-top: 1.5rem;">Send a r\u00e9sum\u00e9 and a paragraph about what you\'d want to work on. We read every introduction.</p>
          </div>
          <div class="cta-panel-actions">
            <a href="mailto:careers@centrekey.com" class="btn btn--accent btn--lg">careers@centrekey.com <span class="btn-arrow" aria-hidden="true">→</span></a>
          </div>
        </div>
      </div>
    </section>
'''
    return body


# ============== TESTIMONIALS PAGE ==============

TESTIMONIALS_STYLES = '''.testimonial-video-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(420px, 1fr)); gap: 2rem; margin-top: 4rem; }
    .testimonial-video { aspect-ratio: 16 / 9; background: var(--ink); position: relative; overflow: hidden; }
    .testimonial-video img { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; opacity: 0.55; }
    .testimonial-video-play { position: absolute; left: 50%; top: 50%; transform: translate(-50%, -50%); width: 76px; height: 76px; border-radius: 50%; background: var(--white); display: flex; align-items: center; justify-content: center; cursor: pointer; transition: transform 0.3s; z-index: 2; }
    .testimonial-video-play:hover { transform: translate(-50%, -50%) scale(1.08); }
    .testimonial-video-play::after { content: ''; width: 0; height: 0; border-left: 16px solid var(--ink); border-top: 11px solid transparent; border-bottom: 11px solid transparent; margin-left: 4px; }
    .testimonial-video-caption { position: absolute; bottom: 1.5rem; left: 1.5rem; right: 1.5rem; z-index: 2; color: var(--white); }
    .testimonial-video-caption-quote { font-family: var(--font-display); font-size: 1.125rem; font-weight: 400; line-height: 1.35; margin-bottom: 0.5rem; }
    .testimonial-video-caption-meta { font-size: 0.75rem; color: rgba(255,255,255,0.7); letter-spacing: 0.06em; text-transform: uppercase; }
    .text-testimonial { padding: 3rem 2.5rem; background: var(--paper); border-left: 3px solid var(--accent); margin-bottom: 1.25rem; }
    .text-testimonial-quote { font-family: var(--font-display); font-size: 1.375rem; font-weight: 400; line-height: 1.45; color: var(--ink); margin-bottom: 1.5rem; }
    .text-testimonial-attr { font-size: 0.875rem; color: var(--ash); }
    .text-testimonial-attr strong { display: block; color: var(--ink); font-family: var(--font-display); font-size: 1rem; font-weight: 500; margin-bottom: 0.125rem; }'''

VIDEO_TESTIMONIALS = [
    ("After eight years, switching was the easiest decision I made this year.", "Owner — King West", '2:48', 601),
    ("CentreKey turned my Liberty Village unit into the highest-yielding asset in my portfolio.", "Owner — Liberty Village", '3:14', 602),
    ("My old manager called me at 2 a.m. CentreKey calls me with a quarterly summary.", "Owner — Yonge & Finch", '2:55', 603),
    ("As a realtor, I refer every condo client. Their first investment finally works.", "Realtor — Toronto Centre", '2:32', 604),
]

TEXT_TESTIMONIALS = [
    ('Quarterly reviews changed how I think about the unit.',
     "I\u2019d owned a Yonge corridor condo for six years before switching to CentreKey. The quarterly performance review on its own \u2014 actual yield, market benchmarks, what to think about for renewal \u2014 is something I never got from my previous manager. It changed how I treat the asset.",
     'A.K.', 'Owner, North York'),
    ('Paralegal access actually mattered.',
     "I had a non-payment situation and my prior manager was suggesting I just absorb it. CentreKey\u2019s paralegal walked me through the LTB process, made sure the N4 was airtight, and we recovered the full arrears. The fee paid for itself many times over in that one matter.",
     'D.S.', 'Owner, Mississauga'),
    ('Transparent reporting is the thing.',
     "Every dollar in, every dollar out, photo-documented work orders, the lease and addenda all in the portal. I check it like I check my brokerage statements \u2014 anytime I want, no email back-and-forth required.",
     'M.R.', 'Owner, Etobicoke'),
    ('They priced our renewal smarter than we would have.',
     "We were going to take the full guideline increase and CentreKey recommended holding rent flat for a strong tenant. Two years later, that tenant is still there. Our cash flow is better than the alternative scenario would have produced.",
     'J.L.', 'Owner, Yorkville'),
    ('Our realtor referrals come back happier.',
     "I send investor clients to CentreKey now. The clients who used to call me complaining about their previous manager don\u2019t call \u2014 and they buy again sooner because their first unit is actually performing.",
     'C.P.', 'Realtor, Toronto Central'),
    ('The 24/7 line is the underrated feature.',
     "Active leak, 11 p.m. on a Sunday. I get a text 30 minutes later that the contractor is on site. Twenty minutes after that, leak stopped. I went back to dinner. That\u2019s what I\u2019m paying for.",
     'S.B.', 'Owner, Liberty Village'),
]


def render_testimonials():
    video_html = '\n        '.join(
        f'<div class="testimonial-video">\n          <img src="https://image.pollinations.ai/prompt/Toronto%20condo%20owner%20professional%20mature%20smiling%20documentary%20portrait%20interview%20bright%20modern%20condo%20interior%20skyline%20warm%20cinematic%20daylight%20premium%20editorial?width=1280&height=720&nologo=true&seed={seed}" alt="Owner testimonial">\n          <div class="testimonial-video-play" aria-label="Play testimonial"></div>\n          <div class="testimonial-video-caption">\n            <div class="testimonial-video-caption-quote">"{quote}"</div>\n            <div class="testimonial-video-caption-meta">{meta} · {duration}</div>\n          </div>\n        </div>'
        for quote, meta, duration, seed in VIDEO_TESTIMONIALS
    )
    text_html = '\n        '.join(
        f'<article class="text-testimonial">\n          <div class="text-testimonial-quote">"{quote}"</div>\n          <p class="text-testimonial-attr"><strong>— {title}</strong>{name}, {role}</p>\n        </article>'
        for title, quote, name, role in TEXT_TESTIMONIALS
    )

    body = f'''
    <section class="hero hero--light">
      <div class="hero-content">
        <span class="eyebrow reveal" style="color: var(--accent);">Owner testimonials</span>
        <h1 class="display-lg reveal reveal-delay-1" style="color: var(--ink);">Real owners.<br><em>Real performance.</em></h1>
        <p class="hero-sub reveal reveal-delay-2" style="color: var(--graphite); max-width: 60ch;">The most credible thing we can show you isn\'t a marketing claim \u2014 it\'s the experience of owners who switched to CentreKey and stayed.</p>
      </div>
    </section>

    <section>
      <div class="container">
        <div class="section-head reveal">
          <span class="eyebrow">In their own words</span>
          <h2 class="display-md">Owner stories on video.</h2>
          <p class="lead">Short, unscripted conversations with CentreKey owners. Recorded in 2026 in their own units, on the buildings they own in. No actors, no scripts.</p>
        </div>
        <div class="testimonial-video-grid reveal">
        {video_html}
        </div>
        <p style="margin-top: 2rem; font-size: 0.875rem; color: var(--ash); text-align: center;" class="reveal">— Video testimonials launching Q2 2026.</p>
      </div>
    </section>

    <section class="bg-paper">
      <div class="container">
        <div class="section-head reveal">
          <span class="eyebrow">Written testimonials</span>
          <h2 class="display-md">From owner reviews and quarterly conversations.</h2>
          <p class="lead">Recurring themes from CentreKey owners across the GTA, with permission to share.</p>
        </div>
        <div class="container-narrow reveal" style="padding: 0;">
        {text_html}
        </div>
      </div>
    </section>

    <section style="background: var(--ink); color: var(--white);">
      <div class="container">
        <div class="cta-panel-inner">
          <div>
            <span class="eyebrow">See your unit in this story.</span>
            <h2 style="color: var(--white); font-size: clamp(2rem, 4vw, 3.5rem); font-weight: 300; letter-spacing: -0.025em; margin-top: 1rem;">Get a free evaluation today.</h2>
            <p style="color: rgba(255,255,255,0.75); font-size: 1.125rem; line-height: 1.55; max-width: 56ch; margin-top: 1.5rem;">No obligation, no sales pressure. We\'ll model what your unit could earn against current submarket comparables and walk you through the math.</p>
          </div>
          <div class="cta-panel-actions">
            <a href="owners.html#evaluation" class="btn btn--accent btn--lg">Request Free Evaluation <span class="btn-arrow" aria-hidden="true">→</span></a>
          </div>
        </div>
      </div>
    </section>
'''
    return body


def main():
    # B2B pages
    for p in B2B_PAGES:
        body = render_b2b(p)
        page_path = f"{p['slug']}.html"
        html = page_shell(p['page_title'], p['description'], page_path, body, extra_styles=B2B_STYLES)
        write_page(page_path, html)
        print(f'  ✓ {page_path}')

    # Tenants
    body = render_tenants()
    html = page_shell(
        'For Tenants',
        'CentreKey tenant resources \u2014 maintenance reporting, rent payment, lease questions, and 24/7 emergency contact.',
        'tenants.html', body, extra_styles=TENANTS_STYLES
    )
    write_page('tenants.html', html)
    print('  ✓ tenants.html')

    # Careers
    body = render_careers()
    html = page_shell(
        'Careers',
        "Open roles at CentreKey \u2014 client experience, maintenance coordination, paralegal services, marketing. Build the GTA's most trusted condo property management firm.",
        'careers.html', body, extra_styles=CAREERS_STYLES
    )
    write_page('careers.html', html)
    print('  ✓ careers.html')

    # Testimonials
    body = render_testimonials()
    html = page_shell(
        'Owner Testimonials',
        'CentreKey owner testimonials \u2014 video and written stories from real owners about real units across the GTA.',
        'testimonials.html', body, extra_styles=TESTIMONIALS_STYLES
    )
    write_page('testimonials.html', html)
    print('  ✓ testimonials.html')


if __name__ == '__main__':
    main()
