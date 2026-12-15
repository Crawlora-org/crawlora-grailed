import { groups } from "./operations.js";
import {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
} from "./client.js";

export class GrailedClient extends CrawloraClient {
  constructor(options = {}) {
    super({ ...options, userAgent: options.userAgent ?? "crawlora-grailed-js/0.1.0" });
    this["categories"] = (...args) => this.request("grailed-categories", ...args);
    this["collection"] = (...args) => this.request("grailed-collection", ...args);
    this["collections"] = (...args) => this.request("grailed-collections", ...args);
    this["designers"] = (...args) => this.request("grailed-designers", ...args);
    this["listing"] = (...args) => this.request("grailed-listing", ...args);
    this["search"] = (...args) => this.request("grailed-search", ...args);
    this["seller"] = (...args) => this.request("grailed-seller", ...args);
    this["sellerReviews"] = (...args) => this.request("grailed-seller-reviews", ...args);
    this["similarListings"] = (...args) => this.request("grailed-similar-listings", ...args);
    this["soldListings"] = (...args) => this.request("grailed-sold-listings", ...args);
    this["suggest"] = (...args) => this.request("grailed-suggest", ...args);
  }
}

export { GrailedClient as Client };
export {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
};
export { groups, operations, operationCount, OperationIds } from "./operations.js";
export const VERSION = "0.1.0";
export default GrailedClient;
