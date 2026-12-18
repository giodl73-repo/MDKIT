#!/usr/bin/env bash
set -euo pipefail

root="$(git rev-parse --show-toplevel)"
name="$1"
case "$name" in
    proof) revision=add5351c0c03dcbf61d66602201ea3fd510cc13b ;;
    mdcrop) revision=5290ec4a915f9a459e999c6195ed083d016b2574 ;;
    mdpath) revision=354bd0be8acc4ad625a236101622f58dc7061c0e ;;
    mdport) revision=02cc7752eaf76d7cbfe7569a5421891a29fd8325 ;;
    slice) revision=e99a4a8afb12e207117493f76b4851a8be55728e ;;
    *) echo "Unknown MDKIT workbench: $name" >&2; exit 1 ;;
esac

source_dir="${RUNNER_TEMP:?}/mdview-$name-source"
tree="$(git rev-parse "HEAD:projects/$name")"
original_tree="$(git rev-parse "$revision^{tree}")"
if [[ "$tree" != "$original_tree" ]]; then
    case "$name" in
        proof) expected=$'.roles/backfill.md\n.roles/bench.md\n.roles/book.md\n.roles/cache.md\n.roles/compose.md\n.roles/office.md\n.roles/panel.md\n.roles/parse.md\n.roles/pixel.md\n.roles/press.md\n.roles/schema.md\n.roles/signal.md\n.roles/source.md\n.roles/stage.md\nCargo.lock\nCargo.toml\nREADME.md\ncrates/proof-canvas/Cargo.toml\ncrates/proof-contract/Cargo.toml\ncrates/proof-contract/src/chart.rs\ncrates/proof-contract/src/diagnostic.rs\ncrates/proof-contract/src/lib.rs\ncrates/proof-contract/src/outline.rs\ncrates/proof-core/Cargo.toml\ncrates/proof-core/src/lib.rs\ncrates/proof-math/Cargo.toml\ncrates/proof-web/Cargo.toml\ncrates/proof-web/src/data_chart.rs\ncrates/proof-web/src/lib.rs\nsrc/chart.rs\nsrc/checks/ascii_box.rs\nsrc/checks/ascii_char.rs\nsrc/checks/markdown.rs\nsrc/checks/markdown_table.rs\nsrc/checks/mod.rs\nsrc/cmd_compile.rs\nsrc/compile_chart.rs\nsrc/compile_directive.rs\nsrc/config.rs\nsrc/diagnostic.rs\nsrc/lib.rs\nsrc/portable/chart/area.rs\nsrc/portable/chart/bar.rs\nsrc/portable/chart/candlestick.rs\nsrc/portable/chart/gantt.rs\nsrc/portable/chart/heatmap.rs\nsrc/portable/chart/line.rs\nsrc/portable/chart/mod.rs\nsrc/portable/chart/render.rs\nsrc/portable/chart/scatter.rs\nsrc/portable/chart/stacked_bar.rs\nsrc/portable/chart/timeline.rs\nsrc/portable/chart/waterfall.rs\nsrc/portable/checks/ascii_box.rs\nsrc/portable/checks/ascii_char.rs\nsrc/portable/checks/markdown.rs\nsrc/portable/checks/markdown_table.rs\nsrc/portable/checks/mod.rs\nsrc/portable/config.rs\nsrc/portable/data.rs\nsrc/portable/diagnostic.rs\nsrc/portable/html.rs\nsrc/portable/mod.rs\nsrc/publish.rs\nsrc/tree/schema.rs\ntests/browser/launcher-readiness.spec.js\ntests/integration_tests.rs\ntools/build-pages.py\nweb/app.js\nweb/index.html' ;;
        mdcrop) expected=$'.roles/stakeholders/future-agent.md\n.roles/stakeholders/proof-publisher.md\n.roles/stakeholders/rag-builder.md\n.roles/stakeholders/repo-maintainer.md\nCargo.lock\nCargo.toml\ncrates/mdcrop-cli/Cargo.toml\ncrates/mdcrop-core/Cargo.toml\ncrates/mdcrop-web/Cargo.toml\ntests/browser/launcher-readiness.spec.js\ntools/wasm-probe/Cargo.lock\ntools/wasm-probe/Cargo.toml\nweb/app.js' ;;
        slice) expected=$'.roles/stakeholders/crop-view-author.md\n.roles/stakeholders/fletch-manifest-user.md\n.roles/stakeholders/icelines-query-user.md\n.roles/stakeholders/mdport-pack-consumer.md\n.roles/stakeholders/proof-report-author.md\ncrates/slice-cli/Cargo.toml\ncrates/slice-core/Cargo.toml\ncrates/slice-mock-client/Cargo.toml\ncrates/slice-sqlite/Cargo.toml\ncrates/slice-web/Cargo.toml\ntests/browser/launcher-readiness.spec.js\nweb/app.js' ;;
        mdport) expected=$'Cargo.toml\ncrates/mdport-web/Cargo.toml\ntests/browser/launcher-readiness.spec.js\nweb/app.js' ;;
        mdpath) expected=$'Cargo.toml\ntests/browser/launcher-readiness.spec.js\nweb/adapter/Cargo.toml\nweb/app.js' ;;
        *) echo "Unexpected change to $name since import" >&2; exit 1 ;;
    esac
    test "$(git diff --name-only "$original_tree" "$tree")" = "$expected"
    owner_revision="$(git rev-parse HEAD)"
    date="$(git show -s --format=%cI "$owner_revision")"
    revision="$(printf '%s source from MDVIEW revision %s\n' "$name" "$owner_revision" |
        GIT_AUTHOR_NAME='MDVIEW Pages' GIT_COMMITTER_NAME='MDVIEW Pages' \
        GIT_AUTHOR_EMAIL='mdview-pages@example.invalid' GIT_COMMITTER_EMAIL='mdview-pages@example.invalid' \
        GIT_AUTHOR_DATE="$date" GIT_COMMITTER_DATE="$date" \
        git commit-tree "$tree" -p "$revision")"
fi
test "$(git rev-parse "$revision^{tree}")" = "$tree"
git worktree add --detach "$source_dir" "$revision"
cd "$source_dir"

install_bindings() {
    local directory="$RUNNER_TEMP/$name-bindgen"
    mkdir -p "$directory"
    curl --fail --location --retry 2 --max-time 60 https://github.com/wasm-bindgen/wasm-bindgen/releases/download/0.2.127/wasm-bindgen-0.2.127-x86_64-unknown-linux-musl.tar.gz -o "$directory/bindgen.tar.gz"
    echo "61d4a7dc85acfa0d2354ccc0b8361928c7e52a746d17f28ebaa795ed3dc1614a  $directory/bindgen.tar.gz" | sha256sum --check
    tar -xzf "$directory/bindgen.tar.gz" -C "$directory" --strip-components=1
    export PATH="$directory:$PATH"
}

if [[ "$name" != proof ]]; then
    export RUSTUP_TOOLCHAIN=1.95.0
    rustup toolchain install 1.95.0 --profile minimal --component rustfmt,clippy --target wasm32-unknown-unknown
fi
rustup show
install_bindings
npm ci --fetch-retries=1 --fetch-timeout=60000
npx playwright install --with-deps chromium

case "$name" in
    proof)
        cargo fmt --all --check
        cargo test --locked -p proof --no-default-features --lib
        cargo test --locked -p proof-web -p proof-math -p proof-canvas
        cargo clippy --locked -p proof --no-default-features --lib -- -D warnings
        cargo clippy --locked -p proof-web -p proof-math -p proof-canvas --all-targets -- -D warnings
        python tools/build-pages.py
        npm run test:pages
        ;;
    mdcrop)
        cargo fmt --all --check
        cargo test --locked --workspace --all-features
        cargo test --locked --manifest-path tools/wasm-probe/Cargo.toml
        cargo clippy --locked -p mdcrop-web --all-features --all-targets -- -D warnings
        cargo clippy --locked -p mdcrop-web --lib --features wasm --target wasm32-unknown-unknown -- -D warnings
        python -B tools/build-pages.py
        npm run test:pages
        ;;
    mdpath)
        cargo fmt --all --check
        cargo test --locked
        pwsh -NoProfile -File tests/check-numeric-uri-boundary.ps1
        cargo doc --locked --no-deps
        cargo package --locked
        cargo test --locked --manifest-path web/adapter/Cargo.toml --all-features
        cargo clippy --locked --all-targets -- -D warnings
        cargo fmt --manifest-path web/adapter/Cargo.toml --check
        cargo clippy --locked --manifest-path web/adapter/Cargo.toml --all-features --all-targets -- -D warnings
        cargo clippy --locked --manifest-path web/adapter/Cargo.toml --lib --features wasm --target wasm32-unknown-unknown -- -D warnings
        python -B tools/build-pages.py
        npm run test:pages
        ;;
    mdport)
        cargo fmt --all --check
        cargo test --locked --workspace --all-features
        cargo clippy --locked --workspace --all-features --all-targets -- -D warnings
        cargo clippy --locked -p mdport-web --lib --features wasm --target wasm32-unknown-unknown -- -D warnings
        python -B tools/build-pages.py
        npm run test:pages
        ;;
    slice)
        cargo fmt --all --check
        cargo test --locked --workspace --all-features
        cargo clippy --locked --workspace --all-features --all-targets -- -D warnings
        cargo clippy --locked -p slice-web --lib --features wasm --target wasm32-unknown-unknown -- -D warnings
        python -B tools/build-pages.py
        npm run test:pages
        ;;
esac

python "$root/tools/qualify-pages-receipt.py" "dist/${name^^}" "$name" "$tree" "$revision"
mkdir -p "$root/target/pages/$name"
cp -a "dist/${name^^}/." "$root/target/pages/$name/"
