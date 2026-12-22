/**
 * Cloudflare Pages Edge Middleware
 * - Permanently redirects (301) non-www (nukuweradventure.com) -> https://www.nukuweradventure.com
 * - Enforces HTTPS on www.nukuweradventure.com
 * - Prevents duplicate SEO indexing of *.pages.dev preview URLs
 */
export async function onRequest(context) {
  const url = new URL(context.request.url);
  const host = url.hostname.toLowerCase();

  // 301 Redirect non-www (apex) or HTTP www -> HTTPS www
  if (
    host === "nukuweradventure.com" ||
    (host === "www.nukuweradventure.com" && url.protocol === "http:")
  ) {
    url.protocol = "https:";
    url.hostname = "www.nukuweradventure.com";
    return Response.redirect(url.toString(), 301);
  }

  const response = await context.next();

  // Block search engines from indexing default Cloudflare *.pages.dev URL
  if (host.endsWith(".pages.dev")) {
    const newResponse = new Response(response.body, response);
    newResponse.headers.set("X-Robots-Tag", "noindex, nofollow");
    return newResponse;
  }

  return response;
}
