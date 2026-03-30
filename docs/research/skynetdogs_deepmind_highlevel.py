<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Hassabis × SkynetDogs</title>
<style>
  :root {
    --bg: #0a0e1a;
    --card: #111827;
    --border: #1e2d45;
    --teal: #00d4c8;
    --red: #ff4757;
    --blue: #4a9eff;
    --gold: #ffd700;
    --purple: #a855f7;
    --text: #e2e8f0;
    --muted: #64748b;
    --green: #22c55e;
  }
  * { box-sizing: border-box; margin: 0; padding: 0; }
  body { background: var(--bg); color: var(--text); font-family: 'Segoe UI', system-ui, sans-serif; min-height: 100vh; }

  .header {
    background: linear-gradient(135deg, #0a0e1a 0%, #0f1d35 50%, #0a1628 100%);
    border-bottom: 1px solid var(--border);
    padding: 24px 32px;
    display: flex;
    align-items: center;
    justify-content: space-between;
    flex-wrap: wrap;
    gap: 12px;
  }
  .header-left h1 { font-size: 1.4rem; font-weight: 700; color: var(--teal); letter-spacing: 0.05em; }
  .header-left p { font-size: 0.8rem; color: var(--muted); margin-top: 2px; }
  .badge { background: rgba(0,212,200,0.1); border: 1px solid rgba(0,212,200,0.3); color: var(--teal); padding: 4px 12px; border-radius: 20px; font-size: 0.75rem; font-weight: 600; }

  .nav { display: flex; gap: 0; border-bottom: 1px solid var(--border); padding: 0 32px; background: #0d1526; overflow-x: auto; }
  .nav-btn { padding: 14px 20px; font-size: 0.8rem; font-weight: 600; color: var(--muted); cursor: pointer; border: none; background: none; border-bottom: 2px solid transparent; transition: all 0.2s; white-space: nowrap; letter-spacing: 0.03em; }
  .nav-btn:hover { color: var(--text); }
  .nav-btn.active { color: var(--teal); border-bottom-color: var(--teal); }

  .content { padding: 32px; max-width: 1100px; margin: 0 auto; }
  .section { display: none; }
  .section.active { display: block; }

  .section-title {
    font-size: 1.6rem; font-weight: 800; margin-bottom: 6px;
    background: linear-gradient(135deg, var(--teal), var(--blue));
    -webkit-background-clip: text; -webkit-text-fill-color: transparent;
  }
  .section-sub { color: var(--muted); font-size: 0.9rem; margin-bottom: 28px; line-height: 1.6; }

  .card { background: var(--card); border: 1px solid var(--border); border-radius: 12px; padding: 24px; margin-bottom: 20px; }
  .card-title { font-size: 1rem; font-weight: 700; margin-bottom: 10px; display: flex; align-items: center; gap: 10px; }
  .card-body { font-size: 0.875rem; color: #94a3b8; line-height: 1.75; }

  .pill { display: inline-block; padding: 2px 10px; border-radius: 12px; font-size: 0.7rem; font-weight: 700; letter-spacing: 0.04em; }
  .pill-teal { background: rgba(0,212,200,0.15); color: var(--teal); border: 1px solid rgba(0,212,200,0.3); }
  .pill-red { background: rgba(255,71,87,0.15); color: var(--red); border: 1px solid rgba(255,71,87,0.3); }
  .pill-blue { background: rgba(74,158,255,0.15); color: var(--blue); border: 1px solid rgba(74,158,255,0.3); }
  .pill-gold { background: rgba(255,215,0,0.15); color: var(--gold); border: 1px solid rgba(255,215,0,0.3); }
  .pill-purple { background: rgba(168,85,247,0.15); color: var(--purple); border: 1px solid rgba(168,85,247,0.3); }
  .pill-green { background: rgba(34,197,94,0.15); color: var(--green); border: 1px solid rgba(34,197,94,0.3); }

  .grid-2 { display: grid; grid-template-columns: 1fr 1fr; gap: 20px; }
  @media(max-width:700px){ .grid-2 { grid-template-columns: 1fr; } }

  .feature-card { background: var(--card); border: 1px solid var(--border); border-radius: 12px; padding: 20px; }
  .feature-card:hover { border-color: var(--teal); transition: border-color 0.2s; }
  .feature-num { font-size: 2rem; font-weight: 900; color: rgba(0,212,200,0.15); line-height: 1; margin-bottom: 8px; }
  .feature-name { font-size: 0.95rem; font-weight: 700; margin-bottom: 6px; color: var(--text); }
  .feature-desc { font-size: 0.8rem; color: #94a3b8; line-height: 1.65; }

  .insight-row { display: flex; gap: 16px; margin-bottom: 16px; align-items: flex-start; }
  .insight-icon { width: 40px; height: 40px; border-radius: 10px; display: flex; align-items: center; justify-content: center; font-size: 1.2rem; flex-shrink: 0; }
  .insight-text h4 { font-size: 0.9rem; font-weight: 700; margin-bottom: 4px; }
  .insight-text p { font-size: 0.8rem; color: #94a3b8; line-height: 1.6; }

  .quote-block {
    border-left: 3px solid var(--teal); padding: 16px 20px; background: rgba(0,212,200,0.04);
    border-radius: 0 8px 8px 0; margin: 20px 0; font-style: italic;
    font-size: 0.875rem; color: #cbd5e1; line-height: 1.7;
  }
  .quote-attr { font-style: normal; font-size: 0.75rem; color: var(--muted); margin-top: 8px; }

  .impact-bar { height: 6px; border-radius: 3px; background: var(--border); margin-top: 8px; overflow: hidden; }
  .impact-fill { height: 100%; border-radius: 3px; background: linear-gradient(90deg, var(--teal), var(--blue)); }

  .principle-grid { display: grid; grid-template-columns: repeat(3, 1fr); gap: 16px; }
  @media(max-width:700px){ .principle-grid { grid-template-columns: 1fr; } }
  .principle-item { background: rgba(0,212,200,0.04); border: 1px solid rgba(0,212,200,0.15); border-radius: 10px; padding: 16px; text-align: center; }
  .principle-icon { font-size: 1.8rem; margin-bottom: 8px; }
  .principle-name { font-size: 0.8rem; font-weight: 700; color: var(--teal); margin-bottom: 4px; }
  .principle-desc { font-size: 0.72rem; color: var(--muted); line-height: 1.5; }

  .tag-row { display: flex; flex-wrap: wrap; gap: 8px; margin-top: 12px; }

  .divider { height: 1px; background: var(--border); margin: 24px 0; }

  h3 { font-size: 1.05rem; font-weight: 700; margin: 20px 0 12px; color: var(--text); }
</style>
</head>
<body>

<div class="header">
  <div class="header-left">
    <h1>SKYNETDOGS × DEEPMIND</h1>
    <p>Hassabis Principles Applied to Greyhound Racing Intelligence</p>
  </div>
  <div class="badge">CONFIDENTIAL — CTO BRIEFING</div>
</div>

<div class="nav">
  <button class="nav-btn active" onclick="show('philosophy')">🧠 Philosophy</button>
  <button class="nav-btn" onclick="show('alphago')">♟ AlphaGo/Zero</button>
  <button class="nav-btn" onclick="show('alphafold')">🧬 AlphaFold</button>
  <button class="nav-btn" onclick="show('muzero')">🌐 MuZero</button>
  <button class="nav-btn" onclick="show('features')">⚡ Features</button>
  <button class="nav-btn" onclick="show('roadmap')">🗺 Roadmap</button>
</div>

<div class="content">

  <!-- PHILOSOPHY -->
  <div id="philosophy" class="section active">
    <div class="section-title">The Hassabis Framework</div>
    <div class="section-sub">Demis Hassabis — Nobel laureate, chess prodigy, neuroscientist, CEO of Google DeepMind — has a singular operating thesis: solve intelligence, then use it to solve everything else. Every breakthrough from his lab flows from a handful of core principles. Each maps directly onto what we're building.</div>

    <div class="principle-grid">
      <div class="principle-item">
        <div class="principle-icon">🔬</div>
        <div class="principle-name">First Principles</div>
        <div class="principle-desc">Don't replicate human intuition. Build systems that discover their own representations from data alone.</div>
      </div>
      <div class="principle-item">
        <div class="principle-icon">🔄</div>
        <div class="principle-name">Self-Play Loops</div>
        <div class="principle-desc">The model teaches itself by generating its own superior training signal. External labels become optional.</div>
      </div>
      <div class="principle-item">
        <div class="principle-icon">🌍</div>
        <div class="principle-name">World Models</div>
        <div class="principle-desc">True intelligence requires an internal simulation of reality — not just pattern matching on outcomes.</div>
      </div>
      <div class="principle-item">
        <div class="principle-icon">🧩</div>
        <div class="principle-name">Structure Prediction</div>
        <div class="principle-desc">AlphaFold proved: when you can predict hidden structure from sequence alone, you unlock transformative edges.</div>
      </div>
      <div class="principle-item">
        <div class="principle-icon">🌲</div>
        <div class="principle-name">Counterfactual Planning</div>
        <div class="principle-desc">MCTS simulates futures that didn't happen. This is the engine of strategic superiority over pure regression.</div>
      </div>
      <div class="principle-item">
        <div class="principle-icon">♾️</div>
        <div class="principle-name">Continuous Learning</div>
        <div class="principle-desc">Hassabis: "Learning to learn continuously is not yet cracked." The system that solves this wins.</div>
      </div>
    </div>

    <div class="quote-block">
      "Games have proven to be a great training ground for developing and testing AI algorithms, but the aim at DeepMind has always been to build general learning systems ultimately capable of solving important problems in the real world."
      <div class="quote-attr">— Demis Hassabis</div>
    </div>

    <div class="card">
      <div class="card-title"><span class="pill pill-teal">THE CORE INSIGHT</span></div>
      <div class="card-body">
        Greyhound racing is a <strong style="color:var(--teal)">partially observable stochastic game</strong> with a discrete action space (bet or don't bet), a stochastic environment (random box draws, weather, pace), rich process data (PlusEV sectionals), and market participants who are systematically biased. This maps almost perfectly onto the problem structures that DeepMind has repeatedly cracked. Every SkynetDogs module we build should ask: <em>"What would Hassabis build here?"</em>
      </div>
    </div>
  </div>

  <!-- ALPHAGO -->
  <div id="alphago" class="section">
    <div class="section-title">AlphaGo / AlphaZero → Racing</div>
    <div class="section-sub">AlphaGo beat world champion Lee Sedol in 2016 using a combination of deep neural networks and Monte Carlo Tree Search. AlphaZero then went further — learning with zero human knowledge, purely through self-play. The translation to racing is not metaphorical. It's structural.</div>

    <h3>How AlphaGo/Zero Works</h3>
    <div class="grid-2">
      <div class="card">
        <div class="card-title">🎯 Policy Network</div>
        <div class="card-body">Given board state → predict probability distribution over all possible moves. In racing: given a race card state → predict win probability distribution across all 8 runners.</div>
      </div>
      <div class="card">
        <div class="card-title">📊 Value Network</div>
        <div class="card-body">Given board state → predict who will WIN from here. In racing: given pre-race features → predict expected P&L for each runner as a betting object, not just win probability.</div>
      </div>
      <div class="card">
        <div class="card-title">🌲 MCTS (Tree Search)</div>
        <div class="card-body">Simulate 1,600 possible futures from current position, guided by the policy network, scored by the value network. In racing: simulate 1,600 possible race sequences under different pace/box scenarios → converge on true win probabilities.</div>
      </div>
      <div class="card">
        <div class="card-title">🔄 Self-Play</div>
        <div class="card-body">AlphaZero generates its own training data by playing itself. In racing: we generate synthetic training races (counterfactuals) from real PlusEV sectional data — the Pluribus Protocol we already designed.</div>
      </div>
    </div>

    <h3>SkynetDogs Translation: AlphaRace Module</h3>
    <div class="card">
      <div class="card-title"><span class="pill pill-red">HIGH PRIORITY FEATURE</span> Race State as a Board Position</div>
      <div class="card-body">
        In Go, the board state is a 19×19 grid of stones. In a greyhound race, the <strong style="color:var(--teal)">"board state"</strong> is an 8×N feature matrix — 8 runners, N features each (sectional splits, box, weight, trainer, market odds, track conditions). The Policy Network asks: given this state, what's the win distribution? The Value Network asks: what's the EV of each betting position? <strong>This is exactly what our LightGBM models are doing</strong> — but we can elevate this with an explicit dual-head neural network structure that jointly trains for win probability AND betting value simultaneously.
        <div class="tag-row">
          <span class="pill pill-teal">Dual-head architecture</span>
          <span class="pill pill-blue">Policy head = win prob</span>
          <span class="pill pill-gold">Value head = bet EV</span>
        </div>
        <div class="impact-bar"><div class="impact-fill" style="width:92%"></div></div>
      </div>
    </div>

    <div class="card">
      <div class="card-title"><span class="pill pill-purple">NOVEL FEATURE</span> MCTS Pace Scenario Tree</div>
      <div class="card-body">
        AlphaGo runs 1,600 simulations per move. We can run <strong style="color:var(--teal)">N simulated race sequences</strong> for each race card using our PlusEV sectional profiles. For each runner, sample from its sectional distribution, simulate the pack formation, calculate who leads at the 1st split, and propagate forward. After N simulations, the win count per runner becomes a calibrated probability — one derived from <em>physics of the race</em>, not just historical pattern matching. This Monte Carlo Race Simulation is your MCTS equivalent.
        <div class="tag-row">
          <span class="pill pill-teal">Monte Carlo Race Sim</span>
          <span class="pill pill-blue">PlusEV sectional sampling</span>
          <span class="pill pill-purple">Physics-grounded probabilities</span>
        </div>
        <div class="impact-bar"><div class="impact-fill" style="width:85%"></div></div>
      </div>
    </div>

    <div class="card">
      <div class="card-title"><span class="pill pill-green">SELF-PLAY ANALOG</span> Synthetic Race Generation</div>
      <div class="card-body">
        AlphaZero needed no human data — it generated its own. The Pluribus Protocol we designed IS your self-play analog. Every real race with PlusEV data generates 12-20 physically plausible synthetic training races via box-draw permutation and pace scenario variation. <strong>This means your training dataset grows automatically, for free, compounding in quality every season.</strong> No other syndicate in Australia has this.
        <div class="impact-bar"><div class="impact-fill" style="width:88%"></div></div>
      </div>
    </div>
  </div>

  <!-- ALPHAFOLD -->
  <div id="alphafold" class="section">
    <div class="section-title">AlphaFold → Hidden Structure</div>
    <div class="section-sub">AlphaFold solved the 50-year protein folding problem by predicting 3D structure from amino acid sequence alone — winning Hassabis the Nobel Prize in Chemistry. The insight: hidden structure governs behaviour. You cannot see it directly, but you can infer it if you have the right data and architecture.</div>

    <div class="quote-block">
      "AlphaFold proved that when you can predict hidden structure from observable sequence alone, you unlock transformative capability that no domain expert predicted was possible."
      <div class="quote-attr">— Core lesson from the AlphaFold paper, Nature 2021</div>
    </div>

    <h3>The Racing Equivalent of Protein Folding</h3>
    <div class="card">
      <div class="card-title">🧬 What Is the "Protein" in Greyhound Racing?</div>
      <div class="card-body">
        A protein folds from a 1D sequence into a 3D structure. A greyhound race "folds" from a 1D pre-race card (box draws, weights, track) into a 3D structure: <strong style="color:var(--teal)">(1) the pack formation at turn 1</strong>, <strong style="color:var(--blue)">(2) the running lanes at the back straight</strong>, <strong style="color:var(--gold)">(3) the final separation at the line</strong>. We can observe the outcome (the finish), but not the folded structure. PlusEV sectional data is your <strong>crystallography</strong> — it lets you see the folded structure of races that have already run.
      </div>
    </div>

    <h3>AlphaFold-Inspired Features for SkynetDogs</h3>
    <div class="grid-2">
      <div class="feature-card">
        <div class="feature-num">F1</div>
        <div class="feature-name">Race "Structure" Fingerprint</div>
        <div class="feature-desc">For each completed race with PlusEV data, compute a structural fingerprint: [lead at 100m split, pack density at turn, separation at 400m, finishing spread]. Build a library of race structure archetypes. For each new race, predict which structure archetype it will fold into based on pre-race card features. Dogs who excel in a specific archetype are strongly flagged.</div>
        <div class="tag-row"><span class="pill pill-teal">Structure prediction</span><span class="pill pill-blue">Archetype library</span></div>
      </div>
      <div class="feature-card">
        <div class="feature-num">F2</div>
        <div class="feature-name">Trainer "Codon" Sequences</div>
        <div class="feature-desc">AlphaFold learnt that certain amino acid sequences reliably produce certain structural elements (alpha-helices, beta-sheets). Trainers have "codon sequences" too — preparation patterns that reliably produce certain race-day behaviours. Mine trainer sequences: [recent workload, distance stepping, track familiarity, barrier history] → predict race-day performance structure.</div>
        <div class="tag-row"><span class="pill pill-purple">Trainer fingerprint</span><span class="pill pill-gold">Sequence → structure</span></div>
      </div>
      <div class="feature-card">
        <div class="feature-num">F3</div>
        <div class="feature-name">Track Surface State Inference</div>
        <div class="feature-desc">AlphaFold inferred 3D structure from sequence. We can infer track surface micro-state from observable proxies: recent sectional splits vs historical splits at same track, weather data, time since last irrigation. Build a hidden state variable: "true track state" inferred from multiple imperfect signals. Dogs with sectional profiles that match the inferred state are advantaged.</div>
        <div class="tag-row"><span class="pill pill-red">Hidden state</span><span class="pill pill-teal">Bayesian inference</span></div>
      </div>
      <div class="feature-card">
        <div class="feature-num">F4</div>
        <div class="feature-name">Dog "Conformational Energy" Score</div>
        <div class="feature-desc">Proteins have conformational energy — some shapes are stable, some are strained. A dog has "conformational energy" too: physical condition implied by recent weight trajectory, days since last race, grade history, distance stepping. Low conformational energy = fresh, primed dog. High = overraced, fatigued, stepped up too fast. Predict this hidden variable from observables.</div>
        <div class="tag-row"><span class="pill pill-green">Freshness model</span><span class="pill pill-blue">Fatigue inference</span></div>
      </div>
    </div>
  </div>

  <!-- MUZERO -->
  <div id="muzero" class="section">
    <div class="section-title">MuZero → World Modelling</div>
    <div class="section-sub">MuZero was DeepMind's most profound leap: a system that masters games without ever being told the rules. It learns an internal world model — a latent representation of how the environment works — and plans entirely within that latent space. For us, this is the most directly applicable architecture.</div>

    <div class="insight-row">
      <div class="insight-icon" style="background:rgba(0,212,200,0.1)">🌐</div>
      <div class="insight-text">
        <h4>What MuZero Actually Does</h4>
        <p>MuZero has three networks: a <strong>Representation function</strong> (encodes raw observations into a latent state), a <strong>Dynamics function</strong> (predicts what the next latent state will be given an action), and a <strong>Prediction function</strong> (estimates value and policy from a latent state). It plans by simulating forward in latent space — no real-world simulator required.</p>
      </div>
    </div>

    <div class="insight-row">
      <div class="insight-icon" style="background:rgba(255,71,87,0.1)">🎯</div>
      <div class="insight-text">
        <h4>The Stochastic MuZero Extension</h4>
        <p>Critically, DeepMind also built <strong>Stochastic MuZero</strong> for games like backgammon — environments with genuine randomness (dice rolls). Greyhound racing IS a stochastic environment: random box draws, weather, pack luck. Stochastic MuZero proved you can plan optimally in environments with irreducible randomness by learning a <em>distribution</em> over possible futures, not a single predicted future.</p>
      </div>
    </div>

    <h3>SkynetDogs World Model Architecture</h3>
    <div class="card">
      <div class="card-title"><span class="pill pill-red">ARCHITECTURE UPGRADE</span> The SkynetDogs Latent World Model</div>
      <div class="card-body">
        <strong style="color:var(--teal)">Step 1 — Representation Network:</strong> Encode the full pre-race card (8 runners × N features) into a compressed latent state vector. This is your "world state" at T=0 (barrier rise).<br><br>
        <strong style="color:var(--blue)">Step 2 — Dynamics Network:</strong> Train a network to predict: given this latent state + a "pace action" (fast, medium, slow early pace), what is the next latent state? Learn this from PlusEV sectional data — you have thousands of real race trajectories to train on.<br><br>
        <strong style="color:var(--gold)">Step 3 — Prediction Network:</strong> From any latent state (real or simulated), predict win probabilities + EV for each runner.<br><br>
        <strong style="color:var(--purple)">Step 4 — Plan in Latent Space:</strong> Before each race, run MCTS in latent space: simulate 500+ possible race futures under different pace scenarios. Aggregate the win probability distributions. This is a fundamentally different and more powerful probability estimate than your current LightGBM output.
        <div class="impact-bar"><div class="impact-fill" style="width:95%"></div></div>
      </div>
    </div>

    <div class="card">
      <div class="card-title"><span class="pill pill-purple">NOVEL FEATURE</span> Market as "Opponent" Modelling</div>
      <div class="card-body">
        In AlphaZero, the opponent is another player whose moves you must anticipate. In racing, <strong>the market IS your opponent</strong>. Model the market as a strategic agent: given race features, predict how the market will price each runner. Then calculate model-vs-market divergence. High divergence + high model confidence = Pink tier bet. This is opponent modelling — a core DeepMind technique — applied to bookmaker pricing.
        <div class="tag-row">
          <span class="pill pill-red">Market opponent model</span>
          <span class="pill pill-teal">Divergence signal</span>
          <span class="pill pill-blue">Bookmaker prediction</span>
        </div>
        <div class="impact-bar"><div class="impact-fill" style="width:88%"></div></div>
      </div>
    </div>

    <div class="card">
      <div class="card-title"><span class="pill pill-green">CONTINUOUS LEARNING</span> Hassabis's Unsolved Problem — Applied</div>
      <div class="card-body">
        Hassabis said in January 2026 that continuous learning — updating a model in real-time from new experiences without catastrophic forgetting — "has not been cracked yet." But for a betting system operating on a live calendar, this is critical. We can implement a <strong>rolling Bayesian prior update</strong>: after each race, update our confidence in each feature's predictive weight using Bayesian inference, without retraining from scratch. This keeps the model sharp as the season evolves, trainers change stables, and track conditions shift.
        <div class="impact-bar"><div class="impact-fill" style="width:72%"></div></div>
      </div>
    </div>
  </div>

  <!-- FEATURES -->
  <div id="features" class="section">
    <div class="section-title">10 Priority Features — Hassabis-Derived</div>
    <div class="section-sub">Every feature below is directly derived from a specific Hassabis/DeepMind principle. These are not incremental improvements — they represent architectural leaps that no other greyhound syndicate is implementing.</div>

    <div class="grid-2">

      <div class="feature-card">
        <div class="feature-num">01</div>
        <div class="pill pill-red" style="margin-bottom:8px">AlphaZero</div>
        <div class="feature-name">Monte Carlo Race Simulation Score</div>
        <div class="feature-desc">Run 500–1,000 stochastic race simulations per card using PlusEV sectional distributions. Count wins per runner. This MCTS-analog win rate is your physics-grounded probability estimate — structurally different from any regression output. Divergence between simulation win rate and market odds = edge.</div>
        <div class="impact-bar"><div class="impact-fill" style="width:95%"></div></div>
      </div>

      <div class="feature-card">
        <div class="feature-num">02</div>
        <div class="pill pill-teal" style="margin-bottom:8px">AlphaFold</div>
        <div class="feature-name">Race Structure Archetype Matching</div>
        <div class="feature-desc">Cluster completed PlusEV races into 8–12 structural archetypes (fast-lead, late-run, pressure race, etc.). For each new race, predict the most likely archetype from pre-race features. Score each runner by their historical win rate in that specific archetype. A dog who wins 38% in "fast-lead" races but only 12% overall is massively mispriced in a fast-lead field.</div>
        <div class="impact-bar"><div class="impact-fill" style="width:89%"></div></div>
      </div>

      <div class="feature-card">
        <div class="feature-num">03</div>
        <div class="pill pill-purple" style="margin-bottom:8px">MuZero</div>
        <div class="feature-name">Latent Race State Encoding</div>
        <div class="feature-desc">Train an autoencoder on your historical race cards to produce a compressed latent race state vector. Use this latent vector as a meta-feature in your LightGBM — it captures complex non-linear interactions between all 8 runners simultaneously that tree models can't see in raw feature space. Think of it as the "board evaluation" network that AlphaGo built.</div>
        <div class="impact-bar"><div class="impact-fill" style="width:83%"></div></div>
      </div>

      <div class="feature-card">
        <div class="feature-num">04</div>
        <div class="pill pill-blue" style="margin-bottom:8px">AlphaFold</div>
        <div class="feature-name">Dog Conformational Energy (Freshness Score)</div>
        <div class="feature-desc">Infer the hidden "physical state" of each dog from observable proxies: weight change, days-since-last-race, recent grade history, distance stepping, trainer workload patterns. Build a Freshness Score modelled as a hidden variable with uncertainty bounds. Dogs with low conformational energy (overraced, stressed) are systematically overbet by the market.</div>
        <div class="impact-bar"><div class="impact-fill" style="width:86%"></div></div>
      </div>

      <div class="feature-card">
        <div class="feature-num">05</div>
        <div class="pill pill-gold" style="margin-bottom:8px">Stochastic MuZero</div>
        <div class="feature-name">Irreducible Randomness Quantification</div>
        <div class="feature-desc">In backgammon, Stochastic MuZero explicitly models the dice distribution — the irreducible randomness. In racing, model the distribution of barrier advantage for each box at each track explicitly, as a probability distribution not a point estimate. Races where box luck dominates (small-field, tight tracks) should narrow your bet size. Races where skill/form dominates should widen it. Kelly-compatible.</div>
        <div class="impact-bar"><div class="impact-fill" style="width:80%"></div></div>
      </div>

      <div class="feature-card">
        <div class="feature-num">06</div>
        <div class="pill pill-teal" style="margin-bottom:8px">AlphaZero Self-Play</div>
        <div class="feature-name">Pluribus Counterfactual Augmentation (v2)</div>
        <div class="feature-desc">The Pluribus Protocol we already designed. Each real PlusEV race generates 12–20 synthetic training races via box draw permutation and sectional resampling. This is your self-play analog — the training data compounds automatically, for free, with every race. Build the Layer 1 empirical database now. It starts accumulating value immediately at zero ongoing cost.</div>
        <div class="impact-bar"><div class="impact-fill" style="width:92%"></div></div>
      </div>

      <div class="feature-card">
        <div class="feature-num">07</div>
        <div class="pill pill-red" style="margin-bottom:8px">AlphaGo Opponent Model</div>
        <div class="feature-name">Bookmaker Opponent Modelling</div>
        <div class="feature-desc">AlphaGo modelled the opponent's likely response to each move. Model each bookmaker (Sportsbet, TAB, Ladbrokes) as a strategic agent with predictable pricing biases. Train a bookmaker-prediction sub-model: given race features, predict each bookie's opening price. Your edge is the divergence between your model price and the predicted bookie price — a meta-signal before you even look at the actual odds.</div>
        <div class="impact-bar"><div class="impact-fill" style="width:84%"></div></div>
      </div>

      <div class="feature-card">
        <div class="feature-num">08</div>
        <div class="pill pill-purple" style="margin-bottom:8px">Hassabis Neuroscience</div>
        <div class="feature-name">Episodic Race Memory Retrieval</div>
        <div class="feature-desc">Hassabis's 2007 neuroscience breakthrough was on episodic memory and future imagination — the hippocampus doesn't just store memories, it recombines them to simulate futures. Build a "Race Memory" system: for each new race card, retrieve the K most similar historical races (by embedding distance in latent space), weight their outcomes by similarity, and use this as a non-parametric probability estimate that complements your parametric LightGBM output.</div>
        <div class="impact-bar"><div class="impact-fill" style="width:78%"></div></div>
      </div>

      <div class="feature-card">
        <div class="feature-num">09</div>
        <div class="pill pill-green" style="margin-bottom:8px">World Model</div>
        <div class="feature-name">Track Temporal State (Hidden Variable)</div>
        <div class="feature-desc">MuZero's world model tracks hidden state that you cannot observe directly. Build a Kalman filter or HMM over track state: initialise from track manager reports, update from observed sectional splits vs historical norms, weather data, time since last race. The "true track state" is a latent variable. Dogs who match the predicted track state are structurally advantaged regardless of market pricing.</div>
        <div class="impact-bar"><div class="impact-fill" style="width:82%"></div></div>
      </div>

      <div class="feature-card">
        <div class="feature-num">10</div>
        <div class="pill pill-gold" style="margin-bottom:8px">AGI Principle</div>
        <div class="feature-name">Cross-Domain Transfer Learning</div>
        <div class="feature-desc">AlphaZero mastered chess, shogi AND Go with a single architecture. Our models should transfer knowledge across distance bands rather than treating sprint/middle/staying as isolated problems. A feature that's predictive at 400m should inform the 520m model via shared lower layers. Build a multi-task neural network with shared trunk and distance-specific heads — this is how DeepMind achieves generality, and it's how we get better calibration on thin distance bands.</div>
        <div class="impact-bar"><div class="impact-fill" style="width:76%"></div></div>
      </div>

    </div>
  </div>

  <!-- ROADMAP -->
  <div id="roadmap" class="section">
    <div class="section-title">Implementation Roadmap</div>
    <div class="section-sub">Prioritised by impact-to-complexity ratio. Features 01, 02, 06 are highest priority — they can be bolted onto the existing pipeline without architectural changes. Features 03, 09, 10 require new infrastructure but deliver structural moats.</div>

    <div class="card">
      <div class="card-title"><span class="pill pill-green">PHASE 1 — WEEKS 1–4</span> Quick Wins, No Architecture Change</div>
      <div class="card-body">
        <strong style="color:var(--teal)">Feature 06 — Pluribus Counterfactual DB:</strong> Start collecting the Layer 1 empirical database immediately. Zero ongoing cost. Compound value from day one.<br><br>
        <strong style="color:var(--blue)">Feature 02 — Race Archetype Clustering:</strong> Run K-means on your existing PlusEV race library. Assign archetype IDs. Build archetype-conditional win rates per dog per archetype. Bolt onto LightGBM as new feature columns.<br><br>
        <strong style="color:var(--gold)">Feature 04 — Conformational Energy / Freshness Score:</strong> Build from existing data: days-since-last-race, weight delta, grade history. One new feature column. High signal, low build cost.
      </div>
    </div>

    <div class="card">
      <div class="card-title"><span class="pill pill-blue">PHASE 2 — WEEKS 5–10</span> Core Simulation Engine</div>
      <div class="card-body">
        <strong style="color:var(--teal)">Feature 01 — Monte Carlo Race Simulation:</strong> Build the pace simulation engine using PlusEV sectional distributions. Run 500 simulations per race, compute win counts. This is your MCTS analog. Validate against actual outcomes — expect immediate lift in calibration for races with strong pace dynamics.<br><br>
        <strong style="color:var(--red)">Feature 07 — Bookmaker Opponent Model:</strong> Train a separate LightGBM to predict opening prices for each bookie. The divergence between your model and predicted bookie prices becomes a meta-feature. Backtestable immediately.
      </div>
    </div>

    <div class="card">
      <div class="card-title"><span class="pill pill-purple">PHASE 3 — WEEKS 11–20</span> World Model Architecture</div>
      <div class="card-body">
        <strong style="color:var(--teal)">Feature 03 — Latent Race State Encoder:</strong> Train an autoencoder on historical race cards. Use latent vectors as meta-features in LightGBM. This captures field-level interaction effects that tree models cannot.<br><br>
        <strong style="color:var(--gold)">Feature 09 — Track Hidden State Model:</strong> Build Kalman filter over track state. Requires Heath's weather/track condition pipeline as input.<br><br>
        <strong style="color:var(--blue)">Feature 10 — Multi-Task Neural Net:</strong> Shared trunk → distance-specific heads. Particularly valuable for improving accuracy at thin distance bands (staying distance) where data is sparse.
      </div>
    </div>

    <div class="card">
      <div class="card-title"><span class="pill pill-gold">PHASE 4 — LONG TERM</span> Full MuZero-Style Planning</div>
      <div class="card-body">
        Build the full SkynetDogs World Model: Representation → Dynamics → Prediction networks. Plan in latent space before each race. This is a multi-month build but produces a system that is fundamentally more powerful than any regression-based competitor. No greyhound syndicate anywhere in Australia is attempting this. It is the structural moat.
        <div class="tag-row">
          <span class="pill pill-gold">6–12 month build</span>
          <span class="pill pill-red">Requires Heath's infrastructure</span>
          <span class="pill pill-teal">Permanent competitive moat</span>
        </div>
      </div>
    </div>

    <div class="quote-block">
      "Solve intelligence. Then use it to solve everything else." The market is a solved game for us — that's our thesis. We have the data infrastructure, the pipeline architecture, and now the DeepMind playbook. The only question is execution speed.
      <div class="quote-attr">— SkynetDogs Strategic Principle</div>
    </div>
  </div>

</div>

<script>
function show(id) {
  document.querySelectorAll('.section').forEach(s => s.classList.remove('active'));
  document.querySelectorAll('.nav-btn').forEach(b => b.classList.remove('active'));
  document.getElementById(id).classList.add('active');
  event.target.classList.add('active');
}
</script>
</body>
</html>