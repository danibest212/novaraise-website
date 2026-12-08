"""
Novaraise Company, Pricing, Legal, Contact & Early Access Pages Builder (8 pages)
"""

from .design_system import (
    COMPANY, PHOTOS, render_head, render_header, render_final_cta, render_footer, render_lead_form
)


def build_about_page() -> str:
    head = render_head(
        title="About Novaraise | Novaraise Digital Solution PLC",
        description="Learn about Novaraise Digital Solution PLC, an emerging technology company in Addis Ababa building AI marketing, SEO, and GEO growth intelligence.",
        path="/about",
    )
    header = render_header(active_group="company", active_path="/about")
    body = f"""
  <main id="main-content">
    <section class="bg-slate-50 border-b border-slate-200/80 pt-14 pb-16 px-4 sm:px-6 lg:px-8">
      <div class="max-w-7xl mx-auto grid grid-cols-1 lg:grid-cols-12 gap-10 items-center">
        <div class="lg:col-span-7 space-y-5">
          <span class="inline-block px-3 py-1 rounded-full bg-blue-50 border border-blue-200 text-xs font-semibold text-nr-blue">About Novaraise</span>
          <h1 class="text-3xl sm:text-5xl font-display font-extrabold text-nr-navy leading-tight">
            Building intelligent marketing infrastructure from Addis Ababa for growing businesses everywhere.
          </h1>
          <p class="text-base sm:text-lg text-slate-600 leading-relaxed">
            <strong>{COMPANY['name']}</strong> is an emerging technology company developing an AI-powered marketing and growth intelligence platform. Our focus is simple: help businesses understand where they stand in search and AI discovery, organize their marketing work, and measure real progress.
          </p>
        </div>
        <div class="lg:col-span-5">
          <div class="rounded-2xl overflow-hidden border border-slate-200 shadow-lg bg-white">
            <img src="{PHOTOS['strategy_meeting']['src']}" alt="{PHOTOS['strategy_meeting']['alt']}" class="w-full aspect-[4/3] object-cover" />
          </div>
        </div>
      </div>
    </section>

    <section class="py-16 px-4 sm:px-6 lg:px-8 bg-white">
      <div class="max-w-4xl mx-auto space-y-8">
        <div class="space-y-3">
          <h2 class="text-2xl font-display font-bold text-nr-navy">Who we are</h2>
          <p class="text-base text-slate-600 leading-relaxed">
            Novaraise is not positioned as a conventional agency selling hours. We are building connected software that brings search intelligence, Generative Engine Optimization (GEO), competitor monitoring, and marketing workflows together in one place.
          </p>
        </div>
        <div class="space-y-3">
          <h2 class="text-2xl font-display font-bold text-nr-navy">Transparency as a standard</h2>
          <p class="text-base text-slate-600 leading-relaxed">
            As an emerging company, we believe credibility comes from honesty. We do not publish invented customer counts, fabricated case studies, or inflated claims. All product previews on this website are clearly marked as conceptual prototypes while we onboard early-access partners.
          </p>
        </div>
        <div class="p-6 rounded-2xl bg-slate-50 border border-slate-200 grid grid-cols-1 sm:grid-cols-2 gap-4 text-sm">
          <div><div class="text-xs font-mono text-slate-500 uppercase">Legal Entity</div><div class="font-semibold text-slate-900 mt-1">{COMPANY['name']}</div></div>
          <div><div class="text-xs font-mono text-slate-500 uppercase">Location</div><div class="font-semibold text-slate-900 mt-1">{COMPANY['location']}</div></div>
          <div><div class="text-xs font-mono text-slate-500 uppercase">Primary Contact</div><div class="font-semibold text-slate-900 mt-1">{COMPANY['contact_person']}</div></div>
          <div><div class="text-xs font-mono text-slate-500 uppercase">Email &amp; Phone</div><div class="font-semibold text-slate-900 mt-1"><a href="mailto:{COMPANY['email']}" class="text-nr-blue hover:underline">{COMPANY['email']}</a> &bull; {COMPANY['phone_display']}</div></div>
        </div>
      </div>
    </section>

    {render_final_cta()}
  </main>"""
    return head + header + body + render_footer()


def build_vision_page() -> str:
    head = render_head(
        title="Our Vision | Novaraise",
        description="Our long-term vision for connecting search visibility, AI-powered marketing intelligence, and measurable business growth.",
        path="/company/vision",
    )
    header = render_header(active_group="company", active_path="/company/vision")
    body = f"""
  <main id="main-content">
    <section class="bg-slate-50 border-b border-slate-200/80 pt-14 pb-12 px-4 sm:px-6 lg:px-8">
      <div class="max-w-4xl mx-auto space-y-4">
        <span class="inline-block px-3 py-1 rounded-full bg-blue-50 border border-blue-200 text-xs font-semibold text-nr-blue">Our Vision</span>
        <h1 class="text-3xl sm:text-5xl font-display font-extrabold text-nr-navy">Make your brand visible. Make your marketing intelligent. Make growth measurable.</h1>
        <p class="text-base sm:text-lg text-slate-600 leading-relaxed">
          Our long-term product vision is to connect marketing intelligence, AI-assisted decision-making, and marketing execution in one coherent platform.
        </p>
      </div>
    </section>
    <section class="py-16 px-4 sm:px-6 lg:px-8 bg-white">
      <div class="max-w-4xl mx-auto space-y-6 text-base text-slate-600 leading-relaxed">
        <p>Too many ambitious businesses in Ethiopia, across Africa, and globally rely on fragmented tools and guesswork when trying to grow online. At the same time, AI-powered discovery is reshaping how customers research products and choose vendors.</p>
        <p>We envision a future where growing businesses, agencies, and founders have access to clear, practical intelligence—seeing both how they rank in traditional search and how they are represented in AI-generated answers—and turning those insights directly into organized, human-led marketing execution.</p>
      </div>
    </section>
    {render_final_cta()}
  </main>"""
    return head + header + body + render_footer()


def build_approach_page() -> str:
    head = render_head(
        title="Our Approach | Novaraise",
        description="How Novaraise builds transparently: distinguishing current capabilities, prototypes, and planned platform milestones.",
        path="/company/approach",
    )
    header = render_header(active_group="company", active_path="/company/approach")
    body = f"""
  <main id="main-content">
    <section class="bg-slate-50 border-b border-slate-200/80 pt-14 pb-12 px-4 sm:px-6 lg:px-8">
      <div class="max-w-4xl mx-auto space-y-4">
        <span class="inline-block px-3 py-1 rounded-full bg-blue-50 border border-blue-200 text-xs font-semibold text-nr-blue">Our Approach</span>
        <h1 class="text-3xl sm:text-5xl font-display font-extrabold text-nr-navy">Clear distinction between what is live, in prototype, and planned.</h1>
        <p class="text-base sm:text-lg text-slate-600 leading-relaxed">We build in close collaboration with early-access partners and communicate our product maturity honestly.</p>
      </div>
    </section>
    <section class="py-16 px-4 sm:px-6 lg:px-8 bg-white">
      <div class="max-w-5xl mx-auto grid grid-cols-1 md:grid-cols-3 gap-6">
        <div class="p-6 rounded-2xl bg-emerald-50/60 border border-emerald-200 space-y-2.5">
          <span class="text-xs font-mono font-semibold text-nr-emerald uppercase">1. Current Focus</span>
          <h2 class="text-lg font-display font-bold text-slate-900">Early-Access Onboarding &amp; Discovery</h2>
          <p class="text-sm text-slate-600 leading-relaxed">Educational resources on SEO &amp; GEO, consultation workflows, and structured early-access discovery with pilot businesses and agencies.</p>
        </div>
        <div class="p-6 rounded-2xl bg-blue-50/60 border border-blue-200 space-y-2.5">
          <span class="text-xs font-mono font-semibold text-nr-blue uppercase">2. Active Prototypes</span>
          <h2 class="text-lg font-display font-bold text-slate-900">Visibility &amp; Workspace Interfaces</h2>
          <p class="text-sm text-slate-600 leading-relaxed">Conceptual dashboards for SEO tracking, AI answer prompt monitoring, competitor share-of-voice, and brief-to-draft workflows.</p>
        </div>
        <div class="p-6 rounded-2xl bg-slate-50 border border-slate-200 space-y-2.5">
          <span class="text-xs font-mono font-semibold text-slate-600 uppercase">3. Planned Roadmap</span>
          <h2 class="text-lg font-display font-bold text-slate-900">Connected Automation &amp; Scale</h2>
          <p class="text-sm text-slate-600 leading-relaxed">Automated visibility alerts, multi-client agency workspaces, and deeper campaign performance attribution shaped by pilot feedback.</p>
        </div>
      </div>
    </section>
    {render_final_cta()}
  </main>"""
    return head + header + body + render_footer()


def build_contact_page() -> str:
    head = render_head(
        title="Contact Us | Novaraise Digital Solution PLC",
        description="Get in touch with Novaraise Digital Solution PLC in Addis Ababa, Ethiopia to discuss early access, product demonstrations, or partnerships.",
        path="/contact",
    )
    header = render_header(active_group="company", active_path="/contact")
    body = f"""
  <main id="main-content">
    <section class="bg-slate-50 border-b border-slate-200/80 pt-14 pb-12 px-4 sm:px-6 lg:px-8">
      <div class="max-w-4xl mx-auto space-y-4">
        <span class="inline-block px-3 py-1 rounded-full bg-blue-50 border border-blue-200 text-xs font-semibold text-nr-blue">Contact</span>
        <h1 class="text-3xl sm:text-5xl font-display font-extrabold text-nr-navy">Talk to our team.</h1>
        <p class="text-base sm:text-lg text-slate-600 leading-relaxed">Have questions about Novaraise, early access, or how GEO and SEO fit your business? Send us a note or reach out directly.</p>
      </div>
    </section>

    <section class="py-14 px-4 sm:px-6 lg:px-8 bg-white">
      <div class="max-w-6xl mx-auto grid grid-cols-1 lg:grid-cols-12 gap-10 items-start">
        <div class="lg:col-span-7 bg-white rounded-2xl border border-slate-200 p-6 sm:p-8 shadow-sm">
          <h2 class="text-xl font-display font-bold text-slate-900 mb-2">Send a Message</h2>
          <p class="text-sm text-slate-500 mb-6">All inquiries are reviewed directly by our team.</p>
          {render_lead_form("contact-form", submit_label="Send Message", source_context="Contact Page")}
        </div>

        <div class="lg:col-span-5 space-y-6">
          <div class="p-6 sm:p-8 rounded-2xl bg-slate-50 border border-slate-200 space-y-5">
            <h3 class="text-lg font-display font-bold text-slate-900 border-b border-slate-200 pb-3">Direct Contact Details</h3>
            <div class="space-y-4 text-sm">
              <div>
                <div class="text-xs font-mono uppercase text-slate-500">Company</div>
                <div class="font-semibold text-slate-900 mt-0.5">{COMPANY['name']}</div>
              </div>
              <div>
                <div class="text-xs font-mono uppercase text-slate-500">Contact Person</div>
                <div class="font-semibold text-slate-900 mt-0.5">{COMPANY['contact_person']}</div>
              </div>
              <div>
                <div class="text-xs font-mono uppercase text-slate-500">Work Email</div>
                <div class="mt-0.5"><a href="mailto:{COMPANY['email']}" class="text-nr-blue font-semibold hover:underline">{COMPANY['email']}</a></div>
              </div>
              <div>
                <div class="text-xs font-mono uppercase text-slate-500">Phone</div>
                <div class="mt-0.5"><a href="tel:{COMPANY['phone_href']}" class="text-nr-emerald font-semibold hover:underline">{COMPANY['phone_display']}</a></div>
              </div>
              <div>
                <div class="text-xs font-mono uppercase text-slate-500">Location</div>
                <div class="text-slate-700 mt-0.5">{COMPANY['location']}</div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </section>
  </main>"""
    return head + header + body + render_footer()


def build_pricing_page() -> str:
    head = render_head(
        title="Pricing & Early Access | Novaraise",
        description="Novaraise is currently onboarding early-access partners. Learn how packaging and commercial terms are structured with pilot teams.",
        path="/pricing",
    )
    header = render_header(active_group="", active_path="/pricing")
    body = f"""
  <main id="main-content">
    <section class="bg-slate-50 border-b border-slate-200/80 pt-14 pb-12 px-4 sm:px-6 lg:px-8">
      <div class="max-w-4xl mx-auto text-center space-y-4">
        <span class="inline-block px-3 py-1 rounded-full bg-blue-50 border border-blue-200 text-xs font-semibold text-nr-blue">Pricing &amp; Early Access</span>
        <h1 class="text-3xl sm:text-5xl font-display font-extrabold text-nr-navy">Commercial packaging shaped with early-access partners.</h1>
        <p class="text-base sm:text-lg text-slate-600 leading-relaxed max-w-2xl mx-auto">
          Because Novaraise is in active early-access development, we do not publish fabricated pricing tiers. Instead, we work directly with each pilot business or agency to confirm scope and fit.
        </p>
      </div>
    </section>

    <section class="py-16 px-4 sm:px-6 lg:px-8 bg-white">
      <div class="max-w-5xl mx-auto grid grid-cols-1 md:grid-cols-2 gap-8">
        <div class="p-8 rounded-2xl bg-white border-2 border-nr-blue space-y-5 flex flex-col justify-between">
          <div class="space-y-4">
            <span class="text-xs font-mono font-semibold text-nr-blue uppercase">Pathway 01</span>
            <h2 class="text-2xl font-display font-bold text-slate-900">Early-Access Program</h2>
            <p class="text-sm text-slate-600 leading-relaxed">Ideal for growing businesses, marketing teams, and founders who want to explore SEO &amp; GEO visibility workflows early and help shape the product.</p>
            <ul class="space-y-2.5 text-sm text-slate-700 pt-2">
              <li class="flex items-center gap-2.5"><i data-lucide="check" class="w-4 h-4 text-nr-emerald"></i><span>Guided onboarding with our product team</span></li>
              <li class="flex items-center gap-2.5"><i data-lucide="check" class="w-4 h-4 text-nr-emerald"></i><span>Custom visibility baseline review</span></li>
              <li class="flex items-center gap-2.5"><i data-lucide="check" class="w-4 h-4 text-nr-emerald"></i><span>Direct input on roadmap priorities</span></li>
            </ul>
          </div>
          <a href="/early-access" class="w-full py-3 px-5 rounded-xl text-center text-sm font-semibold text-white bg-nr-blue hover:bg-nr-blueHover transition-colors">Request Early Access</a>
        </div>

        <div class="p-8 rounded-2xl bg-slate-50 border border-slate-200 space-y-5 flex flex-col justify-between">
          <div class="space-y-4">
            <span class="text-xs font-mono font-semibold text-slate-600 uppercase">Pathway 02</span>
            <h2 class="text-2xl font-display font-bold text-slate-900">Agency &amp; Team Consultation</h2>
            <p class="text-sm text-slate-600 leading-relaxed">Designed for digital marketing agencies and multi-brand teams exploring how to unify client search intelligence, AI visibility, and reporting.</p>
            <ul class="space-y-2.5 text-sm text-slate-700 pt-2">
              <li class="flex items-center gap-2.5"><i data-lucide="check" class="w-4 h-4 text-nr-emerald"></i><span>Walkthrough of conceptual multi-client workflows</span></li>
              <li class="flex items-center gap-2.5"><i data-lucide="check" class="w-4 h-4 text-nr-emerald"></i><span>Discussion of reporting and workflow needs</span></li>
              <li class="flex items-center gap-2.5"><i data-lucide="check" class="w-4 h-4 text-nr-emerald"></i><span>Tailored commercial terms once packaging launches</span></li>
            </ul>
          </div>
          <a href="/contact" class="w-full py-3 px-5 rounded-xl text-center text-sm font-semibold text-slate-800 bg-white border border-slate-300 hover:bg-slate-100 transition-colors">Book a Product Consultation</a>
        </div>
      </div>
    </section>
  </main>"""
    return head + header + body + render_footer()


def build_early_access_page() -> str:
    head = render_head(
        title="Request Early Access | Novaraise",
        description="Join the Novaraise Early Access program or book a product demonstration to explore AI marketing, SEO, and GEO growth intelligence.",
        path="/early-access",
    )
    header = render_header(active_group="", active_path="/early-access")
    body = f"""
  <main id="main-content">
    <section class="bg-slate-50 border-b border-slate-200/80 pt-14 pb-16 px-4 sm:px-6 lg:px-8">
      <div class="max-w-5xl mx-auto grid grid-cols-1 lg:grid-cols-12 gap-10 items-start">
        <div class="lg:col-span-5 space-y-5">
          <span class="inline-block px-3 py-1 rounded-full bg-blue-50 border border-blue-200 text-xs font-semibold text-nr-blue">Early Access</span>
          <h1 class="text-3xl sm:text-4xl font-display font-extrabold text-nr-navy leading-tight">Request Early Access to Novaraise.</h1>
          <p class="text-base text-slate-600 leading-relaxed">
            Tell us a little about your business and what you are hoping to improve. We review every request personally and follow up to schedule a conversation or demonstration.
          </p>
          <div class="p-5 rounded-2xl bg-white border border-slate-200 space-y-3 text-sm text-slate-600">
            <div class="font-semibold text-slate-900">What happens next?</div>
            <p>1. We review your company context and primary area of interest.</p>
            <p>2. We reach out by email to schedule a brief discovery call or demo.</p>
            <p>3. Together we confirm whether an early-access pilot fits your goals.</p>
          </div>
        </div>

        <div class="lg:col-span-7 bg-white rounded-2xl border border-slate-200 p-6 sm:p-8 shadow-sm">
          {render_lead_form("early-access-form", submit_label="Request Early Access", source_context="Early Access")}
        </div>
      </div>
    </section>
  </main>"""
    return head + header + body + render_footer()


def build_privacy_page() -> str:
    head = render_head(
        title="Privacy and Security | Novaraise",
        description="How Novaraise Digital Solution PLC collects, protects, and handles inquiry and early-access information.",
        path="/company/privacy",
    )
    header = render_header(active_group="company", active_path="/company/privacy")
    body = f"""
  <main id="main-content">
    <section class="bg-slate-50 border-b border-slate-200/80 pt-14 pb-12 px-4 sm:px-6 lg:px-8">
      <div class="max-w-3xl mx-auto space-y-3">
        <span class="inline-block px-3 py-1 rounded-full bg-blue-50 border border-blue-200 text-xs font-semibold text-nr-blue">Legal &amp; Trust</span>
        <h1 class="text-3xl sm:text-4xl font-display font-extrabold text-nr-navy">Privacy and Security</h1>
        <p class="text-sm font-mono text-slate-500">Last updated: December 2026 &bull; {COMPANY['name']}</p>
      </div>
    </section>
    <section class="py-14 px-4 sm:px-6 lg:px-8 bg-white">
      <div class="max-w-3xl mx-auto space-y-6 text-sm sm:text-base text-slate-600 leading-relaxed">
        <div>
          <h2 class="text-lg font-display font-bold text-slate-900 mb-2">1. Information We Collect</h2>
          <p>When you submit an early-access or contact form on novaraise.et, we collect only the details you provide: your name, work email, company name, business type, area of interest, and optional message.</p>
        </div>
        <div>
          <h2 class="text-lg font-display font-bold text-slate-900 mb-2">2. How We Use Your Information</h2>
          <p>We use your information strictly to respond to your inquiry, evaluate early-access fit, and communicate regarding Novaraise products. We do not sell or rent contact information to third parties.</p>
        </div>
        <div>
          <h2 class="text-lg font-display font-bold text-slate-900 mb-2">3. Security Practices</h2>
          <p>All traffic to novaraise.et is encrypted via HTTPS/TLS. Form inputs are validated and handled without exposing private credentials in client-side code.</p>
        </div>
        <div>
          <h2 class="text-lg font-display font-bold text-slate-900 mb-2">4. Contact for Privacy Requests</h2>
          <p>To request access, correction, or deletion of your inquiry data, contact <a href="mailto:{COMPANY['email']}" class="text-nr-blue underline">{COMPANY['email']}</a>.</p>
        </div>
      </div>
    </section>
  </main>"""
    return head + header + body + render_footer()


def build_terms_page() -> str:
    head = render_head(
        title="Terms of Service | Novaraise",
        description="Terms governing use of the novaraise.et website and early-access inquiries with Novaraise Digital Solution PLC.",
        path="/company/terms",
    )
    header = render_header(active_group="company", active_path="/company/terms")
    body = f"""
  <main id="main-content">
    <section class="bg-slate-50 border-b border-slate-200/80 pt-14 pb-12 px-4 sm:px-6 lg:px-8">
      <div class="max-w-3xl mx-auto space-y-3">
        <span class="inline-block px-3 py-1 rounded-full bg-blue-50 border border-blue-200 text-xs font-semibold text-nr-blue">Legal</span>
        <h1 class="text-3xl sm:text-4xl font-display font-extrabold text-nr-navy">Terms of Service</h1>
        <p class="text-sm font-mono text-slate-500">Last updated: December 2026 &bull; {COMPANY['name']}</p>
      </div>
    </section>
    <section class="py-14 px-4 sm:px-6 lg:px-8 bg-white">
      <div class="max-w-3xl mx-auto space-y-6 text-sm sm:text-base text-slate-600 leading-relaxed">
        <div>
          <h2 class="text-lg font-display font-bold text-slate-900 mb-2">1. Website Purpose</h2>
          <p>This website is operated by {COMPANY['name']} ({COMPANY['location']}) to provide information about the Novaraise platform, educational guides on SEO and GEO, and early-access registration.</p>
        </div>
        <div>
          <h2 class="text-lg font-display font-bold text-slate-900 mb-2">2. Conceptual Demonstrations</h2>
          <p>Product previews and sample metrics marked as conceptual or illustrative are provided for demonstration purposes only and do not represent guaranteed search rankings, AI citations, or commercial performance.</p>
        </div>
        <div>
          <h2 class="text-lg font-display font-bold text-slate-900 mb-2">3. Intellectual Property</h2>
          <p>All Novaraise trademarks, visual marks, and original written materials on this site belong to {COMPANY['name']}.</p>
        </div>
        <div>
          <h2 class="text-lg font-display font-bold text-slate-900 mb-2">4. Contact</h2>
          <p>Questions regarding these terms may be directed to <a href="mailto:{COMPANY['email']}" class="text-nr-blue underline">{COMPANY['email']}</a>.</p>
        </div>
      </div>
    </section>
  </main>"""
    return head + header + body + render_footer()
