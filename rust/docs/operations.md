# Crawlora Grailed Rust SDK Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `11`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| grailed | `grailed.categories` | `grailed-categories` | `GET /grailed/categories` | none | `ApiKeyAuth` | `GrailedCategoriesResponse` |  |
| grailed | `grailed.collection` | `grailed-collection` | `GET /grailed/collection` | `id` (query i64 required) | `ApiKeyAuth` | `GrailedCollectionResponse` |  |
| grailed | `grailed.collections` | `grailed-collections` | `GET /grailed/collections` | none | `ApiKeyAuth` | `GrailedCollectionsResponse` |  |
| grailed | `grailed.designers` | `grailed-designers` | `GET /grailed/designers` | `q` (query String)<br>`page` (query i64)<br>`limit` (query i64) | `ApiKeyAuth` | `GrailedDesignersResponse` |  |
| grailed | `grailed.listing` | `grailed-listing` | `GET /grailed/listing` | `id` (query i64 required) | `ApiKeyAuth` | `GrailedListingResponse` |  |
| grailed | `grailed.search` | `grailed-search` | `GET /grailed/search` | `q` (query String)<br>`designer` (query String)<br>`department` (query String enum{menswear, womenswear})<br>`category` (query String)<br>`size` (query String)<br>`color` (query String)<br>`condition` (query String enum{is_new, is_gently_used, is_used, is_worn, is_not_specified})<br>`min_price` (query f64)<br>`max_price` (query f64)<br>`sort` (query String enum{heat, heat_recency, followers, newest, price_asc, price_desc, recently_updated, quality})<br>`page` (query i64)<br>`limit` (query i64) | `ApiKeyAuth` | `GrailedSearchResponse` |  |
| grailed | `grailed.seller` | `grailed-seller` | `GET /grailed/seller` | `username` (query String required)<br>`page` (query i64)<br>`limit` (query i64) | `ApiKeyAuth` | `GrailedSellerResponse` |  |
| grailed | `grailed.seller_reviews` | `grailed-seller-reviews` | `GET /grailed/seller-reviews` | `username` (query String required)<br>`page` (query i64) | `ApiKeyAuth` | `GrailedSellerReviewsResponse` |  |
| grailed | `grailed.similar_listings` | `grailed-similar-listings` | `GET /grailed/similar-listings` | `id` (query i64 required)<br>`limit` (query i64) | `ApiKeyAuth` | `GrailedSimilarListingsResponse` |  |
| grailed | `grailed.sold_listings` | `grailed-sold-listings` | `GET /grailed/sold-listings` | `q` (query String)<br>`designer` (query String)<br>`department` (query String enum{menswear, womenswear})<br>`category` (query String)<br>`size` (query String)<br>`color` (query String)<br>`condition` (query String enum{is_new, is_gently_used, is_used, is_worn, is_not_specified})<br>`min_price` (query f64)<br>`max_price` (query f64)<br>`sort` (query String enum{recent, price_asc, price_desc})<br>`page` (query i64)<br>`limit` (query i64) | `ApiKeyAuth` | `GrailedSoldListingsResponse` |  |
| grailed | `grailed.suggest` | `grailed-suggest` | `GET /grailed/suggest` | `q` (query String required) | `ApiKeyAuth` | `GrailedSuggestResponse` |  |
