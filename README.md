# Grailed clients for Crawlora

Official Crawlora client packages for the hosted Grailed API. Access 11 API endpoints covering active and sold fashion listings, designers, seller details, and categories from JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust. These clients call Crawlora's hosted API; they do not scrape Grailed locally. Requests use your Crawlora account and `CRAWLORA_API_KEY`; service usage follows your account billing plan. Crawlora is independent from and not affiliated with or endorsed by Grailed or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=grailed-repository-playground) · [Sign up](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=grailed-repository-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=grailed-repository-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=grailed-repository-pricing)

## Language packages

- JavaScript / TypeScript: [`@crawlora-org/grailed`](javascript/README.md)
- Python: [`crawlora-grailed`](python/README.md)
- Go: [`github.com/Crawlora-org/crawlora-grailed`](go.mod)
- Ruby: [`crawlora-grailed`](ruby/README.md)
- Java: [`net.crawlora:crawlora-grailed:0.1.0`](java/README.md)
- PHP: [`crawlora/grailed`](php/README.md)
- Rust: [`crawlora-grailed`](rust/README.md)

For installation and runnable examples, use the README for your language. See the [API endpoint and parameter reference](docs/usage.md) for shared operation details.

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=grailed-repository-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=grailed-repository-console) to get an API key, or read the [API documentation](https://crawlora.net/docs?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=grailed-repository-api-docs). Keep `CRAWLORA_API_KEY` out of source control.

## API coverage and supported endpoints

The seven language clients provide access to all 11 selected public Grailed API operations. Search or browse by endpoint path and operation ID below; the [complete API reference](docs/usage.md) adds parameters, enums, and response details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/grailed/categories` | `grailed-categories` | List Grailed's facet taxonomy |
| `GET` | `/grailed/collection` | `grailed-collection` | Get one Grailed curated collection's listings |
| `GET` | `/grailed/collections` | `grailed-collections` | List Grailed's curated homepage collections |
| `GET` | `/grailed/designers` | `grailed-designers` | List or search Grailed's designer/brand taxonomy |
| `GET` | `/grailed/listing` | `grailed-listing` | Get a Grailed listing |
| `GET` | `/grailed/search` | `grailed-search` | Search or browse Grailed active listings |
| `GET` | `/grailed/seller` | `grailed-seller` | Get a Grailed seller's profile and active listings |
| `GET` | `/grailed/seller-reviews` | `grailed-seller-reviews` | Get a Grailed seller's buyer feedback |
| `GET` | `/grailed/similar-listings` | `grailed-similar-listings` | Get listings similar to a Grailed listing |
| `GET` | `/grailed/sold-listings` | `grailed-sold-listings` | Search Grailed sold listings (sale price history) |
| `GET` | `/grailed/suggest` | `grailed-suggest` | Grailed search-box typeahead suggestions |

## License

MIT. See [LICENSE](LICENSE).
