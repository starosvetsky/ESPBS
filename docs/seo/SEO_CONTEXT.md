# SEO context — 2026-11-29

Initial setup IN PROGRESS, not a completed comprehensive audit.
Owner instructions: OWNER_BRIEF.txt (full original request, authoritative).
Stack: OpenCart, PHP 8.3, MySQL; existing editorial installer and protected restored design.
News automation 10 retained at 23:00 Asia/Krasnoyarsk.
Separate daily SEO automation energostor-daily-seo-development created at 23:30.
First implemented tool: tools/seo_probe.py, bounded read-only HTTP/HTML baseline.
Output: metrics/2026-11-29-public.json. Raw HTML evidence only; no claim of rendered
schema coverage, field CWV, traffic, ranks or conversions.

Next: finish reading brief, repository architecture and migration scripts; inspect
baseline; aggregate read-only database quality statistics without customer fields;
check representative category/brand/product/filter/pagination/old routes; prepare
SEO_AUDIT, STRATEGY, ROADMAP, BACKLOG, AUTOMATION, CONTENT_PLAN and report.
Get access availability for Webmaster, Metrika and Search Console without secrets.
SMTP leads remain pending owner credentials; prepared handler not activated.

No production SEO deployment, DB/server/URL/access changes or paid services authorized.
Bulk indexing/metadata/category work needs preview, sampled tests and rollback plan.
Do not confuse existing editorial deployment permission with SEO permission.
Keep homepage layout and owner's untracked reference images/PDF untouched.

2026-11-30: fixed seo_probe HTTPError classification: 404/410 recorded as HTTP status rather than transport error. New bounded sample in metrics/2026-11-30-public.json. Initial comprehensive audit remains unfinished. Owner requires substantial articles (roughly 4–7k characters where justified) and individual pixel-mosaic images; do not pad content or claim automated news quality work complete.

2026-12-01: read-only catalog baseline saved in metrics/2026-12-01-catalog.json. 55359 products; missing main image field 55359, missing attribute rows 46334, blank descriptions 3317. No mpn column: duplicate matching needs schema mapping. See report; do not infer missing external assets from one empty DB field.

2026-12-04: schema mapped: oc_product_code has 51697 sku entries, no confirmed MPN; product_image has zero rows. See report and metrics/2026-12-04-catalog-schema.json. Next trace importer before duplicate merges.

2026-12-06: importer traced. Source mpn -> product_code sku (255 chars); model is truncated MPN or fallback id (64 chars), unsuitable as unconditional exact key. Images/documents kept in state.media; standard product.image intentionally empty. Report corrects interpretation, production equivalence still needs sampling.

2026-12-07: live routes media confirmed: 8590 entries with images, 1761 with documents; 20151 image references, 9050 document references. URL health/rights not verified. See metrics and report.

2026-12-08: prioritized backlog, strategy, 90-day roadmap and daily workflow added. Initial comprehensive audit still incomplete; next SEO-04 URL template matrix. No production changes.

2026-12-08: verified catalog root ignores page=2 and returns identical HTML. Actual low-voltage category pagination has distinct HTML and self-canonical. No canonical change needed for tested URLs.

2026-12-09: category parameter sample found empty page=99999 returns HTTP 200 and self-canonical. Verify real boundary across categories before preparing local fix. See daily report.

2026-12-11: verified last and first out-of-range pages on low-voltage, switchgear and automation. All three empty pages respond 200/self-canonical. See daily report for scoped fix criteria.
2026-12-12: local out-of-range category patch preview verified against current controller. Integration and deployment pending. See daily report.
2026-12-13: patched production controller copy passed PHP lint via stdin and six boundary cases. HTTP integration and production approval pending.

2026-12-14: checked robots.txt, sitemap index, three child maps, and nine live URLs. The 44,427 URLs include 44,138 products. No exact duplicate URLs across the maps. All nine sampled pages returned 200 and declared self-canonical. Compare the sitemap against a same-day count of indexable products before evaluating coverage. See the daily report.

2026-12-15: reconciled both catalogue sitemaps against live OpenCart routes. All 44,139 product routes without noindex are listed, including one legacy product URL outside /product/. All 11,220 product routes marked noindex are excluded from the maps. Three HTTP spot checks confirmed the directive. See the daily report.

2026-12-16: sampled five product titles from the first catalogue sitemap. Four identify the product only by brand and article number. Prepared manufacturer-backed previews for two titles and documented acceptance and rollback checks. See the daily report.

2026-12-17: sampled structured data in six server-rendered pages. Article JSON-LD parsed on the editorial example. Prepared an Organization JSON-LD preview for the homepage. Rendered-browser check and deployment approval remain pending.
2026-12-17 evening: prepared five article-to-category link previews and checked all target URLs. Editorial JSON unchanged.

2026-12-20: no verification meta tags or common analytics markers in the source HTML of four sampled pages. Account setup and browser requests remain unverified. Documented a 28-day baseline export from Search Console and Yandex Webmaster for selecting the first product pages to improve.
2026-12-21: checked six legacy URLs and consolidated audit evidence in SEO_AUDIT.md. Search-console data and field performance remain pending.

2026-12-21 evening: checked image dimensions and native lazy loading across four live templates. The process map is the sole sampled image without intrinsic size attributes and already has a CSS-sized container. Browser and field performance measurements remain pending.

2026-12-22: confirmed gzip for home and catalog, and HTTP 304 revalidation for two static images. Recorded a scoped browser check and rollback criteria for any static caching policy. No production changes.

2026-12-24: checked Eltex and D-Link brand URLs, identified a shared second H1 in raw HTML, and prepared sourced Eltex landing copy. Rendered product list and shared heading still need a browser check.

2026-12-26: corrected the heading finding. The extra title is from the embedded SVG. Verified product links in both brand pages and fixed listing parameters leaking into generated product URLs locally. PHP checks passed for product, brand, and category links. Deployment pending.

2026-12-28: verified canonical and noindex on five Eltex URL variants. Brand page 2 declares its own canonical, the sorted view is noindex, and the product with page=2 points to the clean product URL. Recorded the staging acceptance checks for the prepared link fix.

2026-12-30: confirmed noindex on the live enquiry confirmation page, 404 on two alternate routes, and sitemap exclusion. No form submission sent.

2026-12-31: restricted seo_probe title extraction to the HTML head. Verified against a fixture with an embedded SVG title and the live Eltex and D-Link pages.

2026-12-31 evening: verified 20 quote pilot product URLs and the procurement landing. All return 200 and self-canonical without noindex. The landing is linked from home but missing from the three child sitemaps. See the daily report for the scoped sitemap change.

2027-01-02: registered the procurement landing in the release sitemap generator. A local SQLite fixture produced exactly one sitemap entry and the expected OpenCart route. Live XML update awaits approval.
