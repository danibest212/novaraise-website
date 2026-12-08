#!/usr/bin/env python3
"""
Build all 31 pages of the transformed Novaraise website into static_website/.
"""

import os
from site_builder.data_content import ARTICLES
from site_builder.pages_home import build_home_page
from site_builder.pages_platform import PLATFORM_PAGES, build_platform_page
from site_builder.pages_solutions import SOLUTIONS_PAGES, build_solution_page
from site_builder.pages_resources import (
    build_resources_hub, build_seo_guides_page, build_geo_guides_page,
    build_playbooks_page, build_case_studies_page, build_faq_page,
    build_article_page,
)
from site_builder.pages_company import (
    build_about_page, build_vision_page, build_approach_page,
    build_contact_page, build_pricing_page, build_early_access_page,
    build_privacy_page, build_terms_page,
)

OUT_DIR = "/Users/danielbekele/ashewa_pilot_backup/novaraise_odoo/static_website"


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    files = {
        "index.html": build_home_page(),
        "resources.html": build_resources_hub(),
        "resources-seo-guides.html": build_seo_guides_page(),
        "resources-geo-guides.html": build_geo_guides_page(),
        "resources-playbooks.html": build_playbooks_page(),
        "resources-case-studies.html": build_case_studies_page(),
        "resources-faq.html": build_faq_page(),
        "about.html": build_about_page(),
        "company-vision.html": build_vision_page(),
        "company-approach.html": build_approach_page(),
        "contact.html": build_contact_page(),
        "pricing.html": build_pricing_page(),
        "early-access.html": build_early_access_page(),
        "privacy.html": build_privacy_page(),
        "terms.html": build_terms_page(),
    }

    for cfg in PLATFORM_PAGES:
        files[cfg["file"]] = build_platform_page(cfg)

    for cfg in SOLUTIONS_PAGES:
        files[cfg["file"]] = build_solution_page(cfg)

    for idx, art in enumerate(ARTICLES):
        files[f"article-{art['slug']}.html"] = build_article_page(idx, art)

    for fname, html in files.items():
        fpath = os.path.join(OUT_DIR, fname)
        with open(fpath, "w", encoding="utf-8") as f:
            f.write(html)
        print(f"[✓] Built {fname} ({len(html):,} bytes)")

    print(f"\nSuccessfully built {len(files)} pages in {OUT_DIR}")


if __name__ == "__main__":
    main()
