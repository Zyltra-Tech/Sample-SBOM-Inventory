//! xbom-sample-core library
pub mod crypto;

use serde::{Deserialize, Serialize};
use thiserror::Error;

#[derive(Error, Debug)]
pub enum CoreError {
    #[error("Serialization failed")]
    SerializationError(#[from] serde_json::Error),
}

#[derive(Serialize, Deserialize, Debug, Clone)]
pub struct Record {
    pub id: u64,
    pub title: String,
}

pub fn create_record(id: u64, title: &str) -> Record {
    log::info!("Creating record {}", id);
    Record {
        id,
        title: title.to_string(),
    }
}
