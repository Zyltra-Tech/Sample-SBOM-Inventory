//! xbom-sample-cli executable
use anyhow::Result;
use clap::Parser;
use xbom_sample_core::create_record;

#[derive(Parser, Debug)]
#[command(author, version, about = "XBOM Sample CLI")]
struct Args {
    #[arg(short, long)]
    title: String,
}

#[tokio::main]
async fn main() -> Result<()> {
    let args = Args::parse();
    let record = create_record(1, &args.title);
    println!("Created record: {:?}", record);
    Ok(())
}
