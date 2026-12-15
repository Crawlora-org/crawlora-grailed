# Crawlora Grailed API client for Ruby (`crawlora-grailed`)

This Ruby gem calls Crawlora's hosted Grailed API at `https://api.crawlora.net/api/v1`. It exposes 11 endpoints covering active and sold fashion listings, designers, seller details, and categories; it does not call or scrape Grailed directly. Requests require your Crawlora API key and use your account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=grailed-ruby-playground) · [Sign up](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=grailed-ruby-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=grailed-ruby-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=grailed-ruby-pricing)

## Install

```ruby
gem "crawlora-grailed"
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=grailed-ruby-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=grailed-ruby-console) to get an API key, and set `CRAWLORA_API_KEY` before running the client:

```ruby
require "json"
require "crawlora/grailed"

client = Crawlora::Grailed::Client.new
result = client.request("grailed-search", JSON.parse("{\"q\": \"denim jacket\", \"limit\": 3}"))
puts result
client.close
```

Use an operation-specific method for normal calls. `request(operation_id, params = {}, response_type: :auto)` is available for every operation. `response_type: :text` returns raw response text. This gem includes 11 API operations.

```ruby
client = Crawlora::Grailed::Client.new(api_key: ENV.fetch("CRAWLORA_API_KEY"), timeout: 30)
# client.<operation_method>(<endpoint parameters>)
client.close
```

Client options include `api_key`, `base_url`, and `timeout`. Ruby stdlib provides the HTTP and JSON support.

## Supported Grailed API endpoints

Browse every route included in this gem. The [endpoint reference](https://github.com/Crawlora-org/crawlora-grailed/blob/main/docs/usage.md) includes parameter and response details.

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

See [Crawlora](https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=grailed-ruby-homepage), the [API documentation](https://crawlora.net/docs?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=grailed-ruby-api-docs), and [the package repository](https://github.com/Crawlora-org/crawlora-grailed) for account setup, the API operation reference, and release history.
