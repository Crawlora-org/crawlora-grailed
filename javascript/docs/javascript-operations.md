# Crawlora Grailed JavaScript Client Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `11`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| grailed | `grailed.categories` | `grailed-categories` | `GET /grailed/categories` | none | `ApiKeyAuth` | `GrailedCategoriesResponse` |  |
| grailed | `grailed.collection` | `grailed-collection` | `GET /grailed/collection` | `id` (query number required) | `ApiKeyAuth` | `GrailedCollectionResponse` |  |
| grailed | `grailed.collections` | `grailed-collections` | `GET /grailed/collections` | none | `ApiKeyAuth` | `GrailedCollectionsResponse` |  |
| grailed | `grailed.designers` | `grailed-designers` | `GET /grailed/designers` | `q` (query string)<br>`page` (query number)<br>`limit` (query number) | `ApiKeyAuth` | `GrailedDesignersResponse` |  |
| grailed | `grailed.listing` | `grailed-listing` | `GET /grailed/listing` | `id` (query number required) | `ApiKeyAuth` | `GrailedListingResponse` |  |
| grailed | `grailed.search` | `grailed-search` | `GET /grailed/search` | `q` (query string)<br>`designer` (query string)<br>`department` (query "menswear" \| "womenswear")<br>`category` (query string)<br>`size` (query string)<br>`color` (query string)<br>`condition` (query "is_new" \| "is_gently_used" \| "is_used" \| "is_worn" \| "is_not_specified")<br>`min_price` (query number)<br>`max_price` (query number)<br>`sort` (query "heat" \| "heat_recency" \| "followers" \| "newest" \| "price_asc" \| "price_desc" \| "recently_updated" \| "quality")<br>`page` (query number)<br>`limit` (query number) | `ApiKeyAuth` | `GrailedSearchResponse` |  |
| grailed | `grailed.seller` | `grailed-seller` | `GET /grailed/seller` | `username` (query string required)<br>`page` (query number)<br>`limit` (query number) | `ApiKeyAuth` | `GrailedSellerResponse` |  |
| grailed | `grailed.sellerReviews` | `grailed-seller-reviews` | `GET /grailed/seller-reviews` | `username` (query string required)<br>`page` (query number) | `ApiKeyAuth` | `GrailedSellerReviewsResponse` |  |
| grailed | `grailed.similarListings` | `grailed-similar-listings` | `GET /grailed/similar-listings` | `id` (query number required)<br>`limit` (query number) | `ApiKeyAuth` | `GrailedSimilarListingsResponse` |  |
| grailed | `grailed.soldListings` | `grailed-sold-listings` | `GET /grailed/sold-listings` | `q` (query string)<br>`designer` (query string)<br>`department` (query "menswear" \| "womenswear")<br>`category` (query string)<br>`size` (query string)<br>`color` (query string)<br>`condition` (query "is_new" \| "is_gently_used" \| "is_used" \| "is_worn" \| "is_not_specified")<br>`min_price` (query number)<br>`max_price` (query number)<br>`sort` (query "recent" \| "price_asc" \| "price_desc")<br>`page` (query number)<br>`limit` (query number) | `ApiKeyAuth` | `GrailedSoldListingsResponse` |  |
| grailed | `grailed.suggest` | `grailed-suggest` | `GET /grailed/suggest` | `q` (query string required) | `ApiKeyAuth` | `GrailedSuggestResponse` |  |
