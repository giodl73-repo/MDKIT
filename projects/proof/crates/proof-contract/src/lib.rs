//! Shared check interface and diagnostic types.

pub mod diagnostic;

use diagnostic::Diagnostic;
use std::path::Path;
pub trait Check: Send + Sync {
    fn name(&self) -> &'static str;
    fn check(&self, path: &Path, content: &str) -> Vec<Diagnostic>;
}
