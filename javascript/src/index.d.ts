import type {
  CrawloraGeneratedGroups,
  OperationId,
  OperationParamsMap,
  OperationRequestArgs,
  OperationResponseMap
} from "./types.js";

export type CrawloraParams = Record<string, unknown>;
export type CrawloraLogEvent = { event: string; [key: string]: unknown };
export interface CrawloraRequestContext { operationId: string; method: string; url: string; headers: Record<string, string> }
export type CrawloraBeforeRequest = (ctx: CrawloraRequestContext) => void | Promise<void>;
export type CrawloraAfterResponse = (operationId: string, status: number, headers: Record<string, string>, body: unknown) => unknown;

export interface CrawloraClientOptions {
  apiKey?: string;
  jwtToken?: string;
  baseUrl?: string;
  timeout?: number;
  retries?: number;
  retryDelay?: number;
  maxRetryDelay?: number;
  retryStatuses?: Iterable<number>;
  isRetryable?: (status: number, error: CrawloraError) => boolean;
  onRetry?: (attempt: number, error: CrawloraError, delay: number) => void;
  requestId?: boolean;
  idempotencyKeys?: boolean;
  rateLimit?: number;
  maxConcurrency?: number;
  logger?: (event: CrawloraLogEvent) => void;
  beforeRequest?: CrawloraBeforeRequest | Iterable<CrawloraBeforeRequest>;
  afterResponse?: CrawloraAfterResponse | Iterable<CrawloraAfterResponse>;
  headers?: Record<string, string>;
  userAgent?: string | false;
  fetch?: typeof globalThis.fetch;
}

export interface CrawloraRequestOptions {
  headers?: Record<string, string>;
  responseType?: "auto" | "json" | "text" | "stream";
  timeout?: number;
  signal?: AbortSignal;
  retries?: number;
  isRetryable?: (status: number, error: CrawloraError) => boolean;
}

export interface OperationDefinition {
  id: string; method: string; path: string; pathParams: string[];
  queryParams: Array<{ name: string; in?: "query"; collectionFormat?: string; type?: string; required?: boolean; enum?: string[] }>;
  formParams: Array<{ name: string; in?: "formData"; type?: string; required?: boolean; enum?: string[] }>;
  bodyParam?: string; bodyRequired?: boolean; consumes: string[]; produces: string[]; security: string[];
  paginatable?: boolean; cursorParams?: string[];
}

export class CrawloraError extends Error {
  status: number; code?: number; body: unknown; headers: Record<string, string>;
  response?: Response; cause?: unknown; retryable?: boolean; requestId?: string;
}
export class CrawloraClientError extends CrawloraError {}
export class CrawloraServerError extends CrawloraError {}
export class CrawloraNetworkError extends CrawloraError {}

export interface CrawloraPaginateOptions extends CrawloraRequestOptions {
  pageParam?: string; cursorParam?: string; nextCursor?: (page: unknown) => unknown;
  start?: unknown; step?: number; maxPages?: number;
}
export interface CrawloraPaginateItemsOptions extends CrawloraPaginateOptions {
  items?: (page: unknown) => Iterable<unknown>;
}

export class CrawloraClient {
  constructor(options?: CrawloraClientOptions);
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  paginate<I extends OperationId>(operationId: I, params?: OperationParamsMap[I], options?: CrawloraPaginateOptions): AsyncGenerator<OperationResponseMap[I], void, unknown>;
  paginateItems<I extends OperationId>(operationId: I, params?: OperationParamsMap[I], options?: CrawloraPaginateItemsOptions): AsyncGenerator<unknown, void, unknown>;
  [group: string]: unknown;
}
export interface CrawloraClient extends CrawloraGeneratedGroups {}

export class GrailedClient extends CrawloraClient {
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  categories(params?: OperationParamsMap["grailed-categories"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  collection(params: OperationParamsMap["grailed-collection"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  collections(params?: OperationParamsMap["grailed-collections"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  designers(params?: OperationParamsMap["grailed-designers"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  listing(params: OperationParamsMap["grailed-listing"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  search(params?: OperationParamsMap["grailed-search"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  seller(params: OperationParamsMap["grailed-seller"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  sellerReviews(params: OperationParamsMap["grailed-seller-reviews"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  similarListings(params: OperationParamsMap["grailed-similar-listings"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  soldListings(params?: OperationParamsMap["grailed-sold-listings"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  suggest(params: OperationParamsMap["grailed-suggest"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  categories(params?: OperationParamsMap["grailed-categories"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  collection(params: OperationParamsMap["grailed-collection"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  collections(params?: OperationParamsMap["grailed-collections"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  designers(params?: OperationParamsMap["grailed-designers"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  listing(params: OperationParamsMap["grailed-listing"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  search(params?: OperationParamsMap["grailed-search"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  seller(params: OperationParamsMap["grailed-seller"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  sellerReviews(params: OperationParamsMap["grailed-seller-reviews"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  similarListings(params: OperationParamsMap["grailed-similar-listings"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  soldListings(params?: OperationParamsMap["grailed-sold-listings"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  suggest(params: OperationParamsMap["grailed-suggest"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;

  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  categories(...args: OperationRequestArgs<"grailed-categories">): Promise<OperationResponseMap["grailed-categories"]>;
  collection(...args: OperationRequestArgs<"grailed-collection">): Promise<OperationResponseMap["grailed-collection"]>;
  collections(...args: OperationRequestArgs<"grailed-collections">): Promise<OperationResponseMap["grailed-collections"]>;
  designers(...args: OperationRequestArgs<"grailed-designers">): Promise<OperationResponseMap["grailed-designers"]>;
  listing(...args: OperationRequestArgs<"grailed-listing">): Promise<OperationResponseMap["grailed-listing"]>;
  search(...args: OperationRequestArgs<"grailed-search">): Promise<OperationResponseMap["grailed-search"]>;
  seller(...args: OperationRequestArgs<"grailed-seller">): Promise<OperationResponseMap["grailed-seller"]>;
  sellerReviews(...args: OperationRequestArgs<"grailed-seller-reviews">): Promise<OperationResponseMap["grailed-seller-reviews"]>;
  similarListings(...args: OperationRequestArgs<"grailed-similar-listings">): Promise<OperationResponseMap["grailed-similar-listings"]>;
  soldListings(...args: OperationRequestArgs<"grailed-sold-listings">): Promise<OperationResponseMap["grailed-sold-listings"]>;
  suggest(...args: OperationRequestArgs<"grailed-suggest">): Promise<OperationResponseMap["grailed-suggest"]>;
}
export { GrailedClient as Client };
export const operations: Record<string, OperationDefinition>;
export const groups: Record<string, Record<string, string>>;
export const operationCount: number;
export const OperationIds: Readonly<Record<string, OperationId>>;
export const VERSION: string;
export * from "./types.js";
export default GrailedClient;
