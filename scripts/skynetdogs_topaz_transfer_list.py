<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>SkynetDogs Topaz Transfer List v1.5</title>
<style>
:root{--bg:#0f1117;--surface:#181b23;--surface2:#1e2230;--border:#2a2e3b;--text:#e0e4ee;--text-dim:#8891a5;--blue:#4a9eff;--cyan:#22d3ee;--green:#34d399;--amber:#fbbf24;--rose:#fb7185;--violet:#a78bfa;--orange:#fb923c;--lime:#a3e635;--pink:#f472b6;--teal:#2dd4bf;}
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
.b{display:inline-flex;align-items:center;font-size:9px;font-weight:800;text-transform:uppercase;letter-spacing:.8px;padding:2px 7px;border-radius:3px;margin-left:4px;}
.b-50{color:var(--green);background:rgba(52,211,153,.12);border:1px solid rgba(52,211,153,.3);}
.b-red{color:var(--rose);background:rgba(251,113,133,.12);border:1px solid rgba(251,113,133,.3);}
.b-amber{color:var(--amber);background:rgba(251,191,36,.12);border:1px solid rgba(251,191,36,.3);}
.b-blue{color:var(--blue);background:rgba(74,158,255,.12);border:1px solid rgba(74,158,255,.3);}
.b-pink{color:var(--pink);background:rgba(244,114,182,.12);border:1px solid rgba(244,114,182,.3);}
.b-p1{color:var(--blue);background:rgba(74,158,255,.1);border:1px solid rgba(74,158,255,.25);}
.b-p2{color:var(--green);background:rgba(52,211,153,.1);border:1px solid rgba(52,211,153,.25);}
/* Feature tables */
.ft{width:100%;border-collapse:collapse;font-size:11.5px;}
.ft th{text-align:left;padding:7px 10px;color:var(--text-dim);font-size:10px;text-transform:uppercase;letter-spacing:.5px;border-bottom:2px solid var(--border);background:var(--surface2);}
.ft td{padding:6px 10px;border-bottom:1px solid rgba(42,46,59,.5);vertical-align:top;}
.ft tr:hover td{background:rgba(74,158,255,.03);}
.fn{font-family:'JetBrains Mono','Fira Code',monospace;font-size:10.5px;color:var(--blue);}
.fn-w{font-family:'JetBrains Mono','Fira Code',monospace;font-size:10.5px;color:var(--pink);}
.fn-g{font-family:'JetBrains Mono','Fira Code',monospace;font-size:10.5px;color:var(--green);}
.priority{font-size:11px;font-weight:700;padding:2px 7px;border-radius:4px;}
.p-crit{background:rgba(251,113,133,.15);color:var(--rose);}
.p-high{background:rgba(251,191,36,.15);color:var(--amber);}
.p-med{background:rgba(74,158,255,.15);color:var(--blue);}
.p-low{background:rgba(139,148,167,.15);color:var(--text-dim);}
/* Equity badge */
.eq{font-size:10px;font-weight:700;padding:2px 8px;border-radius:3px;}
.eq-50{background:rgba(52,211,153,.1);color:var(--green);border:1px solid rgba(52,211,153,.25);}
.eq-red{background:rgba(251,113,133,.1);color:var(--rose);border:1px solid rgba(251,113,133,.25);}
/* Module block */
.mb{background:var(--surface);border:1px solid var(--border);border-radius:10px;padding:18px 22px;margin-bottom:14px;}
.mb-hdr{display:flex;align-items:center;justify-content:space-between;margin-bottom:12px;flex-wrap:wrap;gap:8px;}
.mb-title{font-size:14px;font-weight:700;display:flex;align-items:center;flex-wrap:wrap;gap:6px;}
.mb-meta{font-size:11px;color:var(--text-dim);}
/* Stats bar */
.stats{display:flex;gap:10px;flex-wrap:wrap;margin-bottom:20px;}
.stat{background:var(--surface);border:1px solid var(--border);border-radius:8px;padding:10px 14px;}
.stat .v{font-size:22px;font-weight:700;}
.stat .l{font-size:10px;text-transform:uppercase;letter-spacing:.7px;color:var(--text-dim);margin-top:2px;}
/* Banner */
.banner{border-radius:8px;padding:14px 18px;margin-bottom:20px;font-size:12px;line-height:1.7;}
.b-green{background:rgba(52,211,153,.06);border:1px solid rgba(52,211,153,.25);}
.b-blue{background:rgba(74,158,255,.06);border:1px solid rgba(74,158,255,.25);}
.b-amber{background:rgba(251,191,36,.06);border:1px solid rgba(251,191,36,.25);}
.b-rose{background:rgba(251,113,133,.06);border:1px solid rgba(251,113,133,.25);}
/* Coverage bar */
.cb{background:var(--surface2);border-radius:3px;height:5px;width:80px;display:inline-block;vertical-align:middle;margin-left:6px;}
.cb-inner{height:5px;border-radius:3px;}
/* Section */
.sec{margin-top:20px;background:var(--surface);border:1px solid var(--border);border-radius:10px;padding:18px 22px;}
.sec h2{font-size:14px;font-weight:700;margin-bottom:12px;}
/* Uplift ranking */
.uplift-row{display:flex;align-items:center;gap:10px;padding:8px 12px;border-radius:6px;margin-bottom:6px;background:var(--surface2);border:1px solid var(--border);}
.uplift-rank{font-size:18px;font-weight:700;width:28px;text-align:center;}
.uplift-body{flex:1;}
.uplift-name{font-size:13px;font-weight:600;}
.uplift-desc{font-size:11px;color:var(--text-dim);}
.uplift-score{font-size:13px;font-weight:700;text-align:right;}
</style>
</head>
<body>
<h1>Topaz Transfer List — Non-PlusEV IP Extraction</h1>
<p class="sub">All Topaz/public-data features &mdash; 50/50 equity, full transfer to Heath v1.5 &mdash; ranked by expected uplift</p>

<div class="tabs">
  <div class="tab active" onclick="T('overview')">Uplift Rankings</div>
  <div class="tab" onclick="T('speed')">Speed & Ratings</div>
  <div class="tab" onclick="T('trueskill')">TrueSkill Stack</div>
  <div class="tab" onclick="T('physics')">Track Physics</div>
  <div class="tab" onclick="T('behaviour')">Behaviour & Form</div>
  <div class="tab" onclick="T('context')">Context & Pace</div>
  <div class="tab" onclick="T('weather')">Weather Stack</div>
  <div class="tab" onclick="T('equity')">Equity Register</div>
</div>

<!-- ======================================================= UPLIFT RANKINGS -->
<div id="overview" class="panel active">

<div class="stats">
  <div class="stat"><div class="v" style="color:var(--green)">991</div><div class="l">Topaz Features</div></div>
  <div class="stat"><div class="v" style="color:var(--blue)">450</div><div class="l">Already in v1.4</div></div>
  <div class="stat"><div class="v" style="color:var(--amber)">541</div><div class="l">To Transfer</div></div>
  <div class="stat"><div class="v" style="color:var(--green)">50/50</div><div class="l">Equity Split</div></div>
  <div class="stat"><div class="v" style="color:var(--pink)">150</div><div class="l">Wadj (M30) New</div></div>
</div>

<div class="banner b-green">
  <strong style="color:var(--green)">Equity rule:</strong> All features derived from Topaz data or publicly available data (track geometry from surveys, weather, TrueSkill computed from Topaz race results) carry the <strong>50/50 Michael + Heath equity split</strong>. Features requiring PlusEV proprietary data carry a reduced equity. This register documents only the Topaz/public stack — the full 50/50 IP to be transferred to Heath.
</div>

<h2 style="font-size:15px;margin-bottom:14px;">Top 20 Uplift Modules — Ranked by Expected Model Impact</h2>

<div class="uplift-row" style="border-color:rgba(251,113,133,.4)">
  <div class="uplift-rank" style="color:var(--rose)">1</div>
  <div class="uplift-body">
    <div class="uplift-name">M10_WADJ — Weather-Adjusted TrueSkill <span class="b b-pink">wadj</span></div>
    <div class="uplift-desc">ts_mu_rank currently AUC 0.6648 (#1 feature). Retrain on wadj_overall removes condition contamination — dogs on Heavy8 vs Good4 correctly separated. Expected ts_mu_rank_wadj AUC → 0.68–0.70.</div>
  </div>
  <div class="uplift-score" style="color:var(--rose)">+0.015–0.035<br><small style="color:var(--text-dim)">AUC gain</small></div>
</div>

<div class="uplift-row" style="border-color:rgba(244,114,182,.4)">
  <div class="uplift-rank" style="color:var(--pink)">2</div>
  <div class="uplift-body">
    <div class="uplift-name">M30D — Core Weather-Adjusted Speed Stack <span class="b b-pink">wadj</span></div>
    <div class="uplift-desc">wadj_overall_speed_lengths, wadj_early_speed_lengths, wadj_late_speed_lengths replacing raw M1/M2/M3. All condition noise removed from every speed rating in the Base model.</div>
  </div>
  <div class="uplift-score" style="color:var(--pink)">+0.010–0.020<br><small style="color:var(--text-dim)">AUC gain</small></div>
</div>

<div class="uplift-row" style="border-color:rgba(251,191,36,.4)">
  <div class="uplift-rank" style="color:var(--amber)">3</div>
  <div class="uplift-body">
    <div class="uplift-name">M30 37 Engineered Features — Rolling Wadj Suite</div>
    <div class="uplift-desc">The complete rolling/trajectory/pace/form stack on wadj splits. Replaces all current M1–M5 rolling features. EMA3/5, mean10, best10, consistency, trajectory, pace symmetry, energy entropy — all on adjusted times.</div>
  </div>
  <div class="uplift-score" style="color:var(--amber)">+0.008–0.015<br><small style="color:var(--text-dim)">AUC gain</small></div>
</div>

<div class="uplift-row" style="border-color:rgba(74,158,255,.4)">
  <div class="uplift-rank" style="color:var(--blue)">4</div>
  <div class="uplift-body">
    <div class="uplift-name">M41I — Market Disagreement (wadj model vs BSP)</div>
    <div class="uplift-desc">BSP implied probability vs wadj-adjusted model probability delta. When model says dog is significantly better/worse than market price, this is directly actionable edge. Top T3 feature.</div>
  </div>
  <div class="uplift-score" style="color:var(--blue)">High edge<br><small style="color:var(--text-dim)">T3 layer</small></div>
</div>

<div class="uplift-row">
  <div class="uplift-rank" style="color:var(--green)">5</div>
  <div class="uplift-body">
    <div class="uplift-name">M30F — Forgive/Sack/wx_geom Flags</div>
    <div class="uplift-desc">forgive_flag (heavy last → fast today), sack_flag (fast last → heavy today), wx_geom_flag (wind aligns with geometry). These are directly actionable betting edge signals — the market systematically misprices them.</div>
  </div>
  <div class="uplift-score" style="color:var(--green)">Direct edge<br><small style="color:var(--text-dim)">Betting signal</small></div>
</div>

<div class="uplift-row">
  <div class="uplift-rank" style="color:var(--green)">6</div>
  <div class="uplift-body">
    <div class="uplift-name">M40G/J — Form Cycle Profile + Archetype Composites</div>
    <div class="uplift-desc">Career stage indicator, form cycle phase (ascending/peak/declining), lifetime peak proximity, archetype composite scores. Dogs near peak on wadj basis combined with archetype identity.</div>
  </div>
  <div class="uplift-score" style="color:var(--green)">+0.005–0.012</div>
</div>

<div class="uplift-row">
  <div class="uplift-rank" style="color:var(--violet)">7</div>
  <div class="uplift-body">
    <div class="uplift-name">M10 TrueSkill Track-Specific + Surface-Specific</div>
    <div class="uplift-desc">ts_mu_wadj_at_track and ts_mu_wadj_on_surface — dogs that specialise in certain tracks or surface types correctly rated higher in those contexts. No raw equivalent exists.</div>
  </div>
  <div class="uplift-score" style="color:var(--violet)">+0.004–0.010</div>
</div>

<div class="uplift-row">
  <div class="uplift-rank" style="color:var(--cyan)">8</div>
  <div class="uplift-body">
    <div class="uplift-name">M26 BoxPriors Wadj + Weather-Regime-Specific</div>
    <div class="uplift-desc">Box priors on wadj_early splits, plus separate heavy-ground and fast-track box priors. Box bias changes significantly between conditions — this separates true box preference from condition coincidence.</div>
  </div>
  <div class="uplift-score" style="color:var(--cyan)">+0.003–0.008</div>
</div>

<div class="uplift-row">
  <div class="uplift-rank" style="color:var(--teal)">9</div>
  <div class="uplift-body">
    <div class="uplift-name">FE94–119 Pace/Deceleration/Cornering Suite</div>
    <div class="uplift-desc">26 new features: deceleration curves on wadj splits, cornering speed profiles from proprietary geometry, pace differential vs race average, early-fast-fade detection index.</div>
  </div>
  <div class="uplift-score" style="color:var(--teal)">+0.003–0.007</div>
</div>

<div class="uplift-row">
  <div class="uplift-rank" style="color:var(--lime)">10</div>
  <div class="uplift-body">
    <div class="uplift-name">M30E — Dog Wet Track Win Rate + Condition Specialty</div>
    <div class="uplift-desc">Historical win rate in heavy conditions (surface_moisture_proxy &gt;0.5), condition specialty score (delta between wet and fast performance). Dogs with genuine wet-track specialisation identified.</div>
  </div>
  <div class="uplift-score" style="color:var(--lime)">+0.002–0.006</div>
</div>

<div class="uplift-row">
  <div class="uplift-rank" style="color:var(--orange)">11</div>
  <div class="uplift-body">
    <div class="uplift-name">M25 SectionalSignatureCluster — Wadj K-means Reclassification</div>
    <div class="uplift-desc">Current clusters trained on raw sectionals. Reclassification on wadj early+late feature space produces condition-agnostic pace archetypes. Front-runner vs closer identification cleaned of condition noise.</div>
  </div>
  <div class="uplift-score" style="color:var(--orange)">+0.002–0.005</div>
</div>

<div class="uplift-row">
  <div class="uplift-rank" style="color:var(--blue)">12</div>
  <div class="uplift-body">
    <div class="uplift-name">M41A/B — Opponent Rank + Energy Budget on Wadj</div>
    <div class="uplift-desc">wadj_overall_z vs field, wadj_early_z vs field. Each dog's pace dimension relative to current field, adjusted for conditions. Pace conflict scores. T3 inputs.</div>
  </div>
  <div class="uplift-score" style="color:var(--blue)">+0.002–0.005</div>
</div>

<div class="uplift-row">
  <div class="uplift-rank" style="color:var(--text-dim)">13</div>
  <div class="uplift-body">
    <div class="uplift-name">M7 ChangePointFlag — CUSUM on Wadj Rolling Series</div>
    <div class="uplift-desc">Structural break detection on wadj_overall_ema5 series. Identifies dogs whose form has genuinely shifted, not just changed due to conditions.</div>
  </div>
  <div class="uplift-score" style="color:var(--text-dim)">+0.001–0.004</div>
</div>

<div class="uplift-row">
  <div class="uplift-rank" style="color:var(--text-dim)">14</div>
  <div class="uplift-body">
    <div class="uplift-name">M24 FirstStarter — Trainer Priors (TrainerId + Bayesian Shrinkage)</div>
    <div class="uplift-desc">Rebuild trainer debut win rate using TrainerId (not TrainerName) + Bayesian shrinkage for sparse trainers. Removes noise from low-sample-size trainer estimates.</div>
  </div>
  <div class="uplift-score" style="color:var(--text-dim)">+0.001–0.003</div>
</div>

<div class="uplift-row">
  <div class="uplift-rank" style="color:var(--text-dim)">15</div>
  <div class="uplift-body">
    <div class="uplift-name">M30B Wind/Geometry Interactions (M13 Enhancement)</div>
    <div class="uplift-desc">Wind direction vs track orientation, headwind/tailwind component per race, track-specific wind exposure index. Small but consistent edge for exposed tracks.</div>
  </div>
  <div class="uplift-score" style="color:var(--text-dim)">+0.001–0.003</div>
</div>
</div>

<!-- ======================================================= SPEED & RATINGS -->
<div id="speed" class="panel">
<div class="banner b-green">All speed features below are derived from Topaz race data (firstSplitTime, resultTime) run through the M30D weather physics engine. Full 50/50 equity. The three M30 production parquets contain all of these.</div>

<div class="mb">
  <div class="mb-hdr">
    <div class="mb-title" style="color:var(--pink)">M30D Core Wadj Speed Outputs <span class="b b-50">50/50 equity</span> <span class="b b-p1">Phase 2</span></div>
    <div class="mb-meta">18 features &bull; m30_weather_adjusted_features.parquet</div>
  </div>
  <table class="ft">
    <thead><tr><th>Feature</th><th>Type</th><th>Key Signal</th><th>Model Target</th></tr></thead>
    <tbody>
      <tr><td class="fn-w">wadj_overall_speed_lengths</td><td>cont, race-rel</td><td>Core adjusted overall rating. Replaces OverallSpeedLengths.</td><td>Base + All Specialists</td></tr>
      <tr><td class="fn-w">wadj_early_speed_lengths</td><td>cont, race-rel</td><td>Adjusted first split. Replaces EarlySpeedLengths.</td><td>Base + Behaviour</td></tr>
      <tr><td class="fn-w">wadj_late_speed_lengths</td><td>cont, race-rel</td><td>Adjusted late split. Replaces LateSpeedLengths.</td><td>Base + Behaviour</td></tr>
      <tr><td class="fn-w">weather_penalty_seconds</td><td>cont, race-level</td><td>Total time penalty for this race. High = heavy conditions.</td><td>Context Specialist</td></tr>
      <tr><td class="fn-w">weather_regime</td><td>cont (0–6), race-level</td><td>6-category physics regime. Replaces Fast/Good/Dead/Slow.</td><td>Context Specialist</td></tr>
      <tr><td class="fn-w">surface_moisture_proxy</td><td>cont (0–1)</td><td>Physics-based moisture. Far more granular than condition codes.</td><td>Context Specialist</td></tr>
      <tr><td class="fn-w">surface_water_load</td><td>cont</td><td>Cumulative rainfall load. Higher = more adverse for early speed.</td><td>Context Specialist</td></tr>
      <tr><td class="fn-w">surface_state</td><td>cat (6 levels)</td><td>Derived surface classification from physics engine.</td><td>Context Specialist</td></tr>
    </tbody>
  </table>
</div>

<div class="mb">
  <div class="mb-hdr">
    <div class="mb-title" style="color:var(--pink)">M30 37 Engineered Rolling Features <span class="b b-50">50/50 equity</span> <span class="b b-p1">Phase 2</span></div>
    <div class="mb-meta">37 features &bull; m30_engineered_37_features.parquet</div>
  </div>
  <table class="ft">
    <thead><tr><th>Feature Group</th><th>Features</th><th>Replaces</th><th>Model Target</th></tr></thead>
    <tbody>
      <tr><td style="font-weight:600;color:var(--pink)">Overall rolling</td><td class="fn-w" style="font-size:10px">ema3, ema5, mean10, best10, std10, consistency, improvement_slope, short_term_trend, trend_acceleration, volatility, volatility_regime</td><td class="fn" style="font-size:10px">M3 OverallSpeed (7 feat)</td><td>Base model</td></tr>
      <tr><td style="font-weight:600;color:var(--pink)">Early rolling</td><td class="fn-w" style="font-size:10px">ema3, ema5, mean10, best10, std10, consistency, at_track_ema5, at_distance_ema5</td><td class="fn" style="font-size:10px">M1 EarlySpeed (7 feat)</td><td>Base model</td></tr>
      <tr><td style="font-weight:600;color:var(--pink)">Late rolling</td><td class="fn-w" style="font-size:10px">ema3, ema5, mean10, best10, std10, consistency</td><td class="fn" style="font-size:10px">M2 LateSpeed (7 feat)</td><td>Base model</td></tr>
      <tr><td style="font-weight:600;color:var(--pink)">Form on wadj</td><td class="fn-w" style="font-size:10px">win_rate_l10, place_rate_l10, severity_consistency, bounce_risk, peak_effort_carryover</td><td class="fn" style="font-size:10px">M4/M5 (partial)</td><td>Behaviour Specialist</td></tr>
      <tr><td style="font-weight:600;color:var(--pink)">Pace/energy</td><td class="fn-w" style="font-size:10px">early_late_balance, pace_symmetry, energy_distribution, lead_hold_score</td><td class="fn" style="font-size:10px">M25 (partial)</td><td>Context Specialist</td></tr>
      <tr><td style="font-weight:600;color:var(--pink)">Track/distance</td><td class="fn-w" style="font-size:10px">at_track_ema5, at_track_best, at_distance_ema5, at_distance_best</td><td style="color:var(--green);font-size:10px">NEW — no raw equivalent</td><td>Base model</td></tr>
    </tbody>
  </table>
</div>

<div class="mb">
  <div class="mb-hdr">
    <div class="mb-title" style="color:var(--cyan)">M30 Career Best Features <span class="b b-50">50/50 equity</span> <span class="b b-p1">Phase 2</span></div>
    <div class="mb-meta">6 features &bull; m30_career_best_features.parquet</div>
  </div>
  <table class="ft">
    <thead><tr><th>Feature</th><th>Description</th><th>Model Target</th></tr></thead>
    <tbody>
      <tr><td class="fn-w">career_best_wadj_overall</td><td style="font-size:11px;color:var(--text-dim)">Lifetime best wadj_overall_speed_lengths (pre-race, shift(1))</td><td>Base model</td></tr>
      <tr><td class="fn-w">career_best_wadj_early</td><td style="font-size:11px;color:var(--text-dim)">Lifetime best wadj_early_speed_lengths</td><td>Base model</td></tr>
      <tr><td class="fn-w">career_best_wadj_late</td><td style="font-size:11px;color:var(--text-dim)">Lifetime best wadj_late_speed_lengths</td><td>Base model</td></tr>
      <tr><td class="fn-w">career_best_wadj_at_track</td><td style="font-size:11px;color:var(--text-dim)">Best wadj performance at this specific track</td><td>Base model</td></tr>
      <tr><td class="fn-w">career_best_wadj_at_distance</td><td style="font-size:11px;color:var(--text-dim)">Best wadj performance at this specific distance</td><td>Base model</td></tr>
      <tr><td class="fn-w">career_best_wadj_overall_z</td><td style="font-size:11px;color:var(--text-dim)">career_best_wadj_overall z-scored within race field</td><td>Base model</td></tr>
    </tbody>
  </table>
</div>
</div>

<!-- ======================================================= TRUESKILL STACK -->
<div id="trueskill" class="panel">
<div class="banner b-blue">
  All TrueSkill features are computed from Topaz race results (dogId, finishing order, meetingDate, raceId). They are public-data derived. Full 50/50 equity. The retrain on wadj_overall_speed_lengths uses the same Topaz data plus M30D weather adjustment — still full equity.
</div>

<div class="mb">
  <div class="mb-hdr">
    <div class="mb-title" style="color:var(--blue)">M10 TrueSkill v1.4 (Already Transferred) <span class="b b-50">50/50 equity</span> <span class="b b-p1">In v1.4</span></div>
    <div class="mb-meta">12 features &bull; already in Heath model</div>
  </div>
  <table class="ft">
    <thead><tr><th>Feature</th><th>v1.4 AUC</th><th>Notes</th></tr></thead>
    <tbody>
      <tr><td class="fn">ts_mu</td><td>—</td><td style="font-size:10px;color:var(--text-dim)">Raw. Already in model.</td></tr>
      <tr><td class="fn">ts_sigma</td><td>—</td><td style="font-size:10px;color:var(--text-dim)">Raw uncertainty. Already in model.</td></tr>
      <tr><td class="fn">ts_mu_rank</td><td><strong style="color:var(--rose)">0.6648 (#1)</strong></td><td style="font-size:10px;color:var(--text-dim)">Top feature. Retrain on wadj is priority 1.</td></tr>
      <tr><td class="fn">ts_mu_z</td><td><strong style="color:var(--rose)">0.6612 (#2)</strong></td><td style="font-size:10px;color:var(--text-dim)">Second top feature.</td></tr>
      <tr><td class="fn">ts_exposure</td><td>—</td><td style="font-size:10px;color:var(--text-dim)">In model.</td></tr>
      <tr><td class="fn">ts_false_favourite_flag</td><td>—</td><td style="font-size:10px;color:var(--text-dim)">In model.</td></tr>
      <tr><td class="fn">ts_breakout_flag</td><td>—</td><td style="font-size:10px;color:var(--text-dim)">In model.</td></tr>
    </tbody>
  </table>
</div>

<div class="mb">
  <div class="mb-hdr">
    <div class="mb-title" style="color:var(--pink)">M10_WADJ TrueSkill (New — Retrain Required) <span class="b b-50">50/50 equity</span> <span class="b b-p1">Phase 2</span></div>
    <div class="mb-meta">12 wadj features + 3 new = 15 total</div>
  </div>
  <table class="ft">
    <thead><tr><th>Feature</th><th>Wadj Upgrade</th><th>Expected Impact</th><th>Status</th></tr></thead>
    <tbody>
      <tr><td class="fn-w">ts_mu_wadj</td><td style="font-size:10px;color:var(--text-dim)">Retrain using wadj_overall_speed_lengths as ranking signal</td><td style="font-size:10px;color:var(--green)">Fundamental improvement</td><td><span class="b b-red">Retrain needed</span></td></tr>
      <tr><td class="fn-w">ts_sigma_wadj</td><td style="font-size:10px;color:var(--text-dim)">Sigma tighter — genuine uncertainty only</td><td style="font-size:10px;color:var(--green)">More reliable uncertainty</td><td><span class="b b-red">Retrain needed</span></td></tr>
      <tr><td class="fn-w">ts_mu_rank_wadj</td><td style="font-size:10px;color:var(--text-dim)">Top feature upgraded. Expected AUC 0.68–0.70.</td><td style="font-size:10px;color:var(--rose)">+0.015–0.035 AUC</td><td><span class="b b-red">Priority 1</span></td></tr>
      <tr><td class="fn-w">ts_mu_z_wadj</td><td style="font-size:10px;color:var(--text-dim)">#2 feature upgraded</td><td style="font-size:10px;color:var(--rose)">+0.015–0.030 AUC</td><td><span class="b b-red">Priority 1</span></td></tr>
      <tr><td class="fn-w">ts_exposure_wadj</td><td style="font-size:10px;color:var(--text-dim)">On wadj basis</td><td>—</td><td><span class="b b-red">Retrain</span></td></tr>
      <tr><td class="fn-w">ts_chaos_adjusted_mu_wadj</td><td style="font-size:10px;color:var(--text-dim)">Chaos-adjusted mu on clean wadj series</td><td>—</td><td><span class="b b-red">Retrain</span></td></tr>
      <tr><td class="fn-g">ts_mu_wadj_at_track</td><td style="font-size:10px;color:var(--text-dim)">NEW: Track-specific TrueSkill estimate</td><td style="font-size:10px;color:var(--green)">+0.004–0.010</td><td><span class="b b-amber">Build new</span></td></tr>
      <tr><td class="fn-g">ts_mu_wadj_on_surface</td><td style="font-size:10px;color:var(--text-dim)">NEW: Surface-grouped (fast vs wet regime)</td><td style="font-size:10px;color:var(--green)">+0.003–0.008</td><td><span class="b b-amber">Build new</span></td></tr>
      <tr><td class="fn-g">ts_mu_wadj_trend</td><td style="font-size:10px;color:var(--text-dim)">NEW: Direction of mu change on wadj series</td><td style="font-size:10px;color:var(--green)">+0.002–0.006</td><td><span class="b b-amber">Build new</span></td></tr>
    </tbody>
  </table>
</div>
</div>

<!-- ======================================================= PHYSICS -->
<div id="physics" class="panel">
<div class="banner b-blue">Track physics features are derived from Michael's proprietary surveyed track measurements (track orientation degrees, radius, width, runup distances) plus Topaz race data. These are 50/50 equity — proprietary geometry data collected by Michael is his IP, combined with Heath's model architecture.</div>

<div class="mb">
  <div class="mb-hdr">
    <div class="mb-title" style="color:var(--cyan)">M13 TrackPhysics — Already Transferred + Enhancements <span class="b b-50">50/50 equity</span></div>
    <div class="mb-meta">7 in v1.4 + 3 new from M30B</div>
  </div>
  <table class="ft">
    <thead><tr><th>Feature</th><th>Source</th><th>Status</th><th>Notes</th></tr></thead>
    <tbody>
      <tr><td class="fn">RunToFirstTurn</td><td style="font-size:10px">Proprietary survey data</td><td><span class="b b-blue">In v1.4</span></td><td style="font-size:10px;color:var(--text-dim)">True measured distance from boxes to first turn marker.</td></tr>
      <tr><td class="fn">RunupRatio</td><td style="font-size:10px">Proprietary survey</td><td><span class="b b-blue">In v1.4</span></td><td style="font-size:10px;color:var(--text-dim)">Run-to-turn / race distance. Key for box advantage.</td></tr>
      <tr><td class="fn">TurnSeverity</td><td style="font-size:10px">Proprietary survey (turn radius)</td><td><span class="b b-blue">In v1.4 (Context)</span></td><td style="font-size:10px;color:var(--text-dim)">1/radius. Tight turns = strong inside advantage.</td></tr>
      <tr><td class="fn">GeomDemand</td><td style="font-size:10px">Computed from survey</td><td><span class="b b-blue">In v1.4</span></td><td style="font-size:10px;color:var(--text-dim)">Overall geometry demand index.</td></tr>
      <tr><td class="fn">IsStraightTrack</td><td style="font-size:10px">Survey binary</td><td><span class="b b-blue">In v1.4</span></td><td style="font-size:10px;color:var(--text-dim)">Straight tracks neutralise box/geometry effects.</td></tr>
      <tr><td class="fn-g">wind_geometry_interaction</td><td style="font-size:10px">M30B — track orientation + wind</td><td><span class="b b-amber">Phase 2 new</span></td><td style="font-size:10px;color:var(--text-dim)">Wind direction vs measured track orientation degrees.</td></tr>
      <tr><td class="fn-g">track_wind_exposure_index</td><td style="font-size:10px">M30B</td><td><span class="b b-amber">Phase 2 new</span></td><td style="font-size:10px;color:var(--text-dim)">Track-specific wind exposure from survey geometry.</td></tr>
      <tr><td class="fn-g">geometry_demand_wadj</td><td style="font-size:10px">GeomDemand × surface_state</td><td><span class="b b-amber">Phase 2 new</span></td><td style="font-size:10px;color:var(--text-dim)">Geometry demand amplified/dampened by surface physics.</td></tr>
    </tbody>
  </table>
</div>

<div class="mb">
  <div class="mb-hdr">
    <div class="mb-title" style="color:var(--cyan)">M14 BoxDynamics — Already Transferred <span class="b b-50">50/50 equity</span></div>
    <div class="mb-meta">10 features — in v1.4</div>
  </div>
  <table class="ft">
    <thead><tr><th>Feature</th><th>Notes</th></tr></thead>
    <tbody>
      <tr><td class="fn">BoxInsideFlag / BoxMiddleFlag / BoxWideFlag</td><td style="font-size:10px;color:var(--text-dim)">Binary position flags. In v1.4.</td></tr>
      <tr><td class="fn">BoxClearanceProbability</td><td style="font-size:10px;color:var(--text-dim)">Physics-derived clearance prob. In v1.4.</td></tr>
      <tr><td class="fn">BoxRunupAlignment</td><td style="font-size:10px;color:var(--text-dim)">How well this box aligns with the runup advantage. In v1.4.</td></tr>
      <tr><td class="fn">InsideSqueezeRisk / OutsideSweepRisk</td><td style="font-size:10px;color:var(--text-dim)">Sparse. In v1.4.</td></tr>
      <tr><td class="fn">ExpectedInsidePathPenalty / ExpectedOutsidePathPenalty</td><td style="font-size:10px;color:var(--text-dim)">Path penalty estimates. In v1.4.</td></tr>
    </tbody>
  </table>
</div>

<div class="mb">
  <div class="mb-hdr">
    <div class="mb-title" style="color:var(--cyan)">M26 BoxPriors — Wadj Rebuild <span class="b b-50">50/50 equity</span> <span class="b b-p1">Phase 2</span></div>
    <div class="mb-meta">6 raw → 12 wadj + regime-specific</div>
  </div>
  <table class="ft">
    <thead><tr><th>Feature</th><th>Wadj Upgrade</th><th>Status</th></tr></thead>
    <tbody>
      <tr><td class="fn-w">TrackBoxPrior_wadj</td><td style="font-size:10px;color:var(--text-dim)">Box prior on wadj_early_speed_lengths per track×box. Removes condition bias from box advantage estimates.</td><td><span class="b b-red">Rebuild</span></td></tr>
      <tr><td class="fn-w">BoxHeatIndex_wadj</td><td style="font-size:10px;color:var(--text-dim)">Relative box advantage vs field wadj early mean.</td><td><span class="b b-red">Rebuild</span></td></tr>
      <tr><td class="fn-w">BoxPodiumRate_wadj</td><td style="font-size:10px;color:var(--text-dim)">Podium rate from wadj-ranked field by box.</td><td><span class="b b-red">Rebuild</span></td></tr>
      <tr><td class="fn-w">BoxBreakConsistency_wadj</td><td style="font-size:10px;color:var(--text-dim)">CV of wadj_early by box position.</td><td><span class="b b-red">Rebuild</span></td></tr>
      <tr><td class="fn-g">TrackBoxPrior_wadj_heavy</td><td style="font-size:10px;color:var(--text-dim)">NEW: Box prior specifically for heavy-ground races (weather_regime &gt; 4). Box bias changes substantially in wet conditions.</td><td><span class="b b-amber">New</span></td></tr>
      <tr><td class="fn-g">TrackBoxPrior_wadj_fast</td><td style="font-size:10px;color:var(--text-dim)">NEW: Box prior for fast-track races (weather_regime &lt; 2).</td><td><span class="b b-amber">New</span></td></tr>
    </tbody>
  </table>
</div>
</div>

<!-- ======================================================= BEHAVIOUR -->
<div id="behaviour" class="panel">
<div class="banner b-green">All behaviour features are derived from Topaz race history data. 50/50 equity throughout.</div>

<div class="mb">
  <div class="mb-hdr">
    <div class="mb-title" style="color:var(--amber)">M4 BehaviourProfiles — Wadj <span class="b b-50">50/50</span> <span class="b b-p1">Phase 2</span></div>
    <div class="mb-meta">4 raw → 4 wadj</div>
  </div>
  <table class="ft">
    <thead><tr><th>v1.4</th><th>v1.5 Wadj</th><th>Logic</th></tr></thead>
    <tbody>
      <tr><td class="fn">WinConversionRate</td><td class="fn-w">wadj_win_rate_l10</td><td style="font-size:10px;color:var(--text-dim)">Win rate where win = top wadj rank in field. Removes lucky wins on heavy ground.</td></tr>
      <tr><td class="fn">RunnerUpIndex</td><td class="fn-w">wadj_place_rate_l10</td><td style="font-size:10px;color:var(--text-dim)">Place rate on wadj-ranked field. Ready in m30_engineered_37.</td></tr>
      <tr><td class="fn">RunnerUpShareOfPlaces</td><td class="fn-w">wadj_runnerup_share</td><td style="font-size:10px;color:var(--text-dim)">place_rate / win_rate on wadj. Identifies dogs who place but don't win.</td></tr>
      <tr><td class="fn">WinScarcityIndex</td><td class="fn-w">wadj_win_scarcity</td><td style="font-size:10px;color:var(--text-dim)">(1 - wadj_win_rate) × wadj_overall_ema5_z. High ability, low wins = scarcity.</td></tr>
    </tbody>
  </table>
</div>

<div class="mb">
  <div class="mb-hdr">
    <div class="mb-title" style="color:var(--amber)">M18 FatigueRecovery — Partial Wadj Upgrade <span class="b b-50">50/50</span> <span class="b b-p1">Phase 2</span></div>
    <div class="mb-meta">8 features — 4 ready, 4 need build</div>
  </div>
  <table class="ft">
    <thead><tr><th>Feature</th><th>Status</th><th>Source</th></tr></thead>
    <tbody>
      <tr><td class="fn-w">wadj_peak_effort_carryover</td><td><span class="b b-blue">Ready</span></td><td style="font-size:10px">m30_engineered_37</td></tr>
      <tr><td class="fn-w">wadj_bounce_risk</td><td><span class="b b-blue">Ready</span></td><td style="font-size:10px">m30_engineered_37</td></tr>
      <tr><td class="fn-w">wadj_freshness_rebound</td><td><span class="b b-blue">Ready</span></td><td style="font-size:10px">m30_engineered_37 (FreshnessRebound)</td></tr>
      <tr><td class="fn-w">FatigueRiskIndex_wadj</td><td><span class="b b-blue">Ready</span></td><td style="font-size:10px">Derived from wadj_peak_effort_carryover</td></tr>
      <tr><td class="fn-w">RecoveryHalfLifeEstimate_wadj</td><td><span class="b b-red">Build (FE120)</span></td><td style="font-size:10px">Requires FE120 fatigue curve refit on wadj</td></tr>
      <tr><td class="fn-w">OptimalRestWindowScore_wadj</td><td><span class="b b-amber">Build</span></td><td style="font-size:10px">Rebuild from wadj rolling outputs</td></tr>
      <tr><td class="fn-w">CompressedSchedulePenalty_wadj</td><td><span class="b b-amber">Build</span></td><td style="font-size:10px">days_between × (wadj_ema3 - wadj_ema5)</td></tr>
      <tr><td class="fn-w">RestMismatchPenalty_wadj</td><td><span class="b b-amber">Build</span></td><td style="font-size:10px">days_break × forgive_flag × wadj_consistency</td></tr>
    </tbody>
  </table>
</div>

<div class="mb">
  <div class="mb-hdr">
    <div class="mb-title" style="color:var(--amber)">M40G Form Cycle Profile (NEW) <span class="b b-50">50/50</span> <span class="b b-p1">Phase 2</span></div>
    <div class="mb-meta">12 new features — all from Topaz data</div>
  </div>
  <table class="ft">
    <thead><tr><th>Feature</th><th>Derivation</th></tr></thead>
    <tbody>
      <tr><td class="fn-g">career_stage_indicator</td><td style="font-size:10px;color:var(--text-dim)">Career run count bucket: debut/developing/prime/veteran. From Topaz start count.</td></tr>
      <tr><td class="fn-g">form_cycle_phase</td><td style="font-size:10px;color:var(--text-dim)">Ascending/peak/declining from wadj_improvement_slope direction + magnitude.</td></tr>
      <tr><td class="fn-g">lifetime_peak_wadj</td><td style="font-size:10px;color:var(--text-dim)">Lifetime best wadj_overall (pre-race, shift(1)). From m30_career_best.</td></tr>
      <tr><td class="fn-g">career_best_proximity_index</td><td style="font-size:10px;color:var(--text-dim)">wadj_overall_ema5 / lifetime_peak_wadj. Near 1.0 = at peak. Key signal.</td></tr>
      <tr><td class="fn-g">peak_proximity_z</td><td style="font-size:10px;color:var(--text-dim)">career_best_proximity_index z-scored vs field.</td></tr>
      <tr><td class="fn-g">age_at_race</td><td style="font-size:10px;color:var(--text-dim)">Age in days at race date from Topaz birth date.</td></tr>
      <tr><td class="fn-g">prime_age_window_flag</td><td style="font-size:10px;color:var(--text-dim)">Flag for typical prime performance window (track × distance specific).</td></tr>
      <tr><td class="fn-g">career_run_count</td><td style="font-size:10px;color:var(--text-dim)">Total career starts pre-race. From Topaz.</td></tr>
    </tbody>
  </table>
</div>
</div>

<!-- ======================================================= CONTEXT -->
<div id="context" class="panel">
<div class="banner b-green">Context features draw on race-level pace dynamics and field composition. All derived from Topaz — 50/50 equity. The M30E/F weather context features add significant new signal.</div>

<div class="mb">
  <div class="mb-hdr">
    <div class="mb-title" style="color:var(--violet)">M30E Dog Condition History (NEW to Context Specialist) <span class="b b-50">50/50</span> <span class="b b-p1">Phase 2</span></div>
    <div class="mb-meta">8 features</div>
  </div>
  <table class="ft">
    <thead><tr><th>Feature</th><th>Derivation</th><th>Why It Matters</th></tr></thead>
    <tbody>
      <tr><td class="fn-w">dog_wet_track_win_rate</td><td style="font-size:10px">Rolling win rate in races where surface_moisture_proxy &gt; 0.5</td><td style="font-size:10px;color:var(--text-dim)">Dogs who genuinely improve in wet conditions (not just happened to win).</td></tr>
      <tr><td class="fn-w">dog_fast_track_win_rate</td><td style="font-size:10px">Rolling win rate in surface_moisture_proxy &lt; 0.2</td><td style="font-size:10px;color:var(--text-dim)">Speed specialists who rely on fast tracks.</td></tr>
      <tr><td class="fn-w">condition_specialty_score</td><td style="font-size:10px">wet_win_rate - fast_win_rate. Positive = wet specialist.</td><td style="font-size:10px;color:var(--text-dim)">Strong signal for surface-specialist dogs the market undervalues.</td></tr>
      <tr><td class="fn-w">condition_specialist_flag</td><td style="font-size:10px">abs(condition_specialty_score) &gt; 0.15</td><td style="font-size:10px;color:var(--text-dim)">Binary flag for strong surface preference.</td></tr>
      <tr><td class="fn-w">best_wadj_on_surface</td><td style="font-size:10px">Best wadj rating grouped by weather_regime bucket</td><td style="font-size:10px;color:var(--text-dim)">Surface-type personal best. Reveals hidden ability in specialist conditions.</td></tr>
      <tr><td class="fn-w">wadj_performance_vs_surface</td><td style="font-size:10px">wadj_overall_ema5 - best_wadj_on_surface</td><td style="font-size:10px;color:var(--text-dim)">How far below surface PB the dog currently is.</td></tr>
    </tbody>
  </table>
</div>

<div class="mb">
  <div class="mb-hdr">
    <div class="mb-title" style="color:var(--violet)">M30F Next-Start Edge Flags (NEW) <span class="b b-50">50/50</span> <span class="b b-p1">Phase 2</span></div>
    <div class="mb-meta">6 features — direct betting edge</div>
  </div>
  <table class="ft">
    <thead><tr><th>Feature</th><th>Logic</th><th>Edge Description</th></tr></thead>
    <tbody>
      <tr><td class="fn-w">forgive_flag</td><td style="font-size:10px">Prior surface_moisture_proxy &gt; 0.5 AND today &lt; 0.3</td><td style="font-size:10px;color:var(--text-dim)">Dog ran on heavy last time, today fast. Market may not have forgiven the heavy run. Form looks bad but wasn't the dog's fault.</td></tr>
      <tr><td class="fn-w">sack_flag</td><td style="font-size:10px">Prior surface_moisture_proxy &lt; 0.2 AND today &gt; 0.5</td><td style="font-size:10px;color:var(--text-dim)">Dog ran great on fast last time, today heavy. Market may be overestimating ability — heavy will hurt. Fade signal.</td></tr>
      <tr><td class="fn-w">wx_geom_flag</td><td style="font-size:10px">Wind direction aligns with track orientation for this box</td><td style="font-size:10px;color:var(--text-dim)">Tailwind for this runner vs headwind for others — small but systematic edge.</td></tr>
      <tr><td class="fn-w">condition_step_up_flag</td><td style="font-size:10px">Today surface_moisture_proxy &gt; prior by &gt;0.3</td><td style="font-size:10px;color:var(--text-dim)">Significantly worse conditions today than last start. Fade signal.</td></tr>
      <tr><td class="fn-w">condition_step_down_flag</td><td style="font-size:10px">Today surface_moisture_proxy &lt; prior by &gt;0.3</td><td style="font-size:10px;color:var(--text-dim)">Better conditions today. Lift signal. Especially powerful for dogs who bombed last time.</td></tr>
      <tr><td class="fn-w">surface_transition_penalty</td><td style="font-size:10px">Magnitude of condition step change × condition_specialty_score</td><td style="font-size:10px;color:var(--text-dim)">Larger for specialist dogs — a wet-ground specialist moving to fast is heavily penalised.</td></tr>
    </tbody>
  </table>
</div>

<div class="mb">
  <div class="mb-hdr">
    <div class="mb-title" style="color:var(--violet)">M41 Opponent-Relative (NEW) <span class="b b-50">50/50</span> <span class="b b-p1">Phase 2</span></div>
    <div class="mb-meta">30 features across 4 sub-modules</div>
  </div>
  <table class="ft">
    <thead><tr><th>Sub-module</th><th>Key Features</th><th>T3 Target</th></tr></thead>
    <tbody>
      <tr><td style="font-weight:600;color:var(--sky)">M41A Opponent Ranks</td><td class="fn-g" style="font-size:10px">wadj_overall_z_vs_field, wadj_early_z_vs_field, wadj_late_z_vs_field, percentile_rank_wadj, field_strength_mean_wadj</td><td style="font-size:10px;color:var(--text-dim)">Replaces M19 with wadj-based field stats. T1 Uncertainty Specialist.</td></tr>
      <tr><td style="font-weight:600;color:var(--sky)">M41B Energy Budget</td><td class="fn-g" style="font-size:10px">energy_budget_vs_field, pace_conflict_score, expected_energy_distribution, early_energy_vs_field, late_energy_vs_field</td><td style="font-size:10px;color:var(--text-dim)">Pace conflict: how many early-speed dogs in field vs this dog. T1 Context Specialist.</td></tr>
      <tr><td style="font-weight:600;color:var(--sky)">M41H Reliability</td><td class="fn-g" style="font-size:10px">wadj_consistency_vs_field, reliability_score, tail_risk_vs_field</td><td style="font-size:10px;color:var(--text-dim)">High ability + high consistency vs field = elite signal. T3 layer.</td></tr>
      <tr><td style="font-weight:600;color:var(--rose)">M41I Market Disagreement</td><td class="fn-g" style="font-size:10px">bsp_vs_wadj_model_delta, market_overvaluation_flag, model_market_direction, bsp_ts_rank_mismatch</td><td style="font-size:10px;color:var(--rose)">HIGHEST EDGE. Direct model-vs-market disagreement. T3 primary input.</td></tr>
    </tbody>
  </table>
</div>
</div>

<!-- ======================================================= WEATHER STACK -->
<div id="weather" class="panel">
<div class="banner b-blue">Complete weather stack delivery summary — what Heath receives in the v1.5 package. All files at <code>S:\Modelling\Docs\Mick\</code>. Join key for all: RunId + DogId + RaceId.</div>

<div class="mb">
  <div class="mb-hdr">
    <div class="mb-title" style="color:var(--pink)">Delivery Package Summary — 3 Production Parquets <span class="b b-50">50/50 equity</span></div>
    <div class="mb-meta">Total: ~1.4GB, 150 wadj features</div>
  </div>
  <table class="ft">
    <thead><tr><th>File</th><th>Size</th><th>Features</th><th>Key Contents</th></tr></thead>
    <tbody>
      <tr>
        <td class="fn-w" style="font-size:10px">M30D/FinalPack_CAPFixed/m30d_final_production_feature_pack_v2.parquet</td>
        <td>679MB</td>
        <td>89</td>
        <td style="font-size:10px;color:var(--text-dim)">wadj_overall/early/late_speed_lengths, weather_penalty_seconds, weather_regime, surface_moisture_proxy, surface_water_load, surface_state, forgive_flag, sack_flag, wx_geom_flag, M30E condition history, M30B wind/geometry interactions. Core for all downstream modules.</td>
      </tr>
      <tr>
        <td class="fn-w" style="font-size:10px">m30_career_best_features.parquet</td>
        <td>96MB</td>
        <td>6</td>
        <td style="font-size:10px;color:var(--text-dim)">career_best_wadj_overall, career_best_wadj_early, career_best_wadj_late, career_best_wadj_at_track, career_best_wadj_at_distance, career_best_wadj_overall_z. All pre-race (shift(1) enforced).</td>
      </tr>
      <tr>
        <td class="fn-w" style="font-size:10px">m30_engineered_37_features.parquet</td>
        <td>596MB</td>
        <td>55</td>
        <td style="font-size:10px;color:var(--text-dim)">Full 37 engineered rolling/trajectory/pace/form features on wadj splits. EMA3/5, mean10, best10, consistency, improvement_slope, short_term_trend, trend_acceleration, volatility_regime, early_late_balance, pace_symmetry, energy_distribution, lead_hold_score, win_rate/place_rate, severity, bounce_risk, peak_effort_carryover, freshness_rebound, track/distance specific series. Leakage-verified: career run counter gate applied, run-0 rows NaN.</td>
      </tr>
    </tbody>
  </table>
</div>

<div class="mb">
  <div class="mb-hdr">
    <div class="mb-title" style="color:var(--pink)">Integration Join Keys &amp; Validation</div>
  </div>
  <table class="ft">
    <thead><tr><th>Check</th><th>Expected Result</th><th>Action if Fail</th></tr></thead>
    <tbody>
      <tr><td style="font-size:11px">Join coverage (RunId+DogId+RaceId)</td><td style="font-size:11px;color:var(--green)">&gt;98% match rate</td><td style="font-size:11px;color:var(--text-dim)">Check Topaz date alignment</td></tr>
      <tr><td style="font-size:11px">wadj_overall_speed_lengths coverage</td><td style="font-size:11px;color:var(--green)">&gt;95% non-null</td><td style="font-size:11px;color:var(--text-dim)">Check M30D split time sources</td></tr>
      <tr><td style="font-size:11px">wadj_early_speed_lengths coverage</td><td style="font-size:11px;color:var(--green)">&gt;90% non-null</td><td style="font-size:11px;color:var(--text-dim)">Check marker1 backfill</td></tr>
      <tr><td style="font-size:11px">wadj_late_speed_lengths coverage</td><td style="font-size:11px;color:var(--amber)">&gt;80% non-null (check)</td><td style="font-size:11px;color:var(--text-dim)">Run 00k_check_late_section_coverage.py</td></tr>
      <tr><td style="font-size:11px">Run-0 rows are NaN (leakage gate)</td><td style="font-size:11px;color:var(--green)">career_run_count=0 → all rolling = NaN</td><td style="font-size:11px;color:var(--text-dim)">Re-apply career counter gate</td></tr>
      <tr><td style="font-size:11px">Rolling features are shift(1)</td><td style="font-size:11px;color:var(--green)">No row where rolling = current race value</td><td style="font-size:11px;color:var(--text-dim)">Re-run leakage audit (58K rows fixed)</td></tr>
    </tbody>
  </table>
</div>
</div>

<!-- ======================================================= EQUITY REGISTER -->
<div id="equity" class="panel">
<div class="banner b-amber">
  <strong style="color:var(--amber)">Equity Framework:</strong> Features built on Topaz data (race results, times, conditions) or publicly available data (track geometry surveys, weather API) = <strong>50/50 Michael + Heath</strong>. Features requiring PlusEV proprietary data (PlusEV-only databases, licensed feeds not available via Topaz) = <strong>reduced equity (to be negotiated)</strong>. This register is the source of truth for the 50/50 claim.
</div>

<table class="ft">
  <thead>
    <tr>
      <th>Module</th>
      <th>Features</th>
      <th>Data Source</th>
      <th>Equity</th>
      <th>Transfer Status</th>
    </tr>
  </thead>
  <tbody>
    <tr><td style="font-weight:600">M1 EarlySpeed (wadj)</td><td>9</td><td style="font-size:10px;color:var(--text-dim)">Topaz firstSplitTime + M30D weather physics</td><td><span class="eq eq-50">50/50</span></td><td><span class="b b-blue">Ready — m30_eng37</span></td></tr>
    <tr><td style="font-weight:600">M2 LateSpeed (wadj)</td><td>7</td><td style="font-size:10px;color:var(--text-dim)">Topaz secondSplitTime + M30D</td><td><span class="eq eq-50">50/50</span></td><td><span class="b b-amber">Check coverage first</span></td></tr>
    <tr><td style="font-weight:600">M3 OverallSpeed (wadj)</td><td>11</td><td style="font-size:10px;color:var(--text-dim)">Topaz resultTime + M30D weather physics</td><td><span class="eq eq-50">50/50</span></td><td><span class="b b-blue">Ready — m30_eng37</span></td></tr>
    <tr><td style="font-weight:600">M4 BehaviourProfiles (wadj)</td><td>4</td><td style="font-size:10px;color:var(--text-dim)">Topaz race results + M30D</td><td><span class="eq eq-50">50/50</span></td><td><span class="b b-blue">Ready — m30_eng37</span></td></tr>
    <tr><td style="font-weight:600">M5 ScaledSeverity (wadj)</td><td>4</td><td style="font-size:10px;color:var(--text-dim)">Topaz race history + M30D</td><td><span class="eq eq-50">50/50</span></td><td><span class="b b-blue">Ready — m30_eng37</span></td></tr>
    <tr><td style="font-weight:600">M10 TrueSkill v1.4 (raw)</td><td>12</td><td style="font-size:10px;color:var(--text-dim)">Topaz race results (dogId, finishing order)</td><td><span class="eq eq-50">50/50</span></td><td><span class="b b-blue">In v1.4</span></td></tr>
    <tr><td style="font-weight:600">M10_WADJ TrueSkill</td><td>15</td><td style="font-size:10px;color:var(--text-dim)">Topaz race results + wadj_overall (M30D)</td><td><span class="eq eq-50">50/50</span></td><td><span class="b b-red">Retrain needed</span></td></tr>
    <tr><td style="font-weight:600">M13 TrackPhysics (survey)</td><td>10</td><td style="font-size:10px;color:var(--text-dim)">Michael's proprietary track surveys + M30B</td><td><span class="eq eq-50">50/50</span></td><td><span class="b b-blue">In v1.4 + 3 new</span></td></tr>
    <tr><td style="font-weight:600">M14 BoxDynamics</td><td>10</td><td style="font-size:10px;color:var(--text-dim)">Track surveys + Topaz box data</td><td><span class="eq eq-50">50/50</span></td><td><span class="b b-blue">In v1.4</span></td></tr>
    <tr><td style="font-weight:600">M15 PhysicsInteractions</td><td>12</td><td style="font-size:10px;color:var(--text-dim)">Speed + track surveys interaction</td><td><span class="eq eq-50">50/50</span></td><td><span class="b b-blue">In v1.4</span></td></tr>
    <tr><td style="font-weight:600">M16 RaceShapeEngine</td><td>10</td><td style="font-size:10px;color:var(--text-dim)">MC simulation on Topaz + survey data</td><td><span class="eq eq-50">50/50</span></td><td><span class="b b-blue">In v1.4</span></td></tr>
    <tr><td style="font-weight:600">M17–M27 (all)</td><td>103</td><td style="font-size:10px;color:var(--text-dim)">Topaz race history + survey data</td><td><span class="eq eq-50">50/50</span></td><td><span class="b b-blue">In v1.4</span></td></tr>
    <tr><td style="font-weight:600">M28 MetaConfidence</td><td>10</td><td style="font-size:10px;color:var(--text-dim)">Computed from T1 model outputs</td><td><span class="eq eq-50">50/50</span></td><td><span class="b b-blue">In v1.4</span></td></tr>
    <tr><td style="font-weight:600">M30 Weather Stack (6 sub-modules)</td><td>~150</td><td style="font-size:10px;color:var(--text-dim)">Topaz race data + weather API + Michael's track orientation surveys</td><td><span class="eq eq-50">50/50</span></td><td><span class="b b-blue">3 parquets ready</span></td></tr>
    <tr><td style="font-weight:600">M26 BoxPriors (wadj)</td><td>12</td><td style="font-size:10px;color:var(--text-dim)">Topaz + M30D</td><td><span class="eq eq-50">50/50</span></td><td><span class="b b-red">Rebuild needed</span></td></tr>
    <tr><td style="font-weight:600">M40 Enriched Profile Suite</td><td>102</td><td style="font-size:10px;color:var(--text-dim)">Topaz + Topaz breeding data + survey</td><td><span class="eq eq-50">50/50</span></td><td><span class="b b-amber">Phase 2 build</span></td></tr>
    <tr><td style="font-weight:600">M41 Opponent-Relative</td><td>30</td><td style="font-size:10px;color:var(--text-dim)">Topaz + M30D + BSP (public)</td><td><span class="eq eq-50">50/50</span></td><td><span class="b b-amber">Phase 2 build</span></td></tr>
    <tr><td style="font-weight:600">xFin (retrained on wadj)</td><td>8</td><td style="font-size:10px;color:var(--text-dim)">Topaz + M30D weather_adjusted_time</td><td><span class="eq eq-50">50/50</span></td><td><span class="b b-red">Retrain needed</span></td></tr>
    <tr><td style="font-weight:600">FE94–122 (pace/fatigue/lane/geometry)</td><td>56</td><td style="font-size:10px;color:var(--text-dim)">Topaz + M30D + survey geometry</td><td><span class="eq eq-50">50/50</span></td><td><span class="b b-amber">Phase 2 build</span></td></tr>
    <tr style="background:rgba(52,211,153,.04);border-top:2px solid var(--border)">
      <td style="font-weight:700">TOTAL 50/50 FEATURES</td>
      <td style="font-weight:700;color:var(--green)">~691</td>
      <td style="font-size:10px;color:var(--text-dim)">All Topaz + survey + weather API</td>
      <td><span class="eq eq-50">50/50</span></td>
      <td style="font-size:11px;color:var(--text-dim)">541 to transfer + 150 ready</td>
    </tr>
  </tbody>
</table>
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