use crawlora_grailed::{Client, GrailedSearchParams, ModelGrailedSearchResponseDoc};

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let api_key = std::env::var("CRAWLORA_API_KEY")?;
    let client = Client::new(api_key)?;
    let response = client
        .grailed
        .search(GrailedSearchParams {
            q: Some("denim jacket".to_owned()),
            limit: Some(3),
            ..Default::default()
        })
        .await?;
    let data: ModelGrailedSearchResponseDoc = response.into_json()?;
    println!("{data:#?}");
    Ok(())
}
