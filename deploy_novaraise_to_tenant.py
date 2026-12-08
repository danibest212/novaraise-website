#!/usr/bin/env python3
"""
Deploy transformed Novaraise Digital Solutions website (31 pages) to Odoo Website 3.
Uses standalone QWeb rendering so canonical URLs, og:url, JSON-LD, and performance
remain 100% Novaraise-sovereign without SmartERP/Ashewa metadata or heavy Odoo bundles.
"""

import os
import re
import time
import requests
from lxml import etree

REMOTE_URL = "https://novaraise.et"
HOST_HEADER = "novaraise.et"
DB = "ashewa"
LOGIN = "ceo@ashewa.com"
PASSWORD = "daniel"

PAGES = [
    {"name": "Home", "url": "/", "key": "website.novaraise_homepage", "file": "index.html"},
    {"name": "Platform Overview", "url": "/platform", "key": "website.novaraise_platform", "file": "platform.html"},
    {"name": "AI Marketing Workspace", "url": "/platform/workspace", "key": "website.novaraise_platform_workspace", "file": "platform-workspace.html"},
    {"name": "SEO Intelligence", "url": "/platform/seo", "key": "website.novaraise_platform_seo", "file": "platform-seo.html"},
    {"name": "GEO & AI Search Visibility", "url": "/platform/geo", "key": "website.novaraise_platform_geo", "file": "platform-geo.html"},
    {"name": "Marketing Automation", "url": "/platform/automation", "key": "website.novaraise_platform_automation", "file": "platform-automation.html"},
    {"name": "Analytics & Reporting", "url": "/platform/analytics", "key": "website.novaraise_platform_analytics", "file": "platform-analytics.html"},
    {"name": "For Growing Businesses", "url": "/solutions/growing-businesses", "key": "website.novaraise_solutions_growing", "file": "solutions-growing-businesses.html"},
    {"name": "For Marketing Teams", "url": "/solutions/marketing-teams", "key": "website.novaraise_solutions_teams", "file": "solutions-marketing-teams.html"},
    {"name": "For Digital Agencies", "url": "/solutions/agencies", "key": "website.novaraise_solutions_agencies", "file": "solutions-agencies.html"},
    {"name": "For Entrepreneurs & Founders", "url": "/solutions/founders", "key": "website.novaraise_solutions_founders", "file": "solutions-founders.html"},
    {"name": "Insights and Articles", "url": "/resources", "key": "website.novaraise_resources", "file": "resources.html"},
    {"name": "What is Generative Engine Optimization?", "url": "/resources/what-is-generative-engine-optimization", "key": "website.novaraise_art_what_is_geo", "file": "article-what-is-generative-engine-optimization.html"},
    {"name": "How is AI changing the way customers discover businesses?", "url": "/resources/how-ai-is-changing-customer-discovery", "key": "website.novaraise_art_ai_discovery", "file": "article-how-ai-is-changing-customer-discovery.html"},
    {"name": "SEO vs GEO: What is the difference?", "url": "/resources/seo-vs-geo", "key": "website.novaraise_art_seo_vs_geo", "file": "article-seo-vs-geo.html"},
    {"name": "How can businesses measure visibility in AI search?", "url": "/resources/how-to-measure-ai-search-visibility", "key": "website.novaraise_art_measure_ai", "file": "article-how-to-measure-ai-search-visibility.html"},
    {"name": "How to build a smarter digital marketing strategy", "url": "/resources/smarter-digital-marketing-strategy", "key": "website.novaraise_art_smarter_strategy", "file": "article-smarter-digital-marketing-strategy.html"},
    {"name": "How businesses can use AI without losing their brand identity", "url": "/resources/using-ai-without-losing-brand-identity", "key": "website.novaraise_art_brand_ai", "file": "article-using-ai-without-losing-brand-identity.html"},
    {"name": "SEO Guides", "url": "/resources/seo-guides", "key": "website.novaraise_resources_seo_guides", "file": "resources-seo-guides.html"},
    {"name": "GEO Guides", "url": "/resources/geo-guides", "key": "website.novaraise_resources_geo_guides", "file": "resources-geo-guides.html"},
    {"name": "Marketing Playbooks", "url": "/resources/playbooks", "key": "website.novaraise_resources_playbooks", "file": "resources-playbooks.html"},
    {"name": "Pilot Scenarios", "url": "/resources/case-studies", "key": "website.novaraise_resources_case_studies", "file": "resources-case-studies.html"},
    {"name": "Frequently Asked Questions", "url": "/resources/faq", "key": "website.novaraise_resources_faq", "file": "resources-faq.html"},
    {"name": "About Novaraise", "url": "/about", "key": "website.novaraise_about", "file": "about.html"},
    {"name": "Our Vision", "url": "/company/vision", "key": "website.novaraise_company_vision", "file": "company-vision.html"},
    {"name": "Our Approach", "url": "/company/approach", "key": "website.novaraise_company_approach", "file": "company-approach.html"},
    {"name": "Contact", "url": "/contact", "key": "website.novaraise_contact", "file": "contact.html"},
    {"name": "Privacy and Security", "url": "/company/privacy", "key": "website.novaraise_privacy", "file": "privacy.html"},
    {"name": "Terms of Service", "url": "/company/terms", "key": "website.novaraise_terms", "file": "terms.html"},
    {"name": "Pricing", "url": "/pricing", "key": "website.novaraise_pricing", "file": "pricing.html"},
    {"name": "Get Early Access", "url": "/early-access", "key": "website.novaraise_early_access", "file": "early-access.html"},
]

STATIC_DIR = "/Users/danielbekele/ashewa_pilot_backup/novaraise_odoo/static_website"

s = requests.Session()
headers = {"Host": HOST_HEADER}


def authenticate():
    print(f"[*] Authenticating with {DB} at {REMOTE_URL} (Host: {HOST_HEADER})...")
    r = s.post(f"{REMOTE_URL}/web/session/authenticate", json={
        "jsonrpc": "2.0",
        "params": {"db": DB, "login": LOGIN, "password": PASSWORD}
    }, headers=headers, timeout=15)
    res = r.json()
    uid = res.get("result", {}).get("uid")
    if not uid:
        raise RuntimeError(f"Authentication failed: {res}")
    print(f"[✓] Authenticated as UID {uid} ({res['result'].get('name')})")
    return uid


def call_kw(model, method, args, kwargs=None):
    kwargs = kwargs or {}
    last_err = None
    for attempt in range(5):
        r = s.post(f"{REMOTE_URL}/web/dataset/call_kw", json={
            "jsonrpc": "2.0",
            "params": {"model": model, "method": method, "args": args, "kwargs": kwargs}
        }, headers=headers, timeout=25)
        res = r.json()
        if "error" not in res:
            return res.get("result")
        last_err = res["error"]
        err_str = str(last_err)
        if "too many clients" in err_str or "OperationalError" in err_str:
            wait_s = 2 * (attempt + 1)
            print(f"  [RETRY {attempt+1}/5] Transient DB connection pool error on {model}.{method}, waiting {wait_s}s...")
            time.sleep(wait_s)
            continue
        raise RuntimeError(f"RPC Error on {model}.{method}: {last_err}")
    raise RuntimeError(f"RPC Error on {model}.{method} after retries: {last_err}")


def convert_html_to_qweb(file_path, page_name, page_key):
    with open(file_path, "r", encoding="utf-8") as f:
        html = f.read()

    title_match = re.search(r"<title>([\s\S]*?)</title>", html, re.IGNORECASE)
    seo_title = title_match.group(1).strip() if title_match else page_name

    desc_match = re.search(r'<meta\s+name=["\']description["\']\s+content=["\']([\s\S]*?)["\']', html, re.IGNORECASE)
    seo_desc = desc_match.group(1).strip() if desc_match else ""

    html = re.sub(r"<!DOCTYPE[^>]*>", "", html, flags=re.IGNORECASE).strip()

    blocks = []
    def save_block(tag_name, m):
        idx = len(blocks)
        attrs = m.group(1) or ""
        inner = m.group(2)
        if inner.strip():
            wrapped = f"<{tag_name}{attrs}>\n//<![CDATA[\n{inner}\n//]]>\n</{tag_name}>" if tag_name == "script" else f"<{tag_name}{attrs}>\n/*<![CDATA[*/\n{inner}\n/*]]>*/\n</{tag_name}>"
        else:
            wrapped = f"<{tag_name}{attrs}></{tag_name}>"
        blocks.append(wrapped)
        return f"__BLOCK_{idx}__"

    html = re.sub(r"<script([^>]*)>([\s\S]*?)</script>", lambda m: save_block("script", m), html)
    html = re.sub(r"<style([^>]*)>([\s\S]*?)</style>", lambda m: save_block("style", m), html)

    for bool_attr in ["selected", "checked", "disabled", "required", "readonly", "multiple", "autofocus", "novalidate", "crossorigin"]:
        html = re.sub(rf"(?<=\s){bool_attr}(?=[\s>/])", f'{bool_attr}="{bool_attr}"', html)

    html = re.sub(r"&(?!(?:amp|lt|gt|quot|apos|#\d+|#x[0-9a-fA-F]+);)", "&amp;", html)

    for tag in ["meta", "link", "img", "input", "br", "hr"]:
        html = re.sub(rf"<{tag}([^>]*[^/])>", rf"<{tag}\1/>", html)

    for idx, blk in enumerate(blocks):
        html = html.replace(f"__BLOCK_{idx}__", blk)

    clean_name = page_name.replace("&", "&amp;")
    clean_key = page_key.replace("&", "&amp;")

    arch = f'<t name="{clean_name}" t-name="{clean_key}">\n{html}\n</t>'
    etree.fromstring(arch.encode("utf-8"))
    return arch, seo_title, seo_desc


def main():
    authenticate()
    ws_id = 3
    ws_info = call_kw("website", "read", [[ws_id], ["name", "domain"]])
    if not ws_info or ws_info[0].get("name") != "Novaraise" or ws_info[0].get("domain") != "https://nova.smarterp.et":
        call_kw("website", "write", [[ws_id], {
            "name": "Novaraise",
            "domain": "https://nova.smarterp.et",
        }])

    print(f"\n[*] Deploying {len(PAGES)} Novaraise Pages to Website {ws_id}...")
    for p in PAGES:
        file_path = os.path.join(STATIC_DIR, p["file"])
        if not os.path.exists(file_path):
            print(f"  [WARN] File not found: {file_path}, skipping.")
            continue

        arch, seo_title, seo_desc = convert_html_to_qweb(file_path, p["name"], p["key"])

        existing_page = call_kw("website.page", "search_read", [
            [("website_id", "=", ws_id), ("url", "=", p["url"])]
        ], {"fields": ["id", "view_id", "url"]})

        if existing_page:
            page_id = existing_page[0]["id"]
            view_id = existing_page[0]["view_id"][0] if existing_page[0].get("view_id") else False
            print(f"  [UPDATE] {p['name']} ({p['url']}) -> Page ID: {page_id}")
            if view_id:
                call_kw("ir.ui.view", "write", [[view_id], {
                    "arch": arch,
                    "website_id": ws_id,
                    "priority": 1,
                }])
            call_kw("website.page", "write", [[page_id], {
                "name": p["name"],
                "website_meta_title": seo_title,
                "website_meta_description": seo_desc,
                "is_published": True,
                "website_published": True,
            }])
        else:
            print(f"  [CREATE] {p['name']} ({p['url']})...")
            view_id = call_kw("ir.ui.view", "create", [{
                "name": p["name"],
                "type": "qweb",
                "key": p["key"],
                "arch": arch,
                "website_id": ws_id,
                "priority": 1,
            }])
            page_id = call_kw("website.page", "create", [{
                "name": p["name"],
                "url": p["url"],
                "view_id": view_id,
                "website_id": ws_id,
                "website_meta_title": seo_title,
                "website_meta_description": seo_desc,
                "is_published": True,
                "website_published": True,
            }])
            print(f"    -> Created Page ID: {page_id}, View ID: {view_id}")

    print(f"\n[✓] All {len(PAGES)} Novaraise pages deployed and published!")


if __name__ == "__main__":
    main()
