#!/usr/bin/env python3
"""Build the static, multi-page SEOVijay preview."""

from html import escape
import argparse
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1] / "site"

SERVICES = [
    {
        "slug": "complete-seo",
        "title": "Complete SEO Services",
        "group": "SEO strategy",
        "intro": "A joined-up plan for organic search. I look at your market, site, content and available resources before setting priorities.",
        "fit": "Businesses with scattered SEO activity or no clear order of work.",
        "problem": "When technical, content and authority tasks are handled separately, it is hard to know what should happen first.",
        "deliverables": ["Business and audience research", "Keyword and search-intent map", "Competitor and website review", "Prioritised roadmap and reporting"],
        "faq": "Content writing or implementation volume depends on the agreed scope and your team's capacity.",
    },
    {
        "slug": "technical-seo",
        "title": "Technical SEO",
        "group": "SEO foundations",
        "intro": "Make it easier for search engines to reach, understand and index the pages that matter to your business.",
        "fit": "Sites with indexing issues, technical debt, performance problems or a planned migration.",
        "problem": "Important pages can be difficult to crawl, duplicated, slow or disconnected from the site structure.",
        "deliverables": ["Crawl and indexation review", "Sitemaps, robots and canonical checks", "Redirect and site-structure review", "Prioritised fixes for your developer"],
        "faq": "I make changes where access and scope allow. Otherwise, I provide clear implementation notes for your developer.",
    },
    {
        "slug": "on-page-seo",
        "title": "On-Page SEO",
        "group": "SEO foundations",
        "intro": "Give each important page a clear purpose and make sure it answers the right search intent.",
        "fit": "Businesses with useful pages that are hard to understand, poorly connected or underperforming.",
        "problem": "Mixed intent, vague headings and weak internal links can make a page less useful to visitors and search engines.",
        "deliverables": ["Keyword-to-page mapping", "Title, description and heading recommendations", "Internal-link improvements", "Content and image optimisation notes"],
        "faq": "Priority pages are agreed first. The number of pages rewritten depends on the engagement scope.",
    },
    {
        "slug": "link-building",
        "title": "Off-Page SEO and Link Building",
        "group": "SEO strategy",
        "intro": "Build relevant authority through useful work, credible mentions and relationships. No spam packages or guaranteed links.",
        "fit": "Businesses with sound site foundations that need a thoughtful authority plan.",
        "problem": "A site may have fewer relevant references than established competitors in the same market.",
        "deliverables": ["Link and brand-mention review", "Relevant outreach opportunities", "Ideas for useful, linkable resources", "Transparent tracking of outreach activity"],
        "faq": "No. Publishers decide what they reference. I do not promise links or use link schemes.",
    },
    {
        "slug": "content-seo",
        "title": "Content SEO and Content Marketing",
        "group": "Content",
        "intro": "Plan pages and articles around real customer questions, useful expertise and clear next steps.",
        "fit": "Teams publishing without a clear search purpose or needing to improve existing content.",
        "problem": "Random topics, overlapping pages and outdated information waste effort and confuse visitors.",
        "deliverables": ["Topic and intent research", "Content briefs and page maps", "Editorial planning", "Refresh and internal-link recommendations"],
        "faq": "Writing and publishing are included only when agreed. You review and approve factual content.",
    },
    {
        "slug": "local-seo",
        "title": "Local SEO",
        "group": "Local search",
        "intro": "Help eligible local and service-area businesses become easier to find and contact in nearby searches.",
        "fit": "Businesses with a genuine local presence or eligible service-area profile.",
        "problem": "Incomplete local information and weak service pages can make it harder for customers to assess a nearby option.",
        "deliverables": ["Local search-intent research", "Location and service-page recommendations", "Citation and information consistency review", "Review response and measurement guidance"],
        "faq": "No. Local results are influenced by relevance, distance and prominence. A consultant cannot control distance or guarantee a Maps position.",
    },
    {
        "slug": "google-business-profile",
        "title": "Google Business Profile Optimisation",
        "group": "Local search",
        "intro": "Keep an eligible business profile accurate, complete and useful to people deciding whom to contact.",
        "fit": "Eligible storefront and service-area businesses with a profile to claim, verify or improve.",
        "problem": "Incorrect categories, hours, services or contact details can leave customers unsure and cause avoidable problems.",
        "deliverables": ["Eligibility and profile review", "Category and service recommendations", "Business information and media checklist", "Post and review-response guidance"],
        "faq": "Never. Reviews must come from genuine customers. I do not create fake addresses or keyword-stuffed business names.",
    },
    {
        "slug": "ai-seo",
        "title": "AI SEO",
        "group": "AI search",
        "intro": "Make your website information easier to understand across conventional search and AI-assisted discovery.",
        "fit": "Businesses that want to prepare their content and brand information for changing search experiences.",
        "problem": "Unclear brand facts, thin pages and weak foundations make trustworthy information harder to interpret.",
        "deliverables": ["Technical and content readiness review", "Brand and entity clarity recommendations", "Useful page structure and topical coverage", "Measurement plan with stated limits"],
        "faq": "It builds on sound SEO. No special file, schema type or content format guarantees AI visibility.",
    },
    {
        "slug": "geo",
        "title": "Generative Engine Optimisation",
        "group": "AI search",
        "intro": "Improve the clarity and credibility of information that generative search systems may use when answering questions.",
        "fit": "Brands with genuine expertise and useful information to make easier to verify and understand.",
        "problem": "Sparse, inconsistent or unsupported brand information offers little useful context for people or answer systems.",
        "deliverables": ["Brand and source consistency review", "Original-value and topical coverage plan", "Clear, structured content recommendations", "Realistic visibility measurement guidance"],
        "faq": "No. Generative systems choose sources independently, and citation behaviour varies by platform and query.",
    },
    {
        "slug": "aeo",
        "title": "Answer Engine Optimisation",
        "group": "AI search",
        "intro": "Answer real customer questions plainly, accurately and with enough context to be useful.",
        "fit": "Sites where customers need clear explanations before comparing services or making contact.",
        "problem": "Useful answers are often missing, buried or separated from their supporting evidence.",
        "deliverables": ["Question and intent research", "Concise answer and heading recommendations", "Useful FAQ planning where appropriate", "Supporting context and internal-link guidance"],
        "faq": "No. Clear answers help visitors, but do not guarantee a special search feature or AI citation.",
    },
    {
        "slug": "ai-visibility-monitoring",
        "title": "AI Brand Visibility and Citation Monitoring",
        "group": "AI search",
        "intro": "Keep a repeatable record of how supported AI search platforms mention a brand and its sources.",
        "fit": "Teams that want to observe AI answers and understand the limits of available monitoring.",
        "problem": "One-off checks are difficult to compare and can overstate what a platform sample represents.",
        "deliverables": ["Agreed prompt set", "Mentions and source tracking where available", "Platform coverage and date notes", "Interpretation with sampling limitations"],
        "faq": "No. Answers change by platform, user, time and prompt. Monitoring is a sample, not a complete record.",
    },
    {
        "slug": "social-media-marketing",
        "title": "Social Media Marketing",
        "group": "Digital support",
        "intro": "Plan useful social content that supports your brand and wider marketing goals.",
        "fit": "Businesses that need a consistent, audience-aware social plan.",
        "problem": "Unplanned posting can consume time without a clear role in the wider marketing mix.",
        "deliverables": ["Channel and audience planning", "Content calendar", "Creative direction", "Reporting aligned to agreed goals"],
        "faq": "Channels and publishing volume are agreed for each engagement. Paid media spend is separate.",
    },
    {
        "slug": "google-ads",
        "title": "Google Ads and Paid Advertising",
        "group": "Digital support",
        "intro": "Plan paid campaigns around clear business actions and report paid outcomes separately from organic search.",
        "fit": "Businesses ready to define a budget, audience, landing page and conversion action.",
        "problem": "Unclear goals or incomplete tracking make it difficult to understand whether spend is useful.",
        "deliverables": ["Keyword and audience research", "Campaign and ad structure", "Landing-page alignment", "Conversion tracking and optimisation plan"],
        "faq": "No. Ad spend is paid to the advertising platform and is not included in consulting fees.",
    },
    {
        "slug": "audit-and-conversion",
        "title": "Website SEO Audit and Conversion Review",
        "group": "Audits",
        "intro": "Review search foundations and the path from landing on a page to making an enquiry.",
        "fit": "Sites with technical questions, traffic but few enquiries, or a redesign under consideration.",
        "problem": "A site can attract visitors but make the next useful action difficult to find or complete.",
        "deliverables": ["Technical and content review", "Usability and conversion-path review", "Forms and calls-to-action assessment", "Prioritised, evidence-based recommendations"],
        "faq": "Testing depends on having enough traffic and a suitable measurement setup. The audit itself does not imply a guaranteed result.",
    },
    {
        "slug": "ecommerce-seo",
        "title": "E-commerce SEO",
        "group": "SEO strategy",
        "intro": "Help shoppers and search engines make sense of product and category pages without creating crawl waste.",
        "fit": "Online stores with growing catalogues, duplicate filters or product pages that need clearer information.",
        "problem": "Faceted navigation, thin product content and weak category structure can hide useful pages.",
        "deliverables": ["Category and product-page review", "Crawl and filter recommendations", "Internal-link and content planning", "Structured data checks where appropriate"],
        "faq": "Platform work is scoped after reviewing your store and its technical constraints.",
    },
]

SERVICE_GROUPS = [
    ("SEO foundations", ["technical-seo", "on-page-seo", "complete-seo"]),
    ("Content and authority", ["content-seo", "link-building", "ecommerce-seo"]),
    ("Local search", ["local-seo", "google-business-profile"]),
    ("AI search", ["ai-seo", "geo", "aeo", "ai-visibility-monitoring"]),
    ("Digital support and audits", ["social-media-marketing", "google-ads", "audit-and-conversion"]),
]
SERVICES_BY_SLUG = {service["slug"]: service for service in SERVICES}

MAIN_PAGES = {
    "seo-services": {
        "title": "SEO Services",
        "description": "SEO services from an independent consultant: technical, on-page, local, content and search strategy.",
        "body": "SEO should start with the business problem, not a preset package. I review how people search, how your website works and what your team can implement. Then we agree the scope and order of work.",
    },
    "ai-seo-geo": {
        "title": "AI SEO and GEO",
        "description": "Understand AI SEO, GEO and answer optimisation. Practical content and technical work without promises of citations.",
        "body": "AI-assisted search is changing how people discover information. The sensible starting point remains the same: useful pages, accurate brand facts, accessible technical foundations and original expertise. I do not promise placements or citations.",
    },
    "local-seo": {
        "title": "Local SEO and Google Business Profile",
        "description": "Local SEO and Google Business Profile support for eligible businesses. Accurate information and useful local pages.",
        "body": "Local search helps people compare nearby businesses. I can review your service pages, profile information and local signals. Eligibility, relevance, distance and prominence all matter; no consultant can control a customer's distance or guarantee Maps visibility.",
    },
    "digital-marketing": {
        "title": "Digital Marketing Support",
        "description": "Selected social media and paid advertising support that complements SEO and keeps paid results distinct.",
        "body": "SEO is the core of my work. I also support selected social and paid campaigns when they fit the business goal. Paid spend, scope and measurement are agreed separately, and paid outcomes are never presented as organic SEO results.",
    },
    "about": {
        "title": "About Vijayarangan",
        "description": "Meet Vijayarangan, the independent SEO consultant behind SEOVijay in Bangalore.",
        "body": "I am Vijayarangan, the independent consultant behind SEOVijay. I work directly with clients, explain what I find in plain English and put the useful work ahead of a polished promise. I am based in Bangalore and can discuss remote projects.",
    },
    "industries": {
        "title": "Industries and fit",
        "description": "A practical conversation about whether SEO support fits your business, customers and market.",
        "body": "I do not publish a list of industries as proof or claim experience that has not been verified. Search needs depend on the audience, site and market. We can discuss your business and decide whether the work is a good fit before agreeing scope.",
    },
    "case-studies": {
        "title": "Selected Work",
        "description": "SEOVijay publishes client work only when evidence and permission are in place.",
        "body": "I only publish client stories when the work, evidence and permission are verified. No case studies or testimonials are being shown here yet. I would rather leave this page honest than fill it with sample clients or invented results.",
    },
    "blog": {
        "title": "Insights",
        "description": "Practical SEO and search visibility articles from SEOVijay.",
        "body": "I am preparing practical notes on search, local visibility and content. I will publish them when they are useful and reviewed, rather than filling this page with generic or unverified articles.",
    },
    "resources": {
        "title": "Resources",
        "description": "Practical SEO checklists and redacted example report structures from SEOVijay.",
        "body": "These resources explain how I approach the work. They are examples and templates, not client documents or performance evidence.",
    },
    "free-seo-audit": {
        "title": "Request a Free SEO Audit",
        "description": "Ask Vijayarangan for an initial website SEO review and a clear first step.",
        "body": "Send your website and the main goal you want SEO to support. I will review the context and tell you whether an initial audit or another next step is useful. A deeper review or implementation is scoped separately.",
    },
    "contact": {
        "title": "Contact SEOVijay",
        "description": "Contact independent SEO consultant Vijayarangan in Bangalore.",
        "body": "Tell me about your business, website and the question you need help with. I will read the context, ask for anything important that is missing and suggest a sensible next conversation.",
    },
}

INDUSTRY_NOTES = [
    ("Healthcare", "Accurate, reviewed service information and a clear path for patients to contact a provider."),
    ("Education", "Course and programme pages that answer practical questions across a longer decision."),
    ("Real estate", "Useful property and locality information without repetitive doorway pages."),
    ("E-commerce", "Clear category structure, product information and crawlable catalogues."),
    ("SaaS and B2B", "Problem and use-case content that supports multi-person buying decisions."),
    ("Hospitality", "Useful booking information alongside local and seasonal search needs."),
    ("Finance", "Careful, evidence-led content where accuracy and trust matter."),
    ("Manufacturing", "Specifications and product information for specialised business searches."),
    ("Automotive", "Clear service and location information for vehicle owners."),
    ("Home services", "Service-area information that reflects actual coverage and eligibility."),
]

PAGE_DETAILS = {
    "seo-services": (
        "A useful SEO plan has to fit the site and the people doing the work.",
        [
            ("Start with the baseline", "Review important pages, search data, technical access and the enquiry path before choosing tactics."),
            ("Set priorities together", "Separate urgent fixes from longer-term opportunities, and note effort, dependencies and owners."),
            ("Keep reporting practical", "Connect completed work to observed changes, state the limits of the data and agree what to do next."),
        ],
    ),
    "ai-seo-geo": (
        "Good information is still the foundation, whatever search interface someone uses.",
        [
            ("Make brand facts consistent", "Use clear, accurate descriptions of services, locations and expertise across the site."),
            ("Answer real questions", "Give useful answers with enough context and evidence for a reader to understand the subject."),
            ("Measure cautiously", "Treat AI answers as variable observations, not guaranteed placements or a complete view of visibility."),
        ],
    ),
    "local-seo": (
        "Local visibility depends on the business, its eligible presence and the information customers need.",
        [
            ("Confirm profile eligibility", "Check that the business model and location meet platform requirements before making profile changes."),
            ("Make local pages useful", "Describe the actual service and area; avoid thin near-duplicate location pages."),
            ("Help customers choose", "Keep contact details, hours and service information accurate, then measure useful actions where possible."),
        ],
    ),
    "digital-marketing": (
        "Each channel needs a clear role and reporting that does not mix unlike results.",
        [
            ("Choose the channel by goal", "Match the audience, action and available budget to the channel before planning activity."),
            ("Keep paid and organic distinct", "Report advertising spend and paid outcomes separately from organic search work."),
            ("Check the destination", "Make sure landing pages, contact routes and measurement are ready before driving more visits."),
        ],
    ),
    "about": (
        "A straightforward working relationship makes decisions and responsibilities easier to understand.",
        [
            ("Speak with the person doing the work", "Recommendations and progress come directly from Vijayarangan, not a hand-off to an unnamed team."),
            ("See the reasoning", "Findings are explained in plain language, with evidence and trade-offs rather than unexplained scores."),
            ("Agree boundaries early", "Access, approvals, implementation owners and reporting expectations are settled before work begins."),
        ],
    ),
    "industries": (
        "The right approach depends on how customers decide and what the business can substantiate.",
        [
            ("Understand the decision", "Consider the questions, risks and comparison steps a customer faces before making contact."),
            ("Check accuracy requirements", "Identify who reviews claims, service details and regulated information before publication."),
            ("Confirm practical fit", "Agree access, internal owners and capacity to implement before defining a scope."),
        ],
    ),
    "case-studies": (
        "When published work is available, a useful case study should show its context and limits.",
        [
            ("Explain the starting point", "Describe the business goal, baseline period and relevant constraints that shaped the work."),
            ("Show what changed", "Separate the actions taken from the outcomes observed and note the measurement source."),
            ("Keep attribution honest", "State what can and cannot be attributed to the work, and publish only with permission."),
        ],
    ),
    "blog": (
        "The editorial focus is practical explanation, not a stream of generic posts.",
        [
            ("Technical foundations", "Plain-language notes on crawling, indexing, site changes and how to prioritise fixes."),
            ("Local and content questions", "Guidance on accurate business information, useful service pages and real customer intent."),
            ("Search changes", "Careful explanations of AI-assisted discovery that distinguish evidence from speculation."),
        ],
    ),
    "resources": (
        "Use these materials to organise a review; they are not client evidence or a substitute for expert judgement.",
        [
            ("Adapt the checklist", "Add your site's URLs, owners and constraints instead of treating a template as a scorecard."),
            ("Record evidence", "Keep the source, date and affected pages with each observation so a teammate can verify it."),
            ("Revisit the priorities", "Update the plan when implementation, performance data or business goals change."),
        ],
    ),
    "free-seo-audit": (
        "A little context helps make an initial review more relevant and avoids guessing about your goals.",
        [
            ("Share the website", "Include the main domain and any important service or location pages you want reviewed."),
            ("Describe the goal", "Tell me what a useful outcome looks like for your business, such as better discovery or a clearer enquiry path."),
            ("Mention constraints", "Note recent site changes, access limits or implementation resources that may affect recommendations."),
        ],
    ),
    "contact": (
        "A short, specific introduction is enough to start a useful conversation.",
        [
            ("Tell me what the business does", "A brief description and the customers you serve gives the website review some context."),
            ("Point to the question", "Share a page, search issue or decision you would like help thinking through."),
            ("Agree the next step", "We can decide whether an initial review, a consultation or no further work makes sense."),
        ],
    ),
}


def icon_svg() -> str:
    return """<svg class="brand-icon" viewBox="0 0 48 48" role="img" aria-label="SEOVijay search trend">
      <rect x="1" y="1" width="46" height="46" rx="10" fill="#34463a"/>
      <circle cx="20" cy="20" r="10" fill="none" stroke="#fff" stroke-width="2.6"/>
      <path d="m27.2 27.2 9.5 9.5" stroke="#fff" stroke-width="3.3" stroke-linecap="square"/>
      <path d="m13.5 22 4.1-4.1 3.2 2.7 5.2-6" fill="none" stroke="#e0a276" stroke-width="2.3" stroke-linecap="square"/>
    </svg>"""


def service_link(service: dict) -> str:
    return f'<a href="/services/{escape(service["slug"])}/">{escape(service["title"])}</a>'


def nav() -> str:
    groups = []
    for label, slugs in SERVICE_GROUPS:
        groups.append(
            '<div class="nav-group"><span>' + escape(label) + "</span>"
            + "".join(service_link(SERVICES_BY_SLUG[slug]) for slug in slugs)
            + "</div>"
        )
    return f"""<a class="skip-link" href="#main-content">Skip to content</a>
<header class="site-header">
  <div class="wrap header-inner">
    <a class="brand" href="/" aria-label="SEOVijay home">{icon_svg()}<span>SEO<span class="brand-accent">Vijay</span></span></a>
    <button class="menu-toggle" type="button" aria-expanded="false" aria-controls="primary-navigation" aria-label="Open navigation">Menu</button>
    <nav class="primary-nav" id="primary-navigation" aria-label="Main navigation">
      <a href="/">Home</a>
      <details class="nav-dropdown"><summary>Services</summary><div class="nav-panel">
        <div class="nav-panel-intro"><strong>SEO services</strong><p>Start with the problem you need to solve.</p><a href="/seo-services/">View all services →</a></div>
        <div class="nav-groups">{''.join(groups)}</div>
      </div></details>
      <a href="/ai-seo-geo/">AI SEO &amp; GEO</a>
      <a href="/local-seo/">Local SEO</a>
      <a href="/industries/">Industries</a>
      <a href="/about/">About</a>
      <details class="nav-dropdown"><summary>Insights</summary><div class="nav-panel nav-panel-small"><a href="/blog/">Blog</a><a href="/resources/">Resources</a></div></details>
      <a href="/contact/">Contact</a>
      <a class="nav-cta" href="/free-seo-audit/">Free SEO audit</a>
    </nav>
  </div>
</header>"""


def footer() -> str:
    return """<footer class="site-footer">
  <div class="wrap footer-grid">
    <div><a class="brand footer-brand" href="/">""" + icon_svg() + """<span>SEO<span class="brand-accent">Vijay</span></span></a>
      <p>Independent SEO consultant in Bangalore. Practical search support, direct from me.</p>
    </div>
    <div><h2>Services</h2><ul><li><a href="/seo-services/">SEO services</a></li><li><a href="/ai-seo-geo/">AI SEO &amp; GEO</a></li><li><a href="/local-seo/">Local SEO &amp; GBP</a></li><li><a href="/digital-marketing/">Digital marketing</a></li></ul></div>
    <div><h2>Explore</h2><ul><li><a href="/about/">About</a></li><li><a href="/industries/">Industries</a></li><li><a href="/case-studies/">Selected work</a></li><li><a href="/blog/">Insights</a></li><li><a href="/resources/">Resources</a></li></ul></div>
    <div><h2>Contact</h2><ul><li><a href="mailto:psvijayarangan2001@gmail.com">Email Vijayarangan</a></li><li><a href="tel:+918660129212">+91 86601 29212</a></li><li><a href="https://wa.me/918660129212">WhatsApp</a></li></ul></div>
  </div>
  <div class="wrap footer-bottom"><span>© 2027 SEOVijay</span><nav aria-label="Legal"><a href="/privacy-policy/">Privacy</a><a href="/terms/">Terms</a><a href="/cookie-policy/">Cookies</a><a href="/disclaimer/">Disclaimer</a></nav></div>
</footer>
<div class="mobile-contact" aria-label="Quick contact"><a href="tel:+918660129212">Call</a><a href="https://wa.me/918660129212">WhatsApp</a></div>"""


def layout(title: str, description: str, body: str, current_path: str = "") -> str:
    return f"""<!doctype html>
<html lang="en"><head>
  <meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="description" content="{escape(description, quote=True)}">
  <meta name="theme-color" content="#ffffff">
  <link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
  <link rel="stylesheet" href="/assets/site.css">
  <title>{escape(title)} | SEOVijay</title>
</head><body data-page="{escape(current_path, quote=True)}">
{nav()}
<main id="main-content">{body}</main>
{footer()}
<script src="/assets/site.js" defer></script>
</body></html>"""


def page_hero(title: str, description: str, eyebrow: str = "SEOVijay") -> str:
    return f"""<section class="page-intro"><div class="wrap">
  <p class="eyebrow">{escape(eyebrow)}</p><h1>{escape(title)}</h1><p class="page-lead">{escape(description)}</p>
</div></section>"""


def service_page(service: dict) -> str:
    deliverables = "".join(f"<li>{escape(item)}</li>" for item in service["deliverables"])
    related = [s for s in SERVICES if s["group"] == service["group"] and s["slug"] != service["slug"]]
    related_html = "".join(f'<li>{service_link(s)}</li>' for s in related[:4])
    review_cards = [
        ("Understand the starting point", service["fit"]),
        ("Check the issue against evidence", service["problem"]),
        ("Turn findings into a usable plan", "Prioritise the relevant deliverables, owners and follow-up measures before work begins."),
    ]
    review_html = "".join(
        f'<article class="detail-card"><span>{index:02d}</span><h3>{escape(title)}</h3><p>{escape(copy)}</p></article>'
        for index, (title, copy) in enumerate(review_cards, 1)
    )
    body = page_hero(service["title"], service["intro"], service["group"])
    body += f"""<section class="section"><div class="wrap content-columns">
  <article class="prose">
    <h2>Who this is for</h2><p>{escape(service["fit"])}</p>
    <h2>The problem I look at</h2><p>{escape(service["problem"])}</p>
    <h2>What can be included</h2><ul>{deliverables}</ul>
    <p class="scope-note">The exact scope depends on your site, market, access and the time your team can put into implementation. We agree it before work starts.</p>
  </article>
  <aside class="side-note"><p class="eyebrow">How I work</p><h2>Evidence first. Then priorities.</h2><ol class="mini-steps"><li>Review your current position.</li><li>Agree the most useful actions.</li><li>Implement, measure and refine.</li></ol><a class="text-link" href="/free-seo-audit/">Ask for an initial review →</a></aside>
</div></section>
<section class="section section-paper"><div class="wrap">
  <div class="section-heading"><p class="eyebrow">A useful review</p><h2>How {escape(service["title"])} work takes shape</h2><p>Recommendations are tied to the site, the business goal and what can realistically be implemented.</p></div>
  <div class="detail-grid">{review_html}</div>
  <p class="scope-note">No ranking or lead volume is guaranteed. The agreed scope will explain what is included, what depends on your team and how progress will be reviewed.</p>
</div></section>
<section class="section section-paper"><div class="wrap">
  <div class="section-heading"><h2>Questions about {escape(service["title"])}</h2></div>
  <details class="faq-item"><summary>What does this service include?</summary><p>The scope is agreed around your priorities. Typical deliverables are listed above; not every item is included in every engagement.</p></details>
  <details class="faq-item"><summary>Can you guarantee a specific outcome?</summary><p>No. Search visibility depends on your starting point, market, implementation and third-party systems. I explain what can be measured and what is uncertain.</p></details>
  <details class="faq-item"><summary>What depends on my business?</summary><p>{escape(service["faq"])} Timely access, accurate information and approvals may also be needed.</p></details>
</div></section>
<section class="section"><div class="wrap"><div class="section-heading"><h2>Related services</h2></div><ul class="related-list">{related_html}</ul><a class="button button-primary" href="/free-seo-audit/">Get a free initial review</a></div></section>"""
    return layout(service["title"], service["intro"], body, f'/services/{service["slug"]}/')


def services_index() -> str:
    grouped = []
    for label, slugs in SERVICE_GROUPS:
        rows = []
        for slug in slugs:
            service = SERVICES_BY_SLUG[slug]
            rows.append(f'<li><a href="/services/{escape(slug)}/"><strong>{escape(service["title"])}</strong><span>{escape(service["intro"])}</span></a></li>')
        grouped.append(f'<section class="service-group"><h2>{escape(label)}</h2><ul class="service-index">{"".join(rows)}</ul></section>')
    body = page_hero("SEO services, organised around your next problem.", MAIN_PAGES["seo-services"]["body"], "Services")
    body += '<section class="section"><div class="wrap">' + "".join(grouped) + '</div></section>'
    return layout(MAIN_PAGES["seo-services"]["title"], MAIN_PAGES["seo-services"]["description"], body, "/seo-services/")


def general_page(slug: str) -> str:
    page = MAIN_PAGES[slug]
    body = page_hero(page["title"], page["body"], "SEOVijay")
    if slug == "ai-seo-geo":
        body += """<section class="section"><div class="wrap"><div class="plain-list">
          <a href="/services/ai-seo/"><span>01</span><strong>AI SEO</strong><small>Build on accessible, useful SEO foundations.</small></a>
          <a href="/services/geo/"><span>02</span><strong>Generative Engine Optimisation</strong><small>Make credible brand information clearer and easier to verify.</small></a>
          <a href="/services/aeo/"><span>03</span><strong>Answer Engine Optimisation</strong><small>Answer real questions with accurate, useful context.</small></a>
          <a href="/services/ai-visibility-monitoring/"><span>04</span><strong>Visibility and citation monitoring</strong><small>Track supported platforms with clear measurement limits.</small></a>
        </div></div></section>"""
    elif slug == "local-seo":
        body += """<section class="section"><div class="wrap plain-list">
          <a href="/services/local-seo/"><span>01</span><strong>Local SEO</strong><small>Local intent, pages, citations and measurement.</small></a>
          <a href="/services/google-business-profile/"><span>02</span><strong>Google Business Profile</strong><small>Accurate information and useful profile management.</small></a>
        </div></section>"""
    elif slug == "digital-marketing":
        body += """<section class="section"><div class="wrap plain-list">
          <a href="/services/social-media-marketing/"><span>01</span><strong>Social Media Marketing</strong><small>Channel planning, editorial support and clear scope.</small></a>
          <a href="/services/google-ads/"><span>02</span><strong>Google Ads and Paid Advertising</strong><small>Paid results are planned and reported separately from SEO.</small></a>
        </div></section>"""
    elif slug == "about":
        body += """<section class="section section-paper"><div class="wrap two-column">
          <div class="prose"><h2>How I work</h2><p>I start by learning what your business needs the website to do. Then I look at the pages, technical setup and search context that affect that goal. I explain the trade-offs and what I would do first.</p><p>I have 5+ years of experience and have served 20+ clients. I do not publish client names, quotes or results without permission and verified evidence.</p></div>
          <aside class="side-note"><h2>Who I may not be a good fit for</h2><ul><li>Anyone looking for guaranteed rankings or leads.</li><li>Businesses wanting bulk links or fabricated reviews.</li><li>Projects that cannot provide accurate facts or timely approvals.</li><li>Teams expecting every channel and deliverable in one fixed package.</li></ul></aside>
        </div></section>"""
    elif slug == "industries":
        entries = "".join(f'<li><strong>{escape(name)}</strong><span>{escape(note)}</span></li>' for name, note in INDUSTRY_NOTES)
        body += f"""<section class="section"><div class="wrap"><p class="caution-note">These are examples of search contexts, not claims of client experience or endorsements. I confirm fit and service scope before accepting work.</p><ul class="industry-notes">{entries}</ul></div></section>"""
    elif slug == "case-studies":
        body += """<section class="section"><div class="wrap narrow"><div class="empty-state"><p class="eyebrow">No public case studies yet</p><h2>Client proof needs permission and evidence.</h2><p>I will add a case study only when the work, measurement context and publication permission are confirmed. Until then, this page stays clear of invented client names and sample results.</p><a class="text-link" href="/seo-services/">See the work I can do →</a></div></div></section>"""
    elif slug == "blog":
        body += """<section class="section"><div class="wrap narrow"><div class="empty-state"><p class="eyebrow">In preparation</p><h2>Useful notes, not filler.</h2><p>Articles will be published after they are reviewed for accuracy and include practical examples. There are no sample or placeholder posts presented as published expertise.</p><a class="text-link" href="/resources/">Browse practical resources →</a></div></div></section>"""
    elif slug == "resources":
        body += """<section class="section"><div class="wrap resource-list">
          <article><span>01</span><div><h2>SEO audit outline</h2><p>A plain-language structure for recording evidence, impact, priority and owner. Contains no client data.</p></div><a href="/resources/audit-outline/">Open outline →</a></article>
          <article><span>02</span><div><h2>Monthly report outline</h2><p>Work completed, search movement, what it means and next actions. No invented performance numbers.</p></div><a href="/resources/monthly-report/">Open outline →</a></article>
          <article><span>03</span><div><h2>Website redesign SEO checklist</h2><p>Questions to resolve before URLs, content and redirects change.</p></div><a href="/resources/redesign-checklist/">Open checklist →</a></article>
        </div></section>"""
    elif slug in ("contact", "free-seo-audit"):
        body += """<section class="section"><div class="wrap contact-layout">
          <div class="prose"><h2>What happens next</h2><ol><li>I read your website and the goal you share.</li><li>I ask for any context needed to understand the situation.</li><li>We agree whether an audit, consultation or another next step makes sense.</li></ol><p>Reply timing will be confirmed for the live service; this preview does not accept or store form submissions.</p></div>
          <aside class="contact-card"><h2>Contact directly</h2><p><a href="mailto:psvijayarangan2001@gmail.com">psvijayarangan2001@gmail.com</a></p><p><a href="tel:+918660129212">+91 86601 29212</a></p><p><a href="https://wa.me/918660129212">Message on WhatsApp</a></p><p class="muted">Bangalore, Karnataka, India</p></aside>
        </div></section>"""
    section_title, detail_cards = PAGE_DETAILS[slug]
    cards_html = "".join(
        f'<article class="detail-card"><span>{index:02d}</span><h3>{escape(title)}</h3><p>{escape(copy)}</p></article>'
        for index, (title, copy) in enumerate(detail_cards, 1)
    )
    body += f"""<section class="section section-paper"><div class="wrap">
      <div class="section-heading"><p class="eyebrow">A closer look</p><h2>{escape(section_title)}</h2></div>
      <div class="detail-grid">{cards_html}</div>
    </div></section>"""
    return layout(page["title"], page["description"], body, f"/{slug}/")


def resource_page(slug: str) -> str:
    resources = {
        "audit-outline": (
            "SEO audit outline",
            "Record the observation, evidence, likely impact, priority, owner and next step. An audit should explain why a finding matters and what needs to happen next.",
            ["Page and search intent", "Crawl and indexation", "On-page clarity and internal links", "Performance and usability", "Prioritised action list"],
            [
                ("Tie findings to pages", "Name example URLs and note how many important pages appear affected."),
                ("Separate evidence from impact", "Record what was observed, then explain the plausible consequence without overstating certainty."),
                ("Give each action an owner", "Add priority, dependencies and a verification step so recommendations can be completed and checked."),
            ],
        ),
        "monthly-report": (
            "Monthly report outline",
            "Keep reporting useful by separating work completed, observed movement, interpretation and proposed actions. Do not treat correlation as proof that one change caused an outcome.",
            ["Work completed and pending", "Search Console trend and date range", "Relevant enquiries where tracking is reliable", "Findings and limitations", "Next priorities and owners"],
            [
                ("State the comparison period", "Keep dates, data source and any seasonal or tracking context beside each trend."),
                ("Explain what changed", "Separate delivered work from observed movement and avoid implying causation without evidence."),
                ("End with decisions", "List the next actions, owners and open questions rather than reporting numbers without context."),
            ],
        ),
        "redesign-checklist": (
            "Website redesign SEO checklist",
            "Use this list before changing a website. Map important URLs first and keep staging blocked from indexing.",
            ["Export current URLs and search data", "Map changed URLs to relevant destinations", "Plan one-step permanent redirects", "Keep useful content and internal links", "Check canonicals, sitemap and indexation after launch"],
            [
                ("Inventory before launch", "Keep a copy of current URLs and identify the pages that bring useful search visits."),
                ("Map changes deliberately", "Choose a relevant destination for each changed page and avoid sending unrelated URLs to the homepage."),
                ("Verify after release", "Check redirects, canonicals, crawl access and important page responses once the new site is live."),
            ],
        ),
    }
    title, intro, items, details = resources[slug]
    list_html = "".join(f"<li>{escape(item)}</li>" for item in items)
    body = page_hero(title, intro, "Resource")
    details_html = "".join(
        f'<article class="detail-card"><span>{index:02d}</span><h3>{escape(heading)}</h3><p>{escape(copy)}</p></article>'
        for index, (heading, copy) in enumerate(details, 1)
    )
    body += f"""<section class="section"><div class="wrap narrow prose">
      <h2>Use this as a working outline</h2><p>This is a generic guide, not client evidence or a substitute for reviewing your site.</p><ul>{list_html}</ul>
      <a class="button button-primary" href="/resources/">Back to resources</a>
    </div></section>
    <section class="section section-paper"><div class="wrap">
      <div class="section-heading"><p class="eyebrow">Put it into practice</p><h2>Make the next step clear</h2></div>
      <div class="detail-grid">{details_html}</div>
    </div></section>"""
    return layout(title, intro, body, f"/resources/{slug}/")


def legal_page(slug: str, title: str, description: str) -> str:
    body = page_hero(title, description, "Preview draft")
    body += '<section class="section"><div class="wrap narrow prose"><p>This page needs review against the actual business, hosting, analytics, cookies and legal requirements before publication. No legal terms are asserted as final in this preview.</p><a class="text-link" href="/contact/">Contact SEOVijay →</a></div></section>'
    return layout(title, description, body, f"/{slug}/")


def write_page(relative: str, content: str) -> None:
    target = ROOT / relative / "index.html"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(content, encoding="utf-8")


def home_page() -> str:
    body = """<section class="hero"><div class="wrap hero-grid">
  <div class="hero-copy"><p class="eyebrow">Independent SEO consultant · Bangalore</p>
    <h1>SEO consultant in Bangalore for clinics, schools and growing businesses.</h1>
    <p class="lead">I find the exact pages, technical issues and local-search gaps holding back enquiries. You get a clear plan, direct communication and plain-language reporting.</p>
    <div class="hero-actions"><a class="button button-primary" href="/free-seo-audit/">Ask about a free initial audit</a><a class="button button-secondary" href="/seo-services/">Explore SEO services</a></div>
    <p class="hero-note">I start with your website and market. No ranking guarantees or made-up numbers.</p>
  </div>
  <div class="audit-frame" aria-label="Animated illustrative SEO audit, not a real client website">
    <div class="audit-browser" aria-hidden="true"><span></span><span></span><span></span><b>ILLUSTRATIVE REVIEW — NO CLIENT DATA</b></div>
    <div class="audit-page" aria-hidden="true">
      <div class="mock-kicker"></div><div class="mock-title"></div><div class="mock-line"></div><div class="mock-line"></div><div class="mock-line short"></div><div class="mock-cta"></div>
      <div class="mock-report"><div class="mock-report-heading"><span>SEARCH VISIBILITY</span><b>ILLUSTRATIVE</b></div>
        <svg class="mock-chart" viewBox="0 0 300 84" role="presentation">
          <path class="chart-grid" d="M0 16H300M0 42H300M0 68H300"/>
          <path class="chart-line" d="M4 65C30 61 39 48 62 52S95 58 116 40 153 46 171 34 202 43 221 23 260 30 296 8"/>
          <circle class="chart-dot" cx="296" cy="8" r="4"/>
        </svg>
        <span class="chart-caption">Concept motion · no client performance data</span>
      </div>
    </div>
    <div class="audit-note note-one"><b>01 · CRAWL</b><span>Search engines cannot reliably reach this service page.</span></div>
    <div class="audit-note note-two"><b>02 · CONTENT</b><span>Name the customer question in the heading.</span></div>
    <div class="audit-note note-three"><b>03 · ENQUIRY</b><span>Move the next action closer to the decision.</span></div>
  </div>
</div></section>
<section class="trust-strip" aria-label="Experience"><div class="wrap trust-row"><p><strong>5+ years</strong><span>of SEO experience</span></p><p><strong>20+ clients</strong><span>served</span></p><p><strong>Direct access</strong><span>to your consultant</span></p></div></section>
<section class="section"><div class="wrap">
  <div class="section-heading"><p class="eyebrow">What is getting in the way?</p><h2>Start with the problem, not a package.</h2><p>I organise the work around what stops customers finding or choosing you.</p></div>
  <div class="problem-list">
    <a href="/services/technical-seo/"><span class="problem-no">01</span><span><strong>People cannot find the right page</strong><small>Technical SEO, on-page structure, intent research and internal links.</small></span><span class="arrow">↗</span></a>
    <a href="/services/content-seo/"><span class="problem-no">02</span><span><strong>The page does not answer clearly</strong><small>Useful content, topic coverage and direct answers to customer questions.</small></span><span class="arrow">↗</span></a>
    <a href="/local-seo/"><span class="problem-no">03</span><span><strong>Nearby customers choose someone else</strong><small>Local SEO and accurate Google Business Profile information.</small></span><span class="arrow">↗</span></a>
    <a href="/services/audit-and-conversion/"><span class="problem-no">04</span><span><strong>Traffic arrives without an enquiry</strong><small>Website audit and a clearer path from visit to action.</small></span><span class="arrow">↗</span></a>
  </div>
</div></section>
<section class="section section-paper"><div class="wrap two-column">
  <div><p class="eyebrow">How we work together</p><h2>Direct advice. A clear scope. No theatre.</h2><p>I’m Vijayarangan, an independent consultant. You speak with the person reviewing the site and guiding the work.</p><a class="text-link" href="/about/">More about how I work →</a></div>
  <div class="principle-list"><p><b>Research before recommendations</b><span>Priorities should follow evidence and business context.</span></p><p><b>Plain-language reporting</b><span>Understand what changed, what it means and what comes next.</span></p><p><b>Honest expectations</b><span>Search and AI answers cannot be controlled or guaranteed.</span></p></div>
</div></section>
<section class="section"><div class="wrap"><div class="section-heading"><p class="eyebrow">A useful sequence</p><h2>Review, fix, measure, improve.</h2></div>
  <ol class="process-line"><li><b>Review</b><span>Understand the site and goal.</span></li><li><b>Audit</b><span>Find evidence and constraints.</span></li><li><b>Prioritise</b><span>Choose work that matters first.</span></li><li><b>Implement</b><span>Make changes or guide your team.</span></li><li><b>Measure</b><span>Use results to choose what follows.</span></li></ol>
</div></section>
<section class="section section-paper"><div class="wrap ai-feature"><div><p class="eyebrow">AI SEO · GEO · AEO</p><h2>Prepare your information for a changing search journey.</h2><p>Clear brand facts, useful pages and strong technical basics help people understand your business. They also give AI-powered search systems better source material to work with. Citation is never guaranteed.</p><a class="text-link" href="/ai-seo-geo/">How AI search work fits with SEO →</a></div><div class="signal-list"><p><span>01</span><b>Accurate brand information</b></p><p><span>02</span><b>Original, useful content</b></p><p><span>03</span><b>Accessible site foundations</b></p></div></div></section>
<section class="section"><div class="wrap"><div class="section-heading"><p class="eyebrow">Proof, when it is ready</p><h2>No invented client stories.</h2><p>I will publish case studies only when the facts and permission are confirmed. Until then, here are the ways I can work with you.</p></div><div class="work-options"><a href="/services/audit-and-conversion/"><b>One-time audit</b><span>Evidence, priorities and practical next steps.</span></a><a href="/seo-services/"><b>Monthly support</b><span>Ongoing work under an agreed scope.</span></a><a href="/contact/"><b>Consultation</b><span>A focused session on a specific issue.</span></a></div></div></section>
<section class="section section-paper"><div class="wrap"><div class="section-heading"><p class="eyebrow">A first conversation</p><h2>What happens after you get in touch?</h2></div><ol class="contact-steps"><li><b>I read your goal</b><span>Share your website and what you want to improve.</span></li><li><b>I review the context</b><span>I’ll ask for information needed to understand the issue.</span></li><li><b>We agree a next step</b><span>Audit, consultation or a clear reason not to proceed.</span></li></ol><p class="reply-note">Reply timing will be confirmed before launch. This preview does not store enquiries.</p></div></section>
<section class="closing"><div class="wrap closing-inner"><div><p class="eyebrow">Start with one clear question</p><h2>What should I investigate first?</h2><p>Tell me what you need the website to do. I’ll explain where I would start.</p></div><a class="button button-warm" href="/contact/">Contact Vijayarangan</a></div></section>"""
    return layout("SEO Consultant in Bangalore", "Independent SEO consultant in Bangalore for clinics, schools and growing businesses. Technical, content, local and AI search support.", body, "/")


def build(base_path: str = "") -> None:
    if base_path and (
        not base_path.startswith("/")
        or base_path.endswith("/")
        or "//" in base_path
    ):
        raise ValueError("base path must start with one slash and have no trailing slash")

    (ROOT / "assets").mkdir(parents=True, exist_ok=True)
    (ROOT / "assets/site.css").write_text(CSS, encoding="utf-8")
    (ROOT / "assets/site.js").write_text(JS, encoding="utf-8")
    (ROOT / "assets/favicon.svg").write_text(FAVICON, encoding="utf-8")
    (ROOT / "index.html").write_text(home_page(), encoding="utf-8")
    write_page("seo-services", services_index())
    for slug in MAIN_PAGES:
        if slug == "seo-services":
            continue
        write_page(slug, general_page(slug))
    for service in SERVICES:
        write_page(f'services/{service["slug"]}', service_page(service))
    write_page("resources/audit-outline", resource_page("audit-outline"))
    write_page("resources/monthly-report", resource_page("monthly-report"))
    write_page("resources/redesign-checklist", resource_page("redesign-checklist"))
    for slug, title in [
        ("privacy-policy", "Privacy Policy"),
        ("terms", "Terms and Conditions"),
        ("cookie-policy", "Cookie Policy"),
        ("disclaimer", "Disclaimer"),
    ]:
        legal_page(slug, title, "Draft for review before publication; final details depend on the live service setup.")
        page = legal_page(slug, title, "Draft for review before publication; final details depend on the live service setup.")
        write_page(slug, page)
    (ROOT / "404.html").write_text(
        layout("Page not found", "This page could not be found.", page_hero("This page could not be found.", "Try the home page or browse the SEO services.", "404") + '<section class="section"><div class="wrap"><a class="button button-primary" href="/">Go to the home page</a></div></section>', "/404/"),
        encoding="utf-8",
    )
    if base_path:
        root_path = re.compile(r"""(\b(?:href|src)=["'])/(?!/|#)""")
        for page in ROOT.rglob("*.html"):
            html = page.read_text(encoding="utf-8")
            page.write_text(root_path.sub(rf"\1{base_path}/", html), encoding="utf-8")


FAVICON = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 48 48"><rect x="1" y="1" width="46" height="46" rx="10" fill="#34463a"/><circle cx="20" cy="20" r="10" fill="none" stroke="#fff" stroke-width="2.6"/><path d="m27.2 27.2 9.5 9.5M13.5 22l4.1-4.1 3.2 2.7 5.2-6" fill="none" stroke="#fff" stroke-width="3"/></svg>"""

JS = """(() => {
  const toggle = document.querySelector(".menu-toggle");
  const nav = document.querySelector(".primary-nav");
  if (!toggle || !nav) return;

  const closeMenu = (returnFocus = false) => {
    nav.classList.remove("is-open");
    toggle.setAttribute("aria-expanded", "false");
    toggle.setAttribute("aria-label", "Open navigation");
    document.body.classList.remove("menu-open");
    if (returnFocus) toggle.focus();
  };

  toggle.addEventListener("click", () => {
    const opening = toggle.getAttribute("aria-expanded") !== "true";
    toggle.setAttribute("aria-expanded", String(opening));
    toggle.setAttribute("aria-label", opening ? "Close navigation" : "Open navigation");
    nav.classList.toggle("is-open", opening);
    document.body.classList.toggle("menu-open", opening);
    if (opening) nav.querySelector("a, summary")?.focus();
  });

  nav.addEventListener("click", event => {
    if (event.target.closest("a") && window.matchMedia("(max-width: 1080px)").matches) closeMenu();
  });

  document.addEventListener("keydown", event => {
    if (event.key === "Escape") {
      nav.querySelectorAll("details[open]").forEach(item => item.removeAttribute("open"));
      if (toggle.getAttribute("aria-expanded") === "true") closeMenu(true);
    }
  });

  document.addEventListener("click", event => {
    if (toggle.getAttribute("aria-expanded") === "true" && !nav.contains(event.target) && !toggle.contains(event.target)) closeMenu();
  });

  if (!window.matchMedia("(prefers-reduced-motion: reduce)").matches && "IntersectionObserver" in window) {
    const revealItems = document.querySelectorAll(
      "main > section:not(.hero), .detail-card, .service-index li, .work-options a, .resource-list article, .industry-notes li, .plain-list > a, .process-line li"
    );
    const observer = new IntersectionObserver(entries => {
      entries.forEach(entry => {
        if (entry.isIntersecting) {
          entry.target.classList.add("is-visible");
          observer.unobserve(entry.target);
        }
      });
    }, { threshold: 0.12, rootMargin: "0px 0px -24px 0px" });

    revealItems.forEach((item, index) => {
      item.classList.add("motion-in");
      item.style.setProperty("--motion-index", String(index % 4));
      observer.observe(item);
    });
    document.body.classList.add("motion-ready");
  }
})();"""

CSS = r"""@charset "UTF-8";
:root{--ink:#20231f;--muted:#656a62;--green:#34463a;--green-dark:#26372d;--rust:#c2571a;--paper:#f7f8f5;--line:#dde1da;--white:#fff;--max:1180px;--radius:7px}
*{box-sizing:border-box}html{scroll-behavior:smooth}body{margin:0;color:var(--ink);background:var(--white);font:16px/1.65 "IBM Plex Sans",Arial,sans-serif;-webkit-font-smoothing:antialiased}body.menu-open{overflow:hidden}
h1,h2,h3,h4{font-family:"Source Serif 4",Georgia,"Times New Roman",serif;line-height:1.12;letter-spacing:-.025em;margin:0 0 16px}h1{font-size:clamp(39px,5vw,62px);max-width:850px}h2{font-size:clamp(30px,3.8vw,44px)}h3{font-size:22px}p{margin:0 0 18px}a{color:var(--green)}img,svg{max-width:100%}a:focus-visible,button:focus-visible,summary:focus-visible{outline:3px solid var(--rust);outline-offset:3px}
.wrap{width:min(100%,var(--max));margin-inline:auto;padding-inline:28px}.skip-link{position:absolute;z-index:1000;top:-80px;left:16px;padding:10px 16px;background:var(--ink);color:#fff}.skip-link:focus{top:12px}
.site-header{position:sticky;z-index:50;top:0;background:rgba(255,255,255,.97);border-bottom:1px solid var(--line)}.header-inner{min-height:78px;display:flex;align-items:center;gap:26px}.brand{display:inline-flex;align-items:center;gap:9px;flex:none;color:var(--ink);font:700 25px Georgia,serif;text-decoration:none}.brand-icon{width:39px;height:39px;display:block}.brand-accent{color:#56664e}
.primary-nav{display:flex;align-items:center;gap:clamp(12px,1.35vw,22px);margin-left:auto}.primary-nav>a,.nav-dropdown>summary{padding:10px 0;color:var(--ink);font-size:14px;font-weight:600;text-decoration:none;white-space:nowrap;cursor:pointer}.primary-nav>a:hover,.nav-dropdown>summary:hover{color:var(--green);text-decoration:underline;text-underline-offset:5px}.nav-dropdown{position:relative}.nav-dropdown>summary{list-style:none}.nav-dropdown>summary::-webkit-details-marker{display:none}.nav-dropdown>summary:after{content:"";display:inline-block;width:6px;height:6px;margin:0 0 3px 7px;border-right:1px solid currentColor;border-bottom:1px solid currentColor;transform:rotate(45deg)}.nav-dropdown[open]>summary:after{transform:rotate(225deg);margin-bottom:0}
.nav-panel{position:absolute;top:calc(100% + 15px);left:-220px;z-index:60;width:min(760px,85vw);display:grid;grid-template-columns:190px 1fr;gap:24px;padding:24px;border:1px solid var(--line);border-radius:8px;background:#fff;box-shadow:0 14px 35px rgba(32,35,31,.13)}.nav-panel:before{content:"";position:absolute;left:240px;top:-7px;width:12px;height:12px;border-top:1px solid var(--line);border-left:1px solid var(--line);background:#fff;transform:rotate(45deg)}.nav-panel-intro{padding:2px 8px 0 0}.nav-panel-intro strong{font:700 21px Georgia,serif}.nav-panel-intro p{margin:8px 0;color:var(--muted);font-size:14px}.nav-panel-intro>a{font-size:14px;font-weight:700}.nav-groups{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:18px 24px}.nav-group{display:grid;align-content:start;gap:6px}.nav-group>span{margin-bottom:4px;color:var(--muted);font-size:11px;font-weight:700;letter-spacing:.07em;text-transform:uppercase}.nav-group a,.nav-panel-small a{color:var(--ink);font-size:14px;text-decoration:none}.nav-group a:hover,.nav-panel-small a:hover{color:var(--green);text-decoration:underline}.nav-panel-small{left:-28px;width:190px;grid-template-columns:1fr;gap:12px;padding:18px}.nav-panel-small:before{left:54px}.nav-cta{padding:10px 13px!important;border-radius:5px;background:var(--green);color:white!important;font-size:13px!important;font-weight:700!important}.nav-cta:hover{background:var(--green-dark);text-decoration:none!important}
.menu-toggle{display:none;min-height:42px;padding:8px 12px;border:1px solid #b8beb4;border-radius:5px;background:white;color:var(--ink);font:600 14px "IBM Plex Sans",Arial,sans-serif}
.hero{padding:78px 0 64px}.hero-grid{display:grid;grid-template-columns:1.04fr .96fr;align-items:center;gap:54px}.eyebrow{margin-bottom:12px;color:#586554;font-size:12px;font-weight:700;letter-spacing:.085em;text-transform:uppercase}.lead,.page-lead{max-width:680px;color:var(--muted);font-size:19px}.lead{margin:22px 0 28px}.hero-actions{display:flex;flex-wrap:wrap;gap:12px}.button{display:inline-flex;min-height:47px;align-items:center;justify-content:center;padding:11px 18px;border:1px solid var(--green);border-radius:var(--radius);background:var(--green);color:white;font-weight:700;text-decoration:none}.button:hover{background:var(--green-dark);border-color:var(--green-dark)}.button-secondary{background:white;color:var(--ink);border-color:#aeb5ab}.button-secondary:hover{background:var(--paper);color:var(--ink)}.button-warm{background:var(--rust);border-color:var(--rust)}.button-warm:hover{background:#9e4515;border-color:#9e4515}.hero-note{max-width:520px;margin-top:17px;border-left:3px solid var(--rust);padding-left:12px;color:var(--muted);font-size:14px}
.audit-frame{position:relative;min-height:390px;overflow:hidden;border:1px solid var(--line);border-radius:7px;background:var(--paper);box-shadow:0 12px 30px rgba(32,35,31,.07)}.audit-browser{height:39px;display:flex;align-items:center;gap:6px;padding:0 13px;border-bottom:1px solid var(--line);background:#fff}.audit-browser span{width:7px;height:7px;border-radius:50%;background:#c1c6be}.audit-browser b{margin-left:7px;color:var(--muted);font:600 9px Arial,sans-serif;letter-spacing:.06em}.audit-page{padding:25px 28px 30px}.mock-kicker{width:80px;height:7px;margin:0 0 21px;background:#59684f}.mock-title{width:71%;height:19px;margin-bottom:12px;background:#30332e}.mock-line{height:7px;margin:9px 0;background:#cfd3cc}.mock-line.short{width:56%}.mock-cta{width:75px;height:20px;margin-top:18px;background:#59684f}.mock-report{margin-top:22px;padding:10px 12px 7px;border:1px solid var(--line);border-radius:4px;background:#fff}.mock-report-heading{display:flex;align-items:center;justify-content:space-between;color:var(--muted);font:700 9px Arial,sans-serif;letter-spacing:.06em}.mock-report-heading b{color:#586554}.mock-chart{display:block;width:100%;height:67px;overflow:visible}.chart-grid{fill:none;stroke:#e8ebe6;stroke-width:1}.chart-line{fill:none;stroke:var(--green);stroke-width:2.5;stroke-linecap:round;stroke-dasharray:360;stroke-dashoffset:360}.chart-dot{fill:var(--rust);transform-box:fill-box;transform-origin:center}.chart-caption{display:block;color:var(--muted);font-size:9px;line-height:1.4}.audit-note{position:absolute;z-index:2;display:grid;gap:3px;max-width:175px;padding:9px 10px;border:1px solid #dfb88e;border-radius:5px;background:#fff8ed;box-shadow:0 4px 12px rgba(32,35,31,.1);font-size:11px;line-height:1.35}.audit-note b{color:#a84914;font-size:10px;letter-spacing:.04em}.note-one{left:16px;bottom:18px}.note-two{top:57px;right:13px}.note-three{right:25px;bottom:95px}.audit-note:after{position:absolute;width:25px;height:1px;background:var(--rust);content:""}.note-one:after{right:-25px;top:14px;transform:rotate(-12deg)}.note-two:after{left:-25px;top:25px;transform:rotate(12deg)}.note-three:after{left:-25px;top:15px;transform:rotate(-10deg)}
@media(prefers-reduced-motion:no-preference){.audit-note{opacity:0;transform:translateY(4px);animation:note-arrive .35s ease-out forwards}.note-two{animation-delay:.15s}.note-three{animation-delay:.3s}.chart-line{animation:chart-draw 2.2s .35s ease-out forwards}.chart-dot{animation:chart-pulse 2.2s 2.6s ease-in-out infinite}.mock-report{animation:report-focus 5s 1.2s ease-in-out infinite}@keyframes note-arrive{to{opacity:1;transform:translateY(0)}}@keyframes chart-draw{to{stroke-dashoffset:0}}@keyframes chart-pulse{50%{transform:scale(1.7);opacity:.65}}@keyframes report-focus{50%{box-shadow:0 0 0 3px rgba(52,70,58,.08)}}}
.trust-strip{border-block:1px solid var(--line)}.trust-row{display:grid;grid-template-columns:repeat(3,1fr)}.trust-row p{display:grid;gap:1px;margin:0;padding:17px 20px;border-right:1px solid var(--line);text-align:center}.trust-row p:last-child{border:0}.trust-row strong{font:700 18px Georgia,serif}.trust-row span{color:var(--muted);font-size:13px}
.section{padding:70px 0}.section-paper{background:var(--paper)}.section-heading{max-width:700px;margin-bottom:32px}.section-heading>p:not(.eyebrow){color:var(--muted)}.problem-list{border-top:1px solid var(--line)}.problem-list>a{display:grid;grid-template-columns:50px 1fr 30px;align-items:center;gap:16px;padding:19px 0;border-bottom:1px solid var(--line);color:var(--ink);text-decoration:none}.problem-no{color:var(--rust);font:18px Georgia,serif}.problem-list strong,.problem-list small{display:block}.problem-list strong{font:700 20px Georgia,serif}.problem-list small{margin-top:3px;color:var(--muted);font-size:14px}.problem-list .arrow{color:var(--rust);font-size:20px;text-align:right}.problem-list>a:hover strong{color:var(--green);text-decoration:underline;text-underline-offset:4px}
.two-column{display:grid;grid-template-columns:.85fr 1.15fr;gap:72px;align-items:start}.principle-list{border-top:1px solid var(--line)}.principle-list p{display:grid;gap:3px;margin:0;padding:16px 0;border-bottom:1px solid var(--line)}.principle-list span{color:var(--muted);font-size:14px}
.process-line{display:grid;grid-template-columns:repeat(5,1fr);gap:0;margin:0;padding:0;list-style:none}.process-line li{position:relative;padding:42px 18px 0 0;border-top:2px solid var(--line)}.process-line li:before{position:absolute;top:-8px;left:0;width:12px;height:12px;border:2px solid var(--green);border-radius:50%;background:white;content:""}.process-line b,.process-line span{display:block}.process-line b{font:700 19px Georgia,serif}.process-line span{margin-top:6px;color:var(--muted);font-size:14px}
.ai-feature{display:grid;grid-template-columns:1fr .8fr;gap:64px;align-items:center}.signal-list{border-top:1px solid #cfd3cc}.signal-list p{display:flex;align-items:center;gap:14px;margin:0;padding:16px 0;border-bottom:1px solid #cfd3cc}.signal-list span{color:var(--rust);font:16px Georgia,serif}.signal-list b{font:700 18px Georgia,serif}
.work-options{display:grid;grid-template-columns:repeat(3,1fr);gap:20px}.work-options a{display:grid;align-content:start;gap:7px;min-height:140px;padding:20px;border:1px solid var(--line);color:var(--ink);text-decoration:none}.work-options a:hover{border-color:#a5afa2}.work-options b{font:700 20px Georgia,serif}.work-options span{color:var(--muted);font-size:14px}
.contact-steps{display:grid;grid-template-columns:repeat(3,1fr);gap:28px;margin:0;padding:0;list-style:none}.contact-steps li{display:grid;align-content:start;gap:8px;border-top:2px solid var(--green);padding-top:15px}.contact-steps b{font:700 20px Georgia,serif}.contact-steps span{color:var(--muted);font-size:14px}.reply-note{margin-top:22px;color:var(--muted);font-size:13px}
.closing{background:#20231f;color:white}.closing-inner{display:flex;align-items:center;justify-content:space-between;gap:30px;padding-block:44px}.closing-inner h2{max-width:680px}.closing-inner p:not(.eyebrow){margin:0;color:#d4d8d1}.closing .eyebrow{color:#c8d0c3}
.page-intro{padding:58px 0 52px;border-bottom:1px solid var(--line);background:var(--paper)}.page-intro h1{max-width:900px}.page-lead{margin:18px 0 0}.content-columns{display:grid;grid-template-columns:minmax(0,1.3fr) minmax(270px,.7fr);gap:70px}.prose{max-width:760px}.prose h2{margin:34px 0 12px;font-size:32px}.prose h2:first-child{margin-top:0}.prose ul,.prose ol{padding-left:22px}.prose li{margin:7px 0}.scope-note,.caution-note{padding:14px 16px;border-left:3px solid var(--rust);background:var(--paper);color:var(--muted);font-size:14px}.side-note{align-self:start;padding:22px;border:1px solid var(--line);background:var(--paper)}.side-note h2{font-size:27px}.side-note p{color:var(--muted);font-size:14px}.side-note ul{padding-left:20px}.side-note li{margin:8px 0;color:var(--muted);font-size:14px}.mini-steps{padding-left:20px}.mini-steps li{padding:5px 0}.text-link{font-weight:700;text-decoration:none}.text-link:hover{text-decoration:underline;text-underline-offset:4px}
.service-group{margin:38px 0}.service-group h2{font-size:30px}.service-index{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:0 36px;margin:0;padding:0;border-top:1px solid var(--line);list-style:none}.service-index li{border-bottom:1px solid var(--line)}.service-index a{display:grid;gap:4px;padding:16px 0;color:var(--ink);text-decoration:none}.service-index a:hover strong{text-decoration:underline;text-underline-offset:3px}.service-index strong{font:700 19px Georgia,serif}.service-index span{color:var(--muted);font-size:14px}.related-list{display:grid;grid-template-columns:repeat(2,1fr);gap:9px 30px;margin:0 0 28px;padding:0;list-style:none}.related-list a{text-decoration:none}.related-list a:hover{text-decoration:underline}
.faq-item{border-top:1px solid var(--line)}.faq-item:last-child{border-bottom:1px solid var(--line)}.faq-item summary{padding:18px 36px 18px 0;cursor:pointer;font-weight:700;list-style:none}.faq-item summary::-webkit-details-marker{display:none}.faq-item summary:after{float:right;content:"+";color:var(--rust);font-size:20px}.faq-item[open] summary:after{content:"−"}.faq-item p{max-width:750px;padding:0 0 16px;color:var(--muted)}
.plain-list{border-top:1px solid var(--line)}.plain-list>a{display:grid;grid-template-columns:45px 245px 1fr;gap:16px;align-items:center;padding:17px 0;border-bottom:1px solid var(--line);color:var(--ink);text-decoration:none}.plain-list>a>span{color:var(--rust);font:18px Georgia,serif}.plain-list strong{font:700 20px Georgia,serif}.plain-list small{color:var(--muted);font-size:14px}.plain-list>a:hover strong{text-decoration:underline}.narrow{max-width:840px}.empty-state{max-width:700px;padding:28px;border:1px solid var(--line);background:var(--paper)}.empty-state h2{font-size:32px}.industry-notes{display:grid;grid-template-columns:repeat(2,1fr);gap:0 42px;margin:28px 0 0;padding:0;border-top:1px solid var(--line);list-style:none}.industry-notes li{display:grid;gap:4px;padding:16px 0;border-bottom:1px solid var(--line)}.industry-notes strong{font:700 19px Georgia,serif}.industry-notes span{color:var(--muted);font-size:14px}.resource-list article{display:grid;grid-template-columns:42px 1fr auto;gap:18px;align-items:center;padding:21px 0;border-top:1px solid var(--line)}.resource-list article:last-child{border-bottom:1px solid var(--line)}.resource-list article>span{color:var(--rust);font:18px Georgia,serif}.resource-list h2{margin:0 0 4px;font-size:24px}.resource-list p{margin:0;color:var(--muted);font-size:14px}.resource-list a{font-weight:700;text-decoration:none}.resource-list a:hover{text-decoration:underline}.contact-layout{display:grid;grid-template-columns:1fr .8fr;gap:65px}.contact-card{padding:24px;border:1px solid var(--line);background:var(--paper)}.contact-card h2{font-size:30px}.contact-card a{font-weight:700}.muted{color:var(--muted)}.footer-grid{display:grid;grid-template-columns:1.5fr repeat(3,1fr);gap:34px;padding-top:48px;padding-bottom:38px}.site-footer{background:#171b17;color:#d9ddd6}.site-footer h2{margin-bottom:13px;color:white;font:700 16px "IBM Plex Sans",Arial,sans-serif;letter-spacing:0}.footer-brand{margin-bottom:14px;color:white}.footer-brand .brand-accent{color:#bac6b7}.footer-grid p{max-width:280px;color:#d0d5ce;font-size:14px}.footer-grid ul{margin:0;padding:0;list-style:none}.footer-grid li{margin:6px 0}.footer-grid a{color:#e5e8e2;font-size:14px;text-decoration:none}.footer-grid a:hover{text-decoration:underline}.footer-bottom{display:flex;justify-content:space-between;gap:18px;padding-top:16px;padding-bottom:18px;border-top:1px solid #343a32;color:#c5cbc1;font-size:13px}.footer-bottom nav{display:flex;flex-wrap:wrap;gap:16px}.footer-bottom a{color:#e5e8e2}.mobile-contact{display:none}
.detail-grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px}.detail-card{min-height:190px;padding:21px;border:1px solid var(--line);background:#fff}.detail-card>span{display:inline-grid;width:30px;height:30px;place-items:center;margin-bottom:16px;border:1px solid #d6ddd4;border-radius:50%;color:var(--rust);font:14px Georgia,serif}.detail-card h3{margin-bottom:9px;font-size:22px}.detail-card p{margin:0;color:var(--muted);font-size:14px}.detail-grid+.scope-note{margin-top:24px}
@media(prefers-reduced-motion:no-preference){.page-intro .wrap{animation:intro-arrive .55s ease-out both}@keyframes intro-arrive{from{opacity:0;transform:translateY(9px)}to{opacity:1;transform:translateY(0)}}body.motion-ready .motion-in{opacity:0;transform:translateY(13px);transition:opacity .55s ease,transform .55s ease;transition-delay:calc(var(--motion-index,0)*65ms)}body.motion-ready .motion-in.is-visible{opacity:1;transform:translateY(0)}.button,.work-options a,.detail-card{transition:transform .2s ease,box-shadow .2s ease,border-color .2s ease}.button:hover,.work-options a:hover,.detail-card:hover{transform:translateY(-2px);box-shadow:0 7px 18px rgba(32,35,31,.08)}}
@media(max-width:1080px){.header-inner{min-height:72px;justify-content:space-between}.menu-toggle{display:inline-flex;align-items:center;justify-content:center}.primary-nav{position:fixed;z-index:55;top:72px;right:0;bottom:0;left:0;display:none;overflow-y:auto;align-items:stretch;flex-direction:column;gap:0;margin:0;padding:18px 26px 30px;background:#fff}.primary-nav.is-open{display:flex}.primary-nav>a,.nav-dropdown>summary{width:100%;padding:14px 0;border-bottom:1px solid var(--line);font-size:16px}.nav-dropdown{width:100%}.nav-panel,.nav-panel-small{position:static;width:100%;display:none;grid-template-columns:1fr;gap:15px;margin:8px 0 15px;padding:16px;border:1px solid var(--line);box-shadow:none}.nav-panel:before{display:none}.nav-dropdown[open]>.nav-panel{display:grid}.nav-groups{grid-template-columns:repeat(2,1fr)}.nav-panel-small[open],.nav-dropdown[open]>.nav-panel-small{display:grid}.nav-cta{margin-top:15px;text-align:center}.header-inner{position:relative}.hero-grid{grid-template-columns:1fr 1fr;gap:30px}.content-columns{gap:36px}.primary-nav .nav-cta{width:max-content}.two-column,.ai-feature{gap:40px}}
@media(max-width:760px){.wrap{padding-inline:20px}.hero{padding:50px 0 42px}.hero-grid{grid-template-columns:1fr;gap:30px}.lead,.page-lead{font-size:17px}.hero-actions{flex-direction:column}.hero-actions .button{width:100%}.audit-frame{min-height:390px}.audit-page{padding:22px 18px 26px}.mock-report{margin-top:17px}.audit-note{max-width:145px;font-size:10px}.note-one{left:10px;bottom:13px}.note-two{top:57px;right:8px}.note-three{display:none}.trust-row{grid-template-columns:1fr}.trust-row p{border-right:0;border-bottom:1px solid var(--line)}.trust-row p:last-child{border-bottom:0}.section{padding:52px 0}.two-column,.ai-feature,.content-columns,.contact-layout{grid-template-columns:1fr;gap:30px}.detail-grid{grid-template-columns:1fr;gap:12px}.detail-card{min-height:0}.process-line{grid-template-columns:1fr;gap:0}.process-line li{padding:13px 0 13px 28px;border-top:0;border-left:2px solid var(--line)}.process-line li:before{top:14px;left:-8px}.process-line span{margin-top:2px}.work-options,.contact-steps,.service-index,.industry-notes{grid-template-columns:1fr;gap:12px}.problem-list>a{grid-template-columns:34px 1fr 22px;gap:10px}.problem-list strong{font-size:18px}.service-group{margin:30px 0}.plain-list>a{grid-template-columns:34px 1fr 20px;gap:10px}.plain-list small{grid-column:2 / -1}.resource-list article{grid-template-columns:30px 1fr;gap:12px}.resource-list article>a{grid-column:2}.footer-grid{grid-template-columns:1fr 1fr;gap:28px}.footer-grid>div:first-child{grid-column:1/-1}.footer-bottom{align-items:flex-start;flex-direction:column}.mobile-contact{position:fixed;z-index:45;right:0;bottom:0;left:0;display:grid;grid-template-columns:1fr 1fr;border-top:1px solid var(--line);background:white}.mobile-contact a{display:grid;min-height:52px;place-items:center;color:var(--ink);font-weight:700;text-decoration:none}.mobile-contact a:last-child{background:var(--rust);color:white}body{padding-bottom:52px}}
@media(max-width:420px){.brand{font-size:22px}.brand-icon{width:34px;height:34px}.nav-groups{grid-template-columns:1fr}.primary-nav{padding-inline:20px}.audit-note{max-width:135px}.audit-page{padding-inline:20px}}
@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}*,*:before,*:after{scroll-behavior:auto!important;animation-duration:.01ms!important;animation-iteration-count:1!important;transition-duration:.01ms!important}.chart-line{stroke-dashoffset:0}}
"""

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Build the static SEOVijay website.")
    parser.add_argument(
        "--base-path",
        default="",
        help="Optional root path for project hosting, e.g. /SEOVIJAY.IN",
    )
    build(parser.parse_args().base_path)
