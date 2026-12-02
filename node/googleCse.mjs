// Google Custom Search JSON API request, answered by SpecStream. Node 18+, no dependencies.
//
//   SPECSTREAM_API_KEY=... node node/googleCse.mjs "your query"

// Before: "https://www.googleapis.com/customsearch/v1"
const ENDPOINT = "https://api.specstream.ai/customsearch/v1";

export async function customSearch(q, { num = 10, start = 1, ...params } = {}) {
  const url = new URL(ENDPOINT);
  url.search = new URLSearchParams({ key: process.env.SPECSTREAM_API_KEY, q, num, start, ...params });
  const response = await fetch(url);
  const body = await response.json();
  if (!response.ok) throw new Error(body.error?.message ?? `HTTP ${response.status}`);
  return body;
}

if (import.meta.url === `file://${process.argv[1]}`) {
  const q = process.argv.slice(2).join(" ") || "open source vector databases";
  const reply = await customSearch(q);
  console.log(`About ${reply.searchInformation.totalResults} results\n`);
  (reply.items ?? []).forEach((item, i) => console.log(`${i + 1}. ${item.title}\n   ${item.link}\n   ${item.snippet ?? ""}\n`));
}
