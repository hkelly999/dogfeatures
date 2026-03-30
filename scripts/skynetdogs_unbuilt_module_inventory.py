<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>SkynetDogs Unbuilt Module Inventory</title>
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
.b{display:inline-flex;align-items:center;font-size:9px;font-weight:800;text-transform:uppercase;letter-spacing:.8px;padding:2px 7px;border-radius:3px;margin-left:4px;}
.b-p2{color:var(--green);background:rgba(52,211,153,.1);border:1px solid rgba(52,211,153,.25);}
.b-p3{color:var(--violet);background:rgba(167,139,250,.1);border:1px solid rgba(167,139,250,.25);}
.b-p4{color:var(--amber);background:rgba(251,191,36,.1);border:1px solid rgba(251,191,36,.25);}
.b-50{color:var(--green);background:rgba(52,211,153,.12);border:1px solid rgba(52,211,153,.3);}
.b-red{color:var(--rose);background:rgba(251,113,133,.12);border:1px solid rgba(251,113,133,.3);}
.b-topaz{color:var(--cyan);background:rgba(34,211,238,.1);border:1px solid rgba(34,211,238,.25);}
.b-plusev{color:var(--orange);background:rgba(251,146,60,.1);border:1px solid rgba(251,146,60,.25);}
.b-hybrid{color:var(--violet);background:rgba(167,139,250,.1);border:1px solid rgba(167,139,250,.25);}
/* Rank cards */
.rank-card{background:var(--surface);border:1px solid var(--border);border-radius:10px;padding:18px 22px;margin-bottom:14px;transition:border-color .15s;}
.rank-card:hover{border-color:var(--border-bright);}
.rank-hdr{display:flex;align-items:flex-start;gap:16px;margin-bottom:12px;}
.rank-num{font-size:32px;font-weight:800;line-height:1;min-width:40px;text-align:center;}
.rank-body{flex:1;}
.rank-title{font-size:15px;font-weight:700;display:flex;align-items:center;flex-wrap:wrap;gap:6px;margin-bottom:4px;}
.rank-desc{font-size:12px;color:var(--text-dim);line-height:1.6;}
.rank-meta{display:flex;gap:12px;flex-wrap:wrap;margin-top:10px;}
.meta-item{font-size:11px;background:var(--surface2);border:1px solid var(--border);border-radius:4px;padding:3px 10px;}
.meta-item span{color:var(--text-dim);}
/* Feature list */
.feat-list{display:flex;flex-wrap:wrap;gap:5px;margin-top:10px;}
.fc{font-size:10px;font-family:'JetBrains Mono','Fira Code',monospace;padding:2px 8px;border-radius:3px;border:1px solid var(--border);color:var(--text-dim);background:var(--surface2);}
.fc-new{color:var(--green);border-color:rgba(52,211,153,.3);background:rgba(52,211,153,.05);}
.fc-wadj{color:var(--pink);border-color:rgba(244,114,182,.3);background:rgba(244,114,182,.05);}
/* Effort bars */
.effort-wrap{display:flex;align-items:center;gap:8px;margin-top:6px;}
.effort-label{font-size:10px;color:var(--text-dim);width:80px;}
.effort-bar{background:var(--surface2);border-radius:3px;height:6px;flex:1;}
.effort-fill{height:6px;border-radius:3px;}
/* Stats */
.stats{display:flex;gap:10px;flex-wrap:wrap;margin-bottom:20px;}
.stat{background:var(--surface);border:1px solid var(--border);border-radius:8px;padding:10px 14px;}
.stat .v{font-size:22px;font-weight:700;}
.stat .l{font-size:10px;text-transform:uppercase;letter-spacing:.7px;color:var(--text-dim);margin-top:2px;}
/* Banner */
.banner{border-radius:8px;padding:14px 18px;margin-bottom:20px;font-size:12px;line-height:1.7;}
.b-info{background:rgba(74,158,255,.06);border:1px solid rgba(74,158,255,.25);}
.b-amber{background:rgba(251,191,36,.06);border:1px solid rgba(251,191,36,.25);}
.b-green{background:rgba(52,211,153,.06);border:1px solid rgba(52,211,153,.25);}
/* Table */
.ft{width:100%;border-collapse:collapse;font-size:11.5px;}
.ft th{text-align:left;padding:7px 10px;color:var(--text-dim);font-size:10px;text-transform:uppercase;letter-spacing:.5px;border-bottom:2px solid var(--border);background:var(--surface2);}
.ft td{padding:6px 10px;border-bottom:1px solid rgba(42,46,59,.5);vertical-align:top;}
.ft tr:hover td{background:rgba(74,158,255,.03);}
.fn{font-family:'JetBrains Mono','Fira Code',monospace;font-size:10.5px;color:var(--blue);}
.fn-g{font-family:'JetBrains Mono','Fira Code',monospace;font-size:10.5px;color:var(--green);}
.sec{margin-top:20px;background:var(--surface);border:1px solid var(--border);border-radius:10px;padding:18px 22px;}
.sec h2{font-size:14px;font-weight:700;margin-bottom:12px;}
/* Code */
.code{background:var(--surface2);border:1px solid var(--border);border-radius:6px;padding:14px 16px;font-family:'JetBrains Mono','Fira Code',monospace;font-size:11px;color:var(--text-dim);white-space:pre-wrap;margin:10px 0;overflow-x:auto;}
.code .kw{color:var(--violet);}
.code .fn2{color:var(--blue);}
.code .str{color:var(--green);}
.code .cm{color:#4a5568;}
</style>
</head>
<body>
<h1>Unbuilt Module Inventory</h1>
<p class="sub">Every unbuilt or partially-built module ranked by expected uplift &mdash; build roadmap for Mick &amp; Heath v1.5 → v1.6</p>

<div class="tabs">
  <div class="tab active" onclick="T('rankings')">Uplift Rankings</div>
  <div class="tab" onclick="T('p2-unbuilt')">Phase 2 Unbuilt</div>
  <div class="tab" onclick="T('m29')">M29 Market Module</div>
  <div class="tab" onclick="T('fe-clusters')">FE Clusters</div>
  <div class="tab" onclick="T('alpharace')">AlphaRace</div>
  <div class="tab" onclick="T('rebuild-todo')">Rebuild Queue</div>
  <div class="tab" onclick="T('roadmap')">Build Roadmap</div>
</div>

<!-- =========================================================== RANKINGS -->
<div id="rankings" class="panel active">

<div class="stats">
  <div class="stat"><div class="v" style="color:var(--rose)">376</div><div class="l">Fully Unbuilt</div></div>
  <div class="stat"><div class="v" style="color:var(--amber)">10</div><div class="l">Partial Rebuilds</div></div>
  <div class="stat"><div class="v" style="color:var(--violet)">~90%</div><div class="l">M29 Unbuilt</div></div>
  <div class="stat"><div class="v" style="color:var(--orange)">18</div><div class="l">FE201–218 (T3)</div></div>
  <div class="stat"><div class="v" style="color:var(--cyan)">3</div><div class="l">AlphaRace Modules</div></div>
</div>

<div class="banner b-info">All modules below are ranked by expected AUC/ROI impact when integrated into Heath's v1.5 architecture. Phase classification (P2/P3/P4) determines build sequence. Equity is noted for each — <span style="color:var(--cyan)">Topaz = 50/50</span>, <span style="color:var(--orange)">PlusEV = reduced</span>, <span style="color:var(--violet)">Hybrid = depends on rebuild</span>.</div>

<!-- Rank 1 -->
<div class="rank-card" style="border-color:rgba(251,113,133,.4)">
  <div class="rank-hdr">
    <div class="rank-num" style="color:var(--rose)">1</div>
    <div class="rank-body">
      <div class="rank-title">M29 Market Module <span class="b b-p4">Phase 4</span> <span class="b b-hybrid">Hybrid equity</span></div>
      <div class="rank-desc">~90% unbuilt. The only significant missing module that operates on live market data (BSP odds, bookmaker prices, market movement). When built, it gives the model direct access to market intelligence — implied probabilities, market overround, drift patterns, steam moves — as training features. The potential AUC lift is very high because market prices encode sophisticated public information the model currently ignores as a signal source (vs comparing against). Key distinction: currently model <em>competes</em> against market; M29 makes model <em>learn from</em> market patterns. Features derived from Betfair BSP (public data) = 50/50. Features derived from Betwatch proprietary feeds = PlusEV equity.</div>
      <div class="rank-meta">
        <div class="meta-item"><span>Features planned: </span>~80</div>
        <div class="meta-item"><span>Est. AUC lift: </span>+0.010–0.025</div>
        <div class="meta-item"><span>Build effort: </span>High (3–4 weeks)</div>
        <div class="meta-item"><span>Mick priority: </span>After Phase 2 delivered</div>
      </div>
    </div>
  </div>
  <div class="effort-wrap">
    <span class="effort-label">Build effort</span>
    <div class="effort-bar"><div class="effort-fill" style="width:85%;background:var(--rose)"></div></div>
    <span style="font-size:11px;color:var(--rose)">High</span>
  </div>
  <div class="effort-wrap">
    <span class="effort-label">Expected uplift</span>
    <div class="effort-bar"><div class="effort-fill" style="width:80%;background:var(--green)"></div></div>
    <span style="font-size:11px;color:var(--green)">+0.010–0.025 AUC</span>
  </div>
</div>

<!-- Rank 2 -->
<div class="rank-card" style="border-color:rgba(74,158,255,.4)">
  <div class="rank-hdr">
    <div class="rank-num" style="color:var(--blue)">2</div>
    <div class="rank-body">
      <div class="rank-title">FE201–218 Cross-Sectional Interactions <span class="b b-p2">Phase 2 (T3 only)</span> <span class="b b-50">50/50</span></div>
      <div class="rank-desc">18 T3-only interaction features that multiply across domains: wadj speed × archetype, wadj early × box geometry, ts_mu_wadj × field strength, opponent rank × market disagreement. These are second-order features — they require M40 and M41 to be live first, then interact their outputs. The T3 model sees these as cross-specialist signals that no individual T1 specialist could learn. High ROI because they capture emergent patterns (e.g., elite-TrueSkill dog + heavy-pace-conflict field + tight geometry = exceptional bet).</div>
      <div class="rank-meta">
        <div class="meta-item"><span>Features: </span>18</div>
        <div class="meta-item"><span>Est. AUC lift: </span>+0.005–0.015</div>
        <div class="meta-item"><span>Dependency: </span>M40 + M41 must be live</div>
        <div class="meta-item"><span>Build effort: </span>Low (once deps ready)</div>
      </div>
    </div>
  </div>
  <div class="effort-wrap">
    <span class="effort-label">Build effort</span>
    <div class="effort-bar"><div class="effort-fill" style="width:25%;background:var(--green)"></div></div>
    <span style="font-size:11px;color:var(--green)">Low (deps only)</span>
  </div>
  <div class="feat-list">
    <span class="fc fc-new">wadj_speed_x_archetype</span>
    <span class="fc fc-new">ts_mu_wadj_x_field_strength</span>
    <span class="fc fc-new">opponent_rank_x_market_delta</span>
    <span class="fc fc-new">wadj_early_x_box_geometry</span>
    <span class="fc fc-new">forgive_x_ts_mu_rank</span>
    <span class="fc fc-new">sack_x_market_overvalue</span>
    <span class="fc fc-new">peak_proximity_x_pace_conflict</span>
    <span class="fc fc-new">condition_specialty_x_regime</span>
  </div>
</div>

<!-- Rank 3 -->
<div class="rank-card" style="border-color:rgba(167,139,250,.4)">
  <div class="rank-hdr">
    <div class="rank-num" style="color:var(--violet)">3</div>
    <div class="rank-body">
      <div class="rank-title">M40 Enriched Profile Suite (10 sub-modules, partially spec'd) <span class="b b-p2">Phase 2</span> <span class="b b-50">50/50</span></div>
      <div class="rank-desc">102 features across M40A–J (Age, Class, Breeding, Trainer, Distance, Track, Form Cycle, Box, Surface, Archetype Composites). M40G (Form Cycle) and M40J (Archetype Composites) are the highest-value sub-modules. M40G adds career stage + peak proximity from wadj bests — the market consistently misprices dogs near their lifetime peak. M40J synthesises everything into composite archetype scores. Sub-modules M40A/B/C are simpler and can be built quickly from Topaz breeding/age columns.</div>
      <div class="rank-meta">
        <div class="meta-item"><span>Features: </span>102</div>
        <div class="meta-item"><span>Est. AUC lift: </span>+0.008–0.018</div>
        <div class="meta-item"><span>Build effort: </span>Medium (1–2 weeks)</div>
        <div class="meta-item"><span>Data source: </span>Topaz age/breeding/class columns</div>
      </div>
    </div>
  </div>
  <div class="effort-wrap">
    <span class="effort-label">Build effort</span>
    <div class="effort-bar"><div class="effort-fill" style="width:55%;background:var(--amber)"></div></div>
    <span style="font-size:11px;color:var(--amber)">Medium</span>
  </div>
</div>

<!-- Rank 4 -->
<div class="rank-card" style="border-color:rgba(34,211,238,.4)">
  <div class="rank-hdr">
    <div class="rank-num" style="color:var(--cyan)">4</div>
    <div class="rank-body">
      <div class="rank-title">FE94–119 Pace/Deceleration/Cornering Suite <span class="b b-p2">Phase 2</span> <span class="b b-50">50/50</span></div>
      <div class="rank-desc">26 new features using wadj splits + proprietary track geometry. Deceleration curves (how quickly does the dog slow after the first section), cornering speed profiles (how well does the dog handle tight geometry from this box), pace differential vs race average, early-fast-fade detection index. These features capture racing mechanics the market cannot observe directly from published times alone — they require the geometry data Michael holds.</div>
      <div class="rank-meta">
        <div class="meta-item"><span>Features: </span>26</div>
        <div class="meta-item"><span>Est. AUC lift: </span>+0.004–0.010</div>
        <div class="meta-item"><span>Build effort: </span>Medium</div>
        <div class="meta-item"><span>Requires: </span>M30D wadj + track geometry</div>
      </div>
    </div>
  </div>
</div>

<!-- Rank 5 -->
<div class="rank-card">
  <div class="rank-hdr">
    <div class="rank-num" style="color:var(--lime)">5</div>
    <div class="rank-body">
      <div class="rank-title">M41 Opponent-Relative (partially spec'd) <span class="b b-p2">Phase 2</span> <span class="b b-50">50/50</span></div>
      <div class="rank-desc">30 features across M41A/B/H/I. M41I (market disagreement signals) is the single highest-edge sub-module and can be built immediately once M30 wadj model probability estimates are available. M41A/B opponent ranks on wadj basis replaces M19 with condition-clean field assessments. M41H reliability scores create a "safe bet" composite for tight markets.</div>
      <div class="rank-meta">
        <div class="meta-item"><span>Features: </span>30</div>
        <div class="meta-item"><span>Est. AUC lift: </span>+0.003–0.010</div>
        <div class="meta-item"><span>M41I edge: </span>Direct betting edge (T3)</div>
      </div>
    </div>
  </div>
</div>

<!-- Rank 6 -->
<div class="rank-card">
  <div class="rank-hdr">
    <div class="rank-num" style="color:var(--teal)">6</div>
    <div class="rank-body">
      <div class="rank-title">FE120 Fatigue Curve Refit + FE121 Lane + FE122 Geometry <span class="b b-p2">Phase 2</span> <span class="b b-50">50/50</span></div>
      <div class="rank-desc">FE120: Fatigue decay curves refit on wadj sectionals (current model is contaminated by heavy-ground fatigue inflation). FE121: Lane occupation probability at each turn — derived from MC simulation + box position + track geometry. FE122: Dog-specific geometry compatibility composite from proprietary survey data. Together: 18 features that model the physical mechanics of how each dog moves through each specific track.</div>
      <div class="rank-meta">
        <div class="meta-item"><span>Features: </span>18</div>
        <div class="meta-item"><span>Est. AUC lift: </span>+0.002–0.007</div>
      </div>
    </div>
  </div>
</div>

<!-- Rank 7 -->
<div class="rank-card">
  <div class="rank-hdr">
    <div class="rank-num" style="color:var(--orange)">7</div>
    <div class="rank-body">
      <div class="rank-title">AlphaRace Suite (3 modules) <span class="b b-p4">Phase 4</span> <span class="b b-plusev">PlusEV equity</span></div>
      <div class="rank-desc">Alpha race identification, race quality scoring, and competitive value extraction. These modules identify structurally weak fields (where the best dog is significantly better than the rest), race quality tiers (open class vs grade races), and value concentration. They are largely built but use PlusEV proprietary race grading data. Strategy: determine whether these can be rebuilt from Topaz grade classifications + TrueSkill field distribution to convert to 50/50 equity.</div>
      <div class="rank-meta">
        <div class="meta-item"><span>Features: </span>~40</div>
        <div class="meta-item"><span>Est. AUC lift: </span>+0.002–0.006</div>
        <div class="meta-item"><span>Equity question: </span>Can grade data come from Topaz?</div>
      </div>
    </div>
  </div>
</div>

<!-- Rank 8 -->
<div class="rank-card">
  <div class="rank-hdr">
    <div class="rank-num" style="color:var(--text-dim)">8</div>
    <div class="rank-body">
      <div class="rank-title">PlusEV FE Modules 1–93 <span class="b b-p3">Phase 3</span> <span class="b b-plusev">PlusEV equity</span></div>
      <div class="rank-desc">669 PlusEV FE features from the proprietary feature library. These are in the BUILT_READY category in the master registry but require PlusEV data to generate. Strategy before Phase 3: audit each FE module to determine which inputs could be reconstructed from Topaz + public data to convert to 50/50 equity. Expected that 30–50% of FE1–93 features can be Topaz-rebuilt, converting them from reduced-equity to full 50/50.</div>
      <div class="rank-meta">
        <div class="meta-item"><span>Features: </span>669</div>
        <div class="meta-item"><span>Topaz-rebuildable: </span>~30–50% est.</div>
        <div class="meta-item"><span>Action: </span>Audit each module input</div>
      </div>
    </div>
  </div>
</div>
</div>

<!-- =========================================================== PHASE 2 UNBUILT -->
<div id="p2-unbuilt" class="panel">
<div class="banner b-green">These are the Phase 2 modules that are <strong>spec'd but not yet built</strong>. They should be Mick's engineering focus immediately after the M30 TrueSkill retrain is complete. All are 50/50 equity.</div>

<table class="ft">
  <thead>
    <tr><th>Module</th><th>Features</th><th>Data Required</th><th>Highest-Value Feature</th><th>Build Order</th><th>Effort</th></tr>
  </thead>
  <tbody>
    <tr>
      <td style="font-weight:600;color:var(--violet)">M40A Age Profile</td><td>8</td>
      <td style="font-size:10px;color:var(--text-dim)">Topaz: dateOfBirth, meetingDate</td>
      <td class="fn-g" style="font-size:10px">prime_age_window_flag</td>
      <td style="font-size:10px">1st in M40 group</td>
      <td style="font-size:10px;color:var(--green)">Low — date arithmetic</td>
    </tr>
    <tr>
      <td style="font-weight:600;color:var(--violet)">M40B Class Profile</td><td>10</td>
      <td style="font-size:10px;color:var(--text-dim)">Topaz: grade, prizeMoney, field_strength</td>
      <td class="fn-g" style="font-size:10px">class_step_up_flag</td>
      <td style="font-size:10px">2nd</td>
      <td style="font-size:10px;color:var(--green)">Low</td>
    </tr>
    <tr>
      <td style="font-weight:600;color:var(--violet)">M40C Breeding Profile</td><td>8</td>
      <td style="font-size:10px;color:var(--text-dim)">Topaz: sireName, damName, dateOfBirth</td>
      <td class="fn-g" style="font-size:10px">sire_debut_win_rate</td>
      <td style="font-size:10px">3rd</td>
      <td style="font-size:10px;color:var(--green)">Low</td>
    </tr>
    <tr>
      <td style="font-weight:600;color:var(--violet)">M40D Trainer Profile</td><td>12</td>
      <td style="font-size:10px;color:var(--text-dim)">Topaz: trainerName/Id + M30D condition</td>
      <td class="fn-g" style="font-size:10px">trainer_wet_track_specialty</td>
      <td style="font-size:10px">4th</td>
      <td style="font-size:10px;color:var(--amber)">Medium (Bayesian shrinkage)</td>
    </tr>
    <tr>
      <td style="font-weight:600;color:var(--violet)">M40E Distance Profile</td><td>8</td>
      <td style="font-size:10px;color:var(--text-dim)">Topaz + m30_career_best</td>
      <td class="fn-g" style="font-size:10px">optimal_distance_estimate</td>
      <td style="font-size:10px">5th</td>
      <td style="font-size:10px;color:var(--green)">Low</td>
    </tr>
    <tr>
      <td style="font-weight:600;color:var(--violet)">M40F Track Profile</td><td>10</td>
      <td style="font-size:10px;color:var(--text-dim)">Topaz + survey geometry + M30D</td>
      <td class="fn-g" style="font-size:10px">track_affinity_score</td>
      <td style="font-size:10px">6th</td>
      <td style="font-size:10px;color:var(--amber)">Medium</td>
    </tr>
    <tr>
      <td style="font-weight:600;color:var(--violet)">M40G Form Cycle</td><td>12</td>
      <td style="font-size:10px;color:var(--text-dim)">Topaz + m30_career_best + wadj series</td>
      <td class="fn-g" style="font-size:10px">career_best_proximity_index</td>
      <td style="font-size:10px">7th — <strong>high value</strong></td>
      <td style="font-size:10px;color:var(--amber)">Medium</td>
    </tr>
    <tr>
      <td style="font-weight:600;color:var(--violet)">M40H Box Profile</td><td>8</td>
      <td style="font-size:10px;color:var(--text-dim)">Topaz + M26 wadj + survey</td>
      <td class="fn-g" style="font-size:10px">dog_box_affinity_at_track</td>
      <td style="font-size:10px">8th</td>
      <td style="font-size:10px;color:var(--green)">Low</td>
    </tr>
    <tr>
      <td style="font-weight:600;color:var(--violet)">M40I Surface Profile</td><td>8</td>
      <td style="font-size:10px;color:var(--text-dim)">Topaz + M30E condition history</td>
      <td class="fn-g" style="font-size:10px">surface_specialty_score (= M30E repackaged)</td>
      <td style="font-size:10px">9th — reuse M30E</td>
      <td style="font-size:10px;color:var(--green)">Very low (M30E repackage)</td>
    </tr>
    <tr>
      <td style="font-weight:600;color:var(--violet)">M40J Archetype Composites</td><td>18</td>
      <td style="font-size:10px;color:var(--text-dim)">M40A–I outputs</td>
      <td class="fn-g" style="font-size:10px">overall_elite_profile_score</td>
      <td style="font-size:10px">10th — last in M40</td>
      <td style="font-size:10px;color:var(--amber)">Medium (composite logic)</td>
    </tr>
    <tr>
      <td style="font-weight:600;color:var(--sky)">M41A Opponent Ranks</td><td>8</td>
      <td style="font-size:10px;color:var(--text-dim)">m30_engineered_37 (race-relative wadj)</td>
      <td class="fn-g" style="font-size:10px">wadj_overall_z_vs_field</td>
      <td style="font-size:10px">Build after M40</td>
      <td style="font-size:10px;color:var(--green)">Low (groupby race)</td>
    </tr>
    <tr>
      <td style="font-weight:600;color:var(--sky)">M41B Energy Budget</td><td>8</td>
      <td style="font-size:10px;color:var(--text-dim)">wadj early/late + race field</td>
      <td class="fn-g" style="font-size:10px">pace_conflict_score</td>
      <td style="font-size:10px">With M41A</td>
      <td style="font-size:10px;color:var(--green)">Low</td>
    </tr>
    <tr>
      <td style="font-weight:600;color:var(--sky)">M41H Reliability</td><td>6</td>
      <td style="font-size:10px;color:var(--text-dim)">wadj consistency vs field</td>
      <td class="fn-g" style="font-size:10px">reliability_score</td>
      <td style="font-size:10px">With M41A/B</td>
      <td style="font-size:10px;color:var(--green)">Low</td>
    </tr>
    <tr>
      <td style="font-weight:600;color:var(--rose)">M41I Market Disagreement</td><td>8</td>
      <td style="font-size:10px;color:var(--text-dim)">BSP (public Betfair) + wadj model prob</td>
      <td class="fn-g" style="font-size:10px">bsp_vs_wadj_model_delta</td>
      <td style="font-size:10px">Build alongside M41A — high priority</td>
      <td style="font-size:10px;color:var(--green)">Low (once model probs available)</td>
    </tr>
    <tr>
      <td style="font-weight:600;color:var(--lime)">FE94–119 Pace/Decel</td><td>26</td>
      <td style="font-size:10px;color:var(--text-dim)">m30_engineered_37 + track geometry</td>
      <td class="fn-g" style="font-size:10px">deceleration_index, cornering_speed_profile</td>
      <td style="font-size:10px">After M40/M41</td>
      <td style="font-size:10px;color:var(--amber)">Medium</td>
    </tr>
    <tr>
      <td style="font-weight:600;color:var(--lime)">FE120–122</td><td>18</td>
      <td style="font-size:10px;color:var(--text-dim)">wadj sectionals + survey geometry + MC sim</td>
      <td class="fn-g" style="font-size:10px">geometry_compatibility_score</td>
      <td style="font-size:10px">With FE94–119</td>
      <td style="font-size:10px;color:var(--amber)">Medium</td>
    </tr>
    <tr>
      <td style="font-weight:600;color:var(--blue)">FE201–218 T3 Interactions</td><td>18</td>
      <td style="font-size:10px;color:var(--text-dim)">M40 + M41 outputs (all Phase 2 deps)</td>
      <td class="fn-g" style="font-size:10px">ts_mu_wadj_x_field_strength</td>
      <td style="font-size:10px">Last — after all Phase 2</td>
      <td style="font-size:10px;color:var(--green)">Low (multiplicative features)</td>
    </tr>
    <tr>
      <td style="font-weight:600;color:var(--rose)">xFin Retrain (wadj target)</td><td>8</td>
      <td style="font-size:10px;color:var(--text-dim)">M30D weather_adjusted_time as training target</td>
      <td class="fn-g" style="font-size:10px">xFin_delta_wadj (expected vs actual wadj)</td>
      <td style="font-size:10px">After M30 TrueSkill retrain</td>
      <td style="font-size:10px;color:var(--amber)">Medium (retrain pipeline)</td>
    </tr>
  </tbody>
</table>
</div>

<!-- =========================================================== M29 MARKET MODULE -->
<div id="m29" class="panel">
<div class="banner b-amber"><strong style="color:var(--amber)">M29 is Mick's next major engineering focus</strong> after Phase 2 is delivered to Heath. It is the only large unbuilt module that operates on market data rather than race data — making it uniquely complementary to all the physics/speed work done so far.</div>

<div class="sec">
  <h2>M29 Market Module — Full Spec</h2>
  <p style="font-size:12px;color:var(--text-dim);margin-bottom:14px;">M29 transforms the model's relationship with the market from "competitor" to "student + competitor." Rather than only comparing model output against BSP, M29 learns market patterns as features — how early price moves, where sharp money goes, overround by field type, drift direction. These features encode market intelligence as model inputs.</p>

  <table class="ft">
    <thead><tr><th>Sub-module</th><th>Features</th><th>Data Source</th><th>Equity</th><th>Description</th></tr></thead>
    <tbody>
      <tr>
        <td style="font-weight:600;color:var(--amber)">M29A BSP Priors</td><td>12</td>
        <td style="font-size:10px;color:var(--text-dim)">Betfair BSP history (public)</td>
        <td><span class="b b-50">50/50</span></td>
        <td style="font-size:10px;color:var(--text-dim)">Dog's historical BSP distribution: mean BSP at this track, mean BSP at this distance, BSP volatility, BSP EMA3/5, BSP percentile in field history. How consistent is the market at pricing this dog?</td>
      </tr>
      <tr>
        <td style="font-weight:600;color:var(--amber)">M29B Market Efficiency</td><td>10</td>
        <td style="font-size:10px;color:var(--text-dim)">BSP + bookmaker prices (Betwatch)</td>
        <td><span class="b b-plusev">Hybrid</span></td>
        <td style="font-size:10px;color:var(--text-dim)">Overround by race type, BSP vs best bookmaker delta, market depth indicator, liquidity proxy, sharp money indicator (price movement direction). Betwatch-derived features = PlusEV equity. BSP-only = 50/50.</td>
      </tr>
      <tr>
        <td style="font-weight:600;color:var(--amber)">M29C Price Movement</td><td>14</td>
        <td style="font-size:10px;color:var(--text-dim)">Betwatch live price feeds</td>
        <td><span class="b b-plusev">PlusEV</span></td>
        <td style="font-size:10px;color:var(--text-dim)">Opening price vs BSP delta (drift/steam), price movement direction and magnitude at 30min/15min/5min pre-race, steam move flag (price shortens significantly = sharp money), drift flag (price lengthens = weak market confidence). Highest-edge sub-module but requires live Betwatch data.</td>
      </tr>
      <tr>
        <td style="font-weight:600;color:var(--amber)">M29D Field Market Profile</td><td>12</td>
        <td style="font-size:10px;color:var(--text-dim)">BSP (public)</td>
        <td><span class="b b-50">50/50</span></td>
        <td style="font-size:10px;color:var(--text-dim)">Race-level market features: market overround, favourite dominance (f1_BSP / f2_BSP ratio), field BSP entropy, price compression index (all dogs similar odds vs spread), price clustering score. Identifies race types the model exploits differently.</td>
      </tr>
      <tr>
        <td style="font-weight:600;color:var(--amber)">M29E Market-Model Calibration</td><td>14</td>
        <td style="font-size:10px;color:var(--text-dim)">BSP + model output</td>
        <td><span class="b b-50">50/50</span></td>
        <td style="font-size:10px;color:var(--text-dim)">Historical calibration of model vs market: rolling model accuracy vs BSP accuracy by track, by distance, by weather regime, by field size. Tells the model where it historically beats the market and where the market is more reliable. T3 meta-feature.</td>
      </tr>
      <tr>
        <td style="font-weight:600;color:var(--amber)">M29F Bookmaker Disagreement</td><td>10</td>
        <td style="font-size:10px;color:var(--text-dim)">Betwatch: Sportsbet, TAB, Ladbrokes, BetDeluxe</td>
        <td><span class="b b-plusev">PlusEV</span></td>
        <td style="font-size:10px;color:var(--text-dim)">Inter-bookmaker price disagreement: when bookmakers disagree significantly about a price, one is wrong. Max/min price spread, bookmaker consensus score, outlier bookmaker flag. The outlier is often worth backing against.</td>
      </tr>
      <tr>
        <td style="font-weight:600;color:var(--amber)">M29G Market Timing</td><td>8</td>
        <td style="font-size:10px;color:var(--text-dim)">Betwatch timestamped prices</td>
        <td><span class="b b-plusev">PlusEV</span></td>
        <td style="font-size:10px;color:var(--text-dim)">Optimal bet timing signals: price at 60/30/15/5 min pre-race, price stability score, late money indicator (large volume change in final 5 min). Used for live system staking logic as well as training features.</td>
      </tr>
    </tbody>
  </table>
</div>

<div class="sec" style="margin-top:16px;">
  <h2>M29 Build Sequence</h2>
  <div class="code"><span class="cm"># M29 Build Sequence (after Phase 2 delivery)
# ============================================
# Step 1: BSP-only features first (50/50 equity, no Betwatch dependency)
python scripts/build_m29a_bsp_priors.py          <span class="cm"># M29A BSP Priors (12 feat)</span>
python scripts/build_m29d_field_market.py         <span class="cm"># M29D Field Market Profile (12 feat)</span>
python scripts/build_m29e_model_calibration.py    <span class="cm"># M29E Market-Model Calibration (14 feat)</span>

# Step 2: Betwatch features (requires Betwatch historical pull)
python scripts/build_m29b_market_efficiency.py    <span class="cm"># M29B Market Efficiency (10 feat)</span>
python scripts/build_m29c_price_movement.py       <span class="cm"># M29C Price Movement (14 feat)</span>
python scripts/build_m29f_bookie_disagreement.py  <span class="cm"># M29F Bookmaker Disagreement (10 feat)</span>
python scripts/build_m29g_market_timing.py        <span class="cm"># M29G Market Timing (8 feat)</span>

# Step 3: Join all M29 features
python scripts/00v_join_m29_for_heath.py

# Expected outputs:
# m29_bsp_features.parquet     (~50/50 equity features)
# m29_betwatch_features.parquet (PlusEV equity features)
# Total: ~80 new M29 features</span></div>
</div>
</div>

<!-- =========================================================== FE CLUSTERS -->
<div id="fe-clusters" class="panel">
<div class="banner b-info">The FE feature clusters span both Phase 2 (FE94–122, 50/50 equity on Topaz data) and Phase 3 (FE1–93, PlusEV equity, audit for Topaz rebuild potential). This tab covers both and ranks the highest-ROI clusters.</div>

<table class="ft">
  <thead>
    <tr><th>FE Cluster</th><th>Count</th><th>Phase</th><th>Equity</th><th>Key Features</th><th>Est. Uplift</th></tr>
  </thead>
  <tbody>
    <tr>
      <td style="font-weight:600;color:var(--lime)">FE94–103 Deceleration</td><td>10</td>
      <td><span class="b b-p2">P2</span></td><td><span class="b b-50">50/50</span></td>
      <td class="fn-g" style="font-size:10px">deceleration_index, fade_risk_score, section_drop_rate</td>
      <td style="font-size:10px;color:var(--green)">+0.002–0.005</td>
    </tr>
    <tr>
      <td style="font-weight:600;color:var(--lime)">FE104–112 Cornering Speed</td><td>9</td>
      <td><span class="b b-p2">P2</span></td><td><span class="b b-50">50/50</span></td>
      <td class="fn-g" style="font-size:10px">cornering_speed_profile, geometry_advantage_score, turn_exit_velocity</td>
      <td style="font-size:10px;color:var(--green)">+0.002–0.005</td>
    </tr>
    <tr>
      <td style="font-weight:600;color:var(--lime)">FE113–119 Pace Differential</td><td>7</td>
      <td><span class="b b-p2">P2</span></td><td><span class="b b-50">50/50</span></td>
      <td class="fn-g" style="font-size:10px">pace_vs_race_avg, early_fast_fade_flag, pace_position_index</td>
      <td style="font-size:10px;color:var(--green)">+0.001–0.003</td>
    </tr>
    <tr>
      <td style="font-weight:600;color:var(--lime)">FE120 Fatigue Curves</td><td>6</td>
      <td><span class="b b-p2">P2</span></td><td><span class="b b-50">50/50</span></td>
      <td class="fn-g" style="font-size:10px">recovery_half_life_wadj, fatigue_decay_rate, optimal_rest_days</td>
      <td style="font-size:10px;color:var(--green)">+0.002–0.004</td>
    </tr>
    <tr>
      <td style="font-weight:600;color:var(--lime)">FE121 Lane Occupation</td><td>6</td>
      <td><span class="b b-p2">P2</span></td><td><span class="b b-50">50/50</span></td>
      <td class="fn-g" style="font-size:10px">lane_occupation_prob_turn1, outside_lane_exposure, clearance_probability_mc</td>
      <td style="font-size:10px;color:var(--green)">+0.001–0.003</td>
    </tr>
    <tr>
      <td style="font-weight:600;color:var(--lime)">FE122 Geometry Profile</td><td>6</td>
      <td><span class="b b-p2">P2</span></td><td><span class="b b-50">50/50</span></td>
      <td class="fn-g" style="font-size:10px">geometry_compatibility, short_runup_affinity, box_geometry_alignment</td>
      <td style="font-size:10px;color:var(--green)">+0.001–0.003</td>
    </tr>
    <tr>
      <td style="font-weight:600;color:var(--blue)">FE201–218 T3 Interactions</td><td>18</td>
      <td><span class="b b-p2">P2 (T3)</span></td><td><span class="b b-50">50/50</span></td>
      <td class="fn-g" style="font-size:10px">ts_mu_wadj_x_field_strength, forgive_x_ts_rank, peak_proximity_x_pace_conflict</td>
      <td style="font-size:10px;color:var(--rose)">+0.005–0.015 (T3 layer)</td>
    </tr>
    <tr>
      <td style="font-weight:600;color:var(--orange)">FE1–30 (PlusEV batch 1)</td><td>30</td>
      <td><span class="b b-p3">P3</span></td><td><span class="b b-plusev">PlusEV</span></td>
      <td style="font-size:10px;color:var(--text-dim)">Various proprietary features from PlusEV feed</td>
      <td style="font-size:10px;color:var(--text-dim)">Audit for Topaz rebuild first</td>
    </tr>
    <tr>
      <td style="font-weight:600;color:var(--orange)">FE31–60 (PlusEV batch 2)</td><td>30</td>
      <td><span class="b b-p3">P3</span></td><td><span class="b b-plusev">PlusEV</span></td>
      <td style="font-size:10px;color:var(--text-dim)">Various proprietary features</td>
      <td style="font-size:10px;color:var(--text-dim)">Audit for Topaz rebuild first</td>
    </tr>
    <tr>
      <td style="font-weight:600;color:var(--orange)">FE61–93 (PlusEV batch 3)</td><td>33</td>
      <td><span class="b b-p3">P3</span></td><td><span class="b b-plusev">PlusEV</span></td>
      <td style="font-size:10px;color:var(--text-dim)">Various proprietary features</td>
      <td style="font-size:10px;color:var(--text-dim)">Audit for Topaz rebuild first</td>
    </tr>
  </tbody>
</table>
</div>

<!-- =========================================================== ALPHARACE -->
<div id="alpharace" class="panel">
<div class="banner b-amber">AlphaRace modules identify structurally exploitable race types. The key question: can these be rebuilt from Topaz grade data + TrueSkill field distribution to convert from PlusEV to 50/50 equity?</div>

<table class="ft">
  <thead><tr><th>Module</th><th>Features</th><th>Current Data Source</th><th>Topaz Rebuild Possible?</th><th>Key Feature</th></tr></thead>
  <tbody>
    <tr>
      <td style="font-weight:600;color:var(--orange)">AlphaRace Identification</td><td>~12</td>
      <td style="font-size:10px;color:var(--text-dim)">PlusEV race grading data</td>
      <td style="font-size:10px;color:var(--green)">YES — use Topaz grade + ts_sigma field distribution. Weak field = high ts_sigma spread + low field ts_mu mean.</td>
      <td class="fn-g" style="font-size:10px">alpha_race_flag, field_weakness_score</td>
    </tr>
    <tr>
      <td style="font-weight:600;color:var(--orange)">Race Quality Scoring</td><td>~14</td>
      <td style="font-size:10px;color:var(--text-dim)">PlusEV prize money tiers</td>
      <td style="font-size:10px;color:var(--green)">PARTIAL — Topaz has prizeMoney column. Combined with ts_mu field mean = race quality proxy.</td>
      <td class="fn-g" style="font-size:10px">race_quality_tier, prize_quality_score</td>
    </tr>
    <tr>
      <td style="font-weight:600;color:var(--orange)">Competitive Value Extraction</td><td>~14</td>
      <td style="font-size:10px;color:var(--text-dim)">PlusEV + BSP combination</td>
      <td style="font-size:10px;color:var(--amber)">PARTIAL — BSP portion is 50/50. PlusEV portion is reduced. Separate at build time.</td>
      <td class="fn-g" style="font-size:10px">value_concentration_score, dominant_dog_gap</td>
    </tr>
  </tbody>
</table>
</div>

<!-- =========================================================== REBUILD QUEUE -->
<div id="rebuild-todo" class="panel">
<div class="banner b-info">These modules exist in v1.4 but need active rebuilding on wadj inputs before Phase 2 delivery. They are not "unbuilt" — they are "incorrectly built" and need correction.</div>

<table class="ft">
  <thead><tr><th>#</th><th>Module</th><th>Problem</th><th>Fix Required</th><th>Script</th><th>Effort</th></tr></thead>
  <tbody>
    <tr>
      <td style="font-weight:700;color:var(--rose)">1</td>
      <td style="font-weight:600">M10 TrueSkill</td>
      <td style="font-size:10px;color:var(--rose)">Trained on raw resultTime — condition contaminated. ts_mu_rank AUC 0.6648 on raw; wadj expected 0.68–0.70.</td>
      <td style="font-size:10px">Retrain using wadj_overall_speed_lengths as ranking signal. Prior-only (shift enforced).</td>
      <td class="fn" style="font-size:10px">00l_build_trueskill_wadj.py</td>
      <td style="font-size:10px;color:var(--amber)">Medium (1–2 days)</td>
    </tr>
    <tr>
      <td style="font-weight:700;color:var(--rose)">2</td>
      <td style="font-weight:600">xFin model</td>
      <td style="font-size:10px;color:var(--rose)">Training target is raw resultTime. Predictions are contaminated by conditions.</td>
      <td style="font-size:10px">Retrain using weather_adjusted_time as target variable. All other pipeline unchanged.</td>
      <td class="fn" style="font-size:10px">00s_retrain_xfin_wadj.py</td>
      <td style="font-size:10px;color:var(--amber)">Medium (1 day)</td>
    </tr>
    <tr>
      <td style="font-weight:700;color:var(--amber)">3</td>
      <td style="font-weight:600">M26 BoxPriors</td>
      <td style="font-size:10px;color:var(--amber)">Box priors calculated on raw early splits. Box advantage estimates condition-contaminated.</td>
      <td style="font-size:10px">Rebuild using wadj_early_speed_lengths. Add weather_regime-specific priors.</td>
      <td class="fn" style="font-size:10px">00p_build_box_priors_wadj.py</td>
      <td style="font-size:10px;color:var(--green)">Low (½ day)</td>
    </tr>
    <tr>
      <td style="font-weight:700;color:var(--amber)">4</td>
      <td style="font-weight:600">M25 SectionalSignatureCluster</td>
      <td style="font-size:10px;color:var(--amber)">Cluster centroids trained on raw sectionals. Front-runner/closer classification contaminated by conditions.</td>
      <td style="font-size:10px">K-means reclassification on wadj_early_ema5 × wadj_late_ema5 feature space.</td>
      <td class="fn" style="font-size:10px">00o_build_sectional_clusters_wadj.py</td>
      <td style="font-size:10px;color:var(--green)">Low (½ day)</td>
    </tr>
    <tr>
      <td style="font-weight:700;color:var(--amber)">5</td>
      <td style="font-weight:600">M7 ChangePointFlag</td>
      <td style="font-size:10px;color:var(--amber)">Simple threshold-based — misses genuine structural breaks vs condition-induced variation.</td>
      <td style="font-size:10px">CUSUM algorithm on wadj_overall_ema5 rolling series.</td>
      <td class="fn" style="font-size:10px">00m_build_changepoint_wadj.py</td>
      <td style="font-size:10px;color:var(--green)">Low (½ day)</td>
    </tr>
    <tr>
      <td style="font-weight:700;color:var(--amber)">6</td>
      <td style="font-weight:600">M9 Overvaluation composites</td>
      <td style="font-size:10px;color:var(--amber)">SpeedSeverityTension and RaceOvervaluationIndex use raw speed — false tension on condition days.</td>
      <td style="font-size:10px">Rebuild composites using wadj_overall_ema5 and wadj_severity_consistency.</td>
      <td class="fn" style="font-size:10px">00n_build_overvaluation_wadj.py</td>
      <td style="font-size:10px;color:var(--green)">Low (½ day)</td>
    </tr>
    <tr>
      <td style="font-weight:700;color:var(--blue)">7</td>
      <td style="font-weight:600">M27 StructuralState thresholds</td>
      <td style="font-size:10px;color:var(--blue)">ImprovingState/RegressingState/VolatileState thresholds assumed, not data-driven.</td>
      <td style="font-size:10px">Run threshold validation script (00q). Empirical quintile boundaries from wadj data.</td>
      <td class="fn" style="font-size:10px">00q_validate_structural_state_wadj.py</td>
      <td style="font-size:10px;color:var(--green)">Low (½ day)</td>
    </tr>
    <tr>
      <td style="font-weight:700;color:var(--blue)">8</td>
      <td style="font-weight:600">Trainer Priors (M24)</td>
      <td style="font-size:10px;color:var(--blue)">Grouped by TrainerName (string) — noise from trainer name variations. No Bayesian shrinkage for sparse trainers.</td>
      <td style="font-size:10px">Rebuild using TrainerId + Bayesian James-Stein shrinkage. Include wadj win rates.</td>
      <td class="fn" style="font-size:10px">00w_rebuild_trainer_priors_wadj.py</td>
      <td style="font-size:10px;color:var(--green)">Low (½ day)</td>
    </tr>
    <tr>
      <td style="font-weight:700;color:var(--blue)">9</td>
      <td style="font-weight:600">FE120 Fatigue Curves</td>
      <td style="font-size:10px;color:var(--blue)">Fatigue curves fit on raw sectionals — heavy-ground races inflate fatigue estimates.</td>
      <td style="font-size:10px">Refit on wadj sectionals. Update half-life estimates using cleaned series.</td>
      <td class="fn" style="font-size:10px">00r_refit_fatigue_curves_wadj.py</td>
      <td style="font-size:10px;color:var(--amber)">Medium (1 day)</td>
    </tr>
    <tr>
      <td style="font-weight:700;color:var(--text-dim)">10</td>
      <td style="font-weight:600">M2 LateSpeed (conditional)</td>
      <td style="font-size:10px;color:var(--text-dim)">Late section coverage — marker2 backfill may be incomplete at some tracks.</td>
      <td style="font-size:10px">Run 00k coverage check first. If &lt;80% at key tracks, build marker2 backfill pipeline.</td>
      <td class="fn" style="font-size:10px">00k_check_late_section_coverage.py</td>
      <td style="font-size:10px;color:var(--green)">Check only (1hr)</td>
    </tr>
  </tbody>
</table>
</div>

<!-- =========================================================== ROADMAP -->
<div id="roadmap" class="panel">
<div class="banner b-green"><strong>Master Build Roadmap</strong> — sequences every unbuilt and rebuild item into a logical engineering plan. Phase 2 items are for immediate delivery to Heath. Phase 3/4 are Mick's medium-term engineering queue.</div>

<div style="display:flex;flex-direction:column;gap:12px;">
  <div style="background:rgba(244,114,182,.06);border:1px solid rgba(244,114,182,.3);border-radius:10px;padding:16px 20px;">
    <div style="font-size:14px;font-weight:700;color:var(--pink);margin-bottom:10px;">IMMEDIATE — Phase 2 Delivery to Heath (this week)</div>
    <table class="ft">
      <thead><tr><th>Action</th><th>Module</th><th>Script</th><th>Output</th></tr></thead>
      <tbody>
        <tr><td>1. Check late section coverage</td><td>M2 LateSpeed</td><td class="fn" style="font-size:10px">00k_check_late_section_coverage</td><td style="font-size:10px">Coverage report</td></tr>
        <tr><td>2. Retrain TrueSkill on wadj</td><td>M10_WADJ</td><td class="fn" style="font-size:10px">00l_build_trueskill_wadj</td><td style="font-size:10px">m10_wadj_trueskill_features.parquet</td></tr>
        <tr><td>3. Rebuild M7 ChangePoint CUSUM</td><td>M7</td><td class="fn" style="font-size:10px">00m_build_changepoint_wadj</td><td style="font-size:10px">ChangePointFlag_wadj column</td></tr>
        <tr><td>4. Rebuild M9 overvaluation composites</td><td>M9</td><td class="fn" style="font-size:10px">00n_build_overvaluation_wadj</td><td style="font-size:10px">SpeedSeverityTension_wadj etc.</td></tr>
        <tr><td>5. K-means reclassify M25 clusters</td><td>M25</td><td class="fn" style="font-size:10px">00o_build_sectional_clusters_wadj</td><td style="font-size:10px">SectionalSignatureCluster_wadj</td></tr>
        <tr><td>6. Rebuild M26 BoxPriors on wadj</td><td>M26</td><td class="fn" style="font-size:10px">00p_build_box_priors_wadj</td><td style="font-size:10px">m26_box_priors_wadj.parquet</td></tr>
        <tr><td>7. Validate M27 thresholds</td><td>M27</td><td class="fn" style="font-size:10px">00q_validate_structural_state_wadj</td><td style="font-size:10px">Validated threshold CSV</td></tr>
        <tr><td>8. Retrain xFin on wadj target</td><td>xFin</td><td class="fn" style="font-size:10px">00s_retrain_xfin_wadj</td><td style="font-size:10px">xfin_wadj_features.parquet</td></tr>
        <tr><td>9. Rebuild trainer priors (TrainerId)</td><td>M24</td><td class="fn" style="font-size:10px">00w_rebuild_trainer_priors_wadj</td><td style="font-size:10px">trainer_priors_wadj.parquet</td></tr>
        <tr><td>10. Master join → Heath delivery</td><td>All</td><td class="fn" style="font-size:10px">00u_master_wadj_join_for_heath</td><td style="font-size:10px">HEATH_DELIVERY_V15_WADJ.parquet</td></tr>
      </tbody>
    </table>
  </div>

  <div style="background:rgba(52,211,153,.05);border:1px solid rgba(52,211,153,.25);border-radius:10px;padding:16px 20px;">
    <div style="font-size:14px;font-weight:700;color:var(--green);margin-bottom:10px;">SHORT TERM — Phase 2 Extensions (next 2 weeks)</div>
    <table class="ft">
      <thead><tr><th>Action</th><th>Module</th><th>Features</th></tr></thead>
      <tbody>
        <tr><td>Build M40A–C (Age, Class, Breeding profiles)</td><td>M40A–C</td><td>26 features</td></tr>
        <tr><td>Build M40D Trainer Profile (Bayesian priors)</td><td>M40D</td><td>12 features</td></tr>
        <tr><td>Build M40E–F (Distance, Track profiles)</td><td>M40E–F</td><td>18 features</td></tr>
        <tr><td>Build M40G Form Cycle (career_best_proximity)</td><td>M40G</td><td>12 features — HIGH VALUE</td></tr>
        <tr><td>Build M40H–J (Box, Surface, Composites)</td><td>M40H–J</td><td>34 features</td></tr>
        <tr><td>Build M41A/B/H Opponent-Relative</td><td>M41A/B/H</td><td>22 features</td></tr>
        <tr><td>Build M41I Market Disagreement</td><td>M41I</td><td>8 features — DIRECT EDGE</td></tr>
        <tr><td>Build FE94–119 Pace/Decel/Cornering</td><td>FE94–119</td><td>26 features</td></tr>
        <tr><td>Refit FE120 fatigue curves on wadj</td><td>FE120</td><td>6 features</td></tr>
        <tr><td>Build FE121–122 Lane + Geometry</td><td>FE121–122</td><td>12 features</td></tr>
        <tr><td>Build FE201–218 T3 interactions (after M40/M41)</td><td>FE201–218</td><td>18 features — T3 layer</td></tr>
      </tbody>
    </table>
  </div>

  <div style="background:rgba(251,191,36,.04);border:1px solid rgba(251,191,36,.25);border-radius:10px;padding:16px 20px;">
    <div style="font-size:14px;font-weight:700;color:var(--amber);margin-bottom:10px;">MEDIUM TERM — M29 Market Module (Mick's next major focus)</div>
    <table class="ft">
      <thead><tr><th>Action</th><th>Module</th><th>Data</th><th>Features</th></tr></thead>
      <tbody>
        <tr><td>Build M29A BSP Priors</td><td>M29A</td><td>BSP public</td><td>12 — 50/50</td></tr>
        <tr><td>Build M29D Field Market Profile</td><td>M29D</td><td>BSP public</td><td>12 — 50/50</td></tr>
        <tr><td>Build M29E Model Calibration</td><td>M29E</td><td>BSP + model output</td><td>14 — 50/50</td></tr>
        <tr><td>Build M29B Market Efficiency</td><td>M29B</td><td>Betwatch</td><td>10 — PlusEV</td></tr>
        <tr><td>Build M29C Price Movement</td><td>M29C</td><td>Betwatch timestamped</td><td>14 — PlusEV</td></tr>
        <tr><td>Build M29F Bookmaker Disagreement</td><td>M29F</td><td>4 bookmakers via Betwatch</td><td>10 — PlusEV</td></tr>
        <tr><td>Build M29G Market Timing</td><td>M29G</td><td>Betwatch live</td><td>8 — PlusEV</td></tr>
      </tbody>
    </table>
  </div>

  <div style="background:rgba(167,139,250,.04);border:1px solid rgba(167,139,250,.25);border-radius:10px;padding:16px 20px;">
    <div style="font-size:14px;font-weight:700;color:var(--violet);margin-bottom:10px;">LONGER TERM — Phase 3 PlusEV Audit + AlphaRace (1–3 months)</div>
    <div style="font-size:12px;color:var(--text-dim);line-height:1.7;">
      1. Audit FE1–93 (669 PlusEV features) — determine which can be rebuilt from Topaz to convert to 50/50 equity<br>
      2. Estimated 30–50% of FE1–93 can be Topaz-rebuilt — that's 200–330 features converting to full equity<br>
      3. AlphaRace modules — attempt Topaz rebuild using TrueSkill field distribution + Topaz grade columns<br>
      4. Remaining PlusEV FE features — negotiate equity split with Heath for Phase 3 integration<br>
      5. Full v1.6 architecture incorporating all Phase 3 features
    </div>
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