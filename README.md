# Google Custom Search JSON API migration

Google ends its Custom Search JSON API for existing customers on January 1, 2027. [SpecStream](https://specstream.ai/?src=gh-cse-migration), the live web data engine, answers the same `GET /customsearch/v1` request in Google's own JSON at `https://api.specstream.ai`. Change the host and the key, and the code that reads `items[]` keeps working.

| | Google Custom Search JSON API | SpecStream |
|---|---|---|
| Address | `https://www.googleapis.com/customsearch/v1` | `https://api.specstream.ai/customsearch/v1` |
| Key | `key=` | `key=`, `X-Goog-Api-Key` or a Bearer token |
| `cx` | required | accepted, not needed |
| Response | `items[].title`, `link`, `snippet`, `displayLink`, `searchInformation`, `queries.nextPage` | the same fields |
| Images | `searchType=image` | `searchType=image`, same `image.*` fields |
| Price | $5 per 1,000 queries | $1 per 1,000 searches |
| After January 1, 2027 | closed to existing customers | open |

Each call runs on SpecStream's fast tier: a 937 ms median over 6,548 live calls in the 7 days to December 1, 2026. The parameters a Google query can carry (`siteSearch`, `exactTerms`, `excludeTerms`, `dateRestrict`, `fileType`, `lr`, `gl`, `sort=date` and more) are read the same way.

## The one line

```diff
- ENDPOINT = "https://www.googleapis.com/customsearch/v1"
+ ENDPOINT = "https://api.specstream.ai/customsearch/v1"
```

## Run the examples

Get a key under Agents & API at [specstream.ai/workspace](https://specstream.ai/workspace). New accounts get $2 of free credit, which is 2,000 fast searches, with no card.

```bash
export SPECSTREAM_API_KEY=your_key

# Python 3.9+, standard library only
python python/google_cse.py "open source vector databases"

# Node 18+, no dependencies
node node/googleCse.mjs "open source vector databases"

# Go 1.21+, standard library only
cd go && go run . "open source vector databases"

# cURL
sh curl.sh "open source vector databases"
```

Each prints the total and the top 10 results as Google did: title, link and snippet. `python/google_cse.py` also has `search_all()`, which follows `queries.nextPage` the way Google clients page.

## Find every call in your code

```bash
python scan/find_cse_calls.py path/to/your/repo
```

It prints each file and line that calls `googleapis.com/customsearch`, builds the `customsearch v1` client, or uses LangChain's `GoogleSearchAPIWrapper` or Open WebUI's `google_pse`, so you know every place to change before the cutoff.

## Prices

| | Price |
|---|---|
| Free credit on sign-up | $2, which is 2,000 fast searches, no card |
| Fast search (every drop-in call) | $1 per 1,000 |
| Extract API, page text as Markdown | $0.80 per 1,000 pages |
| [Monthly Pro Pass](https://specstream.ai/v1/billing/credit-plans/checkout?plan=starter) | $49 a month: 5,000 ready list rows a month and $49 of API credit |

## Links

* Migration guide: [specstream.ai/migrate/google-cse](https://specstream.ai/migrate/google-cse)
* All drop-in APIs (Bing, Tavily, Exa, Firecrawl, SerpApi, Serper, Brave and more): [specstream.ai/migrate](https://specstream.ai/migrate)
* Search API: [specstream.ai/search-api](https://specstream.ai/search-api)
* Prices: [specstream.ai/pricing](https://specstream.ai/pricing)

## Compare and switch

* Side by side: [SerpApi alternative](https://specstream.ai/alternatives/serpapi), [Exa alternative](https://specstream.ai/alternatives/exa), [Tavily alternative](https://specstream.ai/alternatives/tavily), [Firecrawl alternative](https://specstream.ai/alternatives/firecrawl)
* Scores and method on public benchmarks: [specstream.ai/benchmarks](https://specstream.ai/benchmarks)
* Live web search and page text inside Clay tables: [specstream.ai/integrations/clay](https://specstream.ai/integrations/clay)
* Current offers: [specstream.ai/deals](https://specstream.ai/deals)
* Every request ready to run in Postman: [SpecStream API collection](https://www.postman.com/specstream-9463290/specstream/collection/b1o0cmn/specstream-api)
* Monthly plans: Starter $49, Growth $199 and Scale $499, each fee paid back as API credit; Enterprise from $2,500 a month. Every new account starts with $2 of credit, no card: [specstream.ai/pricing](https://specstream.ai/pricing)

## License

MIT
