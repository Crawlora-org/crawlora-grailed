require "json"
require "net/http"
require "uri"

module Crawlora
  module Grailed
    module Errors
      class Error < StandardError
        attr_reader :status, :operation_id, :body

        def initialize(message, status: nil, operation_id: nil, body: nil)
          super(message)
          @status, @operation_id, @body = status, operation_id, body
        end
      end
      class ClientError < Error; end
      class ServerError < Error; end
      class NetworkError < Error; end
    end

    OPERATIONS = JSON.parse(<<~'JSON').freeze
      {"grailed-categories": {"bodyParam": null, "bodyRequired": false, "id": "grailed-categories", "method": "GET", "params": [], "path": "/grailed/categories", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "grailed-collection": {"bodyParam": null, "bodyRequired": false, "id": "grailed-collection", "method": "GET", "params": [{"description": "Collection id, from grailed-collections' own collections[].id field", "in": "query", "name": "id", "required": true, "type": "integer", "x-example": 20}], "path": "/grailed/collection", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "integer"}], "security": ["ApiKeyAuth"]}, "grailed-collections": {"bodyParam": null, "bodyRequired": false, "id": "grailed-collections", "method": "GET", "params": [], "path": "/grailed/collections", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "grailed-designers": {"bodyParam": null, "bodyRequired": false, "id": "grailed-designers", "method": "GET", "params": [{"description": "Free-text designer name filter", "in": "query", "name": "q", "type": "string", "x-example": "gucci"}, {"description": "One-based page number, defaults to 1", "in": "query", "name": "page", "type": "integer", "x-example": 1}, {"description": "Results per page, defaults to 24, maximum 100", "in": "query", "name": "limit", "type": "integer", "x-example": 24}], "path": "/grailed/designers", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "q", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "grailed-listing": {"bodyParam": null, "bodyRequired": false, "id": "grailed-listing", "method": "GET", "params": [{"description": "Listing id, from a search or sold-listings result's own listings[].id field", "in": "query", "name": "id", "required": true, "type": "integer", "x-example": 105379689}], "path": "/grailed/listing", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "integer"}], "security": ["ApiKeyAuth"]}, "grailed-search": {"bodyParam": null, "bodyRequired": false, "id": "grailed-search", "method": "GET", "params": [{"description": "Free-text search query", "in": "query", "name": "q", "type": "string", "x-example": "gucci"}, {"description": "Designer/brand name filter, from grailed-designers' own designers[].name field", "in": "query", "name": "designer", "type": "string", "x-example": "Gucci"}, {"description": "Department filter", "enum": ["menswear", "womenswear"], "in": "query", "name": "department", "type": "string", "x-example": "menswear"}, {"description": "Category facet filter, from grailed-categories' own categories[].value field", "in": "query", "name": "category", "type": "string", "x-example": "tops"}, {"description": "Size facet filter, from grailed-categories' own sizes[].value field", "in": "query", "name": "size", "type": "string", "x-example": "m"}, {"description": "Color facet filter, from grailed-categories' own colors[].value field", "in": "query", "name": "color", "type": "string", "x-example": "black"}, {"description": "Condition filter", "enum": ["is_new", "is_gently_used", "is_used", "is_worn", "is_not_specified"], "in": "query", "name": "condition", "type": "string", "x-example": "is_gently_used"}, {"description": "Minimum price (inclusive), in USD", "in": "query", "name": "min_price", "type": "number", "x-example": 50}, {"description": "Maximum price (inclusive), in USD", "in": "query", "name": "max_price", "type": "number", "x-example": 500}, {"description": "Sort order, defaults to heat", "enum": ["heat", "heat_recency", "followers", "newest", "price_asc", "price_desc", "recently_updated", "quality"], "in": "query", "name": "sort", "type": "string", "x-example": "heat"}, {"description": "One-based page number, defaults to 1", "in": "query", "name": "page", "type": "integer", "x-example": 1}, {"description": "Results per page, defaults to 24, maximum 100", "in": "query", "name": "limit", "type": "integer", "x-example": 24}], "path": "/grailed/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "q", "type": "string"}, {"in": "query", "name": "designer", "type": "string"}, {"enum": ["menswear", "womenswear"], "in": "query", "name": "department", "type": "string"}, {"in": "query", "name": "category", "type": "string"}, {"in": "query", "name": "size", "type": "string"}, {"in": "query", "name": "color", "type": "string"}, {"enum": ["is_new", "is_gently_used", "is_used", "is_worn", "is_not_specified"], "in": "query", "name": "condition", "type": "string"}, {"in": "query", "name": "min_price", "type": "number"}, {"in": "query", "name": "max_price", "type": "number"}, {"enum": ["heat", "heat_recency", "followers", "newest", "price_asc", "price_desc", "recently_updated", "quality"], "in": "query", "name": "sort", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "grailed-seller": {"bodyParam": null, "bodyRequired": false, "id": "grailed-seller", "method": "GET", "params": [{"description": "Grailed username", "in": "query", "name": "username", "required": true, "type": "string", "x-example": "woodlandstepps"}, {"description": "One-based page number for the seller's listings, defaults to 1", "in": "query", "name": "page", "type": "integer", "x-example": 1}, {"description": "Listings per page, defaults to 24, maximum 100", "in": "query", "name": "limit", "type": "integer", "x-example": 24}], "path": "/grailed/seller", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "username", "required": true, "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "grailed-seller-reviews": {"bodyParam": null, "bodyRequired": false, "id": "grailed-seller-reviews", "method": "GET", "params": [{"description": "Grailed username", "in": "query", "name": "username", "required": true, "type": "string", "x-example": "woodlandstepps"}, {"description": "One-based page number, defaults to 1", "in": "query", "name": "page", "type": "integer", "x-example": 1}], "path": "/grailed/seller-reviews", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "username", "required": true, "type": "string"}, {"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "grailed-similar-listings": {"bodyParam": null, "bodyRequired": false, "id": "grailed-similar-listings", "method": "GET", "params": [{"description": "Listing id to find similar listings for", "in": "query", "name": "id", "required": true, "type": "integer", "x-example": 105379689}, {"description": "Results to return, defaults to 30, maximum 99", "in": "query", "name": "limit", "type": "integer", "x-example": 30}], "path": "/grailed/similar-listings", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "integer"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "grailed-sold-listings": {"bodyParam": null, "bodyRequired": false, "id": "grailed-sold-listings", "method": "GET", "params": [{"description": "Free-text search query", "in": "query", "name": "q", "type": "string", "x-example": "gucci"}, {"description": "Designer/brand name filter, from grailed-designers' own designers[].name field", "in": "query", "name": "designer", "type": "string", "x-example": "Gucci"}, {"description": "Department filter", "enum": ["menswear", "womenswear"], "in": "query", "name": "department", "type": "string", "x-example": "menswear"}, {"description": "Category facet filter, from grailed-categories' own categories[].value field", "in": "query", "name": "category", "type": "string", "x-example": "footwear"}, {"description": "Size facet filter, from grailed-categories' own sizes[].value field", "in": "query", "name": "size", "type": "string", "x-example": "9"}, {"description": "Color facet filter, from grailed-categories' own colors[].value field", "in": "query", "name": "color", "type": "string", "x-example": "white"}, {"description": "Condition filter", "enum": ["is_new", "is_gently_used", "is_used", "is_worn", "is_not_specified"], "in": "query", "name": "condition", "type": "string", "x-example": "is_used"}, {"description": "Minimum SOLD price (inclusive), in USD", "in": "query", "name": "min_price", "type": "number", "x-example": 100}, {"description": "Maximum SOLD price (inclusive), in USD", "in": "query", "name": "max_price", "type": "number", "x-example": 500}, {"description": "Sort order, defaults to recent", "enum": ["recent", "price_asc", "price_desc"], "in": "query", "name": "sort", "type": "string", "x-example": "recent"}, {"description": "One-based page number, defaults to 1", "in": "query", "name": "page", "type": "integer", "x-example": 1}, {"description": "Results per page, defaults to 24, maximum 100", "in": "query", "name": "limit", "type": "integer", "x-example": 24}], "path": "/grailed/sold-listings", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "q", "type": "string"}, {"in": "query", "name": "designer", "type": "string"}, {"enum": ["menswear", "womenswear"], "in": "query", "name": "department", "type": "string"}, {"in": "query", "name": "category", "type": "string"}, {"in": "query", "name": "size", "type": "string"}, {"in": "query", "name": "color", "type": "string"}, {"enum": ["is_new", "is_gently_used", "is_used", "is_worn", "is_not_specified"], "in": "query", "name": "condition", "type": "string"}, {"in": "query", "name": "min_price", "type": "number"}, {"in": "query", "name": "max_price", "type": "number"}, {"enum": ["recent", "price_asc", "price_desc"], "in": "query", "name": "sort", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "grailed-suggest": {"bodyParam": null, "bodyRequired": false, "id": "grailed-suggest", "method": "GET", "params": [{"description": "Partial search query", "in": "query", "name": "q", "required": true, "type": "string", "x-example": "guc"}], "path": "/grailed/suggest", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "q", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}}
    JSON
    OPERATION_IDS = JSON.parse(<<~'JSON').freeze
      ["grailed-categories", "grailed-collection", "grailed-collections", "grailed-designers", "grailed-listing", "grailed-search", "grailed-seller", "grailed-seller-reviews", "grailed-similar-listings", "grailed-sold-listings", "grailed-suggest"]
    JSON
    OPERATION_COUNT = OPERATION_IDS.length

    class Client
      attr_reader :base_url

      def initialize(api_key: ENV["CRAWLORA_API_KEY"], base_url: "https://api.crawlora.net/api/v1", timeout: 30, user_agent: "crawlora-grailed-ruby/0.1.0", transport: nil)
        @api_key = api_key
        @base_url = base_url.to_s.sub(%r{/+$}, "")
        @timeout = Float(timeout)
        @user_agent = user_agent
        @transport = transport
        @closed = false
      end

      def request(operation_id, params = {}, response_type: :auto)
        raise Errors::ClientError, "client is closed" if @closed
        operation_id = operation_id.to_s
        operation = OPERATIONS[operation_id]
        raise Errors::ClientError.new("unknown operation: #{operation_id}", operation_id: operation_id) unless operation
        raise Errors::ClientError.new("Crawlora API key is required", operation_id: operation_id) if @api_key.nil? || @api_key.to_s.empty?
        normalized = params.each_with_object({}) { |(key, value), out| out[key.to_s] = value }
        payload = request_body(operation, normalized)
        url = build_url(operation, normalized)
        uri = URI.parse(url)
        request = operation["method"] == "POST" ? Net::HTTP::Post.new(uri) : Net::HTTP::Get.new(uri)
        unless payload.nil?
          request.body = payload
          request["Content-Type"] = "application/json"
        end
        request["x-api-key"] = @api_key
        request["User-Agent"] = @user_agent
        request["Accept"] = operation["produces"].include?("text/plain") ? "application/json, text/plain" : "application/json"
        begin
          if @transport
            response = if operation["method"] == "POST"
              @transport.call(url, request.to_hash, @timeout, "POST", payload)
            else
              @transport.call(url, request.to_hash, @timeout)
            end
            status = Integer(response.fetch(:status) { response.fetch("status") })
            body = response.fetch(:body) { response.fetch("body", "") }
            headers = response.fetch(:headers) { response.fetch("headers", {}) }
            content_type = headers["content-type"] || headers["Content-Type"]
          else
            http = Net::HTTP.new(uri.host, uri.port)
            http.use_ssl = uri.scheme == "https"
            http.open_timeout = @timeout
            http.read_timeout = @timeout
            response = http.start { |connection| connection.request(request) }
            status = response.code.to_i
            body = response.body
            content_type = response["content-type"]
          end
        rescue Timeout::Error, SocketError, SystemCallError, IOError, EOFError, Net::HTTPBadResponse, Net::ProtocolError, OpenSSL::SSL::SSLError => error
          raise Errors::NetworkError.new("Crawlora request failed: #{error.message}", operation_id: operation_id)
        end
        unless status >= 200 && status < 300
          klass = status >= 500 ? Errors::ServerError : Errors::ClientError
          raise klass.new("Crawlora returned HTTP #{status}", status: status, operation_id: operation_id, body: body)
        end
        parse_response(body, content_type, operation, normalized, response_type)
      end

      def close
        @closed = true
      end

      def closed?
        @closed
      end

      def with
        return self unless block_given?
        yield self
      ensure
        close if block_given?
      end

      def self.operation_count
        OPERATION_COUNT
      end

      def self.operation_ids
        OPERATION_IDS
      end

      def self.operations
        OPERATIONS
      end

            define_method('categories') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('grailed-categories', params, response_type: response_type)
      end
      define_method('collection') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('grailed-collection', params, response_type: response_type)
      end
      define_method('collections') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('grailed-collections', params, response_type: response_type)
      end
      define_method('designers') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('grailed-designers', params, response_type: response_type)
      end
      define_method('listing') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('grailed-listing', params, response_type: response_type)
      end
      define_method('search') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('grailed-search', params, response_type: response_type)
      end
      define_method('seller') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('grailed-seller', params, response_type: response_type)
      end
      define_method('seller_reviews') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('grailed-seller-reviews', params, response_type: response_type)
      end
      define_method('similar_listings') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('grailed-similar-listings', params, response_type: response_type)
      end
      define_method('sold_listings') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('grailed-sold-listings', params, response_type: response_type)
      end
      define_method('suggest') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('grailed-suggest', params, response_type: response_type)
      end

      private

      # POST operations take their JSON body under the body parameter name or "body".
      def request_body(operation, params)
        name = operation["bodyParam"]
        return nil if name.nil?
        value = params.key?(name) ? params[name] : params["body"]
        if value.nil?
          raise Errors::ClientError.new("missing request body: #{name}", operation_id: operation["id"]) if operation["bodyRequired"]
          return nil
        end
        value.is_a?(String) ? value : JSON.generate(value)
      end

      def build_url(operation, params)
        known = operation["params"].map { |param| param["name"] }
        known << "body" if operation["bodyParam"]
        unknown = params.keys - known
        raise Errors::ClientError.new("unknown parameters: #{unknown.join(', ')}", operation_id: operation["id"]) unless unknown.empty?
        path = operation["path"].dup
        operation["params"].select { |param| param["in"] == "path" }.each do |param|
          value = params[param["name"]]
          raise Errors::ClientError.new("missing path parameter: #{param['name']}", operation_id: operation["id"]) if value.nil?
          path.sub!("{" + param["name"] + "}", percent_encode(value.to_s))
        end
        pairs = []
        operation["queryParams"].each do |param|
          name = param["name"]
          value = params.key?(name) ? params[name] : param["default"]
          if value.nil?
            raise Errors::ClientError.new("missing query parameter: #{name}", operation_id: operation["id"]) if param["required"]
            next
          end
          enum_values = param["enum"] || (param["items"] && param["items"]["enum"])
          if enum_values && !(value.is_a?(Array) ? value : [value]).all? { |item| enum_values.map(&:to_s).include?(item.to_s) }
            raise Errors::ClientError.new("invalid value for #{name}", operation_id: operation["id"])
          end
          if value.is_a?(Array)
            format = param["collectionFormat"] || "csv"
            if format == "multi"
              value.each { |item| pairs << [name, scalar(item)] }
            else
              separator = {"csv" => ",", "ssv" => " ", "tsv" => "\t", "pipes" => "|"}[format] || ","
              pairs << [name, value.map { |item| scalar(item) }.join(separator)]
            end
          else
            pairs << [name, scalar(value)]
          end
        end
        query = pairs.map { |name, value| "#{percent_encode(name)}=#{percent_encode(value)}" }.join("&")
        @base_url + path + (query.empty? ? "" : "?" + query)
      end

      def scalar(value)
        value == true ? "true" : (value == false ? "false" : value.to_s)
      end

      def percent_encode(value)
        URI::DEFAULT_PARSER.escape(value.to_s, /[^A-Za-z0-9\-._~]/)
      end

      def parse_response(body, content_type, operation, params, response_type)
        type = response_type.to_s
        raise Errors::ClientError.new("response_type must be auto, json, or text", operation_id: operation["id"]) unless %w[auto json text].include?(type)
        format = operation["params"].find { |param| param["name"] == "format" }
        text_formats = format && format["enum"] ? format["enum"].reject { |value| %w[json application/json].include?(value.to_s.downcase) } : []
        raw_format = params["format"] && text_formats.include?(params["format"].to_s)
        json_format = format && format["enum"] && format["enum"].any? { |value| %w[json application/json].include?(value.to_s.downcase) } && %w[json application/json].include?(params["format"].to_s.downcase)
        is_json = json_format || content_type.to_s.downcase.include?("json") || operation["produces"] == ["application/json"]
        return body if type == "text" || raw_format || (type == "auto" && !is_json)
        JSON.parse(body)
      rescue JSON::ParserError => error
        raise Errors::Error.new("invalid JSON response from Crawlora: #{error.message}", operation_id: operation["id"], body: body)
      end

      public
    end
  end
end
