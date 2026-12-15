# @crawlora-org/grailed — Grailed API client for JavaScript and TypeScript

JavaScript and TypeScript client for Crawlora's hosted Grailed API.
It exposes 11 API endpoints for active and sold fashion listings, designers, seller details, and categories through [Crawlora](https://crawlora.net/?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=grailed-javascript-homepage). It does not run a browser or scrape Grailed locally. A Crawlora account and `CRAWLORA_API_KEY` are required, and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by Grailed or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=grailed-javascript-playground) · [Sign up](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=grailed-javascript-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=grailed-javascript-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=grailed-javascript-pricing)

## Install

```sh
npm install @crawlora-org/grailed
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=grailed-javascript-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=grailed-javascript-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.mjs`, then run `node example.mjs` after installing the package and setting your API key.

```js
import process from "node:process";
import { GrailedClient } from "@crawlora-org/grailed";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new GrailedClient({ apiKey });
const result1 = await client.search({ q: "denim jacket", limit: 3 });
console.log(result1);
const result2 = await client.categories({});
console.log(result2);
```

The client also exports `Client` as an alias for `GrailedClient`. Operation
methods are available directly in camelCase and through the `grailed`
group. See the full method and parameter list in the [online reference](https://github.com/Crawlora-org/crawlora-grailed/blob/main/docs/usage.md).

Methods return promises and can be awaited. See the [runnable example](https://github.com/Crawlora-org/crawlora-grailed/blob/main/examples/javascript.mjs) for a complete usage example.

## Supported Grailed API endpoints

This package exposes each route below as a direct method and through the `grailed` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-grailed/blob/main/docs/usage.md) for complete input details.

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

## Configuration

Pass your key through `apiKey` or set `CRAWLORA_API_KEY` and read it from the
environment. Keep credentials out of source control and logs. Requests are
made to Crawlora's hosted API. Response data and availability depend on
Crawlora's current API behavior.
