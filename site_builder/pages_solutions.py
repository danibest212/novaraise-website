"""
Novaraise Solutions Pages Builder (4 audience-specific pages)
"""

from .design_system import (
    PHOTOS, render_head, render_header, render_final_cta, render_footer
)

SOLUTIONS_PAGES = [
    {
        "file": "solutions-growing-businesses.html",
        "path": "/solutions/growing-businesses",
        "key": "website.novaraise_solutions_growing",
        "badge": "For Growing Businesses",
        "title": "For Growing Businesses | Novaraise",
        "description": "Understand your market, improve your online visibility, and make better marketing decisions with Novaraise.",
        "h1": "Understand your market, improve your online visibility, and make better marketing decisions.",
        "lead": "Growing businesses and SMEs rarely have spare time to stitch together five analytics tools. Novaraise gives you a clear view of how customers find you and what to publish next.",
        "photo": PHOTOS["growing_business"],
        "pain_points": [
            ("Limited marketing bandwidth", "Small teams cannot afford to spend days exporting keyword sheets or guessing which topics matter."),
            ("Unclear return on content", "Publishing occasional blog posts without search or AI visibility tracking makes progress hard to measure."),
            ("Local and regional competition", "Whether you serve Addis Ababa, East Africa, or international buyers, customers compare options online before reaching out."),
        ],
        "outcomes": [
            "Spot high-intent customer questions in your industry.",
            "Keep your company description and services clear for both search engines and AI answers.",
            "Track steady progress in plain-language monthly summaries.",
        ],
    },
    {
        "file": "solutions-marketing-teams.html",
        "path": "/solutions/marketing-teams",
        "key": "website.novaraise_solutions_teams",
        "badge": "For Marketing Teams",
        "title": "For Marketing Teams | Novaraise",
        "description": "Reduce disconnected processes and make your marketing operations more organized with Novaraise.",
        "h1": "Reduce disconnected processes and make your marketing operations more organized.",
        "lead": "In-house marketing teams do their best work when search research, content creation, and performance measurement live in one shared rhythm.",
        "photo": PHOTOS["marketing_team"],
        "pain_points": [
            ("Research separated from execution", "SEO findings sit in one folder while content calendars and campaign briefs live somewhere else."),
            ("Brand voice drift", "Using disconnected AI writing tools often leads to generic copy that does not reflect company expertise."),
            ("Time-consuming stakeholder reporting", "Teams spend hours each month assembling updates for leadership instead of shipping better campaigns."),
        ],
        "outcomes": [
            "Connect keyword and GEO opportunities directly to structured content briefs.",
            "Maintain human editorial review and consistent brand standards.",
            "Share clear visibility and conversion summaries with leadership.",
        ],
    },
    {
        "file": "solutions-agencies.html",
        "path": "/solutions/agencies",
        "key": "website.novaraise_solutions_agencies",
        "badge": "For Digital Agencies",
        "title": "For Digital Agencies | Novaraise",
        "description": "Bring research, client visibility insights, and campaign intelligence into a more connected workflow.",
        "h1": "Bring research, client visibility insights, and campaign intelligence into a more connected workflow.",
        "lead": "Clients are increasingly asking agencies how their brand appears in AI search—not just Google rankings. Novaraise helps agencies research, execute, and report across both.",
        "photo": PHOTOS["agency_team"],
        "pain_points": [
            ("Fragmented client toolkits", "Switching between separate SEO, AI monitoring, and content planning tools slows down account teams."),
            ("New client questions on AI visibility", "Agencies need a structured, honest way to benchmark and explain Generative Engine Optimization."),
            ("Manual client reporting", "Compiling monthly visibility trends across multiple accounts takes valuable strategist hours."),
        ],
        "outcomes": [
            "Organize search and AI visibility benchmarks per client.",
            "Turn opportunity gaps into clear, review-ready campaign briefs.",
            "Deliver transparent client updates grounded in real visibility trends.",
        ],
    },
    {
        "file": "solutions-founders.html",
        "path": "/solutions/founders",
        "key": "website.novaraise_solutions_founders",
        "badge": "For Entrepreneurs & Founders",
        "title": "For Entrepreneurs & Founders | Novaraise",
        "description": "Access a clearer picture of your market and the opportunities available to your business.",
        "h1": "Access a clearer picture of your market and the opportunities available to your business.",
        "lead": "As a founder, you need honest market intelligence and a practical way to build visibility—without hiring a large marketing department on day one.",
        "photo": PHOTOS["founder"],
        "pain_points": [
            ("Too much noise, not enough signal", "Founders are bombarded with complex marketing jargon when they just want to know how buyers find solutions like theirs."),
            ("Competing against established brands", "Clear, helpful positioning on specific customer questions helps emerging businesses stand out."),
            ("Limited time for trial and error", "Every hour spent on marketing needs to connect to real customer conversations."),
        ],
        "outcomes": [
            "Understand how buyers phrase their problems in search and AI tools.",
            "Build foundational product and educational pages with clear messaging.",
            "Track early traction and focus on what brings qualified inquiries.",
        ],
    },
]


def build_solution_page(cfg: dict) -> str:
    head = render_head(cfg["title"], cfg["description"], cfg["path"])
    header = render_header(active_group="solutions", active_path=cfg["path"])

    pain_html = "".join([
        f"""<div class="p-6 rounded-2xl bg-slate-50 border border-slate-200 space-y-2">
          <h3 class="text-base font-display font-bold text-slate-900">{p[0]}</h3>
          <p class="text-sm text-slate-600 leading-relaxed">{p[1]}</p>
        </div>"""
        for p in cfg["pain_points"]
    ])

    outcomes_html = "".join([
        f"""<li class="flex items-start gap-3 text-sm text-slate-700">
          <i data-lucide="check-circle-2" class="w-5 h-5 text-nr-emerald shrink-0 mt-0.5"></i>
          <span>{o}</span>
        </li>"""
        for o in cfg["outcomes"]
    ])

    img_cls = "w-full aspect-[16/10] object-cover object-top" if "ngo_grant_meeting" in cfg["photo"]["src"] else "w-full aspect-[16/10] object-cover"

    body = f"""
  <main id="main-content">
    <section class="bg-slate-50 border-b border-slate-200/80 pt-14 pb-16 px-4 sm:px-6 lg:px-8">
      <div class="max-w-7xl mx-auto grid grid-cols-1 lg:grid-cols-12 gap-10 items-center">
        <div class="lg:col-span-6 space-y-5">
          <span class="inline-block px-3 py-1 rounded-full bg-blue-50 border border-blue-200 text-xs font-semibold text-nr-blue">{cfg['badge']}</span>
          <h1 class="text-3xl sm:text-4xl lg:text-5xl font-display font-extrabold text-nr-navy leading-tight">{cfg['h1']}</h1>
          <p class="text-base sm:text-lg text-slate-600 leading-relaxed">{cfg['lead']}</p>
          <div class="flex flex-col sm:flex-row gap-3 pt-2">
            <a href="/early-access" class="inline-flex items-center justify-center gap-2 px-6 py-3.5 rounded-xl text-sm font-semibold text-white bg-nr-blue hover:bg-nr-blueHover transition-colors">
              <span>Request Early Access</span>
              <i data-lucide="arrow-right" class="w-4 h-4"></i>
            </a>
            <a href="/platform" class="inline-flex items-center justify-center gap-2 px-6 py-3.5 rounded-xl text-sm font-semibold text-slate-800 bg-white border border-slate-300 hover:bg-slate-50 transition-colors">
              <span>Explore the Platform</span>
            </a>
          </div>
        </div>
        <div class="lg:col-span-6">
          <div class="rounded-2xl overflow-hidden border border-slate-200 shadow-lg bg-white">
            <img src="{cfg['photo']['src']}" alt="{cfg['photo']['alt']}" class="{img_cls}" />
          </div>
        </div>
      </div>
    </section>

    <section class="py-16 px-4 sm:px-6 lg:px-8 bg-white border-b border-slate-200/70">
      <div class="max-w-7xl mx-auto">
        <h2 class="text-2xl sm:text-3xl font-display font-bold text-nr-navy mb-8">Common Challenges We Help Address</h2>
        <div class="grid grid-cols-1 md:grid-cols-3 gap-6">
          {pain_html}
        </div>
      </div>
    </section>

    <section class="py-16 px-4 sm:px-6 lg:px-8 bg-slate-50">
      <div class="max-w-4xl mx-auto bg-white rounded-2xl border border-slate-200 p-8 space-y-5">
        <h2 class="text-2xl font-display font-bold text-nr-navy">How Novaraise Fits Your Workflow</h2>
        <ul class="space-y-3.5">
          {outcomes_html}
        </ul>
      </div>
    </section>

    {render_final_cta()}
  </main>"""
    return head + header + body + render_footer()
