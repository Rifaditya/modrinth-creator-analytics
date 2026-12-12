"""Headless test suite verifying app.py runs cleanly via Streamlit AppTest."""

from pathlib import Path
import pytest
from streamlit.testing.v1 import AppTest


@pytest.fixture
def app_path() -> str:
    """Return absolute path to app.py."""
    return str(Path(__file__).resolve().parent.parent / "app.py")


def test_app_runs_cleanly(app_path: str):
    """Verify app.py loads, renders all default widgets, and completes with 0 exceptions."""
    at = AppTest.from_file(app_path, default_timeout=30)
    at.run()

    assert not at.exception, f"AppTest encountered exceptions: {at.exception}"

    # Verify metric cards are present
    assert len(at.metric) >= 4, f"Expected at least 4 metrics, got {len(at.metric)}"

    # Verify slider exists
    assert len(at.slider) >= 1, "Milestone slider was not rendered"


def test_app_streamer_mode_toggle(app_path: str):
    """Verify toggling streamer mode masks revenue without causing runtime errors."""
    at = AppTest.from_file(app_path, default_timeout=30)
    at.run()

    # Find the streamer mode checkbox in sidebar
    checkboxes = [cb for cb in at.checkbox if "Streamer" in cb.label]
    assert len(checkboxes) == 1, "Streamer mode checkbox not found"

    # Toggle streamer mode on
    checkboxes[0].check().run()
    assert not at.exception, f"Exceptions after toggling streamer mode: {at.exception}"

    # Verify masked text appears in metric values
    metric_values = [m.value for m in at.metric]
    has_masked = any("••••" in str(v) for v in metric_values)
    assert has_masked, f"Expected masked values in metrics, got {metric_values}"


def test_app_tab2_and_tab3_metrics(app_path: str):
    """Verify Tab 2 (Launchers & Sources) and Tab 3 (Demographics) metrics render cleanly."""
    at = AppTest.from_file(app_path, default_timeout=30)
    at.run()

    assert not at.exception, f"AppTest encountered exceptions: {at.exception}"
    assert len(at.metric) >= 15, f"Expected at least 15 metrics across tabs, got {len(at.metric)}"

    metric_dict = {m.label: m.value for m in at.metric}

    # Tab 2 metrics verification
    assert "Primary Launcher" in metric_dict
    assert "44,055" in metric_dict["Primary Launcher"]

    assert "Web Direct" in metric_dict
    assert "17,845" in metric_dict["Web Direct"]

    assert "Community Launchers" in metric_dict
    assert "16,332" in metric_dict["Community Launchers"]

    assert "Ecosystem Distribution" in metric_dict
    assert "28,031" in metric_dict["Ecosystem Distribution"]

    # Tab 3 metrics verification (Enriched Engine default)
    assert "Sovereign Lead Anchor" in metric_dict
    assert "28,722 DLs" in metric_dict["Sovereign Lead Anchor"]

    assert "Modern Anchors (26.x)" in metric_dict
    assert "89,791 DLs" in metric_dict["Modern Anchors (26.x)"]

    assert "Legacy LTS Anchors" in metric_dict
    assert "4,414 DLs" in metric_dict["Legacy LTS Anchors"]

    assert "Primary Mod Loader" in metric_dict
    assert "Fabric Dominant" in metric_dict["Primary Mod Loader"]


def test_app_version_mode_toggle(app_path: str):
    """Verify switching between Enriched Engine and Raw Telemetry updates metrics dynamically."""
    at = AppTest.from_file(app_path, default_timeout=30)
    at.run()

    # Find the version source radio toggle
    radios = [r for r in at.radio if "Analytics Source" in r.label]
    assert len(radios) == 1, "Analytics Source radio toggle not found"
    radio = radios[0]

    raw_option = [opt for opt in radio.options if "Raw" in opt][0]
    enriched_option = [opt for opt in radio.options if "Enriched" in opt][0]

    # Switch to Raw Modrinth Telemetry
    radio.set_value(raw_option).run()
    assert not at.exception, f"Exceptions after switching to Raw mode: {at.exception}"

    raw_metrics = {m.label: m.value for m in at.metric}
    assert "33,832 DLs" in raw_metrics["Sovereign Lead Anchor"]
    assert "57,487 DLs" in raw_metrics["Modern Anchors (26.x)"]
    assert "3,956 DLs" in raw_metrics["Legacy LTS Anchors"]

    # Switch back to Enriched Engine
    radio.set_value(enriched_option).run()
    assert not at.exception, f"Exceptions after returning to Enriched mode: {at.exception}"

    enriched_metrics = {m.label: m.value for m in at.metric}
    assert "28,722 DLs" in enriched_metrics["Sovereign Lead Anchor"]
    assert "89,791 DLs" in enriched_metrics["Modern Anchors (26.x)"]
    assert "4,414 DLs" in enriched_metrics["Legacy LTS Anchors"]


def test_app_tab4_projects_matrix_and_deep_dive(app_path: str):
    """Verify Tab 4 matrix view, KPI metrics, and sub-view switching to single mod deep-dive."""
    at = AppTest.from_file(app_path, default_timeout=30)
    at.run()

    assert not at.exception, f"AppTest encountered exceptions: {at.exception}"

    metric_dict = {m.label: m.value for m in at.metric}

    # Tab 4 Full Catalog Matrix default metrics
    assert "Catalog Size" in metric_dict
    assert "21 Projects" in metric_dict["Catalog Size"]

    assert "Flagship Mod" in metric_dict
    assert "Dasik Library" in metric_dict["Flagship Mod"]

    assert "Top External Modpack" in metric_dict
    assert "Sensible MC" in metric_dict["Top External Modpack"]

    # Locate Catalog View Mode radio
    radios = [r for r in at.radio if "Catalog View Mode" in r.label]
    assert len(radios) == 1, "Catalog View Mode radio not found"
    view_radio = radios[0]

    deep_dive_opt = [opt for opt in view_radio.options if "Deep-Dive" in opt][0]
    matrix_opt = [opt for opt in view_radio.options if "Matrix" in opt][0]

    # Switch to Single Mod Deep-Dive
    view_radio.set_value(deep_dive_opt).run()
    assert not at.exception, f"Exceptions after switching to Deep-Dive: {at.exception}"

    # Verify selectbox is present
    selectboxes = [sb for sb in at.selectbox if "Select Project to Inspect" in sb.label]
    assert len(selectboxes) == 1, "Project inspect selectbox not found"
    sb = selectboxes[0]

    # Default selected project should be Dasik Library
    deep_metrics = {m.label: m.value for m in at.metric}
    assert any("Dasik Library Downloads" in k for k in deep_metrics)
    assert any("41,167 DLs" in str(v) for v in deep_metrics.values())

    # Switch selectbox to VO: Better Dogs
    if "VO: Better Dogs" in sb.options:
        sb.set_value("VO: Better Dogs").run()
        assert not at.exception, f"Exceptions after selecting VO: Better Dogs: {at.exception}"
        dog_metrics = {m.label: m.value for m in at.metric}
        assert any("VO: Better Dogs Downloads" in k for k in dog_metrics)
        assert any("31,034 DLs" in str(v) for v in dog_metrics.values())

    # Switch back to Matrix
    view_radio.set_value(matrix_opt).run()
    assert not at.exception, f"Exceptions after returning to Matrix view: {at.exception}"


def test_app_tab5_geography_controls(app_path: str):
    """Verify Tab 5 geography metrics, metric radio toggles, and logarithmic checkbox."""
    at = AppTest.from_file(app_path, default_timeout=30)
    at.run()

    assert not at.exception, f"AppTest encountered exceptions: {at.exception}"

    metric_dict = {m.label: m.value for m in at.metric}

    # Tab 5 KPI Cards
    assert "Top Country" in metric_dict
    assert "United States" in metric_dict["Top Country"]

    assert "Identified Nations" in metric_dict
    assert "Sovereign Nations" in metric_dict["Identified Nations"]
    assert "38+" not in metric_dict["Identified Nations"]
    assert "8 Sovereign Nations" in metric_dict["Identified Nations"]

    assert "Identified Traffic" in metric_dict
    assert "23,911 DLs" in metric_dict["Identified Traffic"]

    assert "Unresolved Telemetry" in metric_dict
    assert "76,315 DLs" in metric_dict["Unresolved Telemetry"]

    # Test Metric Toggle
    radios = [r for r in at.radio if "Display Metric" in r.label]
    assert len(radios) == 1, "Display Metric radio toggle not found"
    metric_radio = radios[0]

    # Switch to Playtime (Hours)
    metric_radio.set_value("Playtime (Hours)").run()
    assert not at.exception, f"Exceptions after switching to Playtime metric: {at.exception}"

    # Toggle Logarithmic Color Scale
    checkboxes = [cb for cb in at.checkbox if "Logarithmic" in cb.label]
    assert len(checkboxes) == 1, "Logarithmic scale checkbox not found"
    log_cb = checkboxes[0]

    log_cb.check().run()
    assert not at.exception, f"Exceptions after enabling log scale: {at.exception}"

    log_cb.uncheck().run()
    assert not at.exception, f"Exceptions after disabling log scale: {at.exception}"


def test_app_exclude_pretracking_toggle(app_path: str):
    """Verify toggling 'Exclude Pre-Tracking Baseline (Apr 16–30)' runs cleanly without exceptions."""
    at = AppTest.from_file(app_path, default_timeout=30)
    at.run()

    checkboxes = [cb for cb in at.checkbox if "Pre-Tracking" in cb.label]
    assert len(checkboxes) == 1, "Exclude Pre-Tracking checkbox not found in sidebar"

    # Check the box to exclude pre-tracking baseline (Apr 16–30)
    checkboxes[0].check().run()
    assert not at.exception, f"Exceptions after enabling exclude_pretracking: {at.exception}"

    # Verify metrics updated dynamically to post-May 1st range
    metric_dict = {m.label: m.value for m in at.metric}
    assert "Total Mod Downloads" in metric_dict
    assert "99,043" in metric_dict["Total Mod Downloads"]

    # Uncheck to restore full baseline
    checkboxes[0].uncheck().run()
    assert not at.exception, f"Exceptions after disabling exclude_pretracking: {at.exception}"
    restored_metrics = {m.label: m.value for m in at.metric}
    assert "100,226" in restored_metrics["Total Mod Downloads"]


def test_app_tab1_econometric_and_telemetry_expanders(app_path: str):
    """Verify Tab 1 renders forecaster scenario metrics and econometric/telemetry expanders without errors."""
    at = AppTest.from_file(app_path, default_timeout=30)
    at.run()

    assert not at.exception, f"AppTest encountered exceptions: {at.exception}"

    metric_dict = {m.label: m.value for m in at.metric}

    # Verify 3 scenario bounds metrics are rendered
    assert "Conservative Scenario" in metric_dict, "Conservative Scenario metric missing"
    assert "Baseline / Median" in metric_dict, "Baseline / Median metric missing"
    assert "Optimistic Scenario" in metric_dict, "Optimistic Scenario metric missing"

    # Verify expanders are present
    expander_labels = [exp.label for exp in at.expander]
    has_econometric = any("Econometric Revenue Drivers" in label for label in expander_labels)
    has_telemetry = any("Platform Telemetry Coverage" in label for label in expander_labels)

    assert has_econometric, f"Econometric expander not found in: {expander_labels}"
    assert has_telemetry, f"Telemetry expander not found in: {expander_labels}"


def test_app_b6_b7_visuals_render(app_path: str):
    """Verify Tab 3 engagement index and Tab 5 regional diagnostic render cleanly without errors."""
    at = AppTest.from_file(app_path, default_timeout=30)
    at.run()

    assert not at.exception, f"AppTest encountered exceptions: {at.exception}"

    # Verify Tab 3 engagement callout is present in markdown
    markdown_texts = [m.value for m in at.markdown]
    has_engagement_callout = any(
        "Empirical Justification for Multi-Era Anchor Parity Law" in text
        for text in markdown_texts
    )
    assert has_engagement_callout, "Tab 3 engagement callout not found in markdown elements"

    # Verify Tab 5 regional diagnostic callout is present in markdown
    has_diagnostic_callout = any(
        "Headless Server Distribution Anomaly" in text
        for text in markdown_texts
    )
    assert has_diagnostic_callout, "Tab 5 regional diagnostic callout not found in markdown elements"


def test_app_tab6_econometrics_render(app_path: str):
    """Verify Tab 6 (Advanced Econometrics & Deep Insights) renders cleanly with metrics and callouts."""
    at = AppTest.from_file(app_path, default_timeout=30)
    at.run()

    assert not at.exception, f"AppTest encountered exceptions: {at.exception}"

    metric_dict = {m.label: m.value for m in at.metric}

    # Verify Tab 6 metrics
    assert "Peak Seasonality Day" in metric_dict, "Peak Seasonality Day metric missing"
    assert "Sunday (+30.8%)" in metric_dict["Peak Seasonality Day"]

    assert "Max Single-Day Spike" in metric_dict, "Max Single-Day Spike metric missing"
    assert "1,987 DLs" in metric_dict["Max Single-Day Spike"]

    assert "Version Migration Lag" in metric_dict, "Version Migration Lag metric missing"
    assert "1d Lib vs 5d Content" in metric_dict["Version Migration Lag"]

    assert "Portfolio Concentration" in metric_dict, "Portfolio Concentration metric missing"
    assert "HHI 2,731" in metric_dict["Portfolio Concentration"]

    # Verify Tab 6 analytical callouts in markdown
    markdown_texts = [m.value for m in at.markdown]

    has_seasonality_callout = any(
        "Studio Constitution Friday 19:00 UTC Release Rule" in text
        for text in markdown_texts
    )
    assert has_seasonality_callout, "Seasonality callout not found in markdown"

    has_catalyst_callout = any(
        "Longitudinal Catalyst Attribution" in text
        for text in markdown_texts
    )
    assert has_catalyst_callout, "Catalyst attribution callout not found in markdown"

    has_uptake_callout = any(
        "Headless Automated Uptake vs Human Player Adoption Curves" in text
        for text in markdown_texts
    )
    assert has_uptake_callout, "Version uptake callout not found in markdown"

    has_pareto_callout = any(
        "Lorenz Distribution & Portfolio Diversification" in text
        for text in markdown_texts
    )
    assert has_pareto_callout, "Pareto concentration callout not found in markdown"

    has_waterfall_callout = any(
        "Cumulative Growth Decomposition" in text
        for text in markdown_texts
    )
    assert has_waterfall_callout, "Growth waterfall callout not found in markdown"


def test_app_staleness_warning_banner(app_path: str):
    """Verify sidebar displays >14d staleness warning for bundled historical CSV exports."""
    at = AppTest.from_file(app_path, default_timeout=30)
    at.run()
    assert not at.exception
    warnings = [str(w.value) for w in at.warning]
    assert any("days old" in w and "Manual Modrinth CSV exports" in w for w in warnings), (
        f"Expected >14d staleness warning in sidebar, got: {warnings}"
    )


def test_refresh_version_catalog_append_only_non_overwrite(tmp_path: Path):
    """Verify catalog refresher never overwrites existing keys and filters by --since."""
    import json
    from scripts.refresh_version_catalog import merge_versions_append_only, write_catalog_atomic

    sentinel = {
        "project_id": "orig_proj",
        "project_title": "Original Title",
        "project_slug": "orig-slug",
        "version_id": "existing1",
        "version_number": "1.0.0+1.21.1",
        "game_versions": ["1.21.1"],
        "primary_game_version": "1.21.1",
    }
    catalog = {"existing1": sentinel, "1.0.0+1.21.1": sentinel}
    project = {"id": "p1", "title": "New Mod", "slug": "new-mod"}
    versions = [
        {
            "id": "old_ver",
            "version_number": "0.9.0+1.21.1",
            "date_published": "2026-10-13T23:59:59Z",
            "game_versions": ["1.21.1"],
        },
        {
            "id": "existing1",
            "version_number": "1.0.0+1.21.1",
            "date_published": "2026-10-15T12:00:00Z",
            "game_versions": ["26.1"],
        },
        {
            "id": "new_ver",
            "version_number": "1.1.0+26.1",
            "date_published": "2026-10-14T00:00:00Z",
            "game_versions": ["26.1"],
        },
    ]

    updated, added = merge_versions_append_only(catalog, project, versions, since="2026-10-14")
    assert added == 2
    assert "old_ver" not in updated
    assert updated["existing1"] == sentinel
    assert updated["1.0.0+1.21.1"] == sentinel
    assert updated["new_ver"]["primary_game_version"] == "26.1"
    assert updated["1.1.0+26.1"]["version_id"] == "new_ver"

    out_path = tmp_path / "catalog.json"
    write_catalog_atomic(out_path, updated)
    loaded = json.loads(out_path.read_text(encoding="utf-8"))
    assert loaded == updated






