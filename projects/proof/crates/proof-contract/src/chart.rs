//! Shared chart inputs and rendering errors.

#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub enum ChartKind {
    Bar,
    Line,
    Area,
    StackedBar,
    Waterfall,
    Scatter,
    Heatmap,
    Candlestick,
    Gantt,
    Timeline,
}

impl ChartKind {
    pub fn parse(s: &str) -> Option<Self> {
        match s {
            "bar" => Some(Self::Bar),
            "line" => Some(Self::Line),
            "area" => Some(Self::Area),
            "stacked-bar" => Some(Self::StackedBar),
            "waterfall" => Some(Self::Waterfall),
            "scatter" => Some(Self::Scatter),
            "heatmap" => Some(Self::Heatmap),
            "candlestick" => Some(Self::Candlestick),
            "gantt" => Some(Self::Gantt),
            "timeline" => Some(Self::Timeline),
            _ => None,
        }
    }
}

/// One labeled data point. `label` is the category (bar) or x-label (line).
/// Multi-value chart kinds (candlestick OHLC, gantt start/end, scatter x/y)
/// pack extras after the primary value: the value-side of `label: a, b, c, d`
/// stores `a` in `value` and `[b, c, d]` in `extras`.
#[derive(Debug, Clone)]
pub struct ChartPoint {
    pub label: String,
    pub value: f64,
    pub extras: Vec<f64>,
}

/// Parsed attributes for a proof:chart directive.
#[derive(Debug, Clone)]
pub struct ChartAttrs {
    pub kind: ChartKind,
    pub width: usize,
    pub height: usize,
    pub title: Option<String>,
    pub x_label: Option<String>,
    pub y_label: Option<String>,
    pub max: Option<f64>,
    pub no_chrome: bool,
}

impl Default for ChartAttrs {
    fn default() -> Self {
        ChartAttrs {
            kind: ChartKind::Bar,
            width: 60,
            height: 8,
            title: None,
            x_label: None,
            y_label: None,
            max: None,
            no_chrome: false,
        }
    }
}

/// Resolved chart data: a sequence of labeled points.
#[derive(Debug, Clone)]
pub struct ChartData(pub Vec<ChartPoint>);

#[derive(Debug)]
pub struct ChartError {
    pub code: &'static str,
    pub message: String,
}
