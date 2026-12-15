<?php

declare(strict_types=1);

namespace Crawlora\Grailed;

class CrawloraException extends \RuntimeException
{
    public function __construct(string $message, public readonly ?int $status = null, public readonly ?string $operationId = null, public readonly ?string $responseBody = null, ?\Throwable $previous = null)
    {
        parent::__construct($message, 0, $previous);
    }
}

class ClientException extends CrawloraException {}
class ServerException extends CrawloraException {}
class NetworkException extends CrawloraException {}

final class Client
{
    private static array $operations;
    private bool $closed = false;
    private string $apiKey;
    private string $baseUrl;
    private float $timeout;
    private ?\Closure $transport;

    public const PLATFORM = 'grailed';
    public const VERSION = '0.1.0';
    public const OPERATION_COUNT = 11;
    public const OPERATION_IDS = ["grailed-categories", "grailed-collection", "grailed-collections", "grailed-designers", "grailed-listing", "grailed-search", "grailed-seller", "grailed-seller-reviews", "grailed-similar-listings", "grailed-sold-listings", "grailed-suggest"];

    public function __construct(?string $apiKey = null, string $baseUrl = 'https://api.crawlora.net/api/v1', float $timeout = 30.0, ?callable $transport = null)
    {
        $this->apiKey = $apiKey ?? (getenv('CRAWLORA_API_KEY') ?: '');
        $this->baseUrl = rtrim($baseUrl, '/');
        $this->timeout = $timeout;
        $this->transport = $transport === null ? null : \Closure::fromCallable($transport);
        self::$operations ??= json_decode(<<<'JSON'
{"grailed-categories": {"bodyParam": null, "bodyRequired": false, "id": "grailed-categories", "method": "GET", "params": [], "path": "/grailed/categories", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "grailed-collection": {"bodyParam": null, "bodyRequired": false, "id": "grailed-collection", "method": "GET", "params": [{"description": "Collection id, from grailed-collections' own collections[].id field", "in": "query", "name": "id", "required": true, "type": "integer", "x-example": 20}], "path": "/grailed/collection", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "integer"}], "security": ["ApiKeyAuth"]}, "grailed-collections": {"bodyParam": null, "bodyRequired": false, "id": "grailed-collections", "method": "GET", "params": [], "path": "/grailed/collections", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "grailed-designers": {"bodyParam": null, "bodyRequired": false, "id": "grailed-designers", "method": "GET", "params": [{"description": "Free-text designer name filter", "in": "query", "name": "q", "type": "string", "x-example": "gucci"}, {"description": "One-based page number, defaults to 1", "in": "query", "name": "page", "type": "integer", "x-example": 1}, {"description": "Results per page, defaults to 24, maximum 100", "in": "query", "name": "limit", "type": "integer", "x-example": 24}], "path": "/grailed/designers", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "q", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "grailed-listing": {"bodyParam": null, "bodyRequired": false, "id": "grailed-listing", "method": "GET", "params": [{"description": "Listing id, from a search or sold-listings result's own listings[].id field", "in": "query", "name": "id", "required": true, "type": "integer", "x-example": 105379689}], "path": "/grailed/listing", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "integer"}], "security": ["ApiKeyAuth"]}, "grailed-search": {"bodyParam": null, "bodyRequired": false, "id": "grailed-search", "method": "GET", "params": [{"description": "Free-text search query", "in": "query", "name": "q", "type": "string", "x-example": "gucci"}, {"description": "Designer/brand name filter, from grailed-designers' own designers[].name field", "in": "query", "name": "designer", "type": "string", "x-example": "Gucci"}, {"description": "Department filter", "enum": ["menswear", "womenswear"], "in": "query", "name": "department", "type": "string", "x-example": "menswear"}, {"description": "Category facet filter, from grailed-categories' own categories[].value field", "in": "query", "name": "category", "type": "string", "x-example": "tops"}, {"description": "Size facet filter, from grailed-categories' own sizes[].value field", "in": "query", "name": "size", "type": "string", "x-example": "m"}, {"description": "Color facet filter, from grailed-categories' own colors[].value field", "in": "query", "name": "color", "type": "string", "x-example": "black"}, {"description": "Condition filter", "enum": ["is_new", "is_gently_used", "is_used", "is_worn", "is_not_specified"], "in": "query", "name": "condition", "type": "string", "x-example": "is_gently_used"}, {"description": "Minimum price (inclusive), in USD", "in": "query", "name": "min_price", "type": "number", "x-example": 50}, {"description": "Maximum price (inclusive), in USD", "in": "query", "name": "max_price", "type": "number", "x-example": 500}, {"description": "Sort order, defaults to heat", "enum": ["heat", "heat_recency", "followers", "newest", "price_asc", "price_desc", "recently_updated", "quality"], "in": "query", "name": "sort", "type": "string", "x-example": "heat"}, {"description": "One-based page number, defaults to 1", "in": "query", "name": "page", "type": "integer", "x-example": 1}, {"description": "Results per page, defaults to 24, maximum 100", "in": "query", "name": "limit", "type": "integer", "x-example": 24}], "path": "/grailed/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "q", "type": "string"}, {"in": "query", "name": "designer", "type": "string"}, {"enum": ["menswear", "womenswear"], "in": "query", "name": "department", "type": "string"}, {"in": "query", "name": "category", "type": "string"}, {"in": "query", "name": "size", "type": "string"}, {"in": "query", "name": "color", "type": "string"}, {"enum": ["is_new", "is_gently_used", "is_used", "is_worn", "is_not_specified"], "in": "query", "name": "condition", "type": "string"}, {"in": "query", "name": "min_price", "type": "number"}, {"in": "query", "name": "max_price", "type": "number"}, {"enum": ["heat", "heat_recency", "followers", "newest", "price_asc", "price_desc", "recently_updated", "quality"], "in": "query", "name": "sort", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "grailed-seller": {"bodyParam": null, "bodyRequired": false, "id": "grailed-seller", "method": "GET", "params": [{"description": "Grailed username", "in": "query", "name": "username", "required": true, "type": "string", "x-example": "woodlandstepps"}, {"description": "One-based page number for the seller's listings, defaults to 1", "in": "query", "name": "page", "type": "integer", "x-example": 1}, {"description": "Listings per page, defaults to 24, maximum 100", "in": "query", "name": "limit", "type": "integer", "x-example": 24}], "path": "/grailed/seller", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "username", "required": true, "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "grailed-seller-reviews": {"bodyParam": null, "bodyRequired": false, "id": "grailed-seller-reviews", "method": "GET", "params": [{"description": "Grailed username", "in": "query", "name": "username", "required": true, "type": "string", "x-example": "woodlandstepps"}, {"description": "One-based page number, defaults to 1", "in": "query", "name": "page", "type": "integer", "x-example": 1}], "path": "/grailed/seller-reviews", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "username", "required": true, "type": "string"}, {"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "grailed-similar-listings": {"bodyParam": null, "bodyRequired": false, "id": "grailed-similar-listings", "method": "GET", "params": [{"description": "Listing id to find similar listings for", "in": "query", "name": "id", "required": true, "type": "integer", "x-example": 105379689}, {"description": "Results to return, defaults to 30, maximum 99", "in": "query", "name": "limit", "type": "integer", "x-example": 30}], "path": "/grailed/similar-listings", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "integer"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "grailed-sold-listings": {"bodyParam": null, "bodyRequired": false, "id": "grailed-sold-listings", "method": "GET", "params": [{"description": "Free-text search query", "in": "query", "name": "q", "type": "string", "x-example": "gucci"}, {"description": "Designer/brand name filter, from grailed-designers' own designers[].name field", "in": "query", "name": "designer", "type": "string", "x-example": "Gucci"}, {"description": "Department filter", "enum": ["menswear", "womenswear"], "in": "query", "name": "department", "type": "string", "x-example": "menswear"}, {"description": "Category facet filter, from grailed-categories' own categories[].value field", "in": "query", "name": "category", "type": "string", "x-example": "footwear"}, {"description": "Size facet filter, from grailed-categories' own sizes[].value field", "in": "query", "name": "size", "type": "string", "x-example": "9"}, {"description": "Color facet filter, from grailed-categories' own colors[].value field", "in": "query", "name": "color", "type": "string", "x-example": "white"}, {"description": "Condition filter", "enum": ["is_new", "is_gently_used", "is_used", "is_worn", "is_not_specified"], "in": "query", "name": "condition", "type": "string", "x-example": "is_used"}, {"description": "Minimum SOLD price (inclusive), in USD", "in": "query", "name": "min_price", "type": "number", "x-example": 100}, {"description": "Maximum SOLD price (inclusive), in USD", "in": "query", "name": "max_price", "type": "number", "x-example": 500}, {"description": "Sort order, defaults to recent", "enum": ["recent", "price_asc", "price_desc"], "in": "query", "name": "sort", "type": "string", "x-example": "recent"}, {"description": "One-based page number, defaults to 1", "in": "query", "name": "page", "type": "integer", "x-example": 1}, {"description": "Results per page, defaults to 24, maximum 100", "in": "query", "name": "limit", "type": "integer", "x-example": 24}], "path": "/grailed/sold-listings", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "q", "type": "string"}, {"in": "query", "name": "designer", "type": "string"}, {"enum": ["menswear", "womenswear"], "in": "query", "name": "department", "type": "string"}, {"in": "query", "name": "category", "type": "string"}, {"in": "query", "name": "size", "type": "string"}, {"in": "query", "name": "color", "type": "string"}, {"enum": ["is_new", "is_gently_used", "is_used", "is_worn", "is_not_specified"], "in": "query", "name": "condition", "type": "string"}, {"in": "query", "name": "min_price", "type": "number"}, {"in": "query", "name": "max_price", "type": "number"}, {"enum": ["recent", "price_asc", "price_desc"], "in": "query", "name": "sort", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "grailed-suggest": {"bodyParam": null, "bodyRequired": false, "id": "grailed-suggest", "method": "GET", "params": [{"description": "Partial search query", "in": "query", "name": "q", "required": true, "type": "string", "x-example": "guc"}], "path": "/grailed/suggest", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "q", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}}
JSON, true, 512, JSON_THROW_ON_ERROR);
    }

    public function request(string $operationId, array $params = [], string $responseType = 'auto'): mixed
    {
        if ($this->closed) {
            throw new ClientException('Client is closed', null, $operationId);
        }
        $operation = self::$operations[$operationId] ?? null;
        if ($operation === null) {
            throw new ClientException('Unknown operation: ' . $operationId, null, $operationId);
        }
        if ($this->apiKey === '') {
            throw new ClientException('Crawlora API key is required', null, $operationId);
        }
        $payload = $this->requestBody($operation, $params);
        $url = $this->buildUrl($operation, $params);
        $headers = [
            'x-api-key: ' . $this->apiKey,
            'User-Agent: crawlora-grailed-php/0.1.0',
            'Accept: ' . (in_array('text/plain', $operation['produces'], true) ? 'application/json, text/plain' : 'application/json'),
        ];
        if ($payload !== null) {
            $headers[] = 'Content-Type: application/json';
        }
        try {
            [$status, $contentType, $body] = $this->send($url, $headers, $operationId, $operation['method'], $payload);
        } catch (CrawloraException $exception) {
            throw $exception;
        } catch (\Throwable $exception) {
            throw new NetworkException('Crawlora request failed: ' . $exception->getMessage(), null, $operationId, null, $exception);
        }
        if ($status < 200 || $status >= 300) {
            $class = $status >= 500 ? ServerException::class : ClientException::class;
            throw new $class('Crawlora returned HTTP ' . $status, $status, $operationId, $body);
        }
        return $this->parseResponse($body, $contentType, $operation, $params, $responseType);
    }

    public function close(): void
    {
        $this->closed = true;
    }

    public function isClosed(): bool
    {
        return $this->closed;
    }

    public function operationCount(): int
    {
        return self::OPERATION_COUNT;
    }

    public function operationIds(): array
    {
        return self::OPERATION_IDS;
    }

    public function operations(): array
    {
        return self::$operations;
    }

    public function categories(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("grailed-categories", $params, $responseType);
    }
    public function collection(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("grailed-collection", $params, $responseType);
    }
    public function collections(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("grailed-collections", $params, $responseType);
    }
    public function designers(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("grailed-designers", $params, $responseType);
    }
    public function listing(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("grailed-listing", $params, $responseType);
    }
    public function search(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("grailed-search", $params, $responseType);
    }
    public function seller(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("grailed-seller", $params, $responseType);
    }
    public function seller_reviews(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("grailed-seller-reviews", $params, $responseType);
    }
    public function similar_listings(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("grailed-similar-listings", $params, $responseType);
    }
    public function sold_listings(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("grailed-sold-listings", $params, $responseType);
    }
    public function suggest(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("grailed-suggest", $params, $responseType);
    }

    /** POST operations take their JSON body under the body parameter name or "body". */
    private function requestBody(array $operation, array $params): ?string
    {
        $name = $operation['bodyParam'] ?? null;
        if ($name === null) {
            return null;
        }
        $value = $params[$name] ?? ($params['body'] ?? null);
        if ($value === null) {
            if ($operation['bodyRequired'] ?? false) {
                throw new ClientException('Missing request body: ' . $name, null, $operation['id']);
            }
            return null;
        }
        return is_string($value) ? $value : json_encode($value, JSON_THROW_ON_ERROR);
    }

    private function buildUrl(array $operation, array $params): string
    {
        $known = array_column($operation['params'], 'name');
        if (($operation['bodyParam'] ?? null) !== null) {
            $known[] = 'body';
        }
        $unknown = array_diff(array_keys($params), $known, ['response_type', '_response_type']);
        if ($unknown !== []) {
            throw new ClientException('Unknown parameters: ' . implode(', ', $unknown), null, $operation['id']);
        }
        $path = $operation['path'];
        foreach ($operation['params'] as $param) {
            if ($param['in'] !== 'path') {
                continue;
            }
            $name = $param['name'];
            if (!array_key_exists($name, $params) || $params[$name] === null) {
                throw new ClientException('Missing path parameter: ' . $name, null, $operation['id']);
            }
            $path = str_replace('{' . $name . '}', rawurlencode((string) $params[$name]), $path);
        }
        $pairs = [];
        foreach ($operation['queryParams'] as $param) {
            $name = $param['name'];
            $value = $params[$name] ?? ($param['default'] ?? null);
            if ($value === null) {
                if ($param['required'] ?? false) {
                    throw new ClientException('Missing query parameter: ' . $name, null, $operation['id']);
                }
                continue;
            }
            $enumValues = $param['enum'] ?? ($param['items']['enum'] ?? null);
            $values = is_array($value) ? $value : [$value];
            $invalidEnum = false;
            foreach ($values as $item) {
                if ($enumValues !== null && !in_array((string) $item, array_map('strval', $enumValues), true)) {
                    $invalidEnum = true;
                    break;
                }
            }
            if ($invalidEnum) {
                throw new ClientException('Invalid value for ' . $name, null, $operation['id']);
            }
            if (is_array($value)) {
                $format = $param['collectionFormat'] ?? 'csv';
                if ($format === 'multi') {
                    foreach ($value as $item) {
                        $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($item))];
                    }
                } else {
                    $separator = ['csv' => ',', 'ssv' => ' ', 'tsv' => "\t", 'pipes' => '|'][$format] ?? ',';
                    $pairs[] = [rawurlencode($name), rawurlencode(implode($separator, array_map([$this, 'stringify'], $value)))];
                }
            } else {
                $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($value))];
            }
        }
        $query = implode('&', array_map(static fn(array $pair): string => $pair[0] . '=' . $pair[1], $pairs));
        return $this->baseUrl . $path . ($query === '' ? '' : '?' . $query);
    }

    private function stringify(mixed $value): string
    {
        if (is_bool($value)) {
            return $value ? 'true' : 'false';
        }
        if (is_array($value)) {
            return json_encode($value, JSON_THROW_ON_ERROR);
        }
        return (string) $value;
    }

    private function send(string $url, array $headers, string $operationId, string $method = 'GET', ?string $payload = null): array
    {
        if ($this->transport !== null) {
            $result = $method === 'POST'
                ? ($this->transport)($url, $headers, $this->timeout, $method, $payload)
                : ($this->transport)($url, $headers, $this->timeout);
            return [(int) $result['status'], (string) ($result['content_type'] ?? ''), (string) ($result['body'] ?? '')];
        }
        $handle = curl_init($url);
        if ($handle === false) {
            throw new NetworkException('Could not initialize cURL', null, $operationId);
        }
        curl_setopt_array($handle, $method === 'POST' ? [
            CURLOPT_POST => true,
            CURLOPT_POSTFIELDS => $payload ?? '',
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ] : [
            CURLOPT_HTTPGET => true,
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ]);
        $body = curl_exec($handle);
        if ($body === false) {
            $message = curl_error($handle);
            curl_close($handle);
            throw new NetworkException('Crawlora request failed: ' . $message, null, $operationId);
        }
        $status = (int) curl_getinfo($handle, CURLINFO_RESPONSE_CODE);
        $contentType = (string) curl_getinfo($handle, CURLINFO_CONTENT_TYPE);
        curl_close($handle);
        return [$status, $contentType, (string) $body];
    }

    private function parseResponse(string $body, string $contentType, array $operation, array $params, string $responseType): mixed
    {
        if (!in_array($responseType, ['auto', 'json', 'text'], true)) {
            throw new ClientException('responseType must be auto, json, or text', null, $operation['id']);
        }
        $format = null;
        foreach ($operation['params'] as $param) {
            if ($param['name'] === 'format') {
                $format = $param;
                break;
            }
        }
        $textFormats = array_values(array_filter($format['enum'] ?? [], static fn($value): bool => !in_array(strtolower((string) $value), ['json', 'application/json'], true)));
        $rawFormat = isset($params['format']) && in_array((string) $params['format'], array_map('strval', $textFormats), true);
        $jsonFormat = isset($params['format']) && in_array(strtolower((string) $params['format']), ['json', 'application/json'], true);
        $isJson = $jsonFormat || stripos($contentType, 'json') !== false || $operation['produces'] === ['application/json'];
        if ($responseType === 'text' || $rawFormat || ($responseType === 'auto' && !$isJson)) {
            return $body;
        }
        try {
            return json_decode($body, true, 512, JSON_THROW_ON_ERROR);
        } catch (\JsonException $exception) {
            throw new CrawloraException('Invalid JSON response from Crawlora: ' . $exception->getMessage(), null, $operation['id'], $body, $exception);
        }
    }
}
