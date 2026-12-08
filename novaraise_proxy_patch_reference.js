/**
 * Host-Specific Cloudflare Worker Patch for `novaraise-proxy`
 * Domain: novaraise.et (Odoo Website 3 / nova.smarterp.et)
 *
 * Purpose:
 * 1. Enforce canonical HTTPS + apex domain (`http://` -> `https://`, `www.novaraise.et` -> `novaraise.et`).
 * 2. Serve Novaraise-specific `/robots.txt` without modifying shared Odoo/SmartERP controllers.
 * 3. Serve Novaraise-specific `/sitemap.xml` containing all 31 canonical HTTPS public URLs.
 * 4. Proxy all other requests to the Odoo Website 3 origin (`nova.smarterp.et`).
 *
 * Note: Apply ONLY to `novaraise.et` / `www.novaraise.et` routes in Cloudflare Workers.
 * Do NOT apply to `smarterp.et`.
 */

const CANONICAL_ORIGIN = "https://novaraise.et";

const NOVARAISE_URLS = [
  { path: "/", priority: "1.0", changefreq: "weekly" },
  { path: "/platform", priority: "0.9", changefreq: "weekly" },
  { path: "/platform/seo-intelligence", priority: "0.9", changefreq: "weekly" },
  { path: "/platform/geo", priority: "0.9", changefreq: "weekly" },
  { path: "/platform/content-workflows", priority: "0.8", changefreq: "weekly" },
  { path: "/platform/competitor-intelligence", priority: "0.8", changefreq: "weekly" },
  { path: "/platform/analytics", priority: "0.8", changefreq: "weekly" },
  { path: "/solutions", priority: "0.9", changefreq: "weekly" },
  { path: "/solutions/smbs", priority: "0.8", changefreq: "monthly" },
  { path: "/solutions/agencies", priority: "0.8", changefreq: "monthly" },
  { path: "/solutions/growth-teams", priority: "0.8", changefreq: "monthly" },
  { path: "/pricing", priority: "0.9", changefreq: "weekly" },
  { path: "/early-access", priority: "0.9", changefreq: "weekly" },
  { path: "/resources", priority: "0.8", changefreq: "weekly" },
  { path: "/resources/guides", priority: "0.8", changefreq: "weekly" },
  { path: "/resources/faq", priority: "0.8", changefreq: "monthly" },
  { path: "/resources/pilot-scenarios", priority: "0.8", changefreq: "monthly" },
  { path: "/resources/ai-search-playbook", priority: "0.7", changefreq: "monthly" },
  { path: "/resources/geo-vs-seo-ethiopia", priority: "0.7", changefreq: "monthly" },
  { path: "/resources/entity-authority-checklist", priority: "0.7", changefreq: "monthly" },
  { path: "/resources/structured-data-for-ai", priority: "0.7", changefreq: "monthly" },
  { path: "/resources/b2b-content-workflows", priority: "0.7", changefreq: "monthly" },
  { path: "/resources/competitor-gap-analysis", priority: "0.7", changefreq: "monthly" },
  { path: "/resources/measuring-ai-citations", priority: "0.7", changefreq: "monthly" },
  { path: "/resources/local-to-global-brand-authority", priority: "0.7", changefreq: "monthly" },
  { path: "/about", priority: "0.8", changefreq: "monthly" },
  { path: "/company/vision", priority: "0.7", changefreq: "monthly" },
  { path: "/company/approach", priority: "0.7", changefreq: "monthly" },
  { path: "/contact", priority: "0.8", changefreq: "monthly" },
  { path: "/company/privacy", priority: "0.3", changefreq: "yearly" },
  { path: "/company/terms", priority: "0.3", changefreq: "yearly" },
];

export default {
  async fetch(request, env, ctx) {
    const url = new URL(request.url);

    // 1. Canonical HTTP->HTTPS & www->apex 301 redirects for novaraise.et
    if (
      (url.hostname === "www.novaraise.et" || url.hostname === "novaraise.et") &&
      (url.protocol === "http:" || url.hostname === "www.novaraise.et")
    ) {
      const target = new URL(url.toString());
      target.protocol = "https:";
      target.hostname = "novaraise.et";
      return Response.redirect(target.toString(), 301);
    }

    // 2. Host-specific robots.txt
    if (url.hostname === "novaraise.et" && url.pathname === "/robots.txt") {
      const robotsTxt = [
        "User-agent: *",
        "Allow: /",
        "Disallow: /web/",
        "Disallow: /odoo/",
        "Disallow: /my/",
        "",
        `Sitemap: ${CANONICAL_ORIGIN}/sitemap.xml`,
        "",
      ].join("\n");
      return new Response(robotsTxt, {
        status: 200,
        headers: {
          "Content-Type": "text/plain; charset=utf-8",
          "Cache-Control": "public, max-age=3600",
        },
      });
    }

    // 3. Host-specific sitemap.xml (31 canonical HTTPS URLs)
    if (url.hostname === "novaraise.et" && url.pathname === "/sitemap.xml") {
      const urlEntries = NOVARAISE_URLS.map(
        (u) =>
          `  <url>\n    <loc>${CANONICAL_ORIGIN}${u.path}</loc>\n    <changefreq>${u.changefreq}</changefreq>\n    <priority>${u.priority}</priority>\n  </url>`
      ).join("\n");

      const xml = `<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n${urlEntries}\n</urlset>\n`;
      return new Response(xml, {
        status: 200,
        headers: {
          "Content-Type": "application/xml; charset=utf-8",
          "Cache-Control": "public, max-age=3600",
        },
      });
    }

    // 4. Default origin proxy to Odoo Website 3 (nova.smarterp.et)
    const originUrl = new URL(request.url);
    originUrl.hostname = "nova.smarterp.et";
    const originReq = new Request(originUrl.toString(), request);
    return fetch(originReq);
  },
};
