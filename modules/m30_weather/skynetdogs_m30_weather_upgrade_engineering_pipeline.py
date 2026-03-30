<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>SkynetDogs Weather Upgrade Engineering Pipeline</title>
<style>
:root{--bg:#0f1117;--surface:#181b23;--surface2:#1e2230;--border:#2a2e3b;--text:#e0e4ee;--text-dim:#8891a5;--blue:#4a9eff;--cyan:#22d3ee;--green:#34d399;--amber:#fbbf24;--rose:#fb7185;--violet:#a78bfa;--orange:#fb923c;--lime:#a3e635;--pink:#f472b6;--teal:#2dd4bf;--sky:#38bdf8;}
*{margin:0;padding:0;box-sizing:border-box;}
body{background:var(--bg);color:var(--text);font-family:'Inter',-apple-system,system-ui,sans-serif;line-height:1.5;padding:32px;}
h1{font-size:26px;font-weight:700;margin-bottom:4px;}
.sub{color:var(--text-dim);font-size:13px;margin-bottom:28px;}
.tabs{display:flex;gap:4px;border-bottom:2px solid var(--border);margin-bottom:28px;flex-wrap:wrap;}
.tab{padding:9px 18px;font-size:12px;font-weight:600;cursor:pointer;border:1px solid transparent;border-bottom:none;border-radius:8px 8px 0 0;background:transparent;color:var(--text-dim);transition:all .15s;position:relative;bottom:-2px;}
.tab:hover{color:var(--text);background:var(--surface);}
.tab.active{color:var(--blue);background:var(--surface);border-color:var(--border);border-bottom:2px solid var(--surface);}
.panel{display:none;}.panel.active{display:block;}
/* Badges */
.b{display:inline-flex;align-items:center;font-size:9px;font-weight:800;text-transform:uppercase;letter-spacing:.8px;padding:2px 7px;border-radius:3px;margin-left:5px;}
.b-done{color:var(--green);background:rgba(52,211,153,.12);border:1px solid rgba(52,211,153,.3);}
.b-rebuild{color:var(--rose);background:rgba(251,113,133,.12);border:1px solid rgba(251,113,133,.3);}
.b-todo{color:var(--amber);background:rgba(251,191,36,.12);border:1px solid rgba(251,191,36,.3);}
.b-new{color:var(--green);background:rgba(52,211,153,.12);border:1px solid rgba(52,211,153,.3);}
.b-wadj{color:var(--pink);background:rgba(244,114,182,.12);border:1px solid rgba(244,114,182,.3);}
.b-p1{color:var(--blue);background:rgba(74,158,255,.1);border:1px solid rgba(74,158,255,.25);}
.b-p2{color:var(--green);background:rgba(52,211,153,.1);border:1px solid rgba(52,211,153,.25);}
/* Module cards */
.mc{background:var(--surface);border:1px solid var(--border);border-radius:10px;padding:20px 24px;margin-bottom:16px;}
.mc-hdr{display:flex;align-items:flex-start;justify-content:space-between;margin-bottom:14px;gap:12px;flex-wrap:wrap;}
.mc-title{font-size:15px;font-weight:700;display:flex;align-items:center;flex-wrap:wrap;gap:6px;}
.mc-meta{font-size:11px;color:var(--text-dim);text-align:right;}
/* Feature tables */
.ft{width:100%;border-collapse:collapse;font-size:11.5px;}
.ft th{text-align:left;padding:6px 10px;color:var(--text-dim);font-size:10px;text-transform:uppercase;letter-spacing:.5px;border-bottom:2px solid var(--border);background:var(--surface2);}
.ft td{padding:5px 10px;border-bottom:1px solid rgba(42,46,59,.5);vertical-align:top;}
.ft tr:hover td{background:rgba(74,158,255,.03);}
.fn{font-family:'JetBrains Mono','Fira Code',monospace;font-size:10.5px;color:var(--blue);}
.fn-w{font-family:'JetBrains Mono','Fira Code',monospace;font-size:10.5px;color:var(--pink);}
.fn-n{font-family:'JetBrains Mono','Fira Code',monospace;font-size:10.5px;color:var(--green);}
/* Code blocks */
.code{background:var(--surface2);border:1px solid var(--border);border-radius:6px;padding:14px 16px;font-family:'JetBrains Mono','Fira Code',monospace;font-size:11px;color:var(--text-dim);white-space:pre-wrap;margin:10px 0;overflow-x:auto;}
.code .kw{color:var(--violet);}
.code .fn2{color:var(--blue);}
.code .str{color:var(--green);}
.code .cm{color:#4a5568;}
/* Section */
.sec{margin-top:24px;background:var(--surface);border:1px solid var(--border);border-radius:10px;padding:20px 24px;}
.sec h2{font-size:14px;font-weight:700;margin-bottom:14px;}
/* Info banner */
.banner{border-radius:8px;padding:14px 18px;margin-bottom:20px;font-size:12px;line-height:1.7;}
.banner-pink{background:rgba(244,114,182,.06);border:1px solid rgba(244,114,182,.25);color:var(--text-dim);}
.banner-blue{background:rgba(74,158,255,.06);border:1px solid rgba(74,158,255,.25);color:var(--text-dim);}
.banner-amber{background:rgba(251,191,36,.06);border:1px solid rgba(251,191,36,.25);color:var(--text-dim);}
/* Grid */
.g2{display:grid;grid-template-columns:1fr 1fr;gap:12px;}
.g3{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;}
@media(max-width:800px){.g2,.g3{grid-template-columns:1fr;}}
.card{background:var(--surface2);border:1px solid var(--border);border-radius:8px;padding:14px;}
.card h4{font-size:12px;font-weight:700;margin-bottom:6px;}
.card p,.card li{font-size:11px;color:var(--text-dim);line-height:1.6;}
.card ul{list-style:none;padding:0;}
.card ul li::before{content:'▸ ';color:var(--blue);}
/* Pipeline flow */
.flow{display:flex;align-items:center;gap:8px;flex-wrap:wrap;margin:12px 0;}
.flow-step{background:var(--surface2);border:1px solid var(--border);border-radius:6px;padding:8px 14px;font-size:11px;font-weight:600;text-align:center;}
.flow-arr{color:var(--text-dim);font-size:16px;}
/* Stats */
.stats{display:flex;gap:10px;flex-wrap:wrap;margin-bottom:20px;}
.stat{background:var(--surface);border:1px solid var(--border);border-radius:8px;padding:10px 14px;}
.stat .v{font-size:22px;font-weight:700;font-variant-numeric:tabular-nums;}
.stat .l{font-size:10px;text-transform:uppercase;letter-spacing:.7px;color:var(--text-dim);margin-top:2px;}
/* Progress bar */
.pb-wrap{background:var(--surface2);border-radius:4px;height:6px;margin-top:4px;}
.pb{height:6px;border-radius:4px;}
</style>
</head>
<body>
<h1>M30 Weather Upgrade — Engineering Pipeline</h1>
<p class="sub">Complete module-by-module upgrade spec: every v1.4 feature upgraded to weather-adjusted equivalent &mdash; March 2026</p>

<div class="tabs">
  <div class="tab active" onclick="T('pipeline')">Pipeline Overview</div>
  <div class="tab" onclick="T('speed')">Speed Modules (M1–M3)</div>
  <div class="tab" onclick="T('behaviour')">Behaviour (M4–M5, M18, M20, M24, M27)</div>
  <div class="tab" onclick="T('context')">Context (M6–M9, M17, M21–M25)</div>
  <div class="tab" onclick="T('ability')">Ability (M10, M19)</div>
  <div class="tab" onclick="T('physics')">Physics (M13–M16)</div>
  <div class="tab" onclick="T('code')">Build Scripts</div>
</div>

<!-- ======================================================= PIPELINE OVERVIEW -->
<div id="pipeline" class="panel active">

<div class="stats">
  <div class="stat"><div class="v" style="color:var(--pink)">150</div><div class="l">Wadj Features Built</div></div>
  <div class="stat"><div class="v" style="color:var(--amber)">10</div><div class="l">Modules to Rebuild</div></div>
  <div class="stat"><div class="v" style="color:var(--green)">37</div><div class="l">Eng. Features Ready</div></div>
  <div class="stat"><div class="v" style="color:var(--blue)">3</div><div class="l">Production Parquets</div></div>
  <div class="stat"><div class="v" style="color:var(--violet)">6</div><div class="l">M30 Sub-modules</div></div>
</div>

<div class="banner banner-pink">
  <strong style="color:var(--pink)">Core Principle:</strong> Every feature that uses a raw split time, a speed rating, or a rolling form metric derived from race times must be rebuilt using <code>wadj_*</code> adjusted inputs from M30D. The three production parquets are the foundation — all downstream modules read from these rather than from the raw Topaz split columns.
</div>

<div class="flow">
  <div class="flow-step" style="border-color:rgba(244,114,182,.4);color:var(--pink)">Topaz Raw Splits<br><small>firstSplitTime, resultTime</small></div>
  <div class="flow-arr">→</div>
  <div class="flow-step" style="border-color:rgba(244,114,182,.4);color:var(--pink)">M30D Physics Engine<br><small>surface_moisture, wind, penalty_seconds</small></div>
  <div class="flow-arr">→</div>
  <div class="flow-step" style="border-color:rgba(244,114,182,.4);color:var(--pink)">wadj_* Split Outputs<br><small>679MB parquet, 89 features</small></div>
  <div class="flow-arr">→</div>
  <div class="flow-step" style="border-color:var(--blue);color:var(--blue)">37 Engineered Features<br><small>596MB parquet, rolling/traj/pace</small></div>
  <div class="flow-arr">→</div>
  <div class="flow-step" style="border-color:var(--blue);color:var(--blue)">ALL Module Upgrades<br><small>M1–M27 rebuilt on wadj</small></div>
  <div class="flow-arr">→</div>
  <div class="flow-step" style="border-color:var(--green);color:var(--green)">Heath v1.5 Integration<br><small>T1 Base + 3 Specialists + T3</small></div>
</div>

<div class="sec">
  <h2>Module Upgrade Status Summary</h2>
  <table class="ft">
    <thead><tr><th>Module</th><th>v1.4 Key Inputs</th><th>v1.5 Wadj Inputs</th><th>Source Parquet</th><th>Status</th></tr></thead>
    <tbody>
      <tr><td style="font-weight:600">M1 EarlySpeed</td><td class="fn">EarlySpeedLengths, EMA3/5, Mean10</td><td class="fn-w">wadj_early_speed_lengths, ema3/5, mean10</td><td style="font-size:10px;color:var(--text-dim)">m30_engineered_37</td><td><span class="b b-done">Ready</span></td></tr>
      <tr><td style="font-weight:600">M2 LateSpeed</td><td class="fn">LateSpeedLengths, EMA3/5</td><td class="fn-w">wadj_late_speed_lengths, ema3/5</td><td style="font-size:10px;color:var(--text-dim)">m30_engineered_37</td><td><span class="b b-todo">Check marker2</span></td></tr>
      <tr><td style="font-weight:600">M3 OverallSpeed</td><td class="fn">OverallSpeedLengths, EMA3/5, Mean10</td><td class="fn-w">wadj_overall_speed_lengths, ema3/5, mean10</td><td style="font-size:10px;color:var(--text-dim)">m30_engineered_37</td><td><span class="b b-done">Ready</span></td></tr>
      <tr><td style="font-weight:600">M4 BehaviourProfiles</td><td class="fn">WinConversionRate, RunnerUpIndex</td><td class="fn-w">wadj_win_rate_l10, wadj_place_rate_l10</td><td style="font-size:10px;color:var(--text-dim)">m30_engineered_37</td><td><span class="b b-done">Ready</span></td></tr>
      <tr><td style="font-weight:600">M5 ScaledSeverity</td><td class="fn">MeanSeverityLast10, TailRisk95</td><td class="fn-w">wadj_severity_consistency, wadj_bounce_risk</td><td style="font-size:10px;color:var(--text-dim)">m30_engineered_37</td><td><span class="b b-done">Ready</span></td></tr>
      <tr><td style="font-weight:600">M7 TrajectoryRegime</td><td class="fn">ImprovementSlopeLast10, ChangePointFlag</td><td class="fn-w">wadj_improvement_slope; ChangePointFlag via CUSUM</td><td style="font-size:10px;color:var(--text-dim)">m30_engineered_37 + rebuild CP</td><td><span class="b b-rebuild">Rebuild CP flag</span></td></tr>
      <tr><td style="font-weight:600">M9 Overvaluation</td><td class="fn">SpeedSeverityTension, RaceOvervaluationIndex</td><td class="fn-w">wadj composites</td><td style="font-size:10px;color:var(--text-dim)">Build from m30</td><td><span class="b b-rebuild">Rebuild composites</span></td></tr>
      <tr><td style="font-weight:600">M10 TrueSkill</td><td class="fn">ts_mu, ts_sigma, ts_mu_rank (AUC 0.6648)</td><td class="fn-w">ts_mu_wadj, ts_sigma_wadj, ts_mu_rank_wadj</td><td style="font-size:10px;color:var(--text-dim)">Full retrain required</td><td><span class="b b-rebuild">PRIORITY RETRAIN</span></td></tr>
      <tr><td style="font-weight:600">M25 CompositePace</td><td class="fn">SectionalSignatureCluster</td><td class="fn-w">k-means on wadj splits</td><td style="font-size:10px;color:var(--text-dim)">Build from m30_wadj</td><td><span class="b b-rebuild">Reclassify</span></td></tr>
      <tr><td style="font-weight:600">M26 BoxPriors</td><td class="fn">TrackBoxPrior, BoxHeatIndex</td><td class="fn-w">BoxPrior on wadj_early splits per box×track</td><td style="font-size:10px;color:var(--text-dim)">Build from m30</td><td><span class="b b-rebuild">Rebuild</span></td></tr>
      <tr><td style="font-weight:600">M27 StructuralState</td><td class="fn">ImprovingState, BounceRisk</td><td class="fn-w">Rebuild on wadj series, validated thresholds</td><td style="font-size:10px;color:var(--text-dim)">Build from m30</td><td><span class="b b-rebuild">Validate thresholds</span></td></tr>
    </tbody>
  </table>
</div>
</div>

<!-- ======================================================= SPEED MODULES -->
<div id="speed" class="panel">

<div class="banner banner-pink">
  M1/M2/M3 are the <strong style="color:var(--pink)">most straightforward upgrades</strong>: every raw speed feature has a direct wadj equivalent already built in <code>m30_engineered_37_features.parquet</code>. This is a join operation, not a rebuild. The only question mark is M2 late speed — check marker2 backfill coverage first.
</div>

<div class="mc">
  <div class="mc-hdr">
    <div class="mc-title" style="color:var(--green)">M1 EarlySpeed — Full Wadj Upgrade <span class="b b-done">Ready</span></div>
    <div class="mc-meta">7 raw → 7 wadj + 2 new = 9 features total</div>
  </div>
  <table class="ft">
    <thead><tr><th>v1.4 Feature</th><th>v1.5 Wadj Replacement</th><th>Source Column</th><th>Notes</th></tr></thead>
    <tbody>
      <tr><td class="fn">EarlySpeedLengths</td><td class="fn-w">wadj_early_speed_lengths</td><td style="font-size:10px">m30_weather_adjusted_features</td><td style="font-size:10px;color:var(--text-dim)">Direct replacement. M30D core output.</td></tr>
      <tr><td class="fn">EarlySpeedEMA3</td><td class="fn-w">wadj_early_ema3</td><td style="font-size:10px">m30_engineered_37_features</td><td style="font-size:10px;color:var(--text-dim)">Built. Drop-in.</td></tr>
      <tr><td class="fn">EarlySpeedEMA5</td><td class="fn-w">wadj_early_ema5</td><td style="font-size:10px">m30_engineered_37_features</td><td style="font-size:10px;color:var(--text-dim)">Built. Drop-in.</td></tr>
      <tr><td class="fn">EarlySpeedMean10</td><td class="fn-w">wadj_early_mean10</td><td style="font-size:10px">m30_engineered_37_features</td><td style="font-size:10px;color:var(--text-dim)">Built. Drop-in.</td></tr>
      <tr><td class="fn">EarlySpeedBest10</td><td class="fn-w">wadj_early_best10</td><td style="font-size:10px">m30_engineered_37_features</td><td style="font-size:10px;color:var(--text-dim)">Built. Drop-in.</td></tr>
      <tr><td class="fn">EarlySpeedStd10</td><td class="fn-w">wadj_early_std10</td><td style="font-size:10px">m30_engineered_37_features</td><td style="font-size:10px;color:var(--text-dim)">Std dev on wadj early L10.</td></tr>
      <tr><td class="fn">EarlySpeedConsistency</td><td class="fn-w">wadj_consistency_early</td><td style="font-size:10px">m30_engineered_37_features</td><td style="font-size:10px;color:var(--text-dim)">CV-based on wadj series. Drop-in.</td></tr>
      <tr><td style="color:var(--green);font-size:10px">NEW</td><td class="fn-n">wadj_early_at_track_ema5</td><td style="font-size:10px">m30_engineered_37_features</td><td style="font-size:10px;color:var(--text-dim)">Track-specific wadj early EMA5. No raw equivalent.</td></tr>
      <tr><td style="color:var(--green);font-size:10px">NEW</td><td class="fn-n">wadj_early_at_distance_ema5</td><td style="font-size:10px">m30_engineered_37_features</td><td style="font-size:10px;color:var(--text-dim)">Distance-specific wadj early EMA5. No raw equivalent.</td></tr>
    </tbody>
  </table>
  <div class="banner banner-blue" style="margin-top:12px;">
    <strong>Integration note for Heath:</strong> In the Base model feature set, replace the 7 EarlySpeed columns with the 9 wadj columns above. Join key: RunId + DogId + RaceId. All available in <code>m30_engineered_37_features.parquet</code>.
  </div>
</div>

<div class="mc">
  <div class="mc-hdr">
    <div class="mc-title" style="color:var(--amber)">M2 LateSpeed — Wadj Upgrade (Check Marker2 Coverage First) <span class="b b-todo">Check Coverage</span></div>
    <div class="mc-meta">7 raw → 7 wadj + 2 new</div>
  </div>
  <div class="banner banner-amber">
    <strong>⚠ Before integrating:</strong> Run the marker2 coverage diagnostic. Late section (second split) requires marker2 timing — some tracks may have low coverage. If <code>wadj_late_speed_lengths</code> has &lt;80% coverage at any significant track, implement a backfill strategy before replacing M2 in the Base model.
  </div>
  <div class="code"><span class="cm"># Marker2 coverage diagnostic — run before M2 integration</span>
<span class="kw">import</span> pandas <span class="kw">as</span> pd
m30 = pd.read_parquet(<span class="str">r"S:\Modelling\Docs\Mick\M30D\FinalPack_CAPFixed\m30d_final_production_feature_pack_v2.parquet"</span>)
late_cov = m30.groupby(<span class="str">'trackName'</span>)[<span class="str">'wadj_late_speed_lengths'</span>].apply(<span class="kw">lambda</span> x: x.notna().mean())
print(late_cov.sort_values().to_string())
<span class="cm"># Flag any track below 80% coverage</span>
print(<span class="str">"\nTracks below 80% coverage:"</span>)
print(late_cov[late_cov &lt; 0.8])</div>
  <table class="ft">
    <thead><tr><th>v1.4 Feature</th><th>v1.5 Wadj Replacement</th><th>Source</th><th>Condition</th></tr></thead>
    <tbody>
      <tr><td class="fn">LateSpeedLengths</td><td class="fn-w">wadj_late_speed_lengths</td><td style="font-size:10px">m30_weather_adjusted</td><td style="font-size:10px;color:var(--text-dim)">Proceed if coverage ≥80%</td></tr>
      <tr><td class="fn">LateSpeedEMA3</td><td class="fn-w">wadj_late_ema3</td><td style="font-size:10px">m30_engineered_37</td><td style="font-size:10px;color:var(--text-dim)">Same</td></tr>
      <tr><td class="fn">LateSpeedEMA5</td><td class="fn-w">wadj_late_ema5</td><td style="font-size:10px">m30_engineered_37</td><td style="font-size:10px;color:var(--text-dim)">Same</td></tr>
      <tr><td class="fn">LateSpeedMean10</td><td class="fn-w">wadj_late_mean10</td><td style="font-size:10px">m30_engineered_37</td><td style="font-size:10px;color:var(--text-dim)">Same</td></tr>
      <tr><td class="fn">LateSpeedBest10</td><td class="fn-w">wadj_late_best10</td><td style="font-size:10px">m30_engineered_37</td><td style="font-size:10px;color:var(--text-dim)">Same</td></tr>
      <tr><td class="fn">LateSpeedStd10</td><td class="fn-w">wadj_late_std10</td><td style="font-size:10px">m30_engineered_37</td><td style="font-size:10px;color:var(--text-dim)">Same</td></tr>
      <tr><td class="fn">LateSpeedConsistency</td><td class="fn-w">wadj_consistency_late</td><td style="font-size:10px">m30_engineered_37</td><td style="font-size:10px;color:var(--text-dim)">Same</td></tr>
    </tbody>
  </table>
</div>

<div class="mc">
  <div class="mc-hdr">
    <div class="mc-title" style="color:var(--green)">M3 OverallSpeed — Full Wadj Upgrade <span class="b b-done">Ready</span></div>
    <div class="mc-meta">7 raw → 7 wadj + 4 new = 11 features</div>
  </div>
  <table class="ft">
    <thead><tr><th>v1.4 Feature</th><th>v1.5 Wadj Replacement</th><th>Source</th><th>Notes</th></tr></thead>
    <tbody>
      <tr><td class="fn">OverallSpeedLengths</td><td class="fn-w">wadj_overall_speed_lengths</td><td style="font-size:10px">m30_weather_adjusted</td><td style="font-size:10px;color:var(--text-dim)">Core M30D output. Direct replacement.</td></tr>
      <tr><td class="fn">OverallSpeedEMA3</td><td class="fn-w">wadj_overall_ema3</td><td style="font-size:10px">m30_engineered_37</td><td style="font-size:10px;color:var(--text-dim)">Drop-in.</td></tr>
      <tr><td class="fn">OverallSpeedEMA5</td><td class="fn-w">wadj_overall_ema5</td><td style="font-size:10px">m30_engineered_37</td><td style="font-size:10px;color:var(--text-dim)">Drop-in.</td></tr>
      <tr><td class="fn">OverallSpeedMean10</td><td class="fn-w">wadj_overall_mean10</td><td style="font-size:10px">m30_engineered_37</td><td style="font-size:10px;color:var(--text-dim)">Drop-in.</td></tr>
      <tr><td class="fn">OverallSpeedBest10</td><td class="fn-w">wadj_overall_best10</td><td style="font-size:10px">m30_engineered_37</td><td style="font-size:10px;color:var(--text-dim)">Drop-in.</td></tr>
      <tr><td class="fn">OverallSpeedStd10</td><td class="fn-w">wadj_overall_std10</td><td style="font-size:10px">m30_engineered_37</td><td style="font-size:10px;color:var(--text-dim)">Drop-in.</td></tr>
      <tr><td class="fn">OverallSpeedConsistency</td><td class="fn-w">wadj_consistency_overall</td><td style="font-size:10px">m30_engineered_37</td><td style="font-size:10px;color:var(--text-dim)">CV-based on wadj series.</td></tr>
      <tr><td style="color:var(--green);font-size:10px">NEW</td><td class="fn-n">wadj_overall_at_track_ema5</td><td style="font-size:10px">m30_engineered_37</td><td style="font-size:10px;color:var(--text-dim)">Track-specific overall EMA5.</td></tr>
      <tr><td style="color:var(--green);font-size:10px">NEW</td><td class="fn-n">wadj_overall_at_distance_ema5</td><td style="font-size:10px">m30_engineered_37</td><td style="font-size:10px;color:var(--text-dim)">Distance-specific overall EMA5.</td></tr>
      <tr><td style="color:var(--green);font-size:10px">NEW</td><td class="fn-n">wadj_overall_best_at_track</td><td style="font-size:10px">m30_career_best</td><td style="font-size:10px;color:var(--text-dim)">Career best wadj at this track.</td></tr>
      <tr><td style="color:var(--green);font-size:10px">NEW</td><td class="fn-n">wadj_overall_best_at_distance</td><td style="font-size:10px">m30_career_best</td><td style="font-size:10px;color:var(--text-dim)">Career best wadj at this distance.</td></tr>
    </tbody>
  </table>
</div>

<div class="mc">
  <div class="mc-hdr">
    <div class="mc-title" style="color:var(--pink)">Heath Speed Ratings — Weather Correction Factor <span class="b b-todo">Discuss with Heath</span></div>
    <div class="mc-meta">7 Heath ratings → discuss correction approach</div>
  </div>
  <div class="banner banner-blue">
    Heath's proprietary speed ratings (SectionalRating, OverallBenchmarkRating, EarlySpeedRating etc.) use his own par-curve methodology. Two options for weatherising:
    <br><strong>Option A (recommended):</strong> Apply <code>weather_penalty_seconds</code> from M30D as an additive correction to Heath's ratings. Non-destructive — Heath ratings remain but get a weather correction layer.
    <br><strong>Option B:</strong> Rebuild Heath's par curves using <code>wadj_*</code> split times as the performance input. More work but cleaner long-term.
    <br>Recommended: Start with Option A (additive correction), validate improvement, then consider Option B for v1.6.
  </div>
  <table class="ft">
    <thead><tr><th>Heath Rating</th><th>Weather Correction Approach</th><th>New Column</th></tr></thead>
    <tbody>
      <tr><td class="fn">SectionalRating</td><td style="font-size:11px;color:var(--text-dim)">+ weather_penalty_seconds converted to lengths equivalent</td><td class="fn-n">SectionalRating_wadj</td></tr>
      <tr><td class="fn">EarlySpeedRating</td><td style="font-size:11px;color:var(--text-dim)">+ early section weather penalty (M30B wind component)</td><td class="fn-n">EarlySpeedRating_wadj</td></tr>
      <tr><td class="fn">OverallBenchmarkRating</td><td style="font-size:11px;color:var(--text-dim)">+ overall weather_penalty_seconds</td><td class="fn-n">OverallBenchmarkRating_wadj</td></tr>
      <tr><td class="fn">DaysBreakRating</td><td style="font-size:11px;color:var(--text-dim)">No change — not time-based</td><td class="fn">DaysBreakRating</td></tr>
      <tr><td class="fn">BoxSuitabilityRating</td><td style="font-size:11px;color:var(--text-dim)">Enhance with M30B wind×geometry interaction</td><td class="fn-n">BoxSuitabilityRating_geom</td></tr>
    </tbody>
  </table>
</div>
</div>

<!-- ======================================================= BEHAVIOUR -->
<div id="behaviour" class="panel">

<div class="banner banner-pink">Behaviour features that rely on form records or speed-derived win/place flags need the underlying performance metric upgraded to wadj. Features that measure pure behavioural patterns (box drawing history, role archetypes) are less affected but still benefit from using wadj to rank dogs within races.</div>

<div class="mc">
  <div class="mc-hdr">
    <div class="mc-title" style="color:var(--amber)">M4 BehaviourProfiles — Wadj Win/Place Rates <span class="b b-done">Ready</span></div>
    <div class="mc-meta">4 features → 4 upgraded</div>
  </div>
  <table class="ft">
    <thead><tr><th>v1.4</th><th>v1.5 Wadj</th><th>Logic Change</th></tr></thead>
    <tbody>
      <tr><td class="fn">WinConversionRate</td><td class="fn-w">wadj_win_rate_l10</td><td style="font-size:10px;color:var(--text-dim)">Win rate where "win" = top-ranked by wadj_overall_ema5 in field (not just finishing position). Better separates class from luck.</td></tr>
      <tr><td class="fn">RunnerUpIndex</td><td class="fn-w">wadj_place_rate_l10</td><td style="font-size:10px;color:var(--text-dim)">Place rate on wadj-ranked field. Available in m30_engineered_37.</td></tr>
      <tr><td class="fn">RunnerUpShareOfPlaces</td><td class="fn-w">wadj_runnerup_share</td><td style="font-size:10px;color:var(--text-dim)">Ratio of place_rate to win_rate on wadj basis. Build from wadj_win_rate_l10 / wadj_place_rate_l10.</td></tr>
      <tr><td class="fn">WinScarcityIndex</td><td class="fn-w">wadj_win_scarcity</td><td style="font-size:10px;color:var(--text-dim)">High wadj EMA but low win rate = scarcity signal. Build: (1 - wadj_win_rate_l10) × wadj_overall_ema5_z.</td></tr>
    </tbody>
  </table>
</div>

<div class="mc">
  <div class="mc-hdr">
    <div class="mc-title" style="color:var(--amber)">M5 ScaledSeverity — Wadj Severity <span class="b b-done">Ready</span></div>
    <div class="mc-meta">4 features → 4 upgraded</div>
  </div>
  <div class="banner banner-blue" style="margin-bottom:12px;">Key insight: heavy-ground blowouts currently inflate severity flags — a dog that ran badly in Heavy8 looks like a fragile dog. With wadj, the heavy-ground penalty is removed so only genuine pace failures register as severity.</div>
  <table class="ft">
    <thead><tr><th>v1.4</th><th>v1.5 Wadj</th><th>Logic</th></tr></thead>
    <tbody>
      <tr><td class="fn">MeanSeverityLast10</td><td class="fn-w">wadj_severity_mean_l10</td><td style="font-size:10px;color:var(--text-dim)">Mean deviation below wadj_overall_mean10 for losses. Available in m30_engineered_37 (wadj_severity_consistency).</td></tr>
      <tr><td class="fn">SevereFailureRateLast10</td><td class="fn-w">wadj_severe_failure_rate</td><td style="font-size:10px;color:var(--text-dim)">% of L10 runs where wadj rating was &gt;2σ below personal mean. Build from m30 outputs.</td></tr>
      <tr><td class="fn">TailRisk95Last20</td><td class="fn-w">wadj_tail_risk_95</td><td style="font-size:10px;color:var(--text-dim)">5th percentile of wadj_overall L20. Available in m30_engineered_37.</td></tr>
      <tr><td class="fn">SeverityConsistencyIndex</td><td class="fn-w">wadj_severity_consistency</td><td style="font-size:10px;color:var(--text-dim)">Direct replacement. Built in m30_engineered_37.</td></tr>
    </tbody>
  </table>
</div>

<div class="mc">
  <div class="mc-hdr">
    <div class="mc-title" style="color:var(--amber)">M18 FatigueRecovery — Wadj Fatigue <span class="b b-rebuild">Refit Required</span></div>
    <div class="mc-meta">8 features → 8 upgraded</div>
  </div>
  <table class="ft">
    <thead><tr><th>v1.4</th><th>v1.5 Wadj Logic</th><th>Action</th></tr></thead>
    <tbody>
      <tr><td class="fn">FatigueRiskIndex</td><td style="font-size:10px;color:var(--text-dim)">Recompute using wadj_peak_effort_carryover (in m30_engineered_37) as the peak effort signal. Drop raw peak effort proxy.</td><td><span class="b b-done">Ready (m30)</span></td></tr>
      <tr><td class="fn">RecoveryHalfLifeEstimate</td><td style="font-size:10px;color:var(--text-dim)">Fit recovery curve on wadj series using FE120 fatigue curve refit. Requires FE120 build.</td><td><span class="b b-rebuild">FE120 first</span></td></tr>
      <tr><td class="fn">OptimalRestWindowScore</td><td style="font-size:10px;color:var(--text-dim)">Optimal rest window analysis using wadj rolling means (not raw times). Rebuild from m30 rolling outputs.</td><td><span class="b b-todo">Build</span></td></tr>
      <tr><td class="fn">PeakEffortCarryover</td><td class="fn-w">wadj_peak_effort_carryover</td><td><span class="b b-done">Ready (m30_eng37)</span></td></tr>
      <tr><td class="fn">CompressedSchedulePenalty</td><td style="font-size:10px;color:var(--text-dim)">Days between races × (wadj_overall_ema3 − wadj_overall_ema5). Amplify penalty when recent wadj rating was very high.</td><td><span class="b b-todo">Build</span></td></tr>
      <tr><td class="fn">FreshnessUpsideScore</td><td class="fn-w">wadj_freshness_rebound</td><td><span class="b b-done">Ready (m30_eng37 → FreshnessRebound)</span></td></tr>
      <tr><td class="fn">RepeatPeakFailureFlag</td><td style="font-size:10px;color:var(--text-dim)">Flag where wadj_overall_ema3 was at career peak in prior race → now regressing. Use wadj_bounce_risk (m30_eng37).</td><td><span class="b b-done">Ready (wadj_bounce_risk)</span></td></tr>
      <tr><td class="fn">RestMismatchPenalty</td><td style="font-size:10px;color:var(--text-dim)">Interaction: days_break × forgive_flag × wadj_consistency_overall. Longer rest + forgive + consistent dog = strong upside.</td><td><span class="b b-todo">Build</span></td></tr>
    </tbody>
  </table>
</div>

<div class="mc">
  <div class="mc-hdr">
    <div class="mc-title" style="color:var(--amber)">M27 StructuralState — Validate Thresholds on Wadj <span class="b b-rebuild">Threshold Validation</span></div>
    <div class="mc-meta">10 features → 10 upgraded</div>
  </div>
  <div class="code"><span class="cm"># M27 threshold validation script</span>
<span class="cm"># Run this to get empirical thresholds from wadj data</span>
<span class="kw">import</span> pandas <span class="kw">as</span> pd; <span class="kw">import</span> numpy <span class="kw">as</span> np
m30 = pd.read_parquet(<span class="str">r"S:\Modelling\Docs\Mick\M30D\FinalPack_CAPFixed\m30d_final_production_feature_pack_v2.parquet"</span>)
eng = pd.read_parquet(<span class="str">r"S:\Modelling\Docs\Mick\m30_engineered_37_features.parquet"</span>)
df = m30.merge(eng, on=[<span class="str">'RunId'</span>,<span class="str">'DogId'</span>,<span class="str">'RaceId'</span>], how=<span class="str">'inner'</span>)
<span class="cm"># Compute ImprovingState threshold from win rate quintiles</span>
df[<span class="str">'slope_q'</span>] = pd.qcut(df[<span class="str">'wadj_improvement_slope'</span>].rank(method=<span class="str">'first'</span>), 5, labels=[1,2,3,4,5])
wr = df.groupby(<span class="str">'slope_q'</span>)[<span class="str">'win_flag'</span>].mean()
print(<span class="str">"Win rate by wadj improvement slope quintile:"</span>); print(wr)
<span class="cm"># ImprovingState threshold = slope above which win rate meaningfully rises</span>
df[<span class="str">'bounce_q'</span>] = pd.qcut(df[<span class="str">'wadj_bounce_risk'</span>].rank(method=<span class="str">'first'</span>), 5, labels=[1,2,3,4,5])
print(<span class="str">"\nWin rate by wadj bounce risk quintile:"</span>)
print(df.groupby(<span class="str">'bounce_q'</span>)[<span class="str">'win_flag'</span>].mean())</div>
</div>
</div>

<!-- ======================================================= CONTEXT -->
<div id="context" class="panel">
<div class="banner banner-pink">Context features interact most strongly with weather because they capture pace dynamics, race structure, and execution. Weather noise in these features creates false pace scenarios — a fast-pace race in Heavy8 looks identical to a fast-pace race on Good4 without adjustment.</div>

<div class="mc">
  <div class="mc-hdr">
    <div class="mc-title" style="color:var(--violet)">M7 TrajectoryRegime — CUSUM/PELT ChangePoint on Wadj <span class="b b-rebuild">Rebuild ChangePoint</span></div>
    <div class="mc-meta">9 features → 9 upgraded</div>
  </div>
  <div class="code"><span class="cm"># M7 ChangePointFlag rebuild using CUSUM on wadj_overall_ema5 series</span>
<span class="cm"># pip install ruptures (for PELT) or use simple CUSUM below</span>
<span class="kw">def</span> <span class="fn2">detect_changepoint_cusum</span>(series, threshold=2.5):
    <span class="str">"""Simple CUSUM changepoint on rolling wadj series.
    Returns 1 if a structural break detected in recent 10 runs."""</span>
    s = series.dropna()
    <span class="kw">if</span> len(s) &lt; 8: <span class="kw">return</span> 0
    mu = s[:-3].mean(); sigma = s[:-3].std() + 1e-9
    cusum_pos = cusum_neg = 0; k = 0.5
    <span class="kw">for</span> x <span class="kw">in</span> s[-5:]:
        cusum_pos = max(0, cusum_pos + (x - mu)/sigma - k)
        cusum_neg = max(0, cusum_neg - (x - mu)/sigma - k)
        <span class="kw">if</span> max(cusum_pos, cusum_neg) &gt; threshold: <span class="kw">return</span> 1
    <span class="kw">return</span> 0

<span class="cm"># Apply per dog on wadj_overall_ema5 rolling series</span>
df = df.sort_values([<span class="str">'DogId'</span>, <span class="str">'RaceDate'</span>])
df[<span class="str">'ChangePointFlag_wadj'</span>] = df.groupby(<span class="str">'DogId'</span>)[<span class="str">'wadj_overall_ema5'</span>].transform(
    <span class="kw">lambda</span> x: x.expanding(8).apply(detect_changepoint_cusum, raw=False)
)</div>
  <table class="ft">
    <thead><tr><th>v1.4</th><th>v1.5 Wadj</th><th>Status</th></tr></thead>
    <tbody>
      <tr><td class="fn">ImprovementSlopeLast10</td><td class="fn-w">wadj_improvement_slope</td><td><span class="b b-done">Ready (m30_eng37)</span></td></tr>
      <tr><td class="fn">ShortTermTrendLast5</td><td class="fn-w">wadj_short_term_trend</td><td><span class="b b-done">Ready (m30_eng37)</span></td></tr>
      <tr><td class="fn">TrendAccelerationIndex</td><td class="fn-w">wadj_trend_acceleration</td><td><span class="b b-done">Ready (m30_eng37)</span></td></tr>
      <tr><td class="fn">PerformanceVolatilityLast10</td><td class="fn-w">wadj_volatility</td><td><span class="b b-done">Ready (m30_eng37)</span></td></tr>
      <tr><td class="fn">VolatilityRegimeState</td><td class="fn-w">wadj_volatility_regime</td><td><span class="b b-done">Ready — data-driven quartiles</span></td></tr>
      <tr><td class="fn">ChangePointFlag</td><td class="fn-w">ChangePointFlag_wadj</td><td><span class="b b-rebuild">Build CUSUM script above</span></td></tr>
      <tr><td class="fn">RegimeShiftMagnitude</td><td class="fn-w">wadj_regime_shift_mag</td><td><span class="b b-todo">Build: abs delta between wadj_ema3 and wadj_ema5 z-scores</span></td></tr>
      <tr><td class="fn">BreakoutProbabilityIndex</td><td class="fn-w">wadj_breakout_prob</td><td><span class="b b-todo">Build: P(wadj_ema3 &gt; career_best_wadj × 0.97)</span></td></tr>
      <tr><td class="fn">DeclineRiskScore</td><td class="fn-w">wadj_decline_risk</td><td><span class="b b-todo">Build: negative_slope + high_age + wadj_below_mean_l5</span></td></tr>
    </tbody>
  </table>
</div>

<div class="mc">
  <div class="mc-hdr">
    <div class="mc-title" style="color:var(--violet)">M9 Overvaluation — Rebuild Composites on Wadj <span class="b b-rebuild">Rebuild Composites</span></div>
    <div class="mc-meta">12 features → 12 upgraded</div>
  </div>
  <div class="code"><span class="cm"># M9 overvaluation composite rebuilds on wadj</span>
<span class="cm"># SpeedSeverityTension: high wadj ability + high severity inconsistency</span>
df[<span class="str">'SpeedSeverityTension_wadj'</span>] = df[<span class="str">'wadj_overall_ema5_z'</span>] * df[<span class="str">'wadj_severity_consistency'</span>]

<span class="cm"># FastButFragileFlag: top 25% wadj + bottom 25% wadj consistency</span>
df[<span class="str">'FastButFragileFlag_wadj'</span>] = (
    (df[<span class="str">'wadj_overall_ema5_z'</span>] &gt; df[<span class="str">'wadj_overall_ema5_z'</span>].quantile(0.75)) &amp;
    (df[<span class="str">'wadj_consistency_overall'</span>] &lt; df[<span class="str">'wadj_consistency_overall'</span>].quantile(0.25))
).astype(int)

<span class="cm"># DecliningFavouriteRisk: forgive_flag=0 + sack_flag=1 + wadj_decline_risk &gt; 0.5</span>
df[<span class="str">'DecliningFavouriteRisk_wadj'</span>] = (
    (df[<span class="str">'sack_flag'</span>] == 1) &amp; (df[<span class="str">'wadj_short_term_trend'</span>] &lt; 0)
).astype(int)</div>
</div>

<div class="mc">
  <div class="mc-hdr">
    <div class="mc-title" style="color:var(--violet)">M25 CompositePaceStructure — K-means Reclassify on Wadj <span class="b b-rebuild">Reclassify Clusters</span></div>
    <div class="mc-meta">18 features → 18 upgraded</div>
  </div>
  <div class="code"><span class="cm"># M25 SectionalSignatureCluster reclassification</span>
<span class="cm"># Current cluster centroids trained on raw splits — condition contaminated</span>
<span class="cm"># Reclassify using wadj early + late split feature space</span>
<span class="kw">from</span> sklearn.cluster <span class="kw">import</span> KMeans
<span class="kw">from</span> sklearn.preprocessing <span class="kw">import</span> StandardScaler

eng = pd.read_parquet(<span class="str">r"S:\Modelling\Docs\Mick\m30_engineered_37_features.parquet"</span>)
<span class="cm"># Use wadj_early_ema5 and wadj_late_ema5 as the 2D pace signature space</span>
X = eng[[<span class="str">'wadj_early_ema5'</span>, <span class="str">'wadj_late_ema5'</span>]].dropna()
X_scaled = StandardScaler().fit_transform(X)
km = KMeans(n_clusters=6, random_state=42, n_init=20)
X[<span class="str">'SectionalSignatureCluster_wadj'</span>] = km.fit_predict(X_scaled)
<span class="cm"># Cluster interpretation (examine centroids):</span>
<span class="cm"># 0=Early:Fast/Late:Slow (front-runner), 1=Early:Slow/Late:Fast (closer)</span>
<span class="cm"># 2=Balanced/Fast, 3=Balanced/Slow, 4=High-Early-Low-Late, 5=Chaotic</span>
print(pd.DataFrame(km.cluster_centers_, columns=[<span class="str">'wadj_early'</span>,<span class="str">'wadj_late'</span>]))</div>
  <div style="margin-top:10px">
    <table class="ft">
      <thead><tr><th>v1.4</th><th>v1.5 Wadj</th><th>Status</th></tr></thead>
      <tbody>
        <tr><td class="fn">EarlyLateBalanceScore</td><td class="fn-w">wadj_early_late_balance</td><td><span class="b b-done">Ready (m30_eng37)</span></td></tr>
        <tr><td class="fn">PaceSymmetryIndex</td><td class="fn-w">wadj_pace_symmetry</td><td><span class="b b-done">Ready (m30_eng37)</span></td></tr>
        <tr><td class="fn">EnergyDistributionEntropy</td><td class="fn-w">wadj_energy_distribution</td><td><span class="b b-done">Ready (m30_eng37)</span></td></tr>
        <tr><td class="fn">LeadHoldScore</td><td class="fn-w">wadj_lead_hold_score</td><td><span class="b b-done">Ready (m30_eng37)</span></td></tr>
        <tr><td class="fn">SectionalSignatureCluster</td><td class="fn-w">SectionalSignatureCluster_wadj</td><td><span class="b b-rebuild">K-means reclassify (script above)</span></td></tr>
        <tr><td class="fn">CompositePaceEdgeScore</td><td class="fn-w">wadj_composite_pace_edge</td><td><span class="b b-todo">Build: weighted sum of wadj pace features vs field</span></td></tr>
      </tbody>
    </table>
  </div>
</div>

<div class="mc">
  <div class="mc-hdr">
    <div class="mc-title" style="color:var(--violet)">M30E/F — Weather Context Features (NEW for Context Specialist) <span class="b b-new">New Module</span></div>
    <div class="mc-meta">14 new context features from M30</div>
  </div>
  <table class="ft">
    <thead><tr><th>Feature</th><th>Source</th><th>Specialist Target</th><th>Notes</th></tr></thead>
    <tbody>
      <tr><td class="fn-w">weather_regime</td><td style="font-size:10px">m30_weather_adjusted</td><td style="font-size:10px;color:var(--violet)">Context</td><td style="font-size:10px;color:var(--text-dim)">6-category continuous regime. High signal for switching contexts.</td></tr>
      <tr><td class="fn-w">surface_moisture_proxy</td><td style="font-size:10px">m30_weather_adjusted</td><td style="font-size:10px;color:var(--violet)">Context</td><td style="font-size:10px;color:var(--text-dim)">Physics-based moisture (0–1 continuous). Far more precise than Fast/Good/Dead/Slow.</td></tr>
      <tr><td class="fn-w">surface_water_load</td><td style="font-size:10px">m30_weather_adjusted</td><td style="font-size:10px;color:var(--violet)">Context</td><td style="font-size:10px;color:var(--text-dim)">Cumulative rainfall load index. Higher = more adverse for early speed.</td></tr>
      <tr><td class="fn-w">surface_state</td><td style="font-size:10px">m30_weather_adjusted</td><td style="font-size:10px;color:var(--violet)">Context</td><td style="font-size:10px;color:var(--text-dim)">Derived surface classification from physics (replaces categorical condition).</td></tr>
      <tr><td class="fn-w">weather_penalty_seconds</td><td style="font-size:10px">m30_weather_adjusted</td><td style="font-size:10px;color:var(--violet)">Context</td><td style="font-size:10px;color:var(--text-dim)">Total seconds of weather-induced penalty for this race. Race-level feature.</td></tr>
      <tr><td class="fn-w">forgive_flag</td><td style="font-size:10px">m30_weather_adjusted</td><td style="font-size:10px;color:var(--violet)">Context</td><td style="font-size:10px;color:var(--text-dim)">Prior run on heavy, today fast. Expect performance improvement from condition, not ability.</td></tr>
      <tr><td class="fn-w">sack_flag</td><td style="font-size:10px">m30_weather_adjusted</td><td style="font-size:10px;color:var(--violet)">Context</td><td style="font-size:10px;color:var(--text-dim)">Prior run on fast, today heavy. Expect regression risk.</td></tr>
      <tr><td class="fn-w">wx_geom_flag</td><td style="font-size:10px">m30_weather_adjusted</td><td style="font-size:10px;color:var(--violet)">Context</td><td style="font-size:10px;color:var(--text-dim)">Wind direction aligns with geometry for this dog's box. Uplift signal.</td></tr>
      <tr><td class="fn-w">dog_wet_track_win_rate</td><td style="font-size:10px">m30_career_best</td><td style="font-size:10px;color:var(--violet)">Context</td><td style="font-size:10px;color:var(--text-dim)">Historical win rate in surface_moisture_proxy &gt;0.5 conditions.</td></tr>
      <tr><td class="fn-w">condition_specialty_score</td><td style="font-size:10px">m30_career_best</td><td style="font-size:10px;color:var(--violet)">Context</td><td style="font-size:10px;color:var(--text-dim)">Delta between wet and fast wadj win rates. Specialist signal.</td></tr>
    </tbody>
  </table>
</div>
</div>

<!-- ======================================================= ABILITY -->
<div id="ability" class="panel">

<div class="banner banner-blue">
  <strong>This is the most important tab.</strong> ts_mu_rank (AUC 0.6648) and ts_mu_z (AUC 0.6612) are the #1 and #2 features in the entire v1.4 model. The weather-adjusted TrueSkill retrain is the single highest-ROI action in the entire v1.5 build.
</div>

<div class="mc">
  <div class="mc-hdr">
    <div class="mc-title" style="color:var(--blue)">M10 TrueSkill Retrain — Full Wadj Pipeline <span class="b b-rebuild">Priority Retrain</span></div>
    <div class="mc-meta">12 raw features → 12 wadj + 3 new = 15 features</div>
  </div>
  <div class="code"><span class="cm">"""
M10_WADJ TrueSkill Retrain Pipeline
====================================
Step 1: Run 00j_diagnose_trueskill_trainer_box.py to confirm M30D schema
Step 2: Build wadj performance signal per run
Step 3: Retrain TrueSkill using wadj_overall_speed_lengths as the signal
Step 4: Generate prior features (pre-race only — shift(1) enforced)
Step 5: Save as m10_wadj_trueskill_features.parquet
"""</span>
<span class="kw">import</span> trueskill, pandas <span class="kw">as</span> pd, numpy <span class="kw">as</span> np
<span class="kw">from</span> pathlib <span class="kw">import</span> Path

M30 = Path(<span class="str">r"S:\Modelling\Docs\Mick\M30D\FinalPack_CAPFixed\m30d_final_production_feature_pack_v2.parquet"</span>)
OUT = Path(<span class="str">r"S:\Modelling\Docs\Mick\m10_wadj_trueskill_features.parquet"</span>)

df = pd.read_parquet(M30)
<span class="cm"># Sort strictly chronologically — critical for leakage prevention</span>
df = df.sort_values([<span class="str">'RaceDate'</span>, <span class="str">'RaceId'</span>, <span class="str">'DogId'</span>]).reset_index(drop=True)

env = trueskill.TrueSkill(mu=25, sigma=25/3, beta=25/6, tau=25/300, draw_probability=0)
ratings = {}  <span class="cm"># DogId → Rating (prior only)</span>

records = []
<span class="kw">for</span> _, race <span class="kw">in</span> df.groupby(<span class="str">'RaceId'</span>, sort=False):
    dogs = race[<span class="str">'DogId'</span>].tolist()
    wadj = race[<span class="str">'wadj_overall_speed_lengths'</span>].tolist()
    
    <span class="cm"># Step A: save PRE-RACE priors (not posteriors)</span>
    <span class="kw">for</span> i, did <span class="kw">in</span> enumerate(dogs):
        r = ratings.get(did, env.create_rating())
        records.append({<span class="str">'RunId'</span>: race.iloc[i][<span class="str">'RunId'</span>],
                        <span class="str">'ts_mu_wadj'</span>: r.mu, <span class="str">'ts_sigma_wadj'</span>: r.sigma,
                        <span class="str">'ts_exposure_wadj'</span>: r.mu - 3*r.sigma})
    
    <span class="cm"># Step B: rank by wadj performance (lower lengths = faster = better)</span>
    valid = [(i,w) <span class="kw">for</span> i,w <span class="kw">in</span> enumerate(wadj) <span class="kw">if</span> pd.notna(w)]
    valid.sort(key=<span class="kw">lambda</span> x: x[1])  <span class="cm"># best performance = rank 1</span>
    
    <span class="cm"># Step C: update ratings AFTER saving priors</span>
    rating_groups = [{dogs[i]: ratings.get(dogs[i], env.create_rating())} <span class="kw">for</span> i,_ <span class="kw">in</span> valid]
    <span class="kw">if</span> len(rating_groups) &gt;= 2:
        updated = env.rate(rating_groups)
        <span class="kw">for</span> grp <span class="kw">in</span> updated:
            <span class="kw">for</span> did, r <span class="kw">in</span> grp.items():
                ratings[did] = r

ts = pd.DataFrame(records)
<span class="cm"># Add race-relative features</span>
ts[<span class="str">'ts_mu_rank_wadj'</span>] = ts.groupby(<span class="str">'RunId'</span>)[<span class="str">'ts_mu_wadj'</span>].rank(ascending=False, pct=True)
ts[<span class="str">'ts_mu_z_wadj'</span>] = ts.groupby(<span class="str">'RunId'</span>)[<span class="str">'ts_mu_wadj'</span>].transform(<span class="kw">lambda</span> x: (x-x.mean())/(x.std()+1e-9))
ts.to_parquet(OUT, index=False)
print(f<span class="str">"✅ Saved: {len(ts):,} rows, {len(ts.columns)} columns → {OUT}"</span>)</div>

  <table class="ft">
    <thead><tr><th>v1.4 Feature (Raw)</th><th>v1.5 Feature (Wadj)</th><th>Expected AUC Gain</th><th>Action</th></tr></thead>
    <tbody>
      <tr><td class="fn">ts_mu</td><td class="fn-w">ts_mu_wadj</td><td style="font-size:10px;color:var(--green)">+0.01–0.03</td><td><span class="b b-rebuild">Retrain pipeline above</span></td></tr>
      <tr><td class="fn">ts_sigma</td><td class="fn-w">ts_sigma_wadj</td><td style="font-size:10px;color:var(--green)">Tighter sigma (genuine ability)</td><td><span class="b b-rebuild">Retrain</span></td></tr>
      <tr><td class="fn">ts_exposure</td><td class="fn-w">ts_exposure_wadj</td><td style="font-size:10px">—</td><td><span class="b b-rebuild">Retrain</span></td></tr>
      <tr><td class="fn">ts_mu_rank (AUC 0.6648)</td><td class="fn-w">ts_mu_rank_wadj</td><td style="font-size:10px;color:var(--green)">Expected ↑ to 0.68–0.70</td><td><span class="b b-rebuild">HIGHEST PRIORITY</span></td></tr>
      <tr><td class="fn">ts_mu_z (AUC 0.6612)</td><td class="fn-w">ts_mu_z_wadj</td><td style="font-size:10px;color:var(--green)">Expected ↑ to 0.68+</td><td><span class="b b-rebuild">HIGHEST PRIORITY</span></td></tr>
      <tr><td class="fn">ts_sigma_z</td><td class="fn-w">ts_sigma_z_wadj</td><td style="font-size:10px">—</td><td><span class="b b-rebuild">Retrain</span></td></tr>
      <tr><td class="fn">ts_uncertainty_penalty</td><td class="fn-w">ts_uncertainty_penalty_wadj</td><td style="font-size:10px">—</td><td><span class="b b-rebuild">Retrain</span></td></tr>
      <tr><td class="fn">ts_chaos_adjusted_mu</td><td class="fn-w">ts_chaos_adjusted_mu_wadj</td><td style="font-size:10px">—</td><td><span class="b b-rebuild">Retrain</span></td></tr>
      <tr><td style="color:var(--green);font-size:10px">NEW</td><td class="fn-n">ts_mu_wadj_at_track</td><td style="font-size:10px;color:var(--green)">Track-specific TS estimate</td><td><span class="b b-todo">Build (group by DogId+Track)</span></td></tr>
      <tr><td style="color:var(--green);font-size:10px">NEW</td><td class="fn-n">ts_mu_wadj_on_surface</td><td style="font-size:10px;color:var(--green)">Surface-grouped TS</td><td><span class="b b-todo">Build (group by DogId+weather_regime&gt;3)</span></td></tr>
      <tr><td style="color:var(--green);font-size:10px">NEW</td><td class="fn-n">ts_mu_wadj_trend</td><td style="font-size:10px;color:var(--green)">Direction of mu change</td><td><span class="b b-todo">Build (ts_mu_wadj.diff() sign)</span></td></tr>
    </tbody>
  </table>
</div>
</div>

<!-- ======================================================= PHYSICS -->
<div id="physics" class="panel">

<div class="banner banner-blue">Physics features (M13–M16) are primarily track geometry and box-derived. They don't use split times directly, so many don't need wadj replacement. However, M16 RaceShapeEngine uses MC simulation inputs that can be enriched with wadj-based pace profiles. M26 BoxPriors explicitly needs wadj splits.</div>

<div class="mc">
  <div class="mc-hdr">
    <div class="mc-title" style="color:var(--cyan)">M13 TrackPhysics — Enhance with M30B Wind/Geometry <span class="b b-todo">Enhance</span></div>
    <div class="mc-meta">7 features + 3 new</div>
  </div>
  <table class="ft">
    <thead><tr><th>Feature</th><th>v1.5 Enhancement</th><th>Action</th></tr></thead>
    <tbody>
      <tr><td class="fn">RunToFirstTurn</td><td style="font-size:10px;color:var(--text-dim)">Unchanged. Proprietary survey measurement.</td><td><span class="b b-done">Keep</span></td></tr>
      <tr><td class="fn">RunupRatio</td><td style="font-size:10px;color:var(--text-dim)">Unchanged.</td><td><span class="b b-done">Keep</span></td></tr>
      <tr><td class="fn">TurnSeverity</td><td style="font-size:10px;color:var(--text-dim)">Removed from shared physics set in v1.4. Keep as context specialist feature.</td><td><span class="b b-done">Context specialist</span></td></tr>
      <tr><td class="fn">GeomDemand</td><td style="font-size:10px;color:var(--text-dim)">Unchanged. Geometry-based.</td><td><span class="b b-done">Keep</span></td></tr>
      <tr><td style="color:var(--green);font-size:10px">NEW</td><td class="fn-n">wind_geometry_interaction</td><td><span class="b b-new">From M30B — wind vs track orientation</span></td></tr>
      <tr><td style="color:var(--green);font-size:10px">NEW</td><td class="fn-n">track_wind_exposure_index</td><td><span class="b b-new">From M30B — track-specific wind exposure</span></td></tr>
      <tr><td style="color:var(--green);font-size:10px">NEW</td><td class="fn-n">geometry_demand_wadj</td><td><span class="b b-new">GeomDemand × surface_state interaction</span></td></tr>
    </tbody>
  </table>
</div>

<div class="mc">
  <div class="mc-hdr">
    <div class="mc-title" style="color:var(--cyan)">M26 BoxPriors — Rebuild on Wadj Early Splits per Weather Regime <span class="b b-rebuild">Rebuild</span></div>
    <div class="mc-meta">6 raw → 12 (6 wadj + 6 regime-specific)</div>
  </div>
  <div class="code"><span class="cm"># M26 BoxPriors rebuild on wadj_early_speed_lengths</span>
<span class="cm"># Requires: BoxNumber column in M30D parquet (confirm with 00j diagnostic)</span>
<span class="kw">import</span> pandas <span class="kw">as</span> pd; <span class="kw">import</span> numpy <span class="kw">as</span> np

m30 = pd.read_parquet(<span class="str">r"S:\Modelling\Docs\Mick\M30D\FinalPack_CAPFixed\m30d_final_production_feature_pack_v2.parquet"</span>)

<span class="cm"># Box prior: mean wadj_early_speed_lengths by track × box (historical, shift(1))</span>
m30 = m30.sort_values([<span class="str">'trackName'</span>, <span class="str">'BoxNumber'</span>, <span class="str">'RaceDate'</span>])
m30[<span class="str">'TrackBoxPrior_wadj'</span>] = (
    m30.groupby([<span class="str">'trackName'</span>, <span class="str">'BoxNumber'</span>])[<span class="str">'wadj_early_speed_lengths'</span>]
       .expanding().mean().shift(1).reset_index(level=[0,1], drop=True)
)
<span class="cm"># Weather-regime-specific box priors</span>
m30[<span class="str">'weather_regime_cat'</span>] = pd.cut(m30[<span class="str">'weather_regime'</span>], bins=[0,2,4,6], labels=[<span class="str">'fast'</span>,<span class="str">'mod'</span>,<span class="str">'heavy'</span>])
m30[<span class="str">'TrackBoxPrior_wadj_heavy'</span>] = (
    m30[m30[<span class="str">'weather_regime_cat'</span>]==<span class="str">'heavy'</span>].groupby([<span class="str">'trackName'</span>,<span class="str">'BoxNumber'</span>])[<span class="str">'wadj_early_speed_lengths'</span>]
       .expanding().mean().shift(1).reset_index(level=[0,1], drop=True)
)
<span class="cm"># BoxHeatIndex_wadj: relative box advantage vs field mean at track</span>
m30[<span class="str">'field_mean_wadj_early'</span>] = m30.groupby(<span class="str">'RaceId'</span>)[<span class="str">'wadj_early_speed_lengths'</span>].transform(<span class="str">'mean'</span>)
m30[<span class="str">'BoxHeatIndex_wadj'</span>] = m30[<span class="str">'wadj_early_speed_lengths'</span>] - m30[<span class="str">'field_mean_wadj_early'</span>]</div>
  <table class="ft">
    <thead><tr><th>v1.4</th><th>v1.5 Wadj</th><th>Notes</th></tr></thead>
    <tbody>
      <tr><td class="fn">TrackBoxPrior</td><td class="fn-w">TrackBoxPrior_wadj</td><td style="font-size:10px;color:var(--text-dim)">Box win/place prior on wadj_early splits. Rebuild script above.</td></tr>
      <tr><td class="fn">BoxHeatIndex</td><td class="fn-w">BoxHeatIndex_wadj</td><td style="font-size:10px;color:var(--text-dim)">Relative early speed advantage by box at track on wadj basis.</td></tr>
      <tr><td class="fn">BoxPodiumRate</td><td class="fn-w">BoxPodiumRate_wadj</td><td style="font-size:10px;color:var(--text-dim)">Podium rate from wadj-ranked finishes by box.</td></tr>
      <tr><td class="fn">BoxBreakConsistency</td><td class="fn-w">BoxBreakConsistency_wadj</td><td style="font-size:10px;color:var(--text-dim)">CV of wadj_early by box position.</td></tr>
      <tr><td style="color:var(--green);font-size:10px">NEW</td><td class="fn-n">TrackBoxPrior_wadj_heavy</td><td style="font-size:10px;color:var(--text-dim)">Separate heavy-ground box prior (weather_regime&gt;4).</td></tr>
      <tr><td style="color:var(--green);font-size:10px">NEW</td><td class="fn-n">TrackBoxPrior_wadj_fast</td><td style="font-size:10px;color:var(--text-dim)">Separate fast-track box prior (weather_regime&lt;2).</td></tr>
    </tbody>
  </table>
</div>
</div>

<!-- ======================================================= BUILD SCRIPTS -->
<div id="code" class="panel">
<div class="banner banner-pink"><strong>Build order matters.</strong> Run scripts in this sequence: M30 parquets first (already done), then the remaining rebuild scripts below, then the TrueSkill retrain, then the module integration join.</div>

<div class="sec">
  <h2>Master Build Sequence</h2>
  <div class="code"><span class="cm"># ============================================================
# MASTER WADJ UPGRADE BUILD SEQUENCE
# S:\Modelling\Docs\Mick\scripts\
# ============================================================

# 1. ALREADY DONE — Production parquets exist:
#    m30_weather_adjusted_features.parquet (679MB)
#    m30_career_best_features.parquet (96MB)
#    m30_engineered_37_features.parquet (596MB)

# 2. Run marker2 coverage check (M2 LateSpeed gate)
python 00k_check_late_section_coverage.py

# 3. Rebuild M10 TrueSkill on wadj (highest priority)
python 00l_build_trueskill_wadj.py

# 4. Rebuild M7 ChangePointFlag via CUSUM on wadj series
python 00m_build_changepoint_wadj.py

# 5. Rebuild M9 Overvaluation composites on wadj
python 00n_build_overvaluation_wadj.py

# 6. Rebuild M25 SectionalSignatureCluster (k-means on wadj)
python 00o_build_sectional_clusters_wadj.py

# 7. Rebuild M26 BoxPriors on wadj_early splits
python 00p_build_box_priors_wadj.py

# 8. Validate M27 thresholds and rebuild StructuralState
python 00q_validate_structural_state_wadj.py

# 9. Refit FE120 fatigue curves on wadj sectionals
python 00r_refit_fatigue_curves_wadj.py

# 10. Retrain xFin using weather_adjusted_time as target
python 00s_retrain_xfin_wadj.py

# 11. Build M40/M41 Enriched Profile Suite on wadj
python 00t_build_m40_enriched_profiles.py

# 12. Master join — merge all wadj parquets for Heath delivery
python 00u_master_wadj_join_for_heath.py</span></div>
</div>

<div class="sec">
  <h2>00u_master_wadj_join_for_heath.py — Final Delivery Join</h2>
  <div class="code"><span class="cm">"""
Master join script — combines all wadj parquets into the
Heath delivery package. Join key: RunId + DogId + RaceId.
Output: S:\Modelling\Docs\Mick\HEATH_DELIVERY_V15_WADJ.parquet
"""</span>
<span class="kw">import</span> pandas <span class="kw">as</span> pd; <span class="kw">from</span> pathlib <span class="kw">import</span> Path

BASE = Path(<span class="str">r"S:\Modelling\Docs\Mick"</span>)
KEYS = [<span class="str">'RunId'</span>, <span class="str">'DogId'</span>, <span class="str">'RaceId'</span>]

parquets = {
    <span class="str">'m30_core'</span>: BASE/<span class="str">'M30D/FinalPack_CAPFixed/m30d_final_production_feature_pack_v2.parquet'</span>,
    <span class="str">'m30_career'</span>: BASE/<span class="str">'m30_career_best_features.parquet'</span>,
    <span class="str">'m30_eng37'</span>: BASE/<span class="str">'m30_engineered_37_features.parquet'</span>,
    <span class="str">'m10_ts_wadj'</span>: BASE/<span class="str">'m10_wadj_trueskill_features.parquet'</span>,
    <span class="str">'m26_box_wadj'</span>: BASE/<span class="str">'m26_box_priors_wadj.parquet'</span>,
    <span class="str">'m40_profiles'</span>: BASE/<span class="str">'m40_enriched_profiles.parquet'</span>,
    <span class="str">'m41_opponent'</span>: BASE/<span class="str">'m41_opponent_relative.parquet'</span>,
}

<span class="cm"># Load base (m30_core has all RunId/DogId/RaceId rows)</span>
base = pd.read_parquet(parquets[<span class="str">'m30_core'</span>], columns=KEYS + [c <span class="kw">for</span> c <span class="kw">in</span>
       pd.read_parquet(parquets[<span class="str">'m30_core'</span>], columns=[]).columns <span class="kw">if</span> c.startswith(<span class="str">'wadj_'</span>) <span class="kw">or</span>
       c <span class="kw">in</span> [<span class="str">'weather_regime'</span>,<span class="str">'surface_moisture_proxy'</span>,<span class="str">'surface_water_load'</span>,<span class="str">'surface_state'</span>,
             <span class="str">'weather_penalty_seconds'</span>,<span class="str">'forgive_flag'</span>,<span class="str">'sack_flag'</span>,<span class="str">'wx_geom_flag'</span>]])

<span class="kw">for</span> name, path <span class="kw">in</span> list(parquets.items())[1:]:
    <span class="kw">if</span> path.exists():
        df = pd.read_parquet(path)
        <span class="cm"># Drop any columns already in base to avoid duplicates</span>
        new_cols = [c <span class="kw">for</span> c <span class="kw">in</span> df.columns <span class="kw">if</span> c <span class="kw">not</span> <span class="kw">in</span> base.columns <span class="kw">or</span> c <span class="kw">in</span> KEYS]
        base = base.merge(df[new_cols], on=KEYS, how=<span class="str">'left'</span>)
        print(f<span class="str">f"✓ {name}: {len(new_cols)-len(KEYS)} features merged"</span>)
    <span class="kw">else</span>:
        print(f<span class="str">f"⚠ {name}: not found at {path}"</span>)

OUT = BASE/<span class="str">'HEATH_DELIVERY_V15_WADJ.parquet'</span>
base.to_parquet(OUT, index=False)
print(f<span class="str">f"\n✅ HEATH DELIVERY PACKAGE: {len(base):,} rows, {len(base.columns)} columns"</span>)
print(f<span class="str">f"   Saved: {OUT}"</span>)</div>
</div>
</div>
</div>

<script>
function T(id){
  document.querySelectorAll('.panel').forEach(p=>p.classList.remove('active'));
  document.querySelectorAll('.tab').forEach(t=>t.classList.remove('active'));
  document.getElementById(id).classList.add('active');
  event.currentTarget.classList.add('active');
}
</script>
</body>
</html>