"""
Novaraise Resources Pages Builder (6 hub/guide pages + 6 individual article pages)
"""

import json
from .design_system import (
    SITE_URL, render_head, render_header, render_final_cta, render_footer
)
from .data_content import ARTICLES, FAQS, PILOT_SCENARIOS


def build_resources_hub() -> str:
    head = render_head(
        title="Insights & Articles | Novaraise Resources",
        description="Practical, human-written guides on Generative Engine Optimization (GEO), SEO intelligence, AI visibility measurement, and brand-safe marketing.",
        path="/resources",
    )
    header = render_header(active_group="resources", active_path="/resources")

    toc_links = "".join([
        f'<a href="/resources/{a["slug"]}" class="block px-3 py-2 rounded-lg text-sm text-slate-700 hover:bg-slate-100 hover:text-nr-blue transition-colors">{a["title"]}</a>'
        for a in ARTICLES
    ])

    articles_html = []
    for art in ARTICLES:
        secs_html = "".join([
            f"""<div class="space-y-2">
              <h3 class="text-lg font-display font-bold text-slate-900">{s[0]}</h3>
              <p class="text-sm sm:text-base text-slate-600 leading-relaxed">{s[1]}</p>
            </div>"""
            for s in art["sections"]
        ])
        articles_html.append(f"""
        <article id="{art['id']}" class="scroll-mt-24 bg-white rounded-2xl border border-slate-200 p-7 sm:p-9 space-y-6">
          <div class="flex flex-wrap items-center gap-3 text-xs font-mono text-slate-500">
            <span class="px-2.5 py-1 rounded-md bg-blue-50 text-nr-blue font-semibold">{art['category']}</span>
            <span>{art['read_time']}</span>
          </div>
          <h2 class="text-2xl sm:text-3xl font-display font-bold text-nr-navy leading-snug">
            <a href="/resources/{art['slug']}" class="hover:text-nr-blue transition-colors">{art['title']}</a>
          </h2>
          <p class="text-base text-slate-700 font-medium leading-relaxed border-l-2 border-nr-blue pl-4">{art['summary']}</p>
          <div class="space-y-5 pt-2">
            {secs_html}
          </div>
          <div class="pt-4 border-t border-slate-100">
            <a href="/resources/{art['slug']}" class="inline-flex items-center gap-1.5 text-sm font-semibold text-nr-blue hover:underline">
              <span>Open dedicated article page</span>
              <i data-lucide="arrow-right" class="w-4 h-4"></i>
            </a>
          </div>
        </article>""")

    body = f"""
  <main id="main-content">
    <section class="bg-slate-50 border-b border-slate-200/80 pt-14 pb-12 px-4 sm:px-6 lg:px-8">
      <div class="max-w-7xl mx-auto space-y-4">
        <span class="inline-block px-3 py-1 rounded-full bg-blue-50 border border-blue-200 text-xs font-semibold text-nr-blue">Resources &amp; Education</span>
        <h1 class="text-3xl sm:text-5xl font-display font-extrabold text-nr-navy max-w-3xl">Insights and Articles</h1>
        <p class="text-base sm:text-lg text-slate-600 max-w-2xl leading-relaxed">
          Clear, practical writing on Generative Engine Optimization, search visibility, and building a connected marketing workflow.
        </p>
      </div>
    </section>

    <section class="py-14 px-4 sm:px-6 lg:px-8 bg-white">
      <div class="max-w-7xl mx-auto grid grid-cols-1 lg:grid-cols-12 gap-10">
        <aside class="lg:col-span-4">
          <div class="sticky top-24 p-5 rounded-2xl bg-slate-50 border border-slate-200 space-y-3">
            <div class="text-xs font-mono uppercase tracking-wider text-slate-500 font-semibold px-3">In This Library</div>
            <nav class="space-y-1" aria-label="Article index">
              {toc_links}
            </nav>
            <div class="pt-3 border-t border-slate-200 space-y-1 px-3">
              <a href="/resources/seo-guides" class="block py-1.5 text-sm font-medium text-nr-blue hover:underline">SEO Guides &rarr;</a>
              <a href="/resources/geo-guides" class="block py-1.5 text-sm font-medium text-nr-blue hover:underline">GEO Guides &rarr;</a>
              <a href="/resources/playbooks" class="block py-1.5 text-sm font-medium text-nr-blue hover:underline">Marketing Playbooks &rarr;</a>
              <a href="/resources/faq" class="block py-1.5 text-sm font-medium text-nr-blue hover:underline">FAQ &rarr;</a>
            </div>
          </div>
        </aside>

        <div class="lg:col-span-8 space-y-8">
          {''.join(articles_html)}
        </div>
      </div>
    </section>

    {render_final_cta()}
  </main>"""
    return head + header + body + render_footer()


def build_seo_guides_page() -> str:
    head = render_head(
        title="SEO Guides | Novaraise Resources",
        description="Foundational SEO guides for growing businesses: search intent, site architecture, technical health, and content clarity.",
        path="/resources/seo-guides",
    )
    header = render_header(active_group="resources", active_path="/resources/seo-guides")
    guides = [
        ("01 / Search Intent Foundations", "Map buyer questions before writing", "Group keywords by what the buyer is trying to solve—problem awareness, solution comparison, or vendor evaluation—rather than chasing raw search volume alone."),
        ("02 / Technical Crawlability", "Keep your site fast, clean, and indexable", "Use logical URLs, unique title tags, canonical links, XML sitemaps, and clean mobile layouts so search engines can index every important page without friction."),
        ("03 / On-Page Structure", "Write for humans first, structure for machines", "Use one clear H1 per page, descriptive H2/H3 subheadings, concise paragraphs, and internal links that connect related guides to product pages."),
        ("04 / Steady Measurement", "Track rankings alongside qualified inquiries", "Review ranking movements alongside actual demo or early-access conversions so SEO work stays tied to commercial outcomes."),
    ]
    cards = "".join([
        f"""<div class="p-7 rounded-2xl bg-white border border-slate-200 space-y-3">
          <span class="text-xs font-mono font-semibold text-nr-blue">{g[0]}</span>
          <h2 class="text-xl font-display font-bold text-slate-900">{g[1]}</h2>
          <p class="text-sm text-slate-600 leading-relaxed">{g[2]}</p>
        </div>""" for g in guides
    ])
    body = f"""
  <main id="main-content">
    <section class="bg-slate-50 border-b border-slate-200/80 pt-14 pb-12 px-4 sm:px-6 lg:px-8">
      <div class="max-w-4xl mx-auto space-y-4">
        <span class="inline-block px-3 py-1 rounded-full bg-blue-50 border border-blue-200 text-xs font-semibold text-nr-blue">SEO Guides</span>
        <h1 class="text-3xl sm:text-5xl font-display font-extrabold text-nr-navy">Foundations for sustainable search visibility.</h1>
        <p class="text-base sm:text-lg text-slate-600 leading-relaxed">Practical principles that help businesses earn durable organic traffic without keyword stuffing or shortcuts.</p>
      </div>
    </section>
    <section class="py-14 px-4 sm:px-6 lg:px-8 bg-white">
      <div class="max-w-5xl mx-auto grid grid-cols-1 md:grid-cols-2 gap-6">{cards}</div>
    </section>
    {render_final_cta()}
  </main>"""
    return head + header + body + render_footer()


def build_geo_guides_page() -> str:
    head = render_head(
        title="GEO Guides | Novaraise Resources",
        description="Learn how Generative Engine Optimization (GEO) helps AI answer engines accurately understand and reference your business.",
        path="/resources/geo-guides",
    )
    header = render_header(active_group="resources", active_path="/resources/geo-guides")
    guides = [
        ("01 / Entity Clarity", "Define who you are and what you do in plain language", "AI systems rely on clear, consistent descriptions across your homepage, about page, and structured data. Avoid vague slogans that obscure your actual offering."),
        ("02 / Direct Answers", "Answer buyer questions clearly on your own domain", "Pages that state definitions, comparisons, and scope directly are easier for answer engines to summarize accurately."),
        ("03 / Verifiable Credibility", "Avoid exaggerated claims and unverified metrics", "Transparent explanations of your product stage, company details, and methodology build trust with both human readers and automated evaluators."),
        ("04 / Prompt Monitoring", "Measure visibility across real buyer prompts", "Track a consistent set of category and comparison prompts over time to see where your brand appears and where gaps remain. No tool can guarantee citations."),
    ]
    cards = "".join([
        f"""<div class="p-7 rounded-2xl bg-white border border-slate-200 space-y-3">
          <span class="text-xs font-mono font-semibold text-nr-emerald">{g[0]}</span>
          <h2 class="text-xl font-display font-bold text-slate-900">{g[1]}</h2>
          <p class="text-sm text-slate-600 leading-relaxed">{g[2]}</p>
        </div>""" for g in guides
    ])
    body = f"""
  <main id="main-content">
    <section class="bg-slate-50 border-b border-slate-200/80 pt-14 pb-12 px-4 sm:px-6 lg:px-8">
      <div class="max-w-4xl mx-auto space-y-4">
        <span class="inline-block px-3 py-1 rounded-full bg-emerald-50 border border-emerald-200 text-xs font-semibold text-nr-emerald">GEO Guides</span>
        <h1 class="text-3xl sm:text-5xl font-display font-extrabold text-nr-navy">Structuring your brand for AI-powered discovery.</h1>
        <p class="text-base sm:text-lg text-slate-600 leading-relaxed">How Generative Engine Optimization complements traditional SEO and helps answer engines represent your business accurately.</p>
      </div>
    </section>
    <section class="py-14 px-4 sm:px-6 lg:px-8 bg-white">
      <div class="max-w-5xl mx-auto grid grid-cols-1 md:grid-cols-2 gap-6">{cards}</div>
    </section>
    {render_final_cta()}
  </main>"""
    return head + header + body + render_footer()


def build_playbooks_page() -> str:
    head = render_head(
        title="Marketing Playbooks | Novaraise Resources",
        description="Step-by-step operating playbooks for lean marketing teams, founders, and digital agencies.",
        path="/resources/playbooks",
    )
    header = render_header(active_group="resources", active_path="/resources/playbooks")
    playbooks = [
        ("Playbook 01", "Weekly 60-Minute Visibility Review", "A lightweight weekly checklist to review search queries, check AI answer mentions for core prompts, and pick one high-impact page update."),
        ("Playbook 02", "Turning Competitor Gaps into Educational Guides", "How to compare peer topic coverage, identify unanswered customer questions, and ship a clear, human-reviewed guide in under a week."),
        ("Playbook 03", "Human-in-the-Loop AI Content Workflow", "A four-step editorial workflow—Research Brief, Structured Draft, Fact & Voice Check, Measure—so AI speeds up work without eroding trust."),
    ]
    cards = "".join([
        f"""<div class="p-7 rounded-2xl bg-white border border-slate-200 space-y-3">
          <span class="text-xs font-mono font-semibold text-nr-blue">{p[0]}</span>
          <h2 class="text-xl font-display font-bold text-slate-900">{p[1]}</h2>
          <p class="text-sm text-slate-600 leading-relaxed">{p[2]}</p>
        </div>""" for p in playbooks
    ])
    body = f"""
  <main id="main-content">
    <section class="bg-slate-50 border-b border-slate-200/80 pt-14 pb-12 px-4 sm:px-6 lg:px-8">
      <div class="max-w-4xl mx-auto space-y-4">
        <span class="inline-block px-3 py-1 rounded-full bg-blue-50 border border-blue-200 text-xs font-semibold text-nr-blue">Marketing Playbooks</span>
        <h1 class="text-3xl sm:text-5xl font-display font-extrabold text-nr-navy">Repeatable workflows for connected marketing teams.</h1>
        <p class="text-base sm:text-lg text-slate-600 leading-relaxed">Practical operating rhythms designed for real teams with limited time.</p>
      </div>
    </section>
    <section class="py-14 px-4 sm:px-6 lg:px-8 bg-white">
      <div class="max-w-5xl mx-auto grid grid-cols-1 md:grid-cols-3 gap-6">{cards}</div>
    </section>
    {render_final_cta()}
  </main>"""
    return head + header + body + render_footer()


def build_case_studies_page() -> str:
    head = render_head(
        title="Illustrative Pilot Scenarios | Novaraise Resources",
        description="Explore how growing businesses, agencies, and founders can apply Novaraise workflows. Transparently labeled illustrative scenarios.",
        path="/resources/case-studies",
    )
    header = render_header(active_group="resources", active_path="/resources/case-studies")
    cards = []
    for sc in PILOT_SCENARIOS:
        steps = "".join([f'<li class="flex items-start gap-2.5 text-sm text-slate-700"><i data-lucide="arrow-right" class="w-4 h-4 text-nr-blue shrink-0 mt-0.5"></i><span>{s}</span></li>' for s in sc["workflow"]])
        cards.append(f"""
        <div class="p-7 rounded-2xl bg-white border border-slate-200 space-y-4">
          <div class="flex flex-wrap items-center justify-between gap-2">
            <span class="text-xs font-mono font-semibold text-nr-blue bg-blue-50 px-2.5 py-1 rounded-md">{sc['tag']}</span>
            <span class="text-xs font-medium text-slate-500">{sc['audience']}</span>
          </div>
          <h2 class="text-2xl font-display font-bold text-slate-900">{sc['title']}</h2>
          <p class="text-sm text-slate-600 leading-relaxed"><strong>Challenge:</strong> {sc['challenge']}</p>
          <div class="space-y-2 pt-1">
            <div class="text-xs font-mono uppercase tracking-wider text-slate-500 font-semibold">Intended 4-Stage Workflow</div>
            <ul class="space-y-2">{steps}</ul>
          </div>
          <div class="p-3 rounded-xl bg-amber-50 border border-amber-200 text-xs text-amber-900">{sc['note']}</div>
        </div>""")

    body = f"""
  <main id="main-content">
    <section class="bg-slate-50 border-b border-slate-200/80 pt-14 pb-12 px-4 sm:px-6 lg:px-8">
      <div class="max-w-4xl mx-auto space-y-4">
        <span class="inline-block px-3 py-1 rounded-full bg-amber-50 border border-amber-200 text-xs font-semibold text-amber-800">Illustrative Pilot Scenarios</span>
        <h1 class="text-3xl sm:text-5xl font-display font-extrabold text-nr-navy">How teams apply Novaraise in practice.</h1>
        <p class="text-base sm:text-lg text-slate-600 leading-relaxed">
          Because Novaraise is an emerging platform in early access, we do not publish fabricated customer metrics or invented testimonials. Below are illustrative workflow scenarios showing how different teams use the platform.
        </p>
      </div>
    </section>
    <section class="py-14 px-4 sm:px-6 lg:px-8 bg-white">
      <div class="max-w-5xl mx-auto space-y-6">{''.join(cards)}</div>
    </section>
    {render_final_cta()}
  </main>"""
    return head + header + body + render_footer()


def build_faq_page() -> str:
    faq_ld = json.dumps({
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {
                "@type": "Question",
                "name": item["q"],
                "acceptedAnswer": {"@type": "Answer", "text": item["a"]},
            }
            for item in FAQS
        ],
    })
    head = render_head(
        title="Frequently Asked Questions | Novaraise",
        description="Clear answers about the Novaraise AI marketing, SEO, and GEO platform, early access, and product transparency.",
        path="/resources/faq",
        json_ld=faq_ld,
    )
    header = render_header(active_group="resources", active_path="/resources/faq")

    items_html = []
    for idx, item in enumerate(FAQS):
        items_html.append(f"""
        <div class="border border-slate-200 rounded-2xl bg-white overflow-hidden">
          <button type="button" onclick="toggleFaq({idx})" id="faq-btn-{idx}" aria-expanded="false" aria-controls="faq-ans-{idx}" class="w-full px-6 py-5 text-left flex items-center justify-between gap-4 hover:bg-slate-50 transition-colors">
            <span class="text-base font-display font-bold text-slate-900">{item['q']}</span>
            <i data-lucide="chevron-down" id="faq-icon-{idx}" class="w-5 h-5 text-slate-400 shrink-0 transition-transform duration-200"></i>
          </button>
          <div id="faq-ans-{idx}" class="hidden px-6 pb-5 text-sm text-slate-600 leading-relaxed border-t border-slate-100 pt-4">
            {item['a']}
          </div>
        </div>""")

    body = f"""
  <main id="main-content">
    <section class="bg-slate-50 border-b border-slate-200/80 pt-14 pb-12 px-4 sm:px-6 lg:px-8">
      <div class="max-w-3xl mx-auto space-y-4">
        <span class="inline-block px-3 py-1 rounded-full bg-blue-50 border border-blue-200 text-xs font-semibold text-nr-blue">FAQ</span>
        <h1 class="text-3xl sm:text-5xl font-display font-extrabold text-nr-navy">Frequently Asked Questions</h1>
        <p class="text-base sm:text-lg text-slate-600 leading-relaxed">Straightforward answers about what Novaraise is building, how early access works, and what to expect.</p>
      </div>
    </section>

    <section class="py-14 px-4 sm:px-6 lg:px-8 bg-white">
      <div class="max-w-3xl mx-auto space-y-3.5">
        {''.join(items_html)}
      </div>
    </section>

    {render_final_cta()}
  </main>

  <script>
    function toggleFaq(idx) {{
      const ans = document.getElementById('faq-ans-' + idx);
      const btn = document.getElementById('faq-btn-' + idx);
      const icon = document.getElementById('faq-icon-' + idx);
      if (!ans || !btn) return;
      const isHidden = ans.classList.contains('hidden');
      ans.classList.toggle('hidden');
      btn.setAttribute('aria-expanded', isHidden ? 'true' : 'false');
      if (icon) icon.style.transform = isHidden ? 'rotate(180deg)' : 'rotate(0deg)';
    }}
  </script>"""
    return head + header + body + render_footer()


def build_article_page(idx: int, art: dict) -> str:
    path = f"/resources/{art['slug']}"
    art_ld = json.dumps({
        "@context": "https://schema.org",
        "@type": "Article",
        "headline": art["title"],
        "description": art["summary"],
        "url": f"{SITE_URL}{path}",
        "author": {"@type": "Organization", "name": "Novaraise Digital Solution PLC"},
        "publisher": {"@type": "Organization", "name": "Novaraise Digital Solution PLC", "url": SITE_URL},
    })
    head = render_head(
        title=f"{art['title']} | Novaraise",
        description=art["summary"],
        path=path,
        json_ld=art_ld,
    )
    header = render_header(active_group="resources", active_path="/resources")

    secs_html = "".join([
        f"""<section class="space-y-2.5">
          <h2 class="text-xl sm:text-2xl font-display font-bold text-slate-900">{s[0]}</h2>
          <p class="text-base text-slate-600 leading-relaxed">{s[1]}</p>
        </section>"""
        for s in art["sections"]
    ])

    prev_link = '<div></div>'
    if idx > 0:
        prev_art = ARTICLES[idx - 1]
        prev_link = f'<a href="/resources/{prev_art["slug"]}" class="p-4 rounded-xl border border-slate-200 hover:border-nr-blue/40 bg-slate-50 transition-colors"><div class="text-xs font-mono text-slate-500">&larr; Previous</div><div class="text-sm font-semibold text-slate-900 mt-1">{prev_art["title"]}</div></a>'

    next_link = '<div></div>'
    if idx < len(ARTICLES) - 1:
        next_art = ARTICLES[idx + 1]
        next_link = f'<a href="/resources/{next_art["slug"]}" class="p-4 rounded-xl border border-slate-200 hover:border-nr-blue/40 bg-slate-50 text-right transition-colors"><div class="text-xs font-mono text-slate-500">Next &rarr;</div><div class="text-sm font-semibold text-slate-900 mt-1">{next_art["title"]}</div></a>'

    body = f"""
  <main id="main-content">
    <section class="bg-slate-50 border-b border-slate-200/80 pt-12 pb-12 px-4 sm:px-6 lg:px-8">
      <div class="max-w-3xl mx-auto space-y-4">
        <nav aria-label="Breadcrumb" class="flex items-center gap-2 text-xs font-mono text-slate-500">
          <a href="/" class="hover:text-nr-blue">Home</a>
          <span>/</span>
          <a href="/resources" class="hover:text-nr-blue">Resources</a>
          <span>/</span>
          <span class="text-slate-700">{art['category']}</span>
        </nav>
        <div class="flex items-center gap-3 text-xs font-mono text-slate-500">
          <span class="px-2.5 py-1 rounded-md bg-blue-50 text-nr-blue font-semibold">{art['category']}</span>
          <span>{art['read_time']}</span>
        </div>
        <h1 class="text-3xl sm:text-4xl lg:text-5xl font-display font-extrabold text-nr-navy leading-tight">{art['title']}</h1>
        <p class="text-base sm:text-lg text-slate-600 leading-relaxed">{art['summary']}</p>
      </div>
    </section>

    <article class="py-14 px-4 sm:px-6 lg:px-8 bg-white">
      <div class="max-w-3xl mx-auto space-y-8">
        {secs_html}

        <div class="pt-8 border-t border-slate-200 grid grid-cols-1 sm:grid-cols-2 gap-4">
          {prev_link}
          {next_link}
        </div>
      </div>
    </article>

    {render_final_cta()}
  </main>"""
    return head + header + body + render_footer()
