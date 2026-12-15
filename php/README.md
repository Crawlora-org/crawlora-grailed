# Crawlora Grailed API client for PHP (`crawlora/grailed`)

This PHP package calls Crawlora's hosted Grailed API at `https://api.crawlora.net/api/v1`. It exposes 11 endpoints covering active and sold fashion listings, designers, seller details, and categories. It does not call or scrape Grailed directly. Requests require a Crawlora API key and use your Crawlora account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=grailed-php-playground) · [Sign up](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=grailed-php-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=grailed-php-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=grailed-php-pricing)

## Install

```sh
composer require crawlora/grailed
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=grailed-php-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=grailed-php-console) to get an API key, then set `CRAWLORA_API_KEY` in your environment.

```php
<?php
require __DIR__ . '/vendor/autoload.php';

$client = new Crawlora\Grailed\Client(apiKey: getenv('CRAWLORA_API_KEY'));
$result = $client->request("grailed-search", ['q' => 'denim jacket', 'limit' => 3]);
print_r($result);
$client->close();
```

The client uses PHP cURL and JSON. Constructor options are `apiKey`, `baseUrl`, and `timeout`. Call the operation-specific method for direct access to each supported operation, or `request($operationId, $params, $responseType)` to dispatch by operation ID. Set `$responseType` to `text` for raw text output such as transcript formats. The package includes 11 API operations.

## Supported Grailed API endpoints

Browse every route included in this Composer package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-grailed/blob/main/docs/usage.md) includes parameter and response details.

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

See [Crawlora](https://crawlora.net/?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=grailed-php-homepage), the [API documentation](https://crawlora.net/docs?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=grailed-php-api-docs), and the [PHP client source](https://github.com/Crawlora-org/crawlora-grailed). The complete operation and parameter reference is in the [platform repository](https://github.com/Crawlora-org/crawlora-grailed/blob/main/docs/usage.md).
