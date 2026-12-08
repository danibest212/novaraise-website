"""
Novaraise Digital Solution PLC — Brand & UI Design System
Shared components, navigation, global command search, footer, SEO metadata, and CRM form handler.
"""

import json
import os
from .data_content import SEARCH_INDEX

CDN_IMAGES = "https://raw.githubusercontent.com/danibest212/novaraise-website/main/static_website/images"
SITE_URL = "https://novaraise.et"

COMPANY = {
    "name": "Novaraise Digital Solution PLC",
    "brand": "Novaraise",
    "domain": "novaraise.et",
    "location": "Addis Ababa, Ethiopia",
    "contact_person": "Melaknesh Afework",
    "email": "melak@novarise.et",
    "phone_display": "0922612024",
    "phone_href": "+251922612024",
    "positioning": "An intelligent growth platform connecting search visibility, AI-powered marketing and measurable business performance.",
    "promise": "Make your brand visible. Make your marketing intelligent. Make growth measurable.",
}

PHOTOS = {
    "marketing_team": {
        "src": f"{CDN_IMAGES}/student_remote_earning.jpg",
        "alt": "Marketing and product professionals collaborating around a laptop in a bright modern office",
        "credit": "Unsplash License — Team collaboration at laptop",
    },
    "agency_team": {
        "src": f"{CDN_IMAGES}/software_engineering_team.jpg",
        "alt": "Digital agency specialists working together on laptops at a shared workspace table",
        "credit": "Unsplash License — Collaborative workspace team",
    },
    "growing_business": {
        "src": f"{CDN_IMAGES}/retail_pos_checkout.jpg",
        "alt": "Small business owner managing customer checkout and operations at a modern counter",
        "credit": "Unsplash License — Modern retail & service business owner",
    },
    "founder": {
        "src": f"{CDN_IMAGES}/ngo_grant_meeting.jpg",
        "alt": "Founder and business leader holding a laptop by an office window",
        "credit": "Unsplash License — Entrepreneur in modern office",
    },
    "strategy_meeting": {
        "src": f"{CDN_IMAGES}/executive_leadership_meeting.jpg",
        "alt": "Leadership and marketing team reviewing strategy around a conference table",
        "credit": "Unsplash License — Strategy review meeting",
    },
    "workspace": {
        "src": f"{CDN_IMAGES}/coding_workspace.jpg",
        "alt": "Clean modern laptop workstation displaying structured digital workflows",
        "credit": "Unsplash License — Modern laptop workstation",
    },
}

NAV_GROUPS = [
    {
        "id": "platform",
        "label": "Platform",
        "items": [
            {"label": "Platform Overview", "href": "/platform", "desc": "How search, AI visibility, and operations connect."},
            {"label": "AI Marketing Workspace", "href": "/platform/workspace", "desc": "Plan campaigns and draft brand-consistent content."},
            {"label": "SEO Intelligence", "href": "/platform/seo", "desc": "Discover search demand and track organic rankings."},
            {"label": "GEO & AI Search Visibility", "href": "/platform/geo", "desc": "Monitor brand presence inside AI-generated answers."},
            {"label": "Marketing Automation", "href": "/platform/automation", "desc": "Coordinate recurring workflows with human review."},
            {"label": "Analytics & Reporting", "href": "/platform/analytics", "desc": "Measure visibility trends and campaign impact."},
        ],
    },
    {
        "id": "solutions",
        "label": "Solutions",
        "items": [
            {"label": "For Growing Businesses", "href": "/solutions/growing-businesses", "desc": "Turn market insights into steady customer growth."},
            {"label": "For Marketing Teams", "href": "/solutions/marketing-teams", "desc": "Replace scattered tools with one organized system."},
            {"label": "For Digital Agencies", "href": "/solutions/agencies", "desc": "Unify client research, visibility tracking, and reporting."},
            {"label": "For Entrepreneurs & Founders", "href": "/solutions/founders", "desc": "See your market clearly and move with focus."},
        ],
    },
    {
        "id": "resources",
        "label": "Resources",
        "items": [
            {"label": "Insights and Articles", "href": "/resources", "desc": "Practical guides on GEO, SEO, and modern marketing."},
            {"label": "SEO Guides", "href": "/resources/seo-guides", "desc": "Foundations for sustainable search visibility."},
            {"label": "GEO Guides", "href": "/resources/geo-guides", "desc": "How to structure content for AI answer engines."},
            {"label": "Marketing Playbooks", "href": "/resources/playbooks", "desc": "Step-by-step workflows for lean marketing teams."},
            {"label": "Case Studies", "href": "/resources/case-studies", "desc": "Illustrative pilot scenarios and workflow examples."},
            {"label": "Frequently Asked Questions", "href": "/resources/faq", "desc": "Clear answers about Novaraise and early access."},
        ],
    },
    {
        "id": "company",
        "label": "Company",
        "items": [
            {"label": "About Novaraise", "href": "/about", "desc": "Who we are and why we are building Novaraise."},
            {"label": "Our Vision", "href": "/company/vision", "desc": "Connecting intelligence and execution for growing brands."},
            {"label": "Our Approach", "href": "/company/approach", "desc": "Transparent engineering, current scope, and roadmap."},
            {"label": "Contact", "href": "/contact", "desc": "Speak directly with our team in Addis Ababa."},
            {"label": "Privacy and Security", "href": "/company/privacy", "desc": "How we protect your data and respect user privacy."},
        ],
    },
]

NOVARAISE_LOGO_SVG = """<svg class="w-9 h-9 shrink-0" viewBox="0 0 48 48" fill="none" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
  <defs>
    <linearGradient id="nrBlueGrad" x1="8" y1="8" x2="40" y2="40" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#0057D9"/>
      <stop offset="100%" stop-color="#0096E6"/>
    </linearGradient>
    <linearGradient id="nrEmeraldGrad" x1="10" y1="38" x2="42" y2="6" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#059669"/>
      <stop offset="100%" stop-color="#10B981"/>
    </linearGradient>
  </defs>
  <rect x="2" y="2" width="44" height="44" rx="11" fill="#080E1E"/>
  <path d="M13 35V14H19.5L29.5 27.5V14H35V35H28.5L18.5 21.5V35H13Z" fill="url(#nrBlueGrad)"/>
  <path d="M12 36C21 31 29 22 36.5 11.5L32.5 11L39.5 8L38.5 15.5L35.5 13C28.5 23.5 20.5 32 12 36Z" fill="url(#nrEmeraldGrad)"/>
  <rect x="9" y="31" width="2.5" height="2.5" rx="0.5" fill="#10B981"/>
  <rect x="9" y="35" width="2.5" height="2.5" rx="0.5" fill="#0096E6"/>
  <rect x="13" y="36" width="2.5" height="2.5" rx="0.5" fill="#10B981"/>
</svg>"""


def render_head(title: str, description: str, path: str, json_ld: str = "") -> str:
    canonical = f"{SITE_URL}{path}" if path != "/" else f"{SITE_URL}/"
    ld_block = f'<script type="application/ld+json">{json_ld}</script>' if json_ld else ""
    html_head = f"""<!DOCTYPE html>
<html lang="en" class="scroll-smooth">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{title}</title>
  <meta name="description" content="{description}" />
  <link rel="canonical" href="{canonical}" />

  <meta property="og:type" content="website" />
  <meta property="og:site_name" content="Novaraise" />
  <meta property="og:title" content="{title}" />
  <meta property="og:description" content="{description}" />
  <meta property="og:url" content="{canonical}" />
  <meta name="twitter:card" content="summary_large_image" />
  <meta name="twitter:title" content="{title}" />
  <meta name="twitter:description" content="{description}" />

  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin="anonymous" />
  <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&amp;family=JetBrains+Mono:wght@400;500;600&amp;family=Plus+Jakarta+Sans:wght@600;700;800&amp;display=swap" media="print" onload="this.media='all'" />
  <noscript><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&amp;family=JetBrains+Mono:wght@400;500;600&amp;family=Plus+Jakarta+Sans:wght@600;700;800&amp;display=swap" /></noscript>

  <script defer="defer" src="https://unpkg.com/lucide@latest"></script>
  <style>
    __COMPILED_TAILWIND_CSS__
    body {{
      font-family: 'Inter', system-ui, -apple-system, sans-serif;
      background-color: #FFFFFF;
      color: #0F172A;
    }}
    h1, h2, h3, h4, .font-display {{
      font-family: 'Plus Jakarta Sans', 'Inter', system-ui, sans-serif;
      letter-spacing: -0.02em;
    }}
    .nr-dropdown-panel {{
      opacity: 0;
      visibility: hidden;
      transform: translateY(6px);
      transition: opacity 0.16s ease, transform 0.16s ease, visibility 0.16s;
    }}
    .nr-dropdown:hover .nr-dropdown-panel,
    .nr-dropdown:focus-within .nr-dropdown-panel {{
      opacity: 1;
      visibility: visible;
      transform: translateY(0);
    }}
    @media (prefers-reduced-motion: reduce) {{
      *, ::before, ::after {{
        animation-duration: 0.01ms !important;
        transition-duration: 0.01ms !important;
        scroll-behavior: auto !important;
      }}
    }}
  </style>
  {ld_block}
</head>"""
    css_path = os.path.join(os.path.dirname(__file__), "compiled_tailwind.css")
    compiled_css = open(css_path, encoding="utf-8").read() if os.path.exists(css_path) else ""
    return html_head.replace("__COMPILED_TAILWIND_CSS__", compiled_css)


def render_header(active_group: str = "", active_path: str = "/") -> str:
    desktop_dropdowns = []
    for grp in NAV_GROUPS:
        is_active_grp = grp["id"] == active_group
        btn_cls = "text-nr-blue font-semibold" if is_active_grp else "text-slate-700 hover:text-nr-navy font-medium"
        items_html = []
        for item in grp["items"]:
            active_item_cls = "bg-blue-50/80 text-nr-blue" if item["href"] == active_path else "hover:bg-slate-50 text-slate-900"
            items_html.append(f"""
              <a href="{item['href']}" class="block rounded-xl p-3 transition-colors {active_item_cls}">
                <div class="text-sm font-semibold">{item['label']}</div>
                <div class="text-xs text-slate-500 mt-0.5 leading-snug">{item['desc']}</div>
              </a>""")
        desktop_dropdowns.append(f"""
          <div class="relative nr-dropdown">
            <button type="button" class="inline-flex items-center gap-1 px-3 py-2 text-sm rounded-lg transition-colors {btn_cls}" aria-expanded="false">
              <span>{grp['label']}</span>
              <i data-lucide="chevron-down" class="w-3.5 h-3.5 text-slate-400"></i>
            </button>
            <div class="nr-dropdown-panel absolute left-0 top-full pt-2 w-80 z-50">
              <div class="bg-white rounded-2xl border border-slate-200 shadow-xl shadow-slate-900/10 p-2 space-y-0.5">
                {''.join(items_html)}
              </div>
            </div>
          </div>""")

    pricing_cls = "text-nr-blue font-semibold" if active_path == "/pricing" else "text-slate-700 hover:text-nr-navy font-medium"

    mobile_groups = []
    for grp in NAV_GROUPS:
        links_html = "".join([
            f'<a href="{item["href"]}" class="block py-2 px-3 rounded-lg text-sm {"bg-blue-50 text-nr-blue font-semibold" if item["href"] == active_path else "text-slate-700 hover:bg-slate-50"}">{item["label"]}</a>'
            for item in grp["items"]
        ])
        mobile_groups.append(f"""
          <div class="border-b border-slate-100 pb-3">
            <div class="px-3 py-1.5 text-xs font-mono uppercase tracking-wider text-slate-400">{grp['label']}</div>
            <div class="space-y-0.5">{links_html}</div>
          </div>""")

    return f"""<body class="bg-white text-slate-900 antialiased selection:bg-nr-blue selection:text-white">
  <a href="#main-content" class="sr-only focus:not-sr-only focus:fixed focus:top-3 focus:left-3 focus:z-50 focus:px-4 focus:py-2 focus:rounded-lg focus:bg-nr-navy focus:text-white focus:text-sm font-medium">Skip to main content</a>

  <header class="sticky top-0 z-40 bg-white/95 backdrop-blur-md border-b border-slate-200/80">
    <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 h-18 py-3.5 flex items-center justify-between gap-4">
      <a href="/" class="flex items-center gap-2.5 group focus:outline-none focus-visible:ring-2 focus-visible:ring-nr-blue rounded-lg" aria-label="Novaraise Home">
        {NOVARAISE_LOGO_SVG}
        <div class="flex flex-col">
          <span class="font-display font-extrabold text-lg tracking-tight text-nr-navy leading-none">NOVARAISE</span>
          <span class="text-[10px] font-mono uppercase tracking-wider text-slate-500 mt-1">Growth Intelligence</span>
        </div>
      </a>

      <nav class="hidden lg:flex items-center gap-1" aria-label="Main navigation">
        {''.join(desktop_dropdowns)}
        <a href="/pricing" class="px-3 py-2 text-sm rounded-lg transition-colors {pricing_cls}">Pricing</a>
      </nav>

      <div class="flex items-center gap-2.5">
        <button type="button" onclick="openNrSearch()" class="inline-flex items-center gap-2 px-3 py-2 rounded-xl text-xs font-medium text-slate-600 bg-slate-100 hover:bg-slate-200/80 border border-slate-200/80 transition-colors focus:outline-none focus-visible:ring-2 focus-visible:ring-nr-blue" aria-label="Search site">
          <i data-lucide="search" class="w-3.5 h-3.5 text-slate-500"></i>
          <span class="hidden md:inline">Search</span>
          <kbd class="hidden xl:inline-block px-1.5 py-0.5 text-[10px] font-mono bg-white border border-slate-200 rounded text-slate-400">⌘K</kbd>
        </button>

        <a href="/early-access" class="hidden sm:inline-flex items-center gap-2 px-4 py-2.5 rounded-xl text-sm font-semibold text-white bg-nr-blue hover:bg-nr-blueHover transition-colors shadow-sm focus:outline-none focus-visible:ring-2 focus-visible:ring-offset-2 focus-visible:ring-nr-blue">
          <span>Get Early Access</span>
          <i data-lucide="arrow-right" class="w-4 h-4"></i>
        </a>

        <button type="button" onclick="toggleNovaraiseMenu()" class="lg:hidden p-2 rounded-lg text-slate-700 hover:bg-slate-100 border border-slate-200 focus:outline-none focus-visible:ring-2 focus-visible:ring-nr-blue" aria-label="Open navigation menu" aria-expanded="false" id="nr-mobile-btn">
          <i data-lucide="menu" class="w-5 h-5"></i>
        </button>
      </div>
    </div>

    <!-- Mobile Navigation Drawer -->
    <div id="nr-mobile-drawer" class="hidden lg:hidden border-t border-slate-200 bg-white max-h-[82vh] overflow-y-auto">
      <div class="px-4 py-4 space-y-3">
        {''.join(mobile_groups)}
        <div class="pt-1">
          <a href="/pricing" class="block py-2 px-3 rounded-lg text-sm font-medium text-slate-700 hover:bg-slate-50">Pricing</a>
        </div>
        <div class="pt-2">
          <a href="/early-access" class="w-full inline-flex items-center justify-center gap-2 px-4 py-3 rounded-xl text-sm font-semibold text-white bg-nr-blue hover:bg-nr-blueHover">
            <span>Get Early Access</span>
            <i data-lucide="arrow-right" class="w-4 h-4"></i>
          </a>
        </div>
      </div>
    </div>
  </header>

  <!-- Global Command Search Modal (Cmd+K / Ctrl+K) -->
  <div id="nr-search-modal" class="hidden fixed inset-0 z-50 bg-slate-950/60 backdrop-blur-sm flex items-start justify-center pt-16 sm:pt-24 px-4" role="dialog" aria-modal="true" aria-label="Search Novaraise" onclick="if(event.target===this) closeNrSearch()">
    <div class="w-full max-w-xl bg-white rounded-2xl border border-slate-200 shadow-2xl overflow-hidden">
      <div class="flex items-center gap-3 px-4 py-3.5 border-b border-slate-200">
        <i data-lucide="search" class="w-4 h-4 text-slate-400 shrink-0"></i>
        <input type="text" id="nr-search-input" oninput="filterNrSearch()" placeholder="Search platform features, SEO/GEO guides, or solutions..." class="w-full text-sm text-slate-900 placeholder:text-slate-400 focus:outline-none" autocomplete="off" />
        <button type="button" onclick="closeNrSearch()" class="text-xs font-mono px-2 py-1 rounded bg-slate-100 text-slate-500 hover:text-slate-800">ESC</button>
      </div>
      <div id="nr-search-results" class="max-h-80 overflow-y-auto divide-y divide-slate-100 p-2"></div>
    </div>
  </div>"""


def render_final_cta(
    headline: str = "Your next stage of growth starts with better intelligence.",
    subtext: str = "Discover a more connected way to understand your market, improve your visibility and manage your marketing."
) -> str:
    return f"""
  <section class="py-20 px-4 sm:px-6 lg:px-8 bg-nr-navy text-white">
    <div class="max-w-4xl mx-auto text-center space-y-6">
      <h2 class="text-3xl sm:text-4xl font-display font-bold tracking-tight text-white">{headline}</h2>
      <p class="text-base sm:text-lg text-slate-300 max-w-2xl mx-auto leading-relaxed">{subtext}</p>
      <div class="flex flex-col sm:flex-row items-center justify-center gap-3.5 pt-2">
        <a href="/early-access" class="w-full sm:w-auto inline-flex items-center justify-center gap-2 px-6 py-3.5 rounded-xl text-sm font-semibold text-white bg-nr-blue hover:bg-nr-blueHover transition-colors shadow-lg shadow-nr-blue/25">
          <span>Get Early Access</span>
          <i data-lucide="arrow-right" class="w-4 h-4"></i>
        </a>
        <a href="/contact" class="w-full sm:w-auto inline-flex items-center justify-center gap-2 px-6 py-3.5 rounded-xl text-sm font-semibold text-slate-200 bg-white/10 hover:bg-white/15 border border-white/15 transition-colors">
          <span>Talk to Our Team</span>
        </a>
      </div>
    </div>
  </section>"""


def render_footer() -> str:
    search_json = json.dumps(SEARCH_INDEX)
    return f"""
  <footer class="bg-slate-950 text-slate-300 border-t border-slate-800/80">
    <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-16">
      <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-12 gap-10 pb-12 border-b border-slate-800/80">
        <div class="lg:col-span-4 space-y-4">
          <a href="/" class="inline-flex items-center gap-2.5">
            {NOVARAISE_LOGO_SVG}
            <div class="flex flex-col">
              <span class="font-display font-extrabold text-lg text-white leading-none">NOVARAISE</span>
              <span class="text-[10px] font-mono uppercase tracking-wider text-slate-400 mt-1">Novaraise Digital Solution PLC</span>
            </div>
          </a>
          <p class="text-sm text-slate-400 leading-relaxed max-w-sm">
            An intelligent growth platform connecting search visibility, AI-powered marketing, and measurable business performance. Built in Addis Ababa for ambitious businesses everywhere.
          </p>
          <div class="text-xs text-slate-400 space-y-1.5 pt-1">
            <div><strong class="text-slate-200">Location:</strong> {COMPANY['location']}</div>
            <div><strong class="text-slate-200">Contact:</strong> {COMPANY['contact_person']}</div>
            <div><strong class="text-slate-200">Email:</strong> <a href="mailto:{COMPANY['email']}" class="text-sky-400 hover:underline">{COMPANY['email']}</a></div>
            <div><strong class="text-slate-200">Phone:</strong> <a href="tel:{COMPANY['phone_href']}" class="text-emerald-400 hover:underline">{COMPANY['phone_display']}</a></div>
          </div>
        </div>

        <div class="lg:col-span-2 space-y-3">
          <h3 class="text-xs font-mono uppercase tracking-wider text-slate-400 font-semibold">Platform</h3>
          <ul class="space-y-2.5 text-sm">
            <li><a href="/platform" class="hover:text-white transition-colors">Platform Overview</a></li>
            <li><a href="/platform/workspace" class="hover:text-white transition-colors">AI Marketing Workspace</a></li>
            <li><a href="/platform/seo" class="hover:text-white transition-colors">SEO Intelligence</a></li>
            <li><a href="/platform/geo" class="hover:text-white transition-colors">GEO &amp; AI Visibility</a></li>
            <li><a href="/platform/automation" class="hover:text-white transition-colors">Marketing Automation</a></li>
            <li><a href="/platform/analytics" class="hover:text-white transition-colors">Analytics &amp; Reporting</a></li>
          </ul>
        </div>

        <div class="lg:col-span-2 space-y-3">
          <h3 class="text-xs font-mono uppercase tracking-wider text-slate-400 font-semibold">Solutions</h3>
          <ul class="space-y-2.5 text-sm">
            <li><a href="/solutions/growing-businesses" class="hover:text-white transition-colors">Growing Businesses</a></li>
            <li><a href="/solutions/marketing-teams" class="hover:text-white transition-colors">Marketing Teams</a></li>
            <li><a href="/solutions/agencies" class="hover:text-white transition-colors">Digital Agencies</a></li>
            <li><a href="/solutions/founders" class="hover:text-white transition-colors">Entrepreneurs &amp; Founders</a></li>
            <li><a href="/pricing" class="hover:text-white transition-colors">Pricing &amp; Early Access</a></li>
          </ul>
        </div>

        <div class="lg:col-span-2 space-y-3">
          <h3 class="text-xs font-mono uppercase tracking-wider text-slate-400 font-semibold">Resources</h3>
          <ul class="space-y-2.5 text-sm">
            <li><a href="/resources" class="hover:text-white transition-colors">Insights &amp; Articles</a></li>
            <li><a href="/resources/seo-guides" class="hover:text-white transition-colors">SEO Guides</a></li>
            <li><a href="/resources/geo-guides" class="hover:text-white transition-colors">GEO Guides</a></li>
            <li><a href="/resources/playbooks" class="hover:text-white transition-colors">Marketing Playbooks</a></li>
            <li><a href="/resources/case-studies" class="hover:text-white transition-colors">Pilot Scenarios</a></li>
            <li><a href="/resources/faq" class="hover:text-white transition-colors">FAQ</a></li>
          </ul>
        </div>

        <div class="lg:col-span-2 space-y-3">
          <h3 class="text-xs font-mono uppercase tracking-wider text-slate-400 font-semibold">Company</h3>
          <ul class="space-y-2.5 text-sm">
            <li><a href="/about" class="hover:text-white transition-colors">About Novaraise</a></li>
            <li><a href="/company/vision" class="hover:text-white transition-colors">Our Vision</a></li>
            <li><a href="/company/approach" class="hover:text-white transition-colors">Our Approach</a></li>
            <li><a href="/contact" class="hover:text-white transition-colors">Contact</a></li>
            <li><a href="/early-access" class="text-sky-400 hover:text-sky-300 font-medium transition-colors">Get Early Access</a></li>
          </ul>
        </div>
      </div>

      <div class="pt-8 flex flex-col sm:flex-row items-center justify-between gap-4 text-xs text-slate-500">
        <div>&copy; 2026 Novaraise Digital Solution PLC. All rights reserved.</div>
        <div class="flex items-center gap-6">
          <a href="/company/privacy" class="hover:text-slate-300 transition-colors">Privacy Policy</a>
          <a href="/company/terms" class="hover:text-slate-300 transition-colors">Terms of Service</a>
        </div>
      </div>
    </div>
  </footer>

  <script>
    const NR_SEARCH_INDEX = {search_json};
    document.addEventListener('DOMContentLoaded', function() {{
      if (window.lucide) {{
        window.lucide.createIcons();
      }}
    }});
    function toggleNovaraiseMenu() {{
      const drawer = document.getElementById('nr-mobile-drawer');
      const btn = document.getElementById('nr-mobile-btn');
      if (!drawer) return;
      const isHidden = drawer.classList.contains('hidden');
      drawer.classList.toggle('hidden');
      if (btn) btn.setAttribute('aria-expanded', isHidden ? 'true' : 'false');
    }}
    function openNrSearch() {{
      const modal = document.getElementById('nr-search-modal');
      const inp = document.getElementById('nr-search-input');
      if (!modal) return;
      modal.classList.remove('hidden');
      filterNrSearch();
      if (inp) setTimeout(() => inp.focus(), 30);
    }}
    function closeNrSearch() {{
      const modal = document.getElementById('nr-search-modal');
      if (modal) modal.classList.add('hidden');
    }}
    function filterNrSearch() {{
      const inp = document.getElementById('nr-search-input');
      const box = document.getElementById('nr-search-results');
      if (!box) return;
      const q = (inp ? inp.value : '').trim().toLowerCase();
      const matches = NR_SEARCH_INDEX.filter(item =>
        !q || item.title.toLowerCase().includes(q) || item.desc.toLowerCase().includes(q) || item.cat.toLowerCase().includes(q)
      ).slice(0, 8);
      if (!matches.length) {{
        box.innerHTML = '<div class="p-6 text-center text-sm text-slate-500">No matching pages or guides found.</div>';
        return;
      }}
      box.innerHTML = matches.map(item => `
        <a href="${{item.url}}" class="block px-3.5 py-2.5 rounded-xl hover:bg-slate-50 transition-colors">
          <div class="flex items-center justify-between gap-2">
            <span class="text-sm font-semibold text-slate-900">${{item.title}}</span>
            <span class="text-[10px] font-mono px-2 py-0.5 rounded bg-slate-100 text-slate-600">${{item.cat}}</span>
          </div>
          <div class="text-xs text-slate-500 mt-0.5">${{item.desc}}</div>
        </a>`).join('');
    }}
    document.addEventListener('keydown', function(e) {{
      if ((e.metaKey || e.ctrlKey) && e.key.toLowerCase() === 'k') {{
        e.preventDefault();
        openNrSearch();
      }} else if (e.key === 'Escape') {{
        closeNrSearch();
      }}
    }});
  </script>
</body>
</html>"""


def render_lead_form(form_id: str, submit_label: str = "Request Early Access", source_context: str = "Early Access") -> str:
    return f"""
    <div id="{form_id}-wrap">
      <form id="{form_id}" onsubmit="return handleNovaraiseForm(event, '{form_id}', '{source_context}')" class="space-y-5" novalidate>
        <div class="grid grid-cols-1 sm:grid-cols-2 gap-4">
          <div>
            <label for="{form_id}-name" class="block text-sm font-medium text-slate-800 mb-1.5">Full name <span class="text-rose-600">*</span></label>
            <input type="text" id="{form_id}-name" name="full_name" required autocomplete="name" placeholder="e.g. Selamawit Tadesse" class="w-full px-4 py-3 rounded-xl border border-slate-300 text-sm text-slate-900 placeholder:text-slate-400 focus:outline-none focus:ring-2 focus:ring-nr-blue focus:border-nr-blue" />
          </div>
          <div>
            <label for="{form_id}-email" class="block text-sm font-medium text-slate-800 mb-1.5">Work email <span class="text-rose-600">*</span></label>
            <input type="email" id="{form_id}-email" name="work_email" required autocomplete="email" placeholder="name@company.com" class="w-full px-4 py-3 rounded-xl border border-slate-300 text-sm text-slate-900 placeholder:text-slate-400 focus:outline-none focus:ring-2 focus:ring-nr-blue focus:border-nr-blue" />
          </div>
        </div>

        <div class="grid grid-cols-1 sm:grid-cols-2 gap-4">
          <div>
            <label for="{form_id}-company" class="block text-sm font-medium text-slate-800 mb-1.5">Company name <span class="text-rose-600">*</span></label>
            <input type="text" id="{form_id}-company" name="company_name" required autocomplete="organization" placeholder="Your company or agency" class="w-full px-4 py-3 rounded-xl border border-slate-300 text-sm text-slate-900 placeholder:text-slate-400 focus:outline-none focus:ring-2 focus:ring-nr-blue focus:border-nr-blue" />
          </div>
          <div>
            <label for="{form_id}-type" class="block text-sm font-medium text-slate-800 mb-1.5">Business type <span class="text-rose-600">*</span></label>
            <select id="{form_id}-type" name="business_type" required class="w-full px-4 py-3 rounded-xl border border-slate-300 bg-white text-sm text-slate-900 focus:outline-none focus:ring-2 focus:ring-nr-blue focus:border-nr-blue">
              <option value="">Select business type</option>
              <option value="Growing Business / SME">Growing Business / SME</option>
              <option value="In-House Marketing Team">In-House Marketing Team</option>
              <option value="Digital Marketing Agency">Digital Marketing Agency</option>
              <option value="Startup / Founder">Startup / Founder</option>
              <option value="Enterprise / Other">Enterprise / Other</option>
            </select>
          </div>
        </div>

        <div>
          <label for="{form_id}-interest" class="block text-sm font-medium text-slate-800 mb-1.5">Primary area of interest <span class="text-rose-600">*</span></label>
          <select id="{form_id}-interest" name="interest" required class="w-full px-4 py-3 rounded-xl border border-slate-300 bg-white text-sm text-slate-900 focus:outline-none focus:ring-2 focus:ring-nr-blue focus:border-nr-blue">
            <option value="">Select primary interest</option>
            <option value="GEO & AI Search Visibility">GEO &amp; AI Search Visibility</option>
            <option value="SEO Intelligence & Competitor Tracking">SEO Intelligence &amp; Competitor Tracking</option>
            <option value="AI Marketing Workspace & Workflows">AI Marketing Workspace &amp; Workflows</option>
            <option value="Full Platform Early Access">Full Platform Early Access</option>
            <option value="Product Demonstration">Product Demonstration</option>
          </select>
        </div>

        <div>
          <label for="{form_id}-message" class="block text-sm font-medium text-slate-800 mb-1.5">Optional message</label>
          <textarea id="{form_id}-message" name="message" rows="3" placeholder="Share your goals, website URL, or questions for our team..." class="w-full px-4 py-3 rounded-xl border border-slate-300 text-sm text-slate-900 placeholder:text-slate-400 focus:outline-none focus:ring-2 focus:ring-nr-blue focus:border-nr-blue"></textarea>
        </div>

        <div class="hidden" aria-hidden="true">
          <label for="{form_id}-hp">Leave this field blank</label>
          <input type="text" id="{form_id}-hp" name="company_website_hp" tabindex="-1" autocomplete="off" />
        </div>

        <div id="{form_id}-error" class="hidden p-3.5 rounded-xl bg-rose-50 border border-rose-200 text-rose-700 text-sm" role="alert"></div>

        <button type="submit" id="{form_id}-btn" class="w-full py-3.5 px-6 rounded-xl text-sm font-semibold text-white bg-nr-blue hover:bg-nr-blueHover transition-colors shadow-sm inline-flex items-center justify-center gap-2">
          <span>{submit_label}</span>
          <i data-lucide="arrow-right" class="w-4 h-4"></i>
        </button>

        <p class="text-xs text-slate-500 text-center">
          Early-access registrations are reviewed directly by our team. See our <a href="/company/privacy" class="underline hover:text-slate-800">Privacy Policy</a>.
        </p>
      </form>

      <div id="{form_id}-success" class="hidden p-8 rounded-2xl bg-emerald-50 border border-emerald-200 text-center space-y-4">
        <div class="w-12 h-12 rounded-full bg-emerald-100 text-emerald-700 flex items-center justify-center mx-auto">
          <i data-lucide="check-circle-2" class="w-6 h-6"></i>
        </div>
        <h3 class="text-xl font-display font-bold text-slate-900">Thank you — your request has been recorded</h3>
        <p class="text-sm text-slate-600 max-w-md mx-auto leading-relaxed" id="{form_id}-success-msg"></p>
        <div class="pt-2 flex flex-wrap items-center justify-center gap-3 text-xs text-slate-600">
          <span>Direct contact: <a href="mailto:{COMPANY['email']}" class="text-nr-blue font-medium underline">{COMPANY['email']}</a></span>
          <span>&bull;</span>
          <span>Phone: <a href="tel:{COMPANY['phone_href']}" class="text-nr-blue font-medium underline">{COMPANY['phone_display']}</a></span>
        </div>
      </div>
    </div>

    <script>
      document.addEventListener('DOMContentLoaded', function() {{
        const params = new URLSearchParams(window.location.search);
        const interestParam = params.get('interest');
        const diagParam = params.get('diagnostic');
        if (interestParam) {{
          const sel = document.getElementById('{form_id}-interest');
          if (sel) sel.value = interestParam;
        }}
        if (diagParam) {{
          const msg = document.getElementById('{form_id}-message');
          if (msg && !msg.value) msg.value = diagParam;
        }}
      }});

      function handleNovaraiseForm(e, formId, sourceContext) {{
        e.preventDefault();
        const form = document.getElementById(formId);
        const errBox = document.getElementById(formId + '-error');
        const hp = document.getElementById(formId + '-hp').value.trim();
        if (hp) return false;

        const name = document.getElementById(formId + '-name').value.trim();
        const email = document.getElementById(formId + '-email').value.trim();
        const company = document.getElementById(formId + '-company').value.trim();
        const btype = document.getElementById(formId + '-type').value.trim();
        const interest = document.getElementById(formId + '-interest').value.trim();
        const message = document.getElementById(formId + '-message').value.trim();

        errBox.classList.add('hidden');
        if (!name || !email || !company || !btype || !interest) {{
          errBox.textContent = 'Please complete all required fields marked with *.';
          errBox.classList.remove('hidden');
          return false;
        }}
        if (!/^[^\\s@]+@[^\\s@]+\\.[^\\s@]+$/.test(email)) {{
          errBox.textContent = 'Please enter a valid work email address.';
          errBox.classList.remove('hidden');
          return false;
        }}

        const btn = document.getElementById(formId + '-btn');
        if (btn.disabled) return false;
        btn.disabled = true;
        btn.innerHTML = '<span>Submitting...</span>';

        const body = new FormData();
        body.append('name', '[Novaraise ' + sourceContext + '] ' + interest + ' - ' + company);
        body.append('contact_name', name);
        body.append('email_from', email);
        body.append('partner_name', company);
        body.append('description', 'Source: ' + sourceContext + '\\nBusiness Type: ' + btype + '\\nPrimary Interest: ' + interest + '\\nMessage: ' + (message || 'N/A'));

        fetch('/website/form/crm.lead', {{
          method: 'POST',
          body: body
        }})
        .then(async (resp) => {{
          if (!resp.ok) throw new Error('Server returned status ' + resp.status);
          const data = await resp.json();
          if (!data || !data.id) throw new Error((data && data.error) ? data.error : 'Lead record could not be confirmed.');
          form.classList.add('hidden');
          document.getElementById(formId + '-success-msg').innerHTML =
            'Your inquiry for <strong>' + company + '</strong> (' + interest + ') has been saved to our CRM (<strong>Record #' + data.id + '</strong>). Our team will follow up at <strong>' + email + '</strong>.';
          document.getElementById(formId + '-success').classList.remove('hidden');
          if (window.lucide) window.lucide.createIcons();
        }})
        .catch(() => {{
          btn.disabled = false;
          btn.innerHTML = '<span>{submit_label}</span><i data-lucide="arrow-right" class="w-4 h-4"></i>';
          if (window.lucide) window.lucide.createIcons();
          errBox.textContent = 'We could not submit your request right now. Please try again or email {COMPANY["email"]} directly.';
          errBox.classList.remove('hidden');
        }});
        return false;
      }}
    </script>"""
