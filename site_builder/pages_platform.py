"""
Novaraise Platform Pages Builder (6 pages + Interactive SEO vs GEO Prompt Explorer on /platform/geo)
"""

import json
from .design_system import (
    PHOTOS, SITE_URL, render_head, render_header, render_final_cta, render_footer
)

PLATFORM_PAGES = [
    {
        "file": "platform.html",
        "path": "/platform",
        "key": "website.novaraise_platform",
        "nav_name": "Platform Overview",
        "badge": "Platform Overview",
        "stage": "Early-Access Architecture",
        "title": "Platform Overview | Novaraise Growth Intelligence",
        "description": "Explore how Novaraise connects SEO intelligence, GEO AI visibility, marketing workflows, and growth analytics in one platform.",
        "h1": "One connected platform for search visibility and marketing execution.",
        "lead": "Instead of piecing together separate tools for keyword research, AI visibility, content planning, and reporting, Novaraise brings them into a single coherent workflow.",
        "capabilities": [
            ("Search Intelligence", "Discover real customer search demand, track organic rankings, and evaluate competitor positioning.", "/platform/seo"),
            ("GEO & AI Search Visibility", "Monitor how generative answer engines mention your brand, cite your pages, and frame your category.", "/platform/geo"),
            ("AI Marketing Workspace", "Turn visibility gaps into structured campaign briefs and brand-consistent drafts.", "/platform/workspace"),
            ("Marketing Automation", "Coordinate recurring publishing, review checkpoints, and campaign schedules without losing control.", "/platform/automation"),
            ("Analytics & Reporting", "Review visibility trends, content performance, and lead outcomes in plain-English summaries.", "/platform/analytics"),
        ],
        "photo": PHOTOS["workspace"],
    },
    {
        "file": "platform-workspace.html",
        "path": "/platform/workspace",
        "key": "website.novaraise_platform_workspace",
        "nav_name": "AI Marketing Workspace",
        "badge": "AI Marketing Workspace",
        "stage": "Prototype & Early-Access Pilot",
        "title": "AI Marketing Workspace | Novaraise",
        "description": "Plan campaigns, structure content briefs, and draft brand-aligned marketing materials with human-led editorial control.",
        "h1": "Create brand-consistent marketing work without starting from a blank page.",
        "lead": "The AI Marketing Workspace turns search and GEO findings directly into structured briefs, outlines, and review-ready drafts—while keeping your team in charge of tone and accuracy.",
        "capabilities": [
            ("Briefs grounded in real demand", "Generate content briefs directly from tracked buyer questions and competitor gaps.", ""),
            ("Brand voice guidelines", "Define clear tone, terminology, and claims rules so drafts sound like your company, not a template.", ""),
            ("Human approval checkpoints", "Every piece moves through clear Draft, Review, and Approved stages before publication.", ""),
            ("Multi-format campaign planning", "Organize landing pages, educational guides, and campaign updates in one shared calendar.", ""),
        ],
        "photo": PHOTOS["marketing_team"],
    },
    {
        "file": "platform-seo.html",
        "path": "/platform/seo",
        "key": "website.novaraise_platform_seo",
        "nav_name": "SEO Intelligence",
        "badge": "SEO Intelligence",
        "stage": "Early-Access Core",
        "title": "SEO Intelligence | Novaraise",
        "description": "Discover commercial search demand, analyze competitors, and prioritize organic growth opportunities.",
        "h1": "Understand what your customers search for and where you can win.",
        "lead": "Novaraise helps businesses and agencies move past vanity keyword lists to focus on search topics that actually attract qualified buyers.",
        "capabilities": [
            ("Keyword & topic discovery", "Identify high-intent questions and category terms relevant to your regional and global audience.", ""),
            ("Competitor coverage mapping", "See which topics peer businesses cover well and where clear, helpful guides are missing.", ""),
            ("Technical health checks", "Spot indexing blockers, missing metadata, broken links, and heading structure issues early.", ""),
            ("Prioritized action queue", "Turn audit findings into clear, ranked tasks instead of overwhelming technical spreadsheets.", ""),
        ],
        "photo": PHOTOS["strategy_meeting"],
    },
    {
        "file": "platform-geo.html",
        "path": "/platform/geo",
        "key": "website.novaraise_platform_geo",
        "nav_name": "GEO & AI Search Visibility",
        "badge": "GEO & AI Visibility",
        "stage": "Active Prototype",
        "title": "GEO & AI Search Visibility | Novaraise",
        "description": "Monitor how AI answer engines mention and cite your brand, and structure content for Generative Engine Optimization.",
        "h1": "Measure and improve how AI answer engines understand your brand.",
        "lead": "As buyers ask AI assistants for recommendations and comparisons, knowing whether your brand appears—and how accurately it is described—has become essential.",
        "capabilities": [
            ("Prompt-level visibility tracking", "Monitor a curated set of buyer-intent prompts across major AI answer experiences.", ""),
            ("Brand mention & accuracy review", "Check whether your positioning, services, and regional presence are represented accurately.", ""),
            ("Citation & source analysis", "See which URLs—yours or third-party sites—are being referenced as supporting sources.", ""),
            ("Answer-engine content structure", "Guidance on clear definitions, FAQ schema, and verifiable facts without making unrealistic ranking guarantees.", ""),
        ],
        "photo": PHOTOS["agency_team"],
    },
    {
        "file": "platform-automation.html",
        "path": "/platform/automation",
        "key": "website.novaraise_platform_automation",
        "nav_name": "Marketing Automation",
        "badge": "Marketing Automation",
        "stage": "Planned Roadmap",
        "title": "Marketing Automation | Novaraise",
        "description": "Coordinate recurring marketing workflows, review reminders, and campaign execution with clarity.",
        "h1": "Automate repetitive coordination while keeping strategy human.",
        "lead": "Good marketing automation removes manual handoffs between research, writing, review, and reporting—without spamming customers or publishing unverified AI text.",
        "capabilities": [
            ("Trigger-based content reminders", "Flag pages when search visibility drops or competitor messaging changes.", ""),
            ("Structured review workflows", "Route drafts automatically to subject-matter experts or founders for sign-off.", ""),
            ("Recurring visibility snapshots", "Schedule weekly or monthly search and GEO summaries for stakeholders.", ""),
            ("Honest roadmap transparency", "Core automation triggers are part of our planned expansion alongside early-access partners.", ""),
        ],
        "photo": PHOTOS["workspace"],
    },
    {
        "file": "platform-analytics.html",
        "path": "/platform/analytics",
        "key": "website.novaraise_platform_analytics",
        "nav_name": "Analytics & Reporting",
        "badge": "Analytics & Reporting",
        "stage": "Early-Access Prototype",
        "title": "Analytics & Reporting | Novaraise",
        "description": "Measure SEO trends, AI visibility shifts, and campaign performance in clear executive summaries.",
        "h1": "Connect visibility, campaigns, and measurable business outcomes.",
        "lead": "Business leaders do not need another wall of unlabelled charts. Novaraise organizes performance data around clear questions: what changed, why it matters, and what to do next.",
        "capabilities": [
            ("Unified SEO + GEO trend views", "Track organic search progress alongside AI answer visibility in one place.", ""),
            ("Competitor benchmarking", "Compare share-of-voice trends against key peers over time.", ""),
            ("Conversion & inquiry attribution", "See which educational guides and landing pages drive early-access or demo inquiries.", ""),
            ("Client-ready summaries", "Export clean, plain-language reports for leadership teams or agency clients.", ""),
        ],
        "photo": PHOTOS["founder"],
    },
]

GEO_EXPLORER_SECTION = """
    <section class="py-16 px-4 sm:px-6 lg:px-8 bg-slate-50 border-t border-slate-200/80">
      <div class="max-w-6xl mx-auto space-y-8">
        <div class="flex flex-col md:flex-row md:items-end justify-between gap-4">
          <div class="space-y-2 max-w-2xl">
            <span class="text-xs font-mono uppercase tracking-wider text-nr-emerald font-semibold">Interactive Prompt Explorer</span>
            <h2 class="text-2xl sm:text-3xl font-display font-bold text-nr-navy">Traditional Search vs. AI Answer Engines</h2>
            <p class="text-sm text-slate-600">Select a buyer prompt below to compare how traditional search links differ from synthesized AI answers (illustrative simulation).</p>
          </div>
          <span class="text-xs font-mono px-3 py-1 rounded-lg bg-amber-50 border border-amber-200 text-amber-800 shrink-0">Illustrative Example</span>
        </div>

        <div class="flex flex-wrap gap-2">
          <button type="button" onclick="selectGeoPrompt(0)" id="gp-btn-0" class="gp-btn px-4 py-2 rounded-xl text-xs font-semibold bg-nr-navy text-white">"Best way to measure AI search visibility"</button>
          <button type="button" onclick="selectGeoPrompt(1)" id="gp-btn-1" class="gp-btn px-4 py-2 rounded-xl text-xs font-semibold bg-white text-slate-700 border border-slate-200 hover:bg-slate-100">"How agencies consolidate SEO &amp; GEO reporting"</button>
          <button type="button" onclick="selectGeoPrompt(2)" id="gp-btn-2" class="gp-btn px-4 py-2 rounded-xl text-xs font-semibold bg-white text-slate-700 border border-slate-200 hover:bg-slate-100">"SEO vs GEO for growing B2B companies"</button>
        </div>

        <div class="grid grid-cols-1 md:grid-cols-2 gap-6">
          <div class="p-6 rounded-2xl bg-white border border-slate-200 space-y-3">
            <div class="text-xs font-mono uppercase text-slate-500 font-semibold">Traditional Search (Ranked Links)</div>
            <div id="gp-seo" class="space-y-2.5 text-sm"></div>
          </div>
          <div class="p-6 rounded-2xl bg-nr-navy text-white border border-slate-800 space-y-3">
            <div class="text-xs font-mono uppercase text-emerald-400 font-semibold">Generative Answer Engine (Synthesized Response)</div>
            <div id="gp-geo" class="space-y-3 text-sm text-slate-200"></div>
          </div>
        </div>
      </div>
    </section>

    <script>
      const GEO_PROMPTS = [
        {
          seo: [
            { title: "10 Tools to Track Brand Mentions — Directory", url: "example-directory.com/tools", note: "Listicle page ranking on keyword match" },
            { title: "How can businesses measure visibility in AI search?", url: "novaraise.et/resources/how-to-measure-ai-search-visibility", note: "Dedicated educational guide" }
          ],
          geoSummary: "AI answers summarize the core methodology—tracking a consistent prompt set, checking brand mention accuracy, and logging cited URLs—then cite clear, structured guides directly.",
          geoCited: "Cited source: novaraise.et/resources/how-to-measure-ai-search-visibility"
        },
        {
          seo: [
            { title: "Agency Reporting Templates Spreadsheet", url: "example-templates.com/seo-sheet", note: "Downloadable spreadsheet" },
            { title: "Solutions for Digital Agencies — Novaraise", url: "novaraise.et/solutions/agencies", note: "Workflow overview page" }
          ],
          geoSummary: "Answer engines favor platforms that clearly explain how search research, AI visibility benchmarks, and client reporting connect in one workflow without inflated claims.",
          geoCited: "Cited source: novaraise.et/solutions/agencies"
        },
        {
          seo: [
            { title: "What is SEO? Beginner Guide", url: "example-wiki.org/seo", note: "Broad definition page" },
            { title: "SEO vs GEO: What is the difference?", url: "novaraise.et/resources/seo-vs-geo", note: "Direct comparison article" }
          ],
          geoSummary: "Synthesized answers directly contrast ranking URLs (SEO) with representing brand entities inside generated summaries (GEO), drawing from pages with clear headings and definitions.",
          geoCited: "Cited source: novaraise.et/resources/seo-vs-geo"
        }
      ];
      function selectGeoPrompt(idx) {
        [0,1,2].forEach(i => {
          const b = document.getElementById('gp-btn-' + i);
          if (!b) return;
          b.className = i === idx
            ? 'gp-btn px-4 py-2 rounded-xl text-xs font-semibold bg-nr-navy text-white'
            : 'gp-btn px-4 py-2 rounded-xl text-xs font-semibold bg-white text-slate-700 border border-slate-200 hover:bg-slate-100';
        });
        const item = GEO_PROMPTS[idx];
        document.getElementById('gp-seo').innerHTML = item.seo.map(r => `
          <div class="p-3 rounded-xl bg-slate-50 border border-slate-200">
            <div class="font-semibold text-nr-blue">${r.title}</div>
            <div class="text-xs font-mono text-slate-500 mt-0.5">${r.url}</div>
            <div class="text-xs text-slate-600 mt-1">${r.note}</div>
          </div>`).join('');
        document.getElementById('gp-geo').innerHTML = `
          <p class="leading-relaxed">${item.geoSummary}</p>
          <div class="p-3 rounded-xl bg-slate-900 border border-slate-800 text-xs font-mono text-emerald-300">${item.geoCited}</div>`;
      }
      document.addEventListener('DOMContentLoaded', () => selectGeoPrompt(0));
    </script>
"""


def build_platform_page(cfg: dict) -> str:
    app_ld = json.dumps({
        "@context": "https://schema.org",
        "@type": "SoftwareApplication",
        "name": f"Novaraise — {cfg['nav_name']}",
        "applicationCategory": "BusinessApplication",
        "operatingSystem": "Web",
        "url": f"{SITE_URL}{cfg['path']}",
        "description": cfg["description"],
    })
    head = render_head(cfg["title"], cfg["description"], cfg["path"], json_ld=app_ld)
    header = render_header(active_group="platform", active_path=cfg["path"])

    cap_cards = []
    for cap in cfg["capabilities"]:
        title, desc, link = cap
        link_html = f'<a href="{link}" class="inline-flex items-center gap-1 text-sm font-semibold text-nr-blue hover:underline mt-3"><span>Learn more</span><i data-lucide="arrow-right" class="w-4 h-4"></i></a>' if link else ""
        cap_cards.append(f"""
          <div class="p-6 rounded-2xl bg-white border border-slate-200 space-y-2.5">
            <h2 class="text-lg font-display font-bold text-slate-900">{title}</h2>
            <p class="text-sm text-slate-600 leading-relaxed">{desc}</p>
            {link_html}
          </div>""")

    extra = GEO_EXPLORER_SECTION if cfg["path"] == "/platform/geo" else ""

    body = f"""
  <main id="main-content">
    <section class="bg-slate-50 border-b border-slate-200/80 pt-14 pb-16 px-4 sm:px-6 lg:px-8">
      <div class="max-w-7xl mx-auto grid grid-cols-1 lg:grid-cols-12 gap-10 items-center">
        <div class="lg:col-span-7 space-y-5">
          <div class="flex flex-wrap items-center gap-2.5">
            <span class="px-3 py-1 rounded-full bg-blue-50 border border-blue-200 text-xs font-semibold text-nr-blue">{cfg['badge']}</span>
            <span class="px-3 py-1 rounded-full bg-amber-50 border border-amber-200 text-xs font-mono text-amber-800">{cfg['stage']}</span>
          </div>
          <h1 class="text-3xl sm:text-5xl font-display font-extrabold text-nr-navy leading-tight">{cfg['h1']}</h1>
          <p class="text-base sm:text-lg text-slate-600 leading-relaxed max-w-2xl">{cfg['lead']}</p>
          <div class="flex flex-col sm:flex-row gap-3 pt-2">
            <a href="/early-access" class="inline-flex items-center justify-center gap-2 px-6 py-3.5 rounded-xl text-sm font-semibold text-white bg-nr-blue hover:bg-nr-blueHover transition-colors">
              <span>Request Early Access</span>
              <i data-lucide="arrow-right" class="w-4 h-4"></i>
            </a>
            <a href="/#product-experience" class="inline-flex items-center justify-center gap-2 px-6 py-3.5 rounded-xl text-sm font-semibold text-slate-800 bg-white border border-slate-300 hover:bg-slate-50 transition-colors">
              <span>View Conceptual Demos</span>
            </a>
          </div>
        </div>
        <div class="lg:col-span-5">
          <div class="rounded-2xl overflow-hidden border border-slate-200 shadow-lg bg-white">
            <img src="{cfg['photo']['src']}" alt="{cfg['photo']['alt']}" class="w-full aspect-[4/3] object-cover" />
          </div>
        </div>
      </div>
    </section>

    <section class="py-16 px-4 sm:px-6 lg:px-8 bg-white">
      <div class="max-w-7xl mx-auto">
        <div class="max-w-2xl mb-10 space-y-2">
          <h2 class="text-2xl sm:text-3xl font-display font-bold text-nr-navy">Core Capabilities &amp; Design Focus</h2>
          <p class="text-sm text-slate-600">Built to connect market discovery with practical execution—without unnecessary complexity.</p>
        </div>
        <div class="grid grid-cols-1 md:grid-cols-2 gap-6">
          {''.join(cap_cards)}
        </div>
      </div>
    </section>

    {extra}
    {render_final_cta()}
  </main>"""
    return head + header + body + render_footer()
