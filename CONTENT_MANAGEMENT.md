# Novaraise Website Content Management & Deployment Guide

## Architecture
- **Generator (`site_builder/`)**: Modular Python generator producing 31 static HTML pages in `static_website/` with compiled Tailwind CSS (`site_builder/compiled_tailwind.css`).
- **Deployment (`deploy_novaraise_to_tenant.py`)**: Pushes all 31 HTML files to Odoo 19 Website 3 (`nova.smarterp.et` / `novaraise.et`) as standalone QWeb views (`t-name="novaraise_website.<slug>"`) without `website.layout`, ensuring zero SmartERP/Ashewa metadata leakage and sub-2.5s LCP.
- **CRM Lead Persistence**: `/early-access` and `/contact` submit directly via `FormData` to `/website/form/crm.lead` (no CSRF token required on public form endpoint) with honeypot (`company_website_hp`) spam protection and server-confirmed success states.

## Updating Pages or Articles
1. Edit content in `site_builder/data_content.py`, `site_builder/pages_*.py`, or `site_builder/design_system.py`.
2. Rebuild all 31 HTML pages and recompile Tailwind CSS:
   ```bash
   python3 build_novaraise_site.py
   ```
3. Deploy to Odoo Website 3:
   ```bash
   python3 deploy_novaraise_to_tenant.py
   ```

## Cloudflare Worker Edge Routing
Apply `novaraise_proxy_patch_reference.js` to the `novaraise-proxy` Cloudflare Worker (scoped strictly to `novaraise.et` / `www.novaraise.et`) to enable:
- `http://` -> `https://` and `www.novaraise.et` -> `novaraise.et` 301 redirects
- Host-specific `/robots.txt`
- Host-specific `/sitemap.xml` (31 canonical HTTPS URLs)
