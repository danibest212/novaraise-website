"""
Novaraise Homepage Builder (10-section SaaS customer journey + Interactive GEO Diagnostic)
"""

import json
from .design_system import (
    COMPANY, PHOTOS, SITE_URL, render_head, render_header, render_final_cta, render_footer
)
from .data_content import ARTICLES


def build_home_page() -> str:
    org_ld = json.dumps({
        "@context": "https://schema.org",
        "@type": "Organization",
        "name": COMPANY["name"],
        "alternateName": "Novaraise",
        "url": SITE_URL,
        "email": COMPANY["email"],
        "telephone": COMPANY["phone_href"],
        "address": {
            "@type": "PostalAddress",
            "addressLocality": "Addis Ababa",
            "addressCountry": "ET",
        },
        "description": COMPANY["positioning"],
    })

    head = render_head(
        title="Novaraise — AI Marketing, SEO & GEO Growth Intelligence Platform",
        description="An intelligent growth platform connecting search visibility, AI-powered marketing, and measurable business performance. Request early access.",
        path="/",
        json_ld=org_ld,
    )
    header = render_header(active_group="", active_path="/")

    articles_cards = []
    for art in ARTICLES:
        articles_cards.append(f"""
        <a href="/resources/{art['slug']}" class="group flex flex-col justify-between bg-white rounded-2xl border border-slate-200 p-6 hover:border-nr-blue/40 hover:shadow-lg hover:shadow-slate-900/5 transition-all">
          <div>
            <div class="flex items-center justify-between text-xs font-mono text-slate-500 mb-3">
              <span class="text-nr-blue font-semibold">{art['category']}</span>
              <span>{art['read_time']}</span>
            </div>
            <h3 class="text-lg font-display font-bold text-slate-900 group-hover:text-nr-blue transition-colors leading-snug mb-2.5">{art['title']}</h3>
            <p class="text-sm text-slate-600 leading-relaxed">{art['summary']}</p>
          </div>
          <div class="mt-5 pt-4 border-t border-slate-100 inline-flex items-center gap-1.5 text-sm font-semibold text-nr-blue">
            <span>Read article</span>
            <i data-lucide="arrow-right" class="w-4 h-4 group-hover:translate-x-0.5 transition-transform"></i>
          </div>
        </a>""")

    body = f"""
  <main id="main-content">
    <!-- SECTION 1: PREMIUM HERO EXPERIENCE -->
    <section class="relative overflow-hidden bg-gradient-to-b from-slate-50 via-white to-white pt-14 pb-20 lg:pt-20 lg:pb-28 border-b border-slate-200/70">
      <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div class="grid grid-cols-1 lg:grid-cols-12 gap-12 lg:gap-10 items-center">
          <div class="lg:col-span-6 space-y-6">
            <div class="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-blue-50 border border-blue-200/80 text-xs font-medium text-nr-blue">
              <span class="w-2 h-2 rounded-full bg-nr-emerald"></span>
              <span>Early Access Program &bull; Addis Ababa &amp; Global</span>
            </div>

            <h1 class="text-4xl sm:text-5xl lg:text-[3.35rem] font-display font-extrabold text-nr-navy tracking-tight leading-[1.08]">
              Your marketing. Smarter, more connected, more measurable.
            </h1>

            <p class="text-base sm:text-lg text-slate-600 leading-relaxed max-w-xl">
              Understand where your brand appears across search and AI platforms, discover growth opportunities, and bring your marketing activities together with intelligent workflows.
            </p>

            <p class="text-sm font-medium text-slate-500">
              Make your brand visible. Make your marketing intelligent. Make growth measurable.
            </p>

            <div class="flex flex-col sm:flex-row items-stretch sm:items-center gap-3.5 pt-2">
              <a href="/early-access" class="inline-flex items-center justify-center gap-2 px-6 py-3.5 rounded-xl text-sm font-semibold text-white bg-nr-blue hover:bg-nr-blueHover transition-colors shadow-md shadow-nr-blue/20">
                <span>Request Early Access</span>
                <i data-lucide="arrow-right" class="w-4 h-4"></i>
              </a>
              <a href="/platform" class="inline-flex items-center justify-center gap-2 px-6 py-3.5 rounded-xl text-sm font-semibold text-slate-800 bg-white hover:bg-slate-50 border border-slate-300 transition-colors">
                <span>Explore the Platform</span>
              </a>
            </div>
          </div>

          <div class="lg:col-span-6">
            <div class="rounded-2xl bg-nr-navy text-white border border-slate-800 shadow-2xl shadow-slate-900/20 overflow-hidden">
              <div class="px-4 py-3 bg-slate-950/90 border-b border-slate-800 flex items-center justify-between gap-2">
                <div class="flex items-center gap-2">
                  <span class="w-2.5 h-2.5 rounded-full bg-slate-700"></span>
                  <span class="w-2.5 h-2.5 rounded-full bg-slate-700"></span>
                  <span class="w-2.5 h-2.5 rounded-full bg-slate-700"></span>
                  <span class="ml-2 text-xs font-mono text-slate-400">novaraise.workspace / visibility-overview</span>
                </div>
                <span class="text-[10px] font-mono px-2 py-0.5 rounded bg-slate-800 text-sky-300 border border-slate-700">
                  Conceptual Interface &bull; Illustrative Data
                </span>
              </div>

              <div class="p-5 sm:p-6 space-y-5">
                <div class="grid grid-cols-3 gap-3">
                  <div class="p-3.5 rounded-xl bg-slate-900/90 border border-slate-800">
                    <div class="text-[11px] text-slate-400">Search Visibility</div>
                    <div class="text-xl font-display font-bold text-white mt-1">42.8%</div>
                    <div class="text-[11px] font-mono text-emerald-400 mt-1">+6.4% trend (sample)</div>
                  </div>
                  <div class="p-3.5 rounded-xl bg-slate-900/90 border border-slate-800">
                    <div class="text-[11px] text-slate-400">AI Answer Mentions</div>
                    <div class="text-xl font-display font-bold text-white mt-1">18 / 50</div>
                    <div class="text-[11px] font-mono text-sky-400 mt-1">Tracked buyer prompts</div>
                  </div>
                  <div class="p-3.5 rounded-xl bg-slate-900/90 border border-slate-800">
                    <div class="text-[11px] text-slate-400">Active Workflows</div>
                    <div class="text-xl font-display font-bold text-white mt-1">7</div>
                    <div class="text-[11px] font-mono text-slate-400 mt-1">4 briefs in review</div>
                  </div>
                </div>

                <div class="p-4 rounded-xl bg-slate-900/80 border border-slate-800 space-y-3">
                  <div class="flex items-center justify-between text-xs">
                    <span class="font-semibold text-slate-200">AI Answer Engine Presence (Illustrative)</span>
                    <span class="font-mono text-slate-400">Category: B2B Growth</span>
                  </div>
                  <div class="space-y-2.5 text-xs">
                    <div>
                      <div class="flex justify-between text-slate-300 mb-1">
                        <span>Your Brand (Sample Co.)</span>
                        <span class="font-mono text-emerald-400">36% prompt share</span>
                      </div>
                      <div class="h-2 rounded-full bg-slate-800 overflow-hidden">
                        <div class="h-full bg-nr-emeraldLight rounded-full" style="width: 36%"></div>
                      </div>
                    </div>
                    <div>
                      <div class="flex justify-between text-slate-400 mb-1">
                        <span>Competitor A</span>
                        <span class="font-mono">44% prompt share</span>
                      </div>
                      <div class="h-2 rounded-full bg-slate-800 overflow-hidden">
                        <div class="h-full bg-sky-500 rounded-full" style="width: 44%"></div>
                      </div>
                    </div>
                    <div>
                      <div class="flex justify-between text-slate-400 mb-1">
                        <span>Competitor B</span>
                        <span class="font-mono">20% prompt share</span>
                      </div>
                      <div class="h-2 rounded-full bg-slate-800 overflow-hidden">
                        <div class="h-full bg-slate-500 rounded-full" style="width: 20%"></div>
                      </div>
                    </div>
                  </div>
                </div>

                <div class="p-3.5 rounded-xl bg-blue-950/50 border border-blue-800/60 flex items-start gap-3">
                  <div class="w-8 h-8 rounded-lg bg-nr-blue/20 text-sky-400 flex items-center justify-center shrink-0 mt-0.5">
                    <i data-lucide="sparkles" class="w-4 h-4"></i>
                  </div>
                  <div class="text-xs space-y-1">
                    <div class="font-semibold text-white">Suggested Opportunity: Answer comparison queries directly</div>
                    <div class="text-slate-300 leading-relaxed">
                      12 tracked prompts lack a clear feature-and-scope page on your domain. Open in AI Marketing Workspace to draft a structured guide.
                    </div>
                  </div>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- SECTION 2: CUSTOMER PROBLEM -->
    <section class="py-20 px-4 sm:px-6 lg:px-8 bg-white border-b border-slate-200/70">
      <div class="max-w-7xl mx-auto">
        <div class="max-w-3xl space-y-4 mb-12">
          <span class="text-xs font-mono uppercase tracking-wider text-nr-blue font-semibold">The Challenge</span>
          <h2 class="text-3xl sm:text-4xl font-display font-bold text-nr-navy">
            Marketing is changing. Is your business keeping up?
          </h2>
          <p class="text-base sm:text-lg text-slate-600 leading-relaxed">
            Most growing companies know they need stronger online visibility, yet their marketing reality feels fragmented and hard to measure.
          </p>
        </div>

        <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
          <div class="p-6 rounded-2xl bg-slate-50 border border-slate-200/80 space-y-3">
            <div class="w-10 h-10 rounded-xl bg-blue-100 text-nr-blue flex items-center justify-center">
              <i data-lucide="search" class="w-5 h-5"></i>
            </div>
            <h3 class="text-lg font-display font-bold text-slate-900">Discovery goes beyond traditional search</h3>
            <p class="text-sm text-slate-600 leading-relaxed">Customers are discovering brands through AI-generated answers, summaries, and comparison prompts—not just standard search links.</p>
          </div>

          <div class="p-6 rounded-2xl bg-slate-50 border border-slate-200/80 space-y-3">
            <div class="w-10 h-10 rounded-xl bg-emerald-100 text-nr-emerald flex items-center justify-center">
              <i data-lucide="eye-off" class="w-5 h-5"></i>
            </div>
            <h3 class="text-lg font-display font-bold text-slate-900">Blind spots in AI-generated answers</h3>
            <p class="text-sm text-slate-600 leading-relaxed">Businesses struggle to see whether AI platforms mention their brand accurately, cite their website, or recommend competitors instead.</p>
          </div>

          <div class="p-6 rounded-2xl bg-slate-50 border border-slate-200/80 space-y-3">
            <div class="w-10 h-10 rounded-xl bg-slate-200 text-slate-800 flex items-center justify-center">
              <i data-lucide="layers" class="w-5 h-5"></i>
            </div>
            <h3 class="text-lg font-display font-bold text-slate-900">Scattered tools and disconnected work</h3>
            <p class="text-sm text-slate-600 leading-relaxed">Keyword spreadsheets, content drafts, campaign calendars, and performance reports live in separate apps that never inform one another.</p>
          </div>

          <div class="p-6 rounded-2xl bg-slate-50 border border-slate-200/80 space-y-3">
            <div class="w-10 h-10 rounded-xl bg-blue-100 text-nr-blue flex items-center justify-center">
              <i data-lucide="compass" class="w-5 h-5"></i>
            </div>
            <h3 class="text-lg font-display font-bold text-slate-900">Competitor insight without clear next steps</h3>
            <p class="text-sm text-slate-600 leading-relaxed">Knowing what a competitor ranks for is not helpful unless you can turn that observation into a clear content or campaign action.</p>
          </div>

          <div class="p-6 rounded-2xl bg-slate-50 border border-slate-200/80 space-y-3 md:col-span-2 lg:col-span-2">
            <div class="w-10 h-10 rounded-xl bg-emerald-100 text-nr-emerald flex items-center justify-center">
              <i data-lucide="bar-chart-2" class="w-5 h-5"></i>
            </div>
            <h3 class="text-lg font-display font-bold text-slate-900">Teams need a clearer view of performance</h3>
            <p class="text-sm text-slate-600 leading-relaxed max-w-2xl">Marketing teams and business owners deserve straightforward reporting that connects visibility, content output, and business outcomes without requiring a data analyst.</p>
          </div>
        </div>
      </div>
    </section>

    <!-- SECTION 3: THE NOVARAISE PLATFORM -->
    <section class="py-20 px-4 sm:px-6 lg:px-8 bg-slate-50 border-b border-slate-200/70">
      <div class="max-w-7xl mx-auto">
        <div class="max-w-3xl space-y-4 mb-12">
          <span class="text-xs font-mono uppercase tracking-wider text-nr-blue font-semibold">The Novaraise Platform</span>
          <h2 class="text-3xl sm:text-4xl font-display font-bold text-nr-navy">
            Everything starts with understanding your growth opportunities.
          </h2>
          <p class="text-base sm:text-lg text-slate-600 leading-relaxed">
            Novaraise is designed around four connected pillars that help businesses research their market, strengthen visibility, run organized campaigns, and measure results.
          </p>
        </div>

        <div class="grid grid-cols-1 md:grid-cols-2 gap-6">
          <div class="bg-white rounded-2xl border border-slate-200 p-7 space-y-4 flex flex-col justify-between">
            <div class="space-y-4">
              <div class="flex items-center justify-between">
                <span class="text-xs font-mono font-semibold text-nr-blue bg-blue-50 px-2.5 py-1 rounded-md">A &bull; Search Intelligence</span>
                <i data-lucide="search" class="w-5 h-5 text-nr-blue"></i>
              </div>
              <h3 class="text-xl font-display font-bold text-slate-900">Find what customers actually search for</h3>
              <p class="text-sm text-slate-600 leading-relaxed">Understand demand in your market, spot gaps in competitor coverage, and prioritize topics worth creating.</p>
              <ul class="space-y-2 text-sm text-slate-700 pt-1">
                <li class="flex items-center gap-2.5"><i data-lucide="check" class="w-4 h-4 text-nr-emerald shrink-0"></i><span>Keyword research and demand discovery</span></li>
                <li class="flex items-center gap-2.5"><i data-lucide="check" class="w-4 h-4 text-nr-emerald shrink-0"></i><span>Organic search insights</span></li>
                <li class="flex items-center gap-2.5"><i data-lucide="check" class="w-4 h-4 text-nr-emerald shrink-0"></i><span>Competitor analysis</span></li>
                <li class="flex items-center gap-2.5"><i data-lucide="check" class="w-4 h-4 text-nr-emerald shrink-0"></i><span>Search opportunity discovery</span></li>
              </ul>
            </div>
            <div class="pt-4 border-t border-slate-100">
              <a href="/platform/seo" class="inline-flex items-center gap-1.5 text-sm font-semibold text-nr-blue hover:underline">
                <span>Explore SEO Intelligence</span>
                <i data-lucide="arrow-right" class="w-4 h-4"></i>
              </a>
            </div>
          </div>

          <div class="bg-white rounded-2xl border border-slate-200 p-7 space-y-4 flex flex-col justify-between">
            <div class="space-y-4">
              <div class="flex items-center justify-between">
                <span class="text-xs font-mono font-semibold text-nr-emerald bg-emerald-50 px-2.5 py-1 rounded-md">B &bull; GEO &amp; AI Visibility</span>
                <i data-lucide="sparkles" class="w-5 h-5 text-nr-emerald"></i>
              </div>
              <h3 class="text-xl font-display font-bold text-slate-900">See how AI platforms represent your brand</h3>
              <p class="text-sm text-slate-600 leading-relaxed">Monitor how generative answer engines reference your company, cite your pages, and compare you with peers.</p>
              <ul class="space-y-2 text-sm text-slate-700 pt-1">
                <li class="flex items-center gap-2.5"><i data-lucide="check" class="w-4 h-4 text-nr-emerald shrink-0"></i><span>AI search visibility monitoring</span></li>
                <li class="flex items-center gap-2.5"><i data-lucide="check" class="w-4 h-4 text-nr-emerald shrink-0"></i><span>Brand mention tracking</span></li>
                <li class="flex items-center gap-2.5"><i data-lucide="check" class="w-4 h-4 text-nr-emerald shrink-0"></i><span>Citation and reference analysis</span></li>
                <li class="flex items-center gap-2.5"><i data-lucide="check" class="w-4 h-4 text-nr-emerald shrink-0"></i><span>Competitive AI visibility insights</span></li>
              </ul>
            </div>
            <div class="pt-4 border-t border-slate-100">
              <a href="/platform/geo" class="inline-flex items-center gap-1.5 text-sm font-semibold text-nr-blue hover:underline">
                <span>Explore GEO &amp; AI Visibility</span>
                <i data-lucide="arrow-right" class="w-4 h-4"></i>
              </a>
            </div>
          </div>

          <div class="bg-white rounded-2xl border border-slate-200 p-7 space-y-4 flex flex-col justify-between">
            <div class="space-y-4">
              <div class="flex items-center justify-between">
                <span class="text-xs font-mono font-semibold text-nr-blue bg-blue-50 px-2.5 py-1 rounded-md">C &bull; Intelligent Marketing Operations</span>
                <i data-lucide="workflow" class="w-5 h-5 text-nr-blue"></i>
              </div>
              <h3 class="text-xl font-display font-bold text-slate-900">Turn insights into organized campaigns</h3>
              <p class="text-sm text-slate-600 leading-relaxed">Keep content creation, campaign planning, and recurring workflows aligned with your brand voice and business goals.</p>
              <ul class="space-y-2 text-sm text-slate-700 pt-1">
                <li class="flex items-center gap-2.5"><i data-lucide="check" class="w-4 h-4 text-nr-emerald shrink-0"></i><span>AI-assisted content workflows</span></li>
                <li class="flex items-center gap-2.5"><i data-lucide="check" class="w-4 h-4 text-nr-emerald shrink-0"></i><span>Campaign planning and calendars</span></li>
                <li class="flex items-center gap-2.5"><i data-lucide="check" class="w-4 h-4 text-nr-emerald shrink-0"></i><span>Structured marketing automation</span></li>
                <li class="flex items-center gap-2.5"><i data-lucide="check" class="w-4 h-4 text-nr-emerald shrink-0"></i><span>Brand-aligned marketing activities</span></li>
              </ul>
            </div>
            <div class="pt-4 border-t border-slate-100">
              <a href="/platform/workspace" class="inline-flex items-center gap-1.5 text-sm font-semibold text-nr-blue hover:underline">
                <span>Explore AI Marketing Workspace</span>
                <i data-lucide="arrow-right" class="w-4 h-4"></i>
              </a>
            </div>
          </div>

          <div class="bg-white rounded-2xl border border-slate-200 p-7 space-y-4 flex flex-col justify-between">
            <div class="space-y-4">
              <div class="flex items-center justify-between">
                <span class="text-xs font-mono font-semibold text-nr-emerald bg-emerald-50 px-2.5 py-1 rounded-md">D &bull; Growth Analytics</span>
                <i data-lucide="line-chart" class="w-5 h-5 text-nr-emerald"></i>
              </div>
              <h3 class="text-xl font-display font-bold text-slate-900">Measure what moves the business forward</h3>
              <p class="text-sm text-slate-600 leading-relaxed">Bring search trends, AI visibility shifts, and campaign outcomes into clear reporting for founders and teams.</p>
              <ul class="space-y-2 text-sm text-slate-700 pt-1">
                <li class="flex items-center gap-2.5"><i data-lucide="check" class="w-4 h-4 text-nr-emerald shrink-0"></i><span>Marketing performance reporting</span></li>
                <li class="flex items-center gap-2.5"><i data-lucide="check" class="w-4 h-4 text-nr-emerald shrink-0"></i><span>Visibility trends over time</span></li>
                <li class="flex items-center gap-2.5"><i data-lucide="check" class="w-4 h-4 text-nr-emerald shrink-0"></i><span>Competitor benchmarks</span></li>
                <li class="flex items-center gap-2.5"><i data-lucide="check" class="w-4 h-4 text-nr-emerald shrink-0"></i><span>Actionable recommendations</span></li>
              </ul>
            </div>
            <div class="pt-4 border-t border-slate-100">
              <a href="/platform/analytics" class="inline-flex items-center gap-1.5 text-sm font-semibold text-nr-blue hover:underline">
                <span>Explore Analytics &amp; Reporting</span>
                <i data-lucide="arrow-right" class="w-4 h-4"></i>
              </a>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- SECTION 4: HOW NOVARAISE WORKS -->
    <section class="py-20 px-4 sm:px-6 lg:px-8 bg-white border-b border-slate-200/70">
      <div class="max-w-7xl mx-auto">
        <div class="text-center max-w-3xl mx-auto space-y-4 mb-14">
          <span class="text-xs font-mono uppercase tracking-wider text-nr-blue font-semibold">How It Works</span>
          <h2 class="text-3xl sm:text-4xl font-display font-bold text-nr-navy">
            From insight to action. From action to growth.
          </h2>
          <p class="text-base text-slate-600 leading-relaxed">
            A clear four-stage operating loop that connects market discovery directly to execution and measurement.
          </p>
        </div>

        <div class="relative grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-6">
          <div class="relative p-6 rounded-2xl bg-slate-50 border border-slate-200 hover:border-nr-blue/40 transition-colors space-y-3">
            <div class="flex items-center justify-between">
              <span class="w-9 h-9 rounded-xl bg-nr-navy text-white font-mono text-sm font-bold flex items-center justify-center">01</span>
              <i data-lucide="compass" class="w-5 h-5 text-nr-blue"></i>
            </div>
            <h3 class="text-lg font-display font-bold text-slate-900">1. DISCOVER</h3>
            <p class="text-sm text-slate-600 leading-relaxed">Understand your market, your visibility across search and AI, and your competitors.</p>
          </div>

          <div class="relative p-6 rounded-2xl bg-slate-50 border border-slate-200 hover:border-nr-blue/40 transition-colors space-y-3">
            <div class="flex items-center justify-between">
              <span class="w-9 h-9 rounded-xl bg-nr-blue text-white font-mono text-sm font-bold flex items-center justify-center">02</span>
              <i data-lucide="pen-tool" class="w-5 h-5 text-nr-blue"></i>
            </div>
            <h3 class="text-lg font-display font-bold text-slate-900">2. CREATE</h3>
            <p class="text-sm text-slate-600 leading-relaxed">Develop relevant content and marketing activities aligned with your brand.</p>
          </div>

          <div class="relative p-6 rounded-2xl bg-slate-50 border border-slate-200 hover:border-nr-blue/40 transition-colors space-y-3">
            <div class="flex items-center justify-between">
              <span class="w-9 h-9 rounded-xl bg-nr-sky text-white font-mono text-sm font-bold flex items-center justify-center">03</span>
              <i data-lucide="send" class="w-5 h-5 text-nr-emerald"></i>
            </div>
            <h3 class="text-lg font-display font-bold text-slate-900">3. EXECUTE</h3>
            <p class="text-sm text-slate-600 leading-relaxed">Coordinate marketing workflows, publishing checklists, and campaigns.</p>
          </div>

          <div class="relative p-6 rounded-2xl bg-slate-50 border border-slate-200 hover:border-nr-blue/40 transition-colors space-y-3">
            <div class="flex items-center justify-between">
              <span class="w-9 h-9 rounded-xl bg-nr-emerald text-white font-mono text-sm font-bold flex items-center justify-center">04</span>
              <i data-lucide="trending-up" class="w-5 h-5 text-nr-emerald"></i>
            </div>
            <h3 class="text-lg font-display font-bold text-slate-900">4. MEASURE</h3>
            <p class="text-sm text-slate-600 leading-relaxed">Understand your results, identify new opportunities, and improve your strategy.</p>
          </div>
        </div>
      </div>
    </section>

    <!-- SECTION 5: PRODUCT EXPERIENCE (6 INTERACTIVE CONCEPTUAL VIEWS) -->
    <section id="product-experience" class="py-20 px-4 sm:px-6 lg:px-8 bg-slate-50 border-b border-slate-200/70">
      <div class="max-w-7xl mx-auto">
        <div class="flex flex-col lg:flex-row lg:items-end justify-between gap-6 mb-10">
          <div class="max-w-2xl space-y-3">
            <span class="text-xs font-mono uppercase tracking-wider text-nr-blue font-semibold">Product Experience</span>
            <h2 class="text-3xl sm:text-4xl font-display font-bold text-nr-navy">
              See how the workspace comes together.
            </h2>
            <p class="text-base text-slate-600 leading-relaxed">
              Explore conceptual interface previews across six core views. All sample figures below are illustrative demonstrations of our planned and prototype product experience.
            </p>
          </div>
          <span class="inline-flex items-center gap-2 px-3 py-1.5 rounded-lg bg-amber-50 border border-amber-200 text-xs font-medium text-amber-800 shrink-0">
            <i data-lucide="info" class="w-4 h-4"></i>
            <span>Conceptual Prototypes &bull; Illustrative Sample Metrics</span>
          </span>
        </div>

        <div class="flex flex-wrap gap-2 mb-6" role="tablist" aria-label="Product interface previews">
          <button type="button" onclick="selectProductTab('overview')" id="pe-tab-overview" class="pe-tab px-4 py-2.5 rounded-xl text-xs sm:text-sm font-semibold bg-nr-navy text-white transition-colors">Marketing Overview</button>
          <button type="button" onclick="selectProductTab('seo')" id="pe-tab-seo" class="pe-tab px-4 py-2.5 rounded-xl text-xs sm:text-sm font-semibold bg-white text-slate-700 border border-slate-200 hover:bg-slate-100 transition-colors">SEO Performance</button>
          <button type="button" onclick="selectProductTab('geo')" id="pe-tab-geo" class="pe-tab px-4 py-2.5 rounded-xl text-xs sm:text-sm font-semibold bg-white text-slate-700 border border-slate-200 hover:bg-slate-100 transition-colors">GEO Visibility</button>
          <button type="button" onclick="selectProductTab('competitors')" id="pe-tab-competitors" class="pe-tab px-4 py-2.5 rounded-xl text-xs sm:text-sm font-semibold bg-white text-slate-700 border border-slate-200 hover:bg-slate-100 transition-colors">Competitor Intelligence</button>
          <button type="button" onclick="selectProductTab('workflow')" id="pe-tab-workflow" class="pe-tab px-4 py-2.5 rounded-xl text-xs sm:text-sm font-semibold bg-white text-slate-700 border border-slate-200 hover:bg-slate-100 transition-colors">AI Marketing Workflow</button>
          <button type="button" onclick="selectProductTab('analytics')" id="pe-tab-analytics" class="pe-tab px-4 py-2.5 rounded-xl text-xs sm:text-sm font-semibold bg-white text-slate-700 border border-slate-200 hover:bg-slate-100 transition-colors">Marketing Analytics</button>
        </div>

        <div class="bg-white rounded-2xl border border-slate-200 shadow-sm overflow-hidden">
          <div id="pe-panel-overview" class="pe-panel p-6 sm:p-8 grid grid-cols-1 lg:grid-cols-12 gap-8 items-center">
            <div class="lg:col-span-5 space-y-4">
              <span class="text-xs font-mono text-nr-blue font-semibold">01 / Marketing Overview Dashboard</span>
              <h3 class="text-2xl font-display font-bold text-slate-900">One daily brief for your whole growth picture</h3>
              <p class="text-sm text-slate-600 leading-relaxed">
                Instead of opening five tabs every morning, marketing leads see search visibility, AI answer mentions, active content tasks, and priority recommendations in one view.
              </p>
              <div class="p-3.5 rounded-xl bg-slate-50 border border-slate-200 text-xs text-slate-600">
                <strong>Use case:</strong> A marketing manager starts Monday by reviewing top visibility shifts and assigning two content updates directly from the dashboard.
              </div>
            </div>
            <div class="lg:col-span-7 bg-slate-900 text-white rounded-xl p-5 border border-slate-800 space-y-4">
              <div class="flex items-center justify-between text-xs border-b border-slate-800 pb-3">
                <span class="font-mono text-slate-300">Overview &bull; Sample Workspace</span>
                <span class="text-[11px] font-mono text-amber-300">Illustrative Data</span>
              </div>
              <div class="grid grid-cols-2 sm:grid-cols-4 gap-3 text-xs">
                <div class="p-3 rounded-lg bg-slate-800/80"><div class="text-slate-400">Organic Topics</div><div class="text-lg font-bold mt-1">128</div></div>
                <div class="p-3 rounded-lg bg-slate-800/80"><div class="text-slate-400">AI Prompts</div><div class="text-lg font-bold mt-1">50</div></div>
                <div class="p-3 rounded-lg bg-slate-800/80"><div class="text-slate-400">Open Briefs</div><div class="text-lg font-bold mt-1">6</div></div>
                <div class="p-3 rounded-lg bg-slate-800/80"><div class="text-slate-400">Health Score</div><div class="text-lg font-bold text-emerald-400 mt-1">84 / 100</div></div>
              </div>
              <div class="p-3.5 rounded-lg bg-slate-800/60 border border-slate-700/70 text-xs space-y-2">
                <div class="font-semibold text-slate-200">Priority Queue (Illustrative)</div>
                <div class="flex justify-between text-slate-300"><span>1. Add FAQ schema to Solutions pages</span><span class="text-emerald-400 font-mono">High Impact</span></div>
                <div class="flex justify-between text-slate-300"><span>2. Refresh "GEO vs SEO" comparison guide</span><span class="text-sky-400 font-mono">In Review</span></div>
              </div>
            </div>
          </div>

          <div id="pe-panel-seo" class="pe-panel hidden p-6 sm:p-8 grid grid-cols-1 lg:grid-cols-12 gap-8 items-center">
            <div class="lg:col-span-5 space-y-4">
              <span class="text-xs font-mono text-nr-blue font-semibold">02 / SEO Performance Dashboard</span>
              <h3 class="text-2xl font-display font-bold text-slate-900">Focus on search demand that drives real inquiries</h3>
              <p class="text-sm text-slate-600 leading-relaxed">
                Track commercial-intent keywords, page-level ranking movements, and technical site health without drowning in raw exports.
              </p>
              <div class="p-3.5 rounded-xl bg-slate-50 border border-slate-200 text-xs text-slate-600">
                <strong>Use case:</strong> Identify high-intent topics stuck on page two and schedule structured on-page improvements.
              </div>
            </div>
            <div class="lg:col-span-7 bg-slate-900 text-white rounded-xl p-5 border border-slate-800 space-y-3 text-xs">
              <div class="flex items-center justify-between border-b border-slate-800 pb-3">
                <span class="font-mono text-slate-300">Tracked Search Queries &bull; Illustrative</span>
                <span class="text-emerald-400 font-mono">Region: ET / Global</span>
              </div>
              <div class="divide-y divide-slate-800">
                <div class="py-2.5 flex justify-between items-center"><span>b2b marketing analytics platform</span><span class="font-mono text-emerald-400">Pos #4 (+3)</span></div>
                <div class="py-2.5 flex justify-between items-center"><span>generative engine optimization guide</span><span class="font-mono text-sky-400">Pos #6 (+5)</span></div>
                <div class="py-2.5 flex justify-between items-center"><span>ai search visibility tracking</span><span class="font-mono text-amber-300">Pos #11 (Opportunity)</span></div>
              </div>
            </div>
          </div>

          <div id="pe-panel-geo" class="pe-panel hidden p-6 sm:p-8 grid grid-cols-1 lg:grid-cols-12 gap-8 items-center">
            <div class="lg:col-span-5 space-y-4">
              <span class="text-xs font-mono text-nr-emerald font-semibold">03 / GEO Visibility Dashboard</span>
              <h3 class="text-2xl font-display font-bold text-slate-900">Monitor brand presence inside AI answers</h3>
              <p class="text-sm text-slate-600 leading-relaxed">
                See which buyer prompts mention your brand, which URLs are cited as references, and where your messaging is missing or incomplete.
              </p>
              <div class="p-3.5 rounded-xl bg-slate-50 border border-slate-200 text-xs text-slate-600">
                <strong>Use case:</strong> Discover that AI answers cite a third-party directory instead of your own documentation, then publish a clearer product explainer.
              </div>
            </div>
            <div class="lg:col-span-7 bg-slate-900 text-white rounded-xl p-5 border border-slate-800 space-y-3 text-xs">
              <div class="flex items-center justify-between border-b border-slate-800 pb-3">
                <span class="font-mono text-slate-300">AI Answer Citation Log &bull; Illustrative</span>
                <span class="text-amber-300 font-mono">Conceptual Preview</span>
              </div>
              <div class="space-y-2.5">
                <div class="p-3 rounded-lg bg-slate-800/80 flex justify-between items-center gap-4">
                  <span>"Best ways to measure AI search visibility"</span>
                  <span class="px-2 py-0.5 rounded bg-emerald-950 text-emerald-300 border border-emerald-800 font-mono shrink-0">Cited (/resources)</span>
                </div>
                <div class="p-3 rounded-lg bg-slate-800/80 flex justify-between items-center gap-4">
                  <span>"How agencies consolidate SEO &amp; AI reporting"</span>
                  <span class="px-2 py-0.5 rounded bg-slate-700 text-slate-300 font-mono shrink-0">Not Mentioned</span>
                </div>
              </div>
            </div>
          </div>

          <div id="pe-panel-competitors" class="pe-panel hidden p-6 sm:p-8 grid grid-cols-1 lg:grid-cols-12 gap-8 items-center">
            <div class="lg:col-span-5 space-y-4">
              <span class="text-xs font-mono text-nr-blue font-semibold">04 / Competitor Intelligence</span>
              <h3 class="text-2xl font-display font-bold text-slate-900">Compare positioning across search and AI</h3>
              <p class="text-sm text-slate-600 leading-relaxed">
                Benchmark your topic coverage and AI prompt share against peer businesses so you can spot underserved customer questions.
              </p>
              <div class="p-3.5 rounded-xl bg-slate-50 border border-slate-200 text-xs text-slate-600">
                <strong>Use case:</strong> Identify three buyer-intent topics where competitors have outdated guides and publish clearer, up-to-date resources.
              </div>
            </div>
            <div class="lg:col-span-7 bg-slate-900 text-white rounded-xl p-5 border border-slate-800 space-y-3 text-xs">
              <div class="flex items-center justify-between border-b border-slate-800 pb-3">
                <span class="font-mono text-slate-300">Competitive Share of Voice &bull; Illustrative</span>
                <span class="text-slate-400 font-mono">3 Tracked Peers</span>
              </div>
              <div class="grid grid-cols-3 gap-3 text-center">
                <div class="p-3 rounded-lg bg-slate-800/80"><div class="text-slate-400">Your Brand</div><div class="text-lg font-bold text-emerald-400 mt-1">36%</div></div>
                <div class="p-3 rounded-lg bg-slate-800/80"><div class="text-slate-400">Peer Alpha</div><div class="text-lg font-bold text-sky-400 mt-1">44%</div></div>
                <div class="p-3 rounded-lg bg-slate-800/80"><div class="text-slate-400">Peer Beta</div><div class="text-lg font-bold text-slate-300 mt-1">20%</div></div>
              </div>
            </div>
          </div>

          <div id="pe-panel-workflow" class="pe-panel hidden p-6 sm:p-8 grid grid-cols-1 lg:grid-cols-12 gap-8 items-center">
            <div class="lg:col-span-5 space-y-4">
              <span class="text-xs font-mono text-nr-blue font-semibold">05 / AI Marketing Workflow</span>
              <h3 class="text-2xl font-display font-bold text-slate-900">Structured briefs with human editorial control</h3>
              <p class="text-sm text-slate-600 leading-relaxed">
                Move seamlessly from a visibility gap to a structured content brief, draft, brand-voice check, and scheduled publication.
              </p>
              <div class="p-3.5 rounded-xl bg-slate-50 border border-slate-200 text-xs text-slate-600">
                <strong>Use case:</strong> Keep writers, reviewers, and founders aligned on what is being published and why it matters.
              </div>
            </div>
            <div class="lg:col-span-7 bg-slate-900 text-white rounded-xl p-5 border border-slate-800 space-y-2.5 text-xs">
              <div class="font-mono text-slate-300 border-b border-slate-800 pb-2.5">Campaign Pipeline &bull; Illustrative</div>
              <div class="p-3 rounded-lg bg-slate-800/80 flex justify-between"><span>Brief: GEO Guide for B2B Teams</span><span class="text-amber-300 font-mono">Drafting</span></div>
              <div class="p-3 rounded-lg bg-slate-800/80 flex justify-between"><span>Landing Page: Agency Reporting</span><span class="text-sky-400 font-mono">Human Review</span></div>
              <div class="p-3 rounded-lg bg-slate-800/80 flex justify-between"><span>Article: Measuring AI Visibility</span><span class="text-emerald-400 font-mono">Published</span></div>
            </div>
          </div>

          <div id="pe-panel-analytics" class="pe-panel hidden p-6 sm:p-8 grid grid-cols-1 lg:grid-cols-12 gap-8 items-center">
            <div class="lg:col-span-5 space-y-4">
              <span class="text-xs font-mono text-nr-emerald font-semibold">06 / Marketing Analytics</span>
              <h3 class="text-2xl font-display font-bold text-slate-900">Clear reporting tied to business goals</h3>
              <p class="text-sm text-slate-600 leading-relaxed">
                Connect visibility improvements and campaign output to qualified traffic, demo requests, and early-access inquiries.
              </p>
              <div class="p-3.5 rounded-xl bg-slate-50 border border-slate-200 text-xs text-slate-600">
                <strong>Use case:</strong> Share a concise monthly summary with leadership without spending hours stitching charts together.
              </div>
            </div>
            <div class="lg:col-span-7 bg-slate-900 text-white rounded-xl p-5 border border-slate-800 space-y-3 text-xs">
              <div class="flex items-center justify-between border-b border-slate-800 pb-3">
                <span class="font-mono text-slate-300">Monthly Growth Summary &bull; Illustrative</span>
                <span class="text-emerald-400 font-mono">Sample Trend</span>
              </div>
              <div class="grid grid-cols-3 gap-3">
                <div class="p-3 rounded-lg bg-slate-800/80"><div class="text-slate-400">Qualified Visits</div><div class="text-lg font-bold mt-1">+24%</div></div>
                <div class="p-3 rounded-lg bg-slate-800/80"><div class="text-slate-400">AI Citations</div><div class="text-lg font-bold text-emerald-400 mt-1">18</div></div>
                <div class="p-3 rounded-lg bg-slate-800/80"><div class="text-slate-400">Lead Conv.</div><div class="text-lg font-bold text-sky-400 mt-1">3.4%</div></div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- INTERACTIVE GEO & AI VISIBILITY READINESS DIAGNOSTIC -->
    <section id="geo-diagnostic" class="py-20 px-4 sm:px-6 lg:px-8 bg-white border-b border-slate-200/70">
      <div class="max-w-6xl mx-auto">
        <div class="max-w-3xl space-y-3 mb-10">
          <span class="text-xs font-mono uppercase tracking-wider text-nr-emerald font-semibold">Interactive Self-Assessment</span>
          <h2 class="text-3xl sm:text-4xl font-display font-bold text-nr-navy">
            Check your SEO &amp; GEO readiness in 30 seconds.
          </h2>
          <p class="text-base text-slate-600 leading-relaxed">
            Select the practices your website already has in place to generate an illustrative readiness score and practical next steps.
          </p>
        </div>

        <div class="grid grid-cols-1 lg:grid-cols-12 gap-8 items-start">
          <div class="lg:col-span-7 bg-slate-50 rounded-2xl border border-slate-200 p-6 space-y-3.5">
            <label class="flex items-start gap-3.5 p-3.5 rounded-xl bg-white border border-slate-200 cursor-pointer hover:border-nr-blue/40 transition-colors">
              <input type="checkbox" class="nr-diag-chk mt-1 w-4 h-4 accent-nr-blue" data-points="20" data-gap="Publish a plain-language entity summary explaining who you serve and what you offer." onchange="updateGeoDiagnostic()" checked="checked" />
              <div>
                <div class="text-sm font-semibold text-slate-900">Clear positioning &amp; entity summary on your homepage</div>
                <div class="text-xs text-slate-500 mt-0.5">Visitors and AI crawlers can immediately tell what your company does without jargon.</div>
              </div>
            </label>

            <label class="flex items-start gap-3.5 p-3.5 rounded-xl bg-white border border-slate-200 cursor-pointer hover:border-nr-blue/40 transition-colors">
              <input type="checkbox" class="nr-diag-chk mt-1 w-4 h-4 accent-nr-blue" data-points="20" data-gap="Add Organization, SoftwareApplication, and FAQPage JSON-LD structured data." onchange="updateGeoDiagnostic()" />
              <div>
                <div class="text-sm font-semibold text-slate-900">Structured data (JSON-LD) and clean canonical URLs</div>
                <div class="text-xs text-slate-500 mt-0.5">Machine-readable metadata confirms your brand identity, pages, and FAQs.</div>
              </div>
            </label>

            <label class="flex items-start gap-3.5 p-3.5 rounded-xl bg-white border border-slate-200 cursor-pointer hover:border-nr-blue/40 transition-colors">
              <input type="checkbox" class="nr-diag-chk mt-1 w-4 h-4 accent-nr-blue" data-points="20" data-gap="Create dedicated, indexable pages answering high-intent buyer questions." onchange="updateGeoDiagnostic()" />
              <div>
                <div class="text-sm font-semibold text-slate-900">Dedicated, indexable pages for buyer questions &amp; guides</div>
                <div class="text-xs text-slate-500 mt-0.5">Each core topic or guide has its own URL, title, and clear H1/H2 structure.</div>
              </div>
            </label>

            <label class="flex items-start gap-3.5 p-3.5 rounded-xl bg-white border border-slate-200 cursor-pointer hover:border-nr-blue/40 transition-colors">
              <input type="checkbox" class="nr-diag-chk mt-1 w-4 h-4 accent-nr-blue" data-points="20" data-gap="Replace vague claims with verifiable scope, pricing pathway, and company details." onchange="updateGeoDiagnostic()" />
              <div>
                <div class="text-sm font-semibold text-slate-900">Transparent scope, pricing pathway, and verifiable company details</div>
                <div class="text-xs text-slate-500 mt-0.5">No inflated claims or unverified metrics that erode trust with buyers and answer engines.</div>
              </div>
            </label>

            <label class="flex items-start gap-3.5 p-3.5 rounded-xl bg-white border border-slate-200 cursor-pointer hover:border-nr-blue/40 transition-colors">
              <input type="checkbox" class="nr-diag-chk mt-1 w-4 h-4 accent-nr-blue" data-points="20" data-gap="Track a monthly baseline of 20–30 buyer prompts across traditional search and AI answers." onchange="updateGeoDiagnostic()" />
              <div>
                <div class="text-sm font-semibold text-slate-900">Regular tracking of buyer prompts across search and AI tools</div>
                <div class="text-xs text-slate-500 mt-0.5">You review which topics mention your brand and where competitors appear instead.</div>
              </div>
            </label>
          </div>

          <div class="lg:col-span-5 bg-nr-navy text-white rounded-2xl p-6 sm:p-7 border border-slate-800 space-y-5">
            <div class="flex items-center justify-between border-b border-slate-800 pb-4">
              <div>
                <div class="text-xs font-mono text-slate-400 uppercase">Diagnostic Result (Illustrative)</div>
                <div class="text-3xl font-display font-extrabold text-white mt-1"><span id="diag-score">20</span> / 100</div>
              </div>
              <span id="diag-badge" class="px-3 py-1 rounded-full text-xs font-mono bg-amber-500/20 text-amber-300 border border-amber-500/40">Early Foundation</span>
            </div>

            <div class="h-2.5 rounded-full bg-slate-800 overflow-hidden">
              <div id="diag-bar" class="h-full bg-nr-emeraldLight rounded-full transition-all duration-300" style="width: 20%"></div>
            </div>

            <div class="space-y-2">
              <div class="text-xs font-mono uppercase tracking-wider text-slate-400">Priority Recommendations</div>
              <ul id="diag-actions" class="space-y-2 text-xs text-slate-200 leading-relaxed"></ul>
            </div>

            <a id="diag-cta" href="/early-access?interest=GEO+%26+AI+Search+Visibility" class="w-full py-3.5 px-5 rounded-xl text-sm font-semibold text-white bg-nr-blue hover:bg-nr-blueHover transition-colors inline-flex items-center justify-center gap-2">
              <span>Bring Results to Early Access</span>
              <i data-lucide="arrow-right" class="w-4 h-4"></i>
            </a>
          </div>
        </div>
      </div>
    </section>

    <!-- SECTION 6: WHO NOVARAISE SERVES -->
    <section class="py-20 px-4 sm:px-6 lg:px-8 bg-slate-50 border-b border-slate-200/70">
      <div class="max-w-7xl mx-auto">
        <div class="max-w-3xl space-y-4 mb-12">
          <span class="text-xs font-mono uppercase tracking-wider text-nr-blue font-semibold">Who Novaraise Serves</span>
          <h2 class="text-3xl sm:text-4xl font-display font-bold text-nr-navy">
            Built for teams that want clarity and steady growth.
          </h2>
        </div>

        <div class="grid grid-cols-1 md:grid-cols-2 gap-8">
          <a href="/solutions/growing-businesses" class="group rounded-2xl border border-slate-200 overflow-hidden bg-white hover:shadow-lg transition-all flex flex-col">
            <div class="aspect-[16/9] overflow-hidden bg-slate-100">
              <img src="{PHOTOS['growing_business']['src']}" alt="{PHOTOS['growing_business']['alt']}" loading="lazy" class="w-full h-full object-cover group-hover:scale-103 transition-transform duration-300" />
            </div>
            <div class="p-6 space-y-2.5">
              <span class="text-xs font-mono font-semibold text-nr-blue">For Growing Businesses</span>
              <h3 class="text-xl font-display font-bold text-slate-900 group-hover:text-nr-blue transition-colors">Turn market visibility into steady customer demand</h3>
              <p class="text-sm text-slate-600 leading-relaxed">Understand your market, improve your online visibility and make better marketing decisions.</p>
            </div>
          </a>

          <a href="/solutions/agencies" class="group rounded-2xl border border-slate-200 overflow-hidden bg-white hover:shadow-lg transition-all flex flex-col">
            <div class="aspect-[16/9] overflow-hidden bg-slate-100">
              <img src="{PHOTOS['agency_team']['src']}" alt="{PHOTOS['agency_team']['alt']}" loading="lazy" class="w-full h-full object-cover group-hover:scale-103 transition-transform duration-300" />
            </div>
            <div class="p-6 space-y-2.5">
              <span class="text-xs font-mono font-semibold text-nr-emerald">For Digital Agencies</span>
              <h3 class="text-xl font-display font-bold text-slate-900 group-hover:text-nr-blue transition-colors">Deliver connected client research and reporting</h3>
              <p class="text-sm text-slate-600 leading-relaxed">Bring research, client visibility insights and campaign intelligence into a more connected workflow.</p>
            </div>
          </a>

          <a href="/solutions/marketing-teams" class="group rounded-2xl border border-slate-200 overflow-hidden bg-white hover:shadow-lg transition-all flex flex-col">
            <div class="aspect-[16/9] overflow-hidden bg-slate-100">
              <img src="{PHOTOS['marketing_team']['src']}" alt="{PHOTOS['marketing_team']['alt']}" loading="lazy" class="w-full h-full object-cover group-hover:scale-103 transition-transform duration-300" />
            </div>
            <div class="p-6 space-y-2.5">
              <span class="text-xs font-mono font-semibold text-nr-blue">For Marketing Teams</span>
              <h3 class="text-xl font-display font-bold text-slate-900 group-hover:text-nr-blue transition-colors">Organize workflows across search, content, and analytics</h3>
              <p class="text-sm text-slate-600 leading-relaxed">Reduce disconnected processes and make your marketing operations more organized.</p>
            </div>
          </a>

          <a href="/solutions/founders" class="group rounded-2xl border border-slate-200 overflow-hidden bg-white hover:shadow-lg transition-all flex flex-col">
            <div class="aspect-[16/9] overflow-hidden bg-slate-100">
              <img src="{PHOTOS['founder']['src']}" alt="{PHOTOS['founder']['alt']}" loading="lazy" class="w-full h-full object-cover object-top group-hover:scale-103 transition-transform duration-300" />
            </div>
            <div class="p-6 space-y-2.5">
              <span class="text-xs font-mono font-semibold text-nr-emerald">For Entrepreneurs &amp; Founders</span>
              <h3 class="text-xl font-display font-bold text-slate-900 group-hover:text-nr-blue transition-colors">Move faster with a clear view of your market</h3>
              <p class="text-sm text-slate-600 leading-relaxed">Access a clearer picture of your market and the opportunities available to your business.</p>
            </div>
          </a>
        </div>
      </div>
    </section>

    <!-- SECTION 7: WHY NOVARAISE -->
    <section class="py-20 px-4 sm:px-6 lg:px-8 bg-white border-b border-slate-200/70">
      <div class="max-w-7xl mx-auto">
        <div class="max-w-3xl space-y-4 mb-12">
          <span class="text-xs font-mono uppercase tracking-wider text-nr-blue font-semibold">Why Novaraise</span>
          <h2 class="text-3xl sm:text-4xl font-display font-bold text-nr-navy">
            Designed around connected intelligence and human judgment.
          </h2>
          <p class="text-base text-slate-600 leading-relaxed">
            Most tools either show raw search numbers or generate disconnected text. Novaraise bridges intelligence and execution while keeping your team in control.
          </p>
        </div>

        <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-6">
          <div class="p-6 rounded-2xl bg-slate-50 border border-slate-200 space-y-2.5">
            <h3 class="text-base font-display font-bold text-slate-900">Connected intelligence</h3>
            <p class="text-sm text-slate-600 leading-relaxed">Search demand, AI visibility, and campaign planning inform one another instead of sitting in separate silos.</p>
          </div>
          <div class="p-6 rounded-2xl bg-slate-50 border border-slate-200 space-y-2.5">
            <h3 class="text-base font-display font-bold text-slate-900">Practical AI assistance</h3>
            <p class="text-sm text-slate-600 leading-relaxed">AI helps structure briefs, summarize gaps, and speed up routine work—without drowning your brand in generic copy.</p>
          </div>
          <div class="p-6 rounded-2xl bg-slate-50 border border-slate-200 space-y-2.5">
            <h3 class="text-base font-display font-bold text-slate-900">Human-led strategic control</h3>
            <p class="text-sm text-slate-600 leading-relaxed">Your team reviews positioning, sets priorities, and approves what goes live.</p>
          </div>
          <div class="p-6 rounded-2xl bg-slate-50 border border-slate-200 space-y-2.5">
            <h3 class="text-base font-display font-bold text-slate-900">Transparent insights</h3>
            <p class="text-sm text-slate-600 leading-relaxed">Clear explanations of what is measured, what is illustrative, and what actions make sense next.</p>
          </div>
          <div class="p-6 rounded-2xl bg-slate-50 border border-slate-200 space-y-2.5">
            <h3 class="text-base font-display font-bold text-slate-900">Scalable workflows</h3>
            <p class="text-sm text-slate-600 leading-relaxed">Built to serve lean founder-led businesses today and grow with multi-client agencies and teams tomorrow.</p>
          </div>
          <div class="p-6 rounded-2xl bg-slate-50 border border-slate-200 space-y-2.5">
            <h3 class="text-base font-display font-bold text-slate-900">Measurable marketing objectives</h3>
            <p class="text-sm text-slate-600 leading-relaxed">Every workflow ties back to tangible visibility and inquiry outcomes rather than vanity activity.</p>
          </div>
        </div>
      </div>
    </section>

    <!-- SECTION 8: EDUCATION AND INSIGHTS -->
    <section class="py-20 px-4 sm:px-6 lg:px-8 bg-slate-50">
      <div class="max-w-7xl mx-auto">
        <div class="flex flex-col sm:flex-row sm:items-end justify-between gap-4 mb-12">
          <div class="max-w-2xl space-y-3">
            <span class="text-xs font-mono uppercase tracking-wider text-nr-blue font-semibold">Education &amp; Insights</span>
            <h2 class="text-3xl sm:text-4xl font-display font-bold text-nr-navy">
              Practical guides for modern search and AI visibility.
            </h2>
          </div>
          <a href="/resources" class="inline-flex items-center gap-1.5 text-sm font-semibold text-nr-blue hover:underline shrink-0">
            <span>View all resources</span>
            <i data-lucide="arrow-right" class="w-4 h-4"></i>
          </a>
        </div>

        <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
          {''.join(articles_cards)}
        </div>
      </div>
    </section>

    {render_final_cta()}
  </main>

  <script>
    function selectProductTab(tabId) {{
      const tabs = ['overview', 'seo', 'geo', 'competitors', 'workflow', 'analytics'];
      tabs.forEach(t => {{
        const btn = document.getElementById('pe-tab-' + t);
        const panel = document.getElementById('pe-panel-' + t);
        if (!btn || !panel) return;
        if (t === tabId) {{
          btn.className = 'pe-tab px-4 py-2.5 rounded-xl text-xs sm:text-sm font-semibold bg-nr-navy text-white transition-colors';
          panel.classList.remove('hidden');
        }} else {{
          btn.className = 'pe-tab px-4 py-2.5 rounded-xl text-xs sm:text-sm font-semibold bg-white text-slate-700 border border-slate-200 hover:bg-slate-100 transition-colors';
          panel.classList.add('hidden');
        }}
      }});
    }}

    function updateGeoDiagnostic() {{
      const checks = Array.from(document.querySelectorAll('.nr-diag-chk'));
      if (!checks.length) return;
      let score = 0;
      const gaps = [];
      checks.forEach(c => {{
        if (c.checked) score += parseInt(c.getAttribute('data-points') || '0', 10);
        else gaps.push(c.getAttribute('data-gap'));
      }});
      document.getElementById('diag-score').textContent = score;
      document.getElementById('diag-bar').style.width = score + '%';
      const badge = document.getElementById('diag-badge');
      if (score >= 80) {{
        badge.textContent = 'Strong GEO Readiness';
        badge.className = 'px-3 py-1 rounded-full text-xs font-mono bg-emerald-500/20 text-emerald-300 border border-emerald-500/40';
      }} else if (score >= 40) {{
        badge.textContent = 'Developing Foundation';
        badge.className = 'px-3 py-1 rounded-full text-xs font-mono bg-sky-500/20 text-sky-300 border border-sky-500/40';
      }} else {{
        badge.textContent = 'Early Foundation';
        badge.className = 'px-3 py-1 rounded-full text-xs font-mono bg-amber-500/20 text-amber-300 border border-amber-500/40';
      }}
      const list = document.getElementById('diag-actions');
      if (!gaps.length) {{
        list.innerHTML = '<li class="text-emerald-300">All 5 foundational checks selected. Focus on ongoing prompt monitoring and editorial quality.</li>';
      }} else {{
        list.innerHTML = gaps.slice(0, 3).map(g => '<li class="flex items-start gap-2"><span class="text-sky-400">&rarr;</span><span>' + g + '</span></li>').join('');
      }}
      const cta = document.getElementById('diag-cta');
      if (cta) {{
        const summary = 'Self-Diagnostic Score: ' + score + '/100. Priority gaps: ' + (gaps.join(' | ') || 'None');
        cta.href = '/early-access?interest=' + encodeURIComponent('GEO & AI Search Visibility') + '&diagnostic=' + encodeURIComponent(summary);
      }}
    }}
    document.addEventListener('DOMContentLoaded', updateGeoDiagnostic);
  </script>
"""
    return head + header + body + render_footer()
