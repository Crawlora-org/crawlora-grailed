require_relative "lib/crawlora/grailed/version"

Gem::Specification.new do |spec|
  spec.name = "crawlora-grailed"
  spec.version = Crawlora::Grailed::VERSION
  spec.summary = "Grailed API client for Crawlora (11 endpoints)"
  spec.description = "Ruby client for Crawlora's hosted Grailed API. Access active and sold fashion listings, designers, seller details, and categories. Requires a Crawlora API key."
  spec.authors = ["Crawlora"]
  spec.license = "MIT"
  spec.required_ruby_version = ">= 2.6"
  spec.files = Dir["lib/**/*.rb", "README.md", "CHANGELOG.md", "LICENSE"]
  spec.require_paths = ["lib"]
  spec.homepage = "https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=grailed-ruby-homepage"
  spec.metadata = { "source_code_uri" => "https://github.com/Crawlora-org/crawlora-grailed", "documentation_uri" => "https://github.com/Crawlora-org/crawlora-grailed/blob/main/ruby/README.md", "rubygems_mfa_required" => "true" }

end
