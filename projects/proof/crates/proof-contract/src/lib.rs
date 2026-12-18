//! Shared check interface and diagnostic types.

pub mod chart;
pub mod diagnostic;
pub mod outline;

use diagnostic::Diagnostic;
use std::path::Path;
pub trait Check: Send + Sync {
    fn name(&self) -> &'static str;
    fn check(&self, path: &Path, content: &str) -> Vec<Diagnostic>;
}
