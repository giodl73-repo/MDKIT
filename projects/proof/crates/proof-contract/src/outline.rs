//! Shared document outline records.

/// A heading in the same CommonMark event stream used for browser HTML.
#[derive(Debug, Clone, serde::Serialize, PartialEq, Eq)]
pub struct OutlineHeading {
    pub level: u8,
    pub line: usize,
    pub title: String,
    pub anchor: String,
}
