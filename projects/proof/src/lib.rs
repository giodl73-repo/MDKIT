#![allow(
    clippy::approx_constant,
    clippy::doc_lazy_continuation,
    clippy::empty_line_after_doc_comments,
    clippy::explicit_counter_loop,
    clippy::manual_strip,
    clippy::needless_range_loop,
    clippy::ptr_arg,
    clippy::redundant_closure,
    clippy::redundant_field_names,
    clippy::single_match,
    clippy::too_many_arguments,
    clippy::type_complexity,
    clippy::unnecessary_map_or,
    clippy::unnecessary_sort_by,
    clippy::unnecessary_to_owned
)]

pub mod portable;

#[cfg(feature = "native")]
pub mod ai;
#[cfg(feature = "native")]
pub mod artifact;
#[cfg(feature = "native")]
pub mod backfill;
#[cfg(feature = "native")]
pub mod cache;
#[cfg(feature = "native")]
pub mod chart;
#[cfg(feature = "native")]
pub mod checks;
#[cfg(feature = "native")]
pub mod compile;
#[cfg(feature = "native")]
pub(crate) mod compile_cache;
#[allow(dead_code)]
#[cfg(feature = "native")]
pub mod compile_chart;
#[cfg(feature = "native")]
pub(crate) mod compile_dashboard;
#[allow(dead_code)]
#[cfg(feature = "native")]
pub mod compile_directive;
#[cfg(feature = "native")]
pub(crate) mod compile_element;
#[cfg(feature = "native")]
pub(crate) mod compile_figure;
#[cfg(feature = "native")]
pub(crate) mod compile_format;
#[cfg(feature = "native")]
pub(crate) mod compile_math;
#[cfg(feature = "native")]
pub(crate) mod compile_mdcrop;
#[cfg(feature = "native")]
pub(crate) mod compile_output;
#[allow(dead_code)]
#[cfg(feature = "native")]
pub mod compile_prose;
#[cfg(feature = "native")]
pub(crate) mod compile_region;
#[cfg(feature = "native")]
pub(crate) mod compile_slides;
#[allow(dead_code)]
#[cfg(feature = "native")]
pub mod compile_source;
#[cfg(feature = "native")]
pub(crate) mod compile_symbol;
#[allow(dead_code)]
#[cfg(feature = "native")]
pub mod compile_toc;
#[allow(dead_code)]
#[cfg(feature = "native")]
pub mod compile_tree;
#[cfg(feature = "native")]
pub mod compile_types;
#[cfg(feature = "native")]
pub(crate) mod compile_validation;
#[cfg(feature = "native")]
pub mod config;
#[cfg(feature = "native")]
pub mod dashboard;
#[cfg(feature = "native")]
pub mod davinci;
#[cfg(feature = "native")]
pub mod depends;
#[cfg(feature = "native")]
pub mod diagnostic;
#[cfg(feature = "native")]
pub mod diagnostic_registry;
#[cfg(feature = "native")]
pub mod draft;
#[cfg(feature = "native")]
pub mod element;
#[cfg(feature = "native")]
pub mod figure;
#[cfg(feature = "native")]
pub mod fix;
#[cfg(feature = "native")]
pub mod frontmatter;
#[cfg(feature = "native")]
pub mod layout;
#[cfg(feature = "native")]
pub mod lint;
#[cfg(feature = "native")]
pub mod math;
#[cfg(feature = "native")]
pub mod mdcrop_side_info;
#[cfg(feature = "native")]
mod mdport_output;
#[cfg(feature = "native")]
pub mod publication;
#[cfg(feature = "native")]
pub mod publish;
#[cfg(feature = "native")]
pub mod runner;
#[cfg(feature = "native")]
pub mod slide;
#[cfg(feature = "native")]
pub mod spec_gen;
#[cfg(feature = "native")]
pub mod symbol;
#[cfg(feature = "native")]
pub mod tree;
#[cfg(feature = "native")]
pub mod unused;

#[cfg(feature = "native")]
pub use config::ProofConfig;
#[cfg(feature = "native")]
pub use diagnostic::{Diagnostic, RichContext, Severity};
#[cfg(feature = "native")]
pub use diagnostic_registry::{lookup as lookup_diagnostic_code, DiagnosticCode, DIAGNOSTIC_CODES};
#[cfg(feature = "native")]
pub use fix::{Confidence, Edit, Fix, FixOptions, FixPlan, FixResult};
#[cfg(feature = "native")]
pub use lint::lint_paths;
#[cfg(feature = "native")]
pub use runner::{RunSummary, Runner};
