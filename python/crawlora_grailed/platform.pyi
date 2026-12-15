from __future__ import annotations

import sys
from typing import Any, Callable, Iterable, Iterator, Literal, Mapping, overload

if sys.version_info >= (3, 11):
    from typing import NotRequired, Required, TypedDict, Unpack
else:
    from typing_extensions import NotRequired, Required, TypedDict, Unpack

ResponseType = Literal["auto", "json", "text", "stream"]

class CrawloraError(Exception):
    status: int
    code: int | None
    body: Any
    raw_body: str
    headers: Mapping[str, str]
    request_id: str | None
    def __init__(self, message: str, *, status: int = ..., code: int | None = ..., body: Any = ..., raw_body: str = ..., headers: Mapping[str, str] | None = ..., request_id: str | None = ..., cause: BaseException | None = ...) -> None: ...

class CrawloraClientError(CrawloraError): ...
class CrawloraServerError(CrawloraError): ...
class CrawloraNetworkError(CrawloraError): ...

class _RequestOptions(TypedDict, total=False):
    _response_type: ResponseType
    _timeout: float
    _headers: Mapping[str, str]

ModelAppResponse = TypedDict('ModelAppResponse', {
    'code': NotRequired[int],
    'data': NotRequired[Any],
    'msg': NotRequired[Any],
}, total=False)

ModelGrailedSuggestResponseDoc = TypedDict('ModelGrailedSuggestResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelGrailedSuggestResponse],
    'msg': NotRequired[str],
}, total=False)

ModelGrailedSuggestResponse = TypedDict('ModelGrailedSuggestResponse', {
    'extras': NotRequired[dict[str, Any]],
    'fetched_at': NotRequired[str],
    'query': NotRequired[str],
    'suggestions': NotRequired[list[ModelGrailedSuggestion]],
}, total=False)

ModelGrailedSuggestion = TypedDict('ModelGrailedSuggestion', {
    'extras': NotRequired[dict[str, Any]],
    'popularity': NotRequired[int],
    'query': NotRequired[str],
    'total_results': NotRequired[int],
}, total=False)

ModelGrailedSoldListingsResponseDoc = TypedDict('ModelGrailedSoldListingsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelGrailedSoldListingsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelGrailedSoldListingsResponse = TypedDict('ModelGrailedSoldListingsResponse', {
    'category': NotRequired[str],
    'color': NotRequired[str],
    'condition': NotRequired[str],
    'count': NotRequired[int],
    'department': NotRequired[str],
    'designer': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'fetched_at': NotRequired[str],
    'limit': NotRequired[int],
    'listings': NotRequired[list[ModelGrailedListing]],
    'max_price': NotRequired[float],
    'min_price': NotRequired[float],
    'page': NotRequired[int],
    'query': NotRequired[str],
    'size': NotRequired[str],
    'sort': NotRequired[str],
    'source_url': NotRequired[str],
    'total_pages': NotRequired[int],
    'total_results': NotRequired[int],
}, total=False)

ModelGrailedListing = TypedDict('ModelGrailedListing', {
    'bumped_at': NotRequired[str],
    'buy_now': NotRequired[bool],
    'category': NotRequired[str],
    'category_path': NotRequired[str],
    'color': NotRequired[str],
    'condition': NotRequired[str],
    'cover_photo_url': NotRequired[str],
    'created_at': NotRequired[str],
    'currency': NotRequired[str],
    'department': NotRequired[str],
    'designers': NotRequired[list[str]],
    'extras': NotRequired[dict[str, Any]],
    'follower_count': NotRequired[int],
    'id': NotRequired[int],
    'location': NotRequired[str],
    'make_offer': NotRequired[bool],
    'photo_count': NotRequired[int],
    'price': NotRequired[float],
    'seller': NotRequired[ModelGrailedListingSeller],
    'size': NotRequired[str],
    'sold': NotRequired[bool],
    'sold_at': NotRequired[str],
    'sold_price': NotRequired[float],
    'title': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelGrailedListingSeller = TypedDict('ModelGrailedListingSeller', {
    'avatar_url': NotRequired[str],
    'id': NotRequired[int],
    'rating_average': NotRequired[float],
    'rating_count': NotRequired[int],
    'total_bought_and_sold': NotRequired[int],
    'trusted_seller': NotRequired[bool],
    'username': NotRequired[str],
}, total=False)

ModelGrailedSimilarListingsResponseDoc = TypedDict('ModelGrailedSimilarListingsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelGrailedSimilarListingsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelGrailedSimilarListingsResponse = TypedDict('ModelGrailedSimilarListingsResponse', {
    'count': NotRequired[int],
    'fetched_at': NotRequired[str],
    'id': NotRequired[int],
    'limit': NotRequired[int],
    'listings': NotRequired[list[ModelGrailedListing]],
    'source_url': NotRequired[str],
}, total=False)

ModelGrailedSellerReviewsResponseDoc = TypedDict('ModelGrailedSellerReviewsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelGrailedSellerReviewsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelGrailedSellerReviewsResponse = TypedDict('ModelGrailedSellerReviewsResponse', {
    'count': NotRequired[int],
    'extras': NotRequired[dict[str, Any]],
    'fetched_at': NotRequired[str],
    'has_more': NotRequired[bool],
    'page': NotRequired[int],
    'reviews': NotRequired[list[ModelGrailedSellerReview]],
    'source_url': NotRequired[str],
    'user_id': NotRequired[int],
    'username': NotRequired[str],
}, total=False)

ModelGrailedSellerReview = TypedDict('ModelGrailedSellerReview', {
    'created_at': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'id': NotRequired[int],
    'listing': NotRequired[ModelGrailedSellerReviewListing],
    'note': NotRequired[str],
    'rating': NotRequired[float],
    'tags': NotRequired[list[str]],
}, total=False)

ModelGrailedSellerReviewListing = TypedDict('ModelGrailedSellerReviewListing', {
    'id': NotRequired[int],
    'price': NotRequired[float],
    'sold': NotRequired[bool],
    'title': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelGrailedSellerResponseDoc = TypedDict('ModelGrailedSellerResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelGrailedSellerResponse],
    'msg': NotRequired[str],
}, total=False)

ModelGrailedSellerResponse = TypedDict('ModelGrailedSellerResponse', {
    'active_listings_count': NotRequired[int],
    'count': NotRequired[int],
    'extras': NotRequired[dict[str, Any]],
    'fetched_at': NotRequired[str],
    'limit': NotRequired[int],
    'listings': NotRequired[list[ModelGrailedListing]],
    'page': NotRequired[int],
    'profile': NotRequired[ModelGrailedSellerProfile],
    'source_url': NotRequired[str],
    'total_pages': NotRequired[int],
    'username': NotRequired[str],
}, total=False)

ModelGrailedSellerProfile = TypedDict('ModelGrailedSellerProfile', {
    'avatar_url': NotRequired[str],
    'banned': NotRequired[bool],
    'confirmed': NotRequired[bool],
    'created_at': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'follower_count': NotRequired[int],
    'following_count': NotRequired[int],
    'id': NotRequired[int],
    'listings_for_sale_count': NotRequired[int],
    'location': NotRequired[str],
    'quick_responder': NotRequired[bool],
    'rating_average': NotRequired[float],
    'rating_count': NotRequired[int],
    'sold_count': NotRequired[int],
    'speedy_shipper': NotRequired[bool],
    'tag_list': NotRequired[list[str]],
    'total_bought_and_sold': NotRequired[int],
    'trusted_seller': NotRequired[bool],
    'username': NotRequired[str],
    'verified': NotRequired[bool],
}, total=False)

ModelGrailedSearchResponseDoc = TypedDict('ModelGrailedSearchResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelGrailedSearchResponse],
    'msg': NotRequired[str],
}, total=False)

ModelGrailedSearchResponse = TypedDict('ModelGrailedSearchResponse', {
    'category': NotRequired[str],
    'color': NotRequired[str],
    'condition': NotRequired[str],
    'count': NotRequired[int],
    'department': NotRequired[str],
    'designer': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'fetched_at': NotRequired[str],
    'limit': NotRequired[int],
    'listings': NotRequired[list[ModelGrailedListing]],
    'max_price': NotRequired[float],
    'min_price': NotRequired[float],
    'page': NotRequired[int],
    'query': NotRequired[str],
    'size': NotRequired[str],
    'sort': NotRequired[str],
    'source_url': NotRequired[str],
    'total_pages': NotRequired[int],
    'total_results': NotRequired[int],
}, total=False)

ModelGrailedListingResponseDoc = TypedDict('ModelGrailedListingResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelGrailedListingResponse],
    'msg': NotRequired[str],
}, total=False)

ModelGrailedListingResponse = TypedDict('ModelGrailedListingResponse', {
    'buy_now': NotRequired[bool],
    'category': NotRequired[str],
    'category_path': NotRequired[str],
    'collaboration': NotRequired[str],
    'condition': NotRequired[str],
    'created_at': NotRequired[str],
    'currency': NotRequired[str],
    'deleted': NotRequired[bool],
    'department': NotRequired[str],
    'description': NotRequired[str],
    'designers': NotRequired[list[ModelGrailedListingDesigner]],
    'dropped': NotRequired[bool],
    'exact_size': NotRequired[str],
    'expired': NotRequired[bool],
    'extras': NotRequired[dict[str, Any]],
    'fetched_at': NotRequired[str],
    'follower_count': NotRequired[int],
    'id': NotRequired[int],
    'make_offer': NotRequired[bool],
    'measurements': NotRequired[list[ModelGrailedMeasurement]],
    'photos': NotRequired[list[str]],
    'pretty_size': NotRequired[str],
    'price': NotRequired[float],
    'price_updated_at': NotRequired[str],
    'published': NotRequired[bool],
    'seller': NotRequired[ModelGrailedSellerProfile],
    'size': NotRequired[str],
    'sold': NotRequired[bool],
    'sold_at': NotRequired[str],
    'sold_price': NotRequired[float],
    'sold_shipping_price': NotRequired[float],
    'source_url': NotRequired[str],
    'styles': NotRequired[list[str]],
    'subcategory': NotRequired[str],
    'title': NotRequired[str],
    'traits': NotRequired[dict[str, str]],
    'url': NotRequired[str],
}, total=False)

ModelGrailedMeasurement = TypedDict('ModelGrailedMeasurement', {
    'department_mapping_id': NotRequired[int],
    'inches': NotRequired[float],
    'measurement_type_id': NotRequired[int],
}, total=False)

ModelGrailedListingDesigner = TypedDict('ModelGrailedListingDesigner', {
    'departments': NotRequired[list[str]],
    'id': NotRequired[int],
    'logo_url': NotRequired[str],
    'name': NotRequired[str],
    'slug': NotRequired[str],
}, total=False)

ModelGrailedDesignersResponseDoc = TypedDict('ModelGrailedDesignersResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelGrailedDesignersResponse],
    'msg': NotRequired[str],
}, total=False)

ModelGrailedDesignersResponse = TypedDict('ModelGrailedDesignersResponse', {
    'count': NotRequired[int],
    'designers': NotRequired[list[ModelGrailedDesigner]],
    'extras': NotRequired[dict[str, Any]],
    'fetched_at': NotRequired[str],
    'limit': NotRequired[int],
    'page': NotRequired[int],
    'query': NotRequired[str],
    'source_url': NotRequired[str],
    'total_pages': NotRequired[int],
    'total_results': NotRequired[int],
}, total=False)

ModelGrailedDesigner = TypedDict('ModelGrailedDesigner', {
    'departments': NotRequired[list[str]],
    'extras': NotRequired[dict[str, Any]],
    'id': NotRequired[int],
    'listings_count': NotRequired[int],
    'logo_url': NotRequired[str],
    'name': NotRequired[str],
    'slug': NotRequired[str],
}, total=False)

ModelGrailedCollectionsResponseDoc = TypedDict('ModelGrailedCollectionsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelGrailedCollectionsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelGrailedCollectionsResponse = TypedDict('ModelGrailedCollectionsResponse', {
    'collections': NotRequired[list[ModelGrailedCollectionSummary]],
    'count': NotRequired[int],
    'extras': NotRequired[dict[str, Any]],
    'fetched_at': NotRequired[str],
    'source_url': NotRequired[str],
}, total=False)

ModelGrailedCollectionSummary = TypedDict('ModelGrailedCollectionSummary', {
    'external_id': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'id': NotRequired[int],
    'last_refreshed_at': NotRequired[str],
    'preview_photos': NotRequired[list[str]],
    'title': NotRequired[str],
    'top_designers': NotRequired[list[str]],
}, total=False)

ModelGrailedCollectionResponseDoc = TypedDict('ModelGrailedCollectionResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelGrailedCollectionResponse],
    'msg': NotRequired[str],
}, total=False)

ModelGrailedCollectionResponse = TypedDict('ModelGrailedCollectionResponse', {
    'count': NotRequired[int],
    'external_id': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'fetched_at': NotRequired[str],
    'id': NotRequired[int],
    'last_refreshed_at': NotRequired[str],
    'listings': NotRequired[list[ModelGrailedCollectionListing]],
    'source_url': NotRequired[str],
    'title': NotRequired[str],
}, total=False)

ModelGrailedCollectionListing = TypedDict('ModelGrailedCollectionListing', {
    'buy_now': NotRequired[bool],
    'category_path': NotRequired[str],
    'condition': NotRequired[str],
    'cover_photo_url': NotRequired[str],
    'currency': NotRequired[str],
    'department': NotRequired[str],
    'designers': NotRequired[list[str]],
    'extras': NotRequired[dict[str, Any]],
    'follower_count': NotRequired[int],
    'id': NotRequired[int],
    'make_offer': NotRequired[bool],
    'price': NotRequired[float],
    'seller_id': NotRequired[int],
    'seller_rating': NotRequired[float],
    'size': NotRequired[str],
    'sold': NotRequired[bool],
    'sold_price': NotRequired[float],
    'title': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelGrailedCategoriesResponseDoc = TypedDict('ModelGrailedCategoriesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelGrailedCategoriesResponse],
    'msg': NotRequired[str],
}, total=False)

ModelGrailedCategoriesResponse = TypedDict('ModelGrailedCategoriesResponse', {
    'categories': NotRequired[list[ModelGrailedFacetCount]],
    'category_paths': NotRequired[list[ModelGrailedFacetCount]],
    'colors': NotRequired[list[ModelGrailedFacetCount]],
    'conditions': NotRequired[list[ModelGrailedFacetCount]],
    'departments': NotRequired[list[ModelGrailedFacetCount]],
    'extras': NotRequired[dict[str, Any]],
    'fetched_at': NotRequired[str],
    'sizes': NotRequired[list[ModelGrailedFacetCount]],
}, total=False)

ModelGrailedFacetCount = TypedDict('ModelGrailedFacetCount', {
    'count': NotRequired[int],
    'value': NotRequired[str],
}, total=False)

GrailedCategoriesResponse = ModelGrailedCategoriesResponseDoc
GrailedCategoriesParams = TypedDict('GrailedCategoriesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

GrailedCollectionResponse = ModelGrailedCollectionResponseDoc
GrailedCollectionParams = TypedDict('GrailedCollectionParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[int],
}, total=False)

GrailedCollectionsResponse = ModelGrailedCollectionsResponseDoc
GrailedCollectionsParams = TypedDict('GrailedCollectionsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

GrailedDesignersResponse = ModelGrailedDesignersResponseDoc
GrailedDesignersParams = TypedDict('GrailedDesignersParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'q': NotRequired[str],
    'page': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

GrailedListingResponse = ModelGrailedListingResponseDoc
GrailedListingParams = TypedDict('GrailedListingParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[int],
}, total=False)

GrailedSearchResponse = ModelGrailedSearchResponseDoc
GrailedSearchParams = TypedDict('GrailedSearchParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'q': NotRequired[str],
    'designer': NotRequired[str],
    'department': NotRequired[Literal['menswear', 'womenswear']],
    'category': NotRequired[str],
    'size': NotRequired[str],
    'color': NotRequired[str],
    'condition': NotRequired[Literal['is_new', 'is_gently_used', 'is_used', 'is_worn', 'is_not_specified']],
    'min_price': NotRequired[float],
    'max_price': NotRequired[float],
    'sort': NotRequired[Literal['heat', 'heat_recency', 'followers', 'newest', 'price_asc', 'price_desc', 'recently_updated', 'quality']],
    'page': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

GrailedSellerResponse = ModelGrailedSellerResponseDoc
GrailedSellerParams = TypedDict('GrailedSellerParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'username': Required[str],
    'page': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

GrailedSellerReviewsResponse = ModelGrailedSellerReviewsResponseDoc
GrailedSellerReviewsParams = TypedDict('GrailedSellerReviewsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'username': Required[str],
    'page': NotRequired[int],
}, total=False)

GrailedSimilarListingsResponse = ModelGrailedSimilarListingsResponseDoc
GrailedSimilarListingsParams = TypedDict('GrailedSimilarListingsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[int],
    'limit': NotRequired[int],
}, total=False)

GrailedSoldListingsResponse = ModelGrailedSoldListingsResponseDoc
GrailedSoldListingsParams = TypedDict('GrailedSoldListingsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'q': NotRequired[str],
    'designer': NotRequired[str],
    'department': NotRequired[Literal['menswear', 'womenswear']],
    'category': NotRequired[str],
    'size': NotRequired[str],
    'color': NotRequired[str],
    'condition': NotRequired[Literal['is_new', 'is_gently_used', 'is_used', 'is_worn', 'is_not_specified']],
    'min_price': NotRequired[float],
    'max_price': NotRequired[float],
    'sort': NotRequired[Literal['recent', 'price_asc', 'price_desc']],
    'page': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

GrailedSuggestResponse = ModelGrailedSuggestResponseDoc
GrailedSuggestParams = TypedDict('GrailedSuggestParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'q': Required[str],
}, total=False)

class GrailedGroup:
    @overload
    def categories(self, **params: Unpack[GrailedCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def categories(self, **params: Unpack[GrailedCategoriesTextResponseParams]) -> str: ...
    @overload
    def categories(self, **params: Unpack[GrailedCategoriesDefaultParams]) -> GrailedCategoriesResponse: ...
    @overload
    def collection(self, **params: Unpack[GrailedCollectionStreamParams]) -> BinaryIO: ...
    @overload
    def collection(self, **params: Unpack[GrailedCollectionTextResponseParams]) -> str: ...
    @overload
    def collection(self, **params: Unpack[GrailedCollectionDefaultParams]) -> GrailedCollectionResponse: ...
    @overload
    def collections(self, **params: Unpack[GrailedCollectionsStreamParams]) -> BinaryIO: ...
    @overload
    def collections(self, **params: Unpack[GrailedCollectionsTextResponseParams]) -> str: ...
    @overload
    def collections(self, **params: Unpack[GrailedCollectionsDefaultParams]) -> GrailedCollectionsResponse: ...
    @overload
    def designers(self, **params: Unpack[GrailedDesignersStreamParams]) -> BinaryIO: ...
    @overload
    def designers(self, **params: Unpack[GrailedDesignersTextResponseParams]) -> str: ...
    @overload
    def designers(self, **params: Unpack[GrailedDesignersDefaultParams]) -> GrailedDesignersResponse: ...
    @overload
    def listing(self, **params: Unpack[GrailedListingStreamParams]) -> BinaryIO: ...
    @overload
    def listing(self, **params: Unpack[GrailedListingTextResponseParams]) -> str: ...
    @overload
    def listing(self, **params: Unpack[GrailedListingDefaultParams]) -> GrailedListingResponse: ...
    @overload
    def search(self, **params: Unpack[GrailedSearchStreamParams]) -> BinaryIO: ...
    @overload
    def search(self, **params: Unpack[GrailedSearchTextResponseParams]) -> str: ...
    @overload
    def search(self, **params: Unpack[GrailedSearchDefaultParams]) -> GrailedSearchResponse: ...
    @overload
    def seller(self, **params: Unpack[GrailedSellerStreamParams]) -> BinaryIO: ...
    @overload
    def seller(self, **params: Unpack[GrailedSellerTextResponseParams]) -> str: ...
    @overload
    def seller(self, **params: Unpack[GrailedSellerDefaultParams]) -> GrailedSellerResponse: ...
    @overload
    def seller_reviews(self, **params: Unpack[GrailedSellerReviewsStreamParams]) -> BinaryIO: ...
    @overload
    def seller_reviews(self, **params: Unpack[GrailedSellerReviewsTextResponseParams]) -> str: ...
    @overload
    def seller_reviews(self, **params: Unpack[GrailedSellerReviewsDefaultParams]) -> GrailedSellerReviewsResponse: ...
    @overload
    def similar_listings(self, **params: Unpack[GrailedSimilarListingsStreamParams]) -> BinaryIO: ...
    @overload
    def similar_listings(self, **params: Unpack[GrailedSimilarListingsTextResponseParams]) -> str: ...
    @overload
    def similar_listings(self, **params: Unpack[GrailedSimilarListingsDefaultParams]) -> GrailedSimilarListingsResponse: ...
    @overload
    def sold_listings(self, **params: Unpack[GrailedSoldListingsStreamParams]) -> BinaryIO: ...
    @overload
    def sold_listings(self, **params: Unpack[GrailedSoldListingsTextResponseParams]) -> str: ...
    @overload
    def sold_listings(self, **params: Unpack[GrailedSoldListingsDefaultParams]) -> GrailedSoldListingsResponse: ...
    @overload
    def suggest(self, **params: Unpack[GrailedSuggestStreamParams]) -> BinaryIO: ...
    @overload
    def suggest(self, **params: Unpack[GrailedSuggestTextResponseParams]) -> str: ...
    @overload
    def suggest(self, **params: Unpack[GrailedSuggestDefaultParams]) -> GrailedSuggestResponse: ...

OperationId = Literal[
    'grailed-categories',
    'grailed-collection',
    'grailed-collections',
    'grailed-designers',
    'grailed-listing',
    'grailed-search',
    'grailed-seller',
    'grailed-seller-reviews',
    'grailed-similar-listings',
    'grailed-sold-listings',
    'grailed-suggest',
]

class CrawloraClient:
    grailed: GrailedGroup
    api_key: str
    jwt_token: str
    base_url: str
    timeout: float
    retries: int
    retry_delay: float
    max_retry_delay: float
    retry_statuses: frozenset[int] | None
    retry_predicate: Callable[[int, BaseException | None], bool] | None
    on_retry: Callable[[int, BaseException, float], None] | None
    request_id: bool
    idempotency_keys: bool
    rate_limit: float | None
    max_concurrency: int | None
    logger: Callable[[Mapping[str, Any]], None] | None
    before_request: list[Callable[[dict[str, Any]], None]]
    after_response: list[Callable[[str, int, Mapping[str, str], Any], Any]]
    headers: dict[str, str]
    user_agent: str
    def _is_retryable(self, status: int, exc: BaseException | None) -> bool: ...
    def _compute_retry_delay(self, attempt: int, headers: Mapping[str, str]) -> float: ...
    def _log(self, event: Mapping[str, Any]) -> None: ...
    def __init__(
        self,
        *,
        api_key: str | None = ...,
        jwt_token: str | None = ...,
        base_url: str | None = ...,
        timeout: float = ...,
        retries: int = ...,
        retry_delay: float = ...,
        max_retry_delay: float = ...,
        retry_statuses: Iterable[int] | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
        on_retry: Callable[[int, BaseException, float], None] | None = ...,
        request_id: bool = ...,
        idempotency_keys: bool = ...,
        rate_limit: float | None = ...,
        max_concurrency: int | None = ...,
        logger: Callable[[Mapping[str, Any]], None] | None = ...,
        before_request: Callable[[dict[str, Any]], None] | Iterable[Callable[[dict[str, Any]], None]] | None = ...,
        after_response: Callable[[str, int, Mapping[str, str], Any], Any] | Iterable[Callable[[str, int, Mapping[str, str], Any], Any]] | None = ...,
        headers: Mapping[str, str] | None = ...,
        user_agent: str | None = ...,
        transport: Callable[..., Any] | None = ...,
    ) -> None: ...
    def close(self) -> None: ...
    def __enter__(self) -> CrawloraClient: ...
    def __exit__(self, *exc: Any) -> None: ...
    def paginate(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    def paginate_items(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        items: Callable[[Any], Any] | None = ...,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    @overload
    def operation(
        self,
        operation_id: Literal['grailed-categories'],
        params: GrailedCategoriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> GrailedCategoriesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['grailed-collection'],
        params: GrailedCollectionParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> GrailedCollectionResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['grailed-collections'],
        params: GrailedCollectionsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> GrailedCollectionsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['grailed-designers'],
        params: GrailedDesignersParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> GrailedDesignersResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['grailed-listing'],
        params: GrailedListingParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> GrailedListingResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['grailed-search'],
        params: GrailedSearchParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> GrailedSearchResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['grailed-seller'],
        params: GrailedSellerParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> GrailedSellerResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['grailed-seller-reviews'],
        params: GrailedSellerReviewsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> GrailedSellerReviewsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['grailed-similar-listings'],
        params: GrailedSimilarListingsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> GrailedSimilarListingsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['grailed-sold-listings'],
        params: GrailedSoldListingsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> GrailedSoldListingsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['grailed-suggest'],
        params: GrailedSuggestParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> GrailedSuggestResponse: ...
    @overload
    def operation(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...
    @overload
    def request(
        self,
        operation_id: Literal['grailed-categories'],
        params: GrailedCategoriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> GrailedCategoriesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['grailed-collection'],
        params: GrailedCollectionParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> GrailedCollectionResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['grailed-collections'],
        params: GrailedCollectionsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> GrailedCollectionsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['grailed-designers'],
        params: GrailedDesignersParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> GrailedDesignersResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['grailed-listing'],
        params: GrailedListingParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> GrailedListingResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['grailed-search'],
        params: GrailedSearchParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> GrailedSearchResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['grailed-seller'],
        params: GrailedSellerParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> GrailedSellerResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['grailed-seller-reviews'],
        params: GrailedSellerReviewsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> GrailedSellerReviewsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['grailed-similar-listings'],
        params: GrailedSimilarListingsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> GrailedSimilarListingsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['grailed-sold-listings'],
        params: GrailedSoldListingsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> GrailedSoldListingsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['grailed-suggest'],
        params: GrailedSuggestParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> GrailedSuggestResponse: ...
    @overload
    def request(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...

VERSION: str

# Internal helpers reused by the async client; not part of the public API.
def _build_request(base_url: str, operation: Mapping[str, Any], params: dict[str, Any]) -> tuple[Any, Any, dict[str, str]]: ...
def _merge_headers(*sources: Mapping[str, str]) -> dict[str, str]: ...
def _auth_headers(security: list[str], api_key: str, jwt_token: str) -> dict[str, str]: ...
def _ensure_request_id(headers: dict[str, str]) -> str: ...
def _header_value(headers: Mapping[str, str], name: str) -> str: ...
def _parse_response(body: bytes, content_type: str, response_type: str) -> Any: ...
def _validate_response_type(response_type: str) -> ResponseType: ...
def _api_error_class(status: int) -> type[CrawloraError]: ...
def _run_before_request(hooks: list[Any], ctx: dict[str, Any]) -> None: ...
def _run_after_response(hooks: list[Any], operation_id: Any, status: int, headers: Mapping[str, str], body: Any) -> Any: ...
def _allowed_params(operation_id: str) -> set[str]: ...

from typing import BinaryIO

class AsyncCrawloraClient:
    def __init__(self, **kwargs: Any) -> None: ...
    async def aclose(self) -> None: ...
    async def __aenter__(self) -> AsyncCrawloraClient: ...
    async def __aexit__(self, *exc: Any) -> None: ...
    async def request(self, operation_id: str, params: Mapping[str, Any] | None = ..., *, response_type: ResponseType = ..., timeout: float | None = ..., headers: Mapping[str, str] | None = ..., retries: int | None = ..., retry_predicate: Callable[[int, BaseException | None], bool] | None = ...) -> Any: ...

class GrailedClient(CrawloraClient):
    def __enter__(self) -> GrailedClient: ...
    @overload
    def categories(self, **params: Unpack[GrailedCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def categories(self, **params: Unpack[GrailedCategoriesTextResponseParams]) -> str: ...
    @overload
    def categories(self, **params: Unpack[GrailedCategoriesDefaultParams]) -> GrailedCategoriesResponse: ...
    @overload
    def collection(self, **params: Unpack[GrailedCollectionStreamParams]) -> BinaryIO: ...
    @overload
    def collection(self, **params: Unpack[GrailedCollectionTextResponseParams]) -> str: ...
    @overload
    def collection(self, **params: Unpack[GrailedCollectionDefaultParams]) -> GrailedCollectionResponse: ...
    @overload
    def collections(self, **params: Unpack[GrailedCollectionsStreamParams]) -> BinaryIO: ...
    @overload
    def collections(self, **params: Unpack[GrailedCollectionsTextResponseParams]) -> str: ...
    @overload
    def collections(self, **params: Unpack[GrailedCollectionsDefaultParams]) -> GrailedCollectionsResponse: ...
    @overload
    def designers(self, **params: Unpack[GrailedDesignersStreamParams]) -> BinaryIO: ...
    @overload
    def designers(self, **params: Unpack[GrailedDesignersTextResponseParams]) -> str: ...
    @overload
    def designers(self, **params: Unpack[GrailedDesignersDefaultParams]) -> GrailedDesignersResponse: ...
    @overload
    def listing(self, **params: Unpack[GrailedListingStreamParams]) -> BinaryIO: ...
    @overload
    def listing(self, **params: Unpack[GrailedListingTextResponseParams]) -> str: ...
    @overload
    def listing(self, **params: Unpack[GrailedListingDefaultParams]) -> GrailedListingResponse: ...
    @overload
    def search(self, **params: Unpack[GrailedSearchStreamParams]) -> BinaryIO: ...
    @overload
    def search(self, **params: Unpack[GrailedSearchTextResponseParams]) -> str: ...
    @overload
    def search(self, **params: Unpack[GrailedSearchDefaultParams]) -> GrailedSearchResponse: ...
    @overload
    def seller(self, **params: Unpack[GrailedSellerStreamParams]) -> BinaryIO: ...
    @overload
    def seller(self, **params: Unpack[GrailedSellerTextResponseParams]) -> str: ...
    @overload
    def seller(self, **params: Unpack[GrailedSellerDefaultParams]) -> GrailedSellerResponse: ...
    @overload
    def seller_reviews(self, **params: Unpack[GrailedSellerReviewsStreamParams]) -> BinaryIO: ...
    @overload
    def seller_reviews(self, **params: Unpack[GrailedSellerReviewsTextResponseParams]) -> str: ...
    @overload
    def seller_reviews(self, **params: Unpack[GrailedSellerReviewsDefaultParams]) -> GrailedSellerReviewsResponse: ...
    @overload
    def similar_listings(self, **params: Unpack[GrailedSimilarListingsStreamParams]) -> BinaryIO: ...
    @overload
    def similar_listings(self, **params: Unpack[GrailedSimilarListingsTextResponseParams]) -> str: ...
    @overload
    def similar_listings(self, **params: Unpack[GrailedSimilarListingsDefaultParams]) -> GrailedSimilarListingsResponse: ...
    @overload
    def sold_listings(self, **params: Unpack[GrailedSoldListingsStreamParams]) -> BinaryIO: ...
    @overload
    def sold_listings(self, **params: Unpack[GrailedSoldListingsTextResponseParams]) -> str: ...
    @overload
    def sold_listings(self, **params: Unpack[GrailedSoldListingsDefaultParams]) -> GrailedSoldListingsResponse: ...
    @overload
    def suggest(self, **params: Unpack[GrailedSuggestStreamParams]) -> BinaryIO: ...
    @overload
    def suggest(self, **params: Unpack[GrailedSuggestTextResponseParams]) -> str: ...
    @overload
    def suggest(self, **params: Unpack[GrailedSuggestDefaultParams]) -> GrailedSuggestResponse: ...

class AsyncGrailedClient(AsyncCrawloraClient):
    async def __aenter__(self) -> AsyncGrailedClient: ...
    grailed: _AsyncGrailedGroup
    @overload
    async def categories(self, **params: Unpack[GrailedCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def categories(self, **params: Unpack[GrailedCategoriesTextResponseParams]) -> str: ...
    @overload
    async def categories(self, **params: Unpack[GrailedCategoriesDefaultParams]) -> GrailedCategoriesResponse: ...
    @overload
    async def collection(self, **params: Unpack[GrailedCollectionStreamParams]) -> BinaryIO: ...
    @overload
    async def collection(self, **params: Unpack[GrailedCollectionTextResponseParams]) -> str: ...
    @overload
    async def collection(self, **params: Unpack[GrailedCollectionDefaultParams]) -> GrailedCollectionResponse: ...
    @overload
    async def collections(self, **params: Unpack[GrailedCollectionsStreamParams]) -> BinaryIO: ...
    @overload
    async def collections(self, **params: Unpack[GrailedCollectionsTextResponseParams]) -> str: ...
    @overload
    async def collections(self, **params: Unpack[GrailedCollectionsDefaultParams]) -> GrailedCollectionsResponse: ...
    @overload
    async def designers(self, **params: Unpack[GrailedDesignersStreamParams]) -> BinaryIO: ...
    @overload
    async def designers(self, **params: Unpack[GrailedDesignersTextResponseParams]) -> str: ...
    @overload
    async def designers(self, **params: Unpack[GrailedDesignersDefaultParams]) -> GrailedDesignersResponse: ...
    @overload
    async def listing(self, **params: Unpack[GrailedListingStreamParams]) -> BinaryIO: ...
    @overload
    async def listing(self, **params: Unpack[GrailedListingTextResponseParams]) -> str: ...
    @overload
    async def listing(self, **params: Unpack[GrailedListingDefaultParams]) -> GrailedListingResponse: ...
    @overload
    async def search(self, **params: Unpack[GrailedSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def search(self, **params: Unpack[GrailedSearchTextResponseParams]) -> str: ...
    @overload
    async def search(self, **params: Unpack[GrailedSearchDefaultParams]) -> GrailedSearchResponse: ...
    @overload
    async def seller(self, **params: Unpack[GrailedSellerStreamParams]) -> BinaryIO: ...
    @overload
    async def seller(self, **params: Unpack[GrailedSellerTextResponseParams]) -> str: ...
    @overload
    async def seller(self, **params: Unpack[GrailedSellerDefaultParams]) -> GrailedSellerResponse: ...
    @overload
    async def seller_reviews(self, **params: Unpack[GrailedSellerReviewsStreamParams]) -> BinaryIO: ...
    @overload
    async def seller_reviews(self, **params: Unpack[GrailedSellerReviewsTextResponseParams]) -> str: ...
    @overload
    async def seller_reviews(self, **params: Unpack[GrailedSellerReviewsDefaultParams]) -> GrailedSellerReviewsResponse: ...
    @overload
    async def similar_listings(self, **params: Unpack[GrailedSimilarListingsStreamParams]) -> BinaryIO: ...
    @overload
    async def similar_listings(self, **params: Unpack[GrailedSimilarListingsTextResponseParams]) -> str: ...
    @overload
    async def similar_listings(self, **params: Unpack[GrailedSimilarListingsDefaultParams]) -> GrailedSimilarListingsResponse: ...
    @overload
    async def sold_listings(self, **params: Unpack[GrailedSoldListingsStreamParams]) -> BinaryIO: ...
    @overload
    async def sold_listings(self, **params: Unpack[GrailedSoldListingsTextResponseParams]) -> str: ...
    @overload
    async def sold_listings(self, **params: Unpack[GrailedSoldListingsDefaultParams]) -> GrailedSoldListingsResponse: ...
    @overload
    async def suggest(self, **params: Unpack[GrailedSuggestStreamParams]) -> BinaryIO: ...
    @overload
    async def suggest(self, **params: Unpack[GrailedSuggestTextResponseParams]) -> str: ...
    @overload
    async def suggest(self, **params: Unpack[GrailedSuggestDefaultParams]) -> GrailedSuggestResponse: ...

class _AsyncGrailedGroup:
    @overload
    async def categories(self, **params: Unpack[GrailedCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def categories(self, **params: Unpack[GrailedCategoriesTextResponseParams]) -> str: ...
    @overload
    async def categories(self, **params: Unpack[GrailedCategoriesDefaultParams]) -> GrailedCategoriesResponse: ...
    @overload
    async def collection(self, **params: Unpack[GrailedCollectionStreamParams]) -> BinaryIO: ...
    @overload
    async def collection(self, **params: Unpack[GrailedCollectionTextResponseParams]) -> str: ...
    @overload
    async def collection(self, **params: Unpack[GrailedCollectionDefaultParams]) -> GrailedCollectionResponse: ...
    @overload
    async def collections(self, **params: Unpack[GrailedCollectionsStreamParams]) -> BinaryIO: ...
    @overload
    async def collections(self, **params: Unpack[GrailedCollectionsTextResponseParams]) -> str: ...
    @overload
    async def collections(self, **params: Unpack[GrailedCollectionsDefaultParams]) -> GrailedCollectionsResponse: ...
    @overload
    async def designers(self, **params: Unpack[GrailedDesignersStreamParams]) -> BinaryIO: ...
    @overload
    async def designers(self, **params: Unpack[GrailedDesignersTextResponseParams]) -> str: ...
    @overload
    async def designers(self, **params: Unpack[GrailedDesignersDefaultParams]) -> GrailedDesignersResponse: ...
    @overload
    async def listing(self, **params: Unpack[GrailedListingStreamParams]) -> BinaryIO: ...
    @overload
    async def listing(self, **params: Unpack[GrailedListingTextResponseParams]) -> str: ...
    @overload
    async def listing(self, **params: Unpack[GrailedListingDefaultParams]) -> GrailedListingResponse: ...
    @overload
    async def search(self, **params: Unpack[GrailedSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def search(self, **params: Unpack[GrailedSearchTextResponseParams]) -> str: ...
    @overload
    async def search(self, **params: Unpack[GrailedSearchDefaultParams]) -> GrailedSearchResponse: ...
    @overload
    async def seller(self, **params: Unpack[GrailedSellerStreamParams]) -> BinaryIO: ...
    @overload
    async def seller(self, **params: Unpack[GrailedSellerTextResponseParams]) -> str: ...
    @overload
    async def seller(self, **params: Unpack[GrailedSellerDefaultParams]) -> GrailedSellerResponse: ...
    @overload
    async def seller_reviews(self, **params: Unpack[GrailedSellerReviewsStreamParams]) -> BinaryIO: ...
    @overload
    async def seller_reviews(self, **params: Unpack[GrailedSellerReviewsTextResponseParams]) -> str: ...
    @overload
    async def seller_reviews(self, **params: Unpack[GrailedSellerReviewsDefaultParams]) -> GrailedSellerReviewsResponse: ...
    @overload
    async def similar_listings(self, **params: Unpack[GrailedSimilarListingsStreamParams]) -> BinaryIO: ...
    @overload
    async def similar_listings(self, **params: Unpack[GrailedSimilarListingsTextResponseParams]) -> str: ...
    @overload
    async def similar_listings(self, **params: Unpack[GrailedSimilarListingsDefaultParams]) -> GrailedSimilarListingsResponse: ...
    @overload
    async def sold_listings(self, **params: Unpack[GrailedSoldListingsStreamParams]) -> BinaryIO: ...
    @overload
    async def sold_listings(self, **params: Unpack[GrailedSoldListingsTextResponseParams]) -> str: ...
    @overload
    async def sold_listings(self, **params: Unpack[GrailedSoldListingsDefaultParams]) -> GrailedSoldListingsResponse: ...
    @overload
    async def suggest(self, **params: Unpack[GrailedSuggestStreamParams]) -> BinaryIO: ...
    @overload
    async def suggest(self, **params: Unpack[GrailedSuggestTextResponseParams]) -> str: ...
    @overload
    async def suggest(self, **params: Unpack[GrailedSuggestDefaultParams]) -> GrailedSuggestResponse: ...

GrailedCategoriesDefaultParams = TypedDict('GrailedCategoriesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

GrailedCategoriesTextResponseParams = TypedDict('GrailedCategoriesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

GrailedCategoriesStreamParams = TypedDict('GrailedCategoriesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

GrailedCollectionDefaultParams = TypedDict('GrailedCollectionDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[int],
}, total=False)

GrailedCollectionTextResponseParams = TypedDict('GrailedCollectionTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[int],
}, total=False)

GrailedCollectionStreamParams = TypedDict('GrailedCollectionStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[int],
}, total=False)

GrailedCollectionsDefaultParams = TypedDict('GrailedCollectionsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

GrailedCollectionsTextResponseParams = TypedDict('GrailedCollectionsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

GrailedCollectionsStreamParams = TypedDict('GrailedCollectionsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

GrailedDesignersDefaultParams = TypedDict('GrailedDesignersDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'q': NotRequired[str],
    'page': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

GrailedDesignersTextResponseParams = TypedDict('GrailedDesignersTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'q': NotRequired[str],
    'page': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

GrailedDesignersStreamParams = TypedDict('GrailedDesignersStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'q': NotRequired[str],
    'page': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

GrailedListingDefaultParams = TypedDict('GrailedListingDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[int],
}, total=False)

GrailedListingTextResponseParams = TypedDict('GrailedListingTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[int],
}, total=False)

GrailedListingStreamParams = TypedDict('GrailedListingStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[int],
}, total=False)

GrailedSearchDefaultParams = TypedDict('GrailedSearchDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'q': NotRequired[str],
    'designer': NotRequired[str],
    'department': NotRequired[Literal['menswear', 'womenswear']],
    'category': NotRequired[str],
    'size': NotRequired[str],
    'color': NotRequired[str],
    'condition': NotRequired[Literal['is_new', 'is_gently_used', 'is_used', 'is_worn', 'is_not_specified']],
    'min_price': NotRequired[float],
    'max_price': NotRequired[float],
    'sort': NotRequired[Literal['heat', 'heat_recency', 'followers', 'newest', 'price_asc', 'price_desc', 'recently_updated', 'quality']],
    'page': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

GrailedSearchTextResponseParams = TypedDict('GrailedSearchTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'q': NotRequired[str],
    'designer': NotRequired[str],
    'department': NotRequired[Literal['menswear', 'womenswear']],
    'category': NotRequired[str],
    'size': NotRequired[str],
    'color': NotRequired[str],
    'condition': NotRequired[Literal['is_new', 'is_gently_used', 'is_used', 'is_worn', 'is_not_specified']],
    'min_price': NotRequired[float],
    'max_price': NotRequired[float],
    'sort': NotRequired[Literal['heat', 'heat_recency', 'followers', 'newest', 'price_asc', 'price_desc', 'recently_updated', 'quality']],
    'page': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

GrailedSearchStreamParams = TypedDict('GrailedSearchStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'q': NotRequired[str],
    'designer': NotRequired[str],
    'department': NotRequired[Literal['menswear', 'womenswear']],
    'category': NotRequired[str],
    'size': NotRequired[str],
    'color': NotRequired[str],
    'condition': NotRequired[Literal['is_new', 'is_gently_used', 'is_used', 'is_worn', 'is_not_specified']],
    'min_price': NotRequired[float],
    'max_price': NotRequired[float],
    'sort': NotRequired[Literal['heat', 'heat_recency', 'followers', 'newest', 'price_asc', 'price_desc', 'recently_updated', 'quality']],
    'page': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

GrailedSellerDefaultParams = TypedDict('GrailedSellerDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'username': Required[str],
    'page': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

GrailedSellerTextResponseParams = TypedDict('GrailedSellerTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'username': Required[str],
    'page': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

GrailedSellerStreamParams = TypedDict('GrailedSellerStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'username': Required[str],
    'page': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

GrailedSellerReviewsDefaultParams = TypedDict('GrailedSellerReviewsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'username': Required[str],
    'page': NotRequired[int],
}, total=False)

GrailedSellerReviewsTextResponseParams = TypedDict('GrailedSellerReviewsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'username': Required[str],
    'page': NotRequired[int],
}, total=False)

GrailedSellerReviewsStreamParams = TypedDict('GrailedSellerReviewsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'username': Required[str],
    'page': NotRequired[int],
}, total=False)

GrailedSimilarListingsDefaultParams = TypedDict('GrailedSimilarListingsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[int],
    'limit': NotRequired[int],
}, total=False)

GrailedSimilarListingsTextResponseParams = TypedDict('GrailedSimilarListingsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[int],
    'limit': NotRequired[int],
}, total=False)

GrailedSimilarListingsStreamParams = TypedDict('GrailedSimilarListingsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[int],
    'limit': NotRequired[int],
}, total=False)

GrailedSoldListingsDefaultParams = TypedDict('GrailedSoldListingsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'q': NotRequired[str],
    'designer': NotRequired[str],
    'department': NotRequired[Literal['menswear', 'womenswear']],
    'category': NotRequired[str],
    'size': NotRequired[str],
    'color': NotRequired[str],
    'condition': NotRequired[Literal['is_new', 'is_gently_used', 'is_used', 'is_worn', 'is_not_specified']],
    'min_price': NotRequired[float],
    'max_price': NotRequired[float],
    'sort': NotRequired[Literal['recent', 'price_asc', 'price_desc']],
    'page': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

GrailedSoldListingsTextResponseParams = TypedDict('GrailedSoldListingsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'q': NotRequired[str],
    'designer': NotRequired[str],
    'department': NotRequired[Literal['menswear', 'womenswear']],
    'category': NotRequired[str],
    'size': NotRequired[str],
    'color': NotRequired[str],
    'condition': NotRequired[Literal['is_new', 'is_gently_used', 'is_used', 'is_worn', 'is_not_specified']],
    'min_price': NotRequired[float],
    'max_price': NotRequired[float],
    'sort': NotRequired[Literal['recent', 'price_asc', 'price_desc']],
    'page': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

GrailedSoldListingsStreamParams = TypedDict('GrailedSoldListingsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'q': NotRequired[str],
    'designer': NotRequired[str],
    'department': NotRequired[Literal['menswear', 'womenswear']],
    'category': NotRequired[str],
    'size': NotRequired[str],
    'color': NotRequired[str],
    'condition': NotRequired[Literal['is_new', 'is_gently_used', 'is_used', 'is_worn', 'is_not_specified']],
    'min_price': NotRequired[float],
    'max_price': NotRequired[float],
    'sort': NotRequired[Literal['recent', 'price_asc', 'price_desc']],
    'page': NotRequired[int],
    'limit': NotRequired[int],
}, total=False)

GrailedSuggestDefaultParams = TypedDict('GrailedSuggestDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'q': Required[str],
}, total=False)

GrailedSuggestTextResponseParams = TypedDict('GrailedSuggestTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'q': Required[str],
}, total=False)

GrailedSuggestStreamParams = TypedDict('GrailedSuggestStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'q': Required[str],
}, total=False)
