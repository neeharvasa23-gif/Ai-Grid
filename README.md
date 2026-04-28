# Ai-Grid
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>AI Grid — Power Consumption Predictor</title>
<link href="https://fonts.googleapis.com/css2?family=Syne:wght@400;500;600;700;800&family=DM+Mono:wght@300;400;500&display=swap" rel="stylesheet">
<style>
  :root {
    --bg: #0a0e1a;
    --bg2: #0f1526;
    --bg3: #141b30;
    --surface: #1a2238;
    --surface2: #202840;
    --border: rgba(99,140,255,0.12);
    --border2: rgba(99,140,255,0.22);
    --accent: #4f8cff;
    --accent2: #00e5a0;
    --accent3: #ff6b6b;
    --accent4: #ffc94a;
    --text: #e8edf8;
    --text2: #8a96b8;
    --text3: #4a5470;
    --thermal: #ff6b6b;
    --hydro: #00e5a0;
    --nuclear: #4f8cff;
    --renewable: #ffc94a;
    --central: #b57bff;
    --state: #00d4e5;
    --glow: 0 0 40px rgba(79,140,255,0.15);
  }

  * { box-sizing: border-box; margin: 0; padding: 0; }

  body {
    font-family: 'Syne', sans-serif;
    background: var(--bg);
    color: var(--text);
    min-height: 100vh;
    overflow-x: hidden;
  }

  /* Animated grid background */
  body::before {
    content: '';
    position: fixed;
    inset: 0;
    background-image:
      linear-gradient(rgba(79,140,255,0.04) 1px, transparent 1px),
      linear-gradient(90deg, rgba(79,140,255,0.04) 1px, transparent 1px);
    background-size: 48px 48px;
    pointer-events: none;
    z-index: 0;
  }

  /* Glow orbs */
  .orb {
    position: fixed;
    border-radius: 50%;
    filter: blur(80px);
    pointer-events: none;
    z-index: 0;
    opacity: 0.35;
  }
  .orb1 { width: 600px; height: 600px; background: radial-gradient(circle, rgba(79,140,255,0.3) 0%, transparent 70%); top: -200px; left: -200px; }
  .orb2 { width: 500px; height: 500px; background: radial-gradient(circle, rgba(0,229,160,0.2) 0%, transparent 70%); bottom: -150px; right: -150px; }
  .orb3 { width: 300px; height: 300px; background: radial-gradient(circle, rgba(181,123,255,0.2) 0%, transparent 70%); top: 40%; left: 60%; }

  .container {
    position: relative;
    z-index: 1;
    max-width: 1100px;
    margin: 0 auto;
    padding: 0 2rem 4rem;
  }

  /* HEADER */
  header {
    padding: 3rem 0 2.5rem;
    display: flex;
    align-items: flex-start;
    justify-content: space-between;
    border-bottom: 1px solid var(--border);
    margin-bottom: 2.5rem;
    animation: fadeDown 0.7s ease both;
  }

  .logo-area { display: flex; flex-direction: column; gap: 6px; }

  .logo-tag {
    display: inline-flex;
    align-items: center;
    gap: 8px;
    font-size: 10px;
    letter-spacing: 0.18em;
    color: var(--accent);
    text-transform: uppercase;
    font-family: 'DM Mono', monospace;
    margin-bottom: 6px;
  }

  .logo-tag::before {
    content: '';
    width: 24px;
    height: 1px;
    background: var(--accent);
  }

  h1 {
    font-size: clamp(28px, 4vw, 44px);
    font-weight: 800;
    letter-spacing: -0.02em;
    line-height: 1.1;
    background: linear-gradient(135deg, #e8edf8 0%, #4f8cff 60%, #00e5a0 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
  }

  .subtitle { font-size: 14px; color: var(--text2); margin-top: 8px; font-weight: 400; }

  .header-stats {
    display: flex;
    gap: 1.5rem;
    align-items: flex-start;
    padding-top: 8px;
  }

  .stat-pill {
    text-align: center;
    padding: 10px 18px;
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 12px;
  }

  .stat-pill .sv { font-size: 20px; font-weight: 700; color: var(--accent2); font-family: 'DM Mono', monospace; }
  .stat-pill .sl { font-size: 10px; color: var(--text3); margin-top: 2px; letter-spacing: 0.05em; }

  /* MAIN LAYOUT */
  .main-grid {
    display: grid;
    grid-template-columns: 1fr 380px;
    gap: 1.5rem;
    align-items: start;
  }

  /* PANEL */
  .panel {
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 20px;
    padding: 1.75rem;
    animation: fadeUp 0.6s ease both;
  }

  .panel-header {
    display: flex;
    align-items: center;
    gap: 10px;
    margin-bottom: 1.5rem;
  }

  .panel-icon {
    width: 36px; height: 36px;
    border-radius: 10px;
    display: flex; align-items: center; justify-content: center;
    font-size: 16px;
  }

  .panel-title { font-size: 13px; font-weight: 600; letter-spacing: 0.06em; text-transform: uppercase; color: var(--text2); }

  /* SLIDERS */
  .inputs-grid {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 1.25rem;
  }

  .input-field { display: flex; flex-direction: column; gap: 8px; }

  .input-label {
    display: flex;
    align-items: center;
    justify-content: space-between;
  }

  .input-label span:first-child {
    font-size: 12px;
    color: var(--text2);
    font-weight: 500;
    display: flex;
    align-items: center;
    gap: 6px;
  }

  .dot {
    width: 8px; height: 8px;
    border-radius: 50%;
    display: inline-block;
    flex-shrink: 0;
  }

  .input-label .cur-val {
    font-size: 13px;
    font-weight: 600;
    font-family: 'DM Mono', monospace;
    color: var(--text);
  }

  input[type=range] {
    -webkit-appearance: none;
    appearance: none;
    width: 100%;
    height: 4px;
    border-radius: 2px;
    outline: none;
    cursor: pointer;
    transition: opacity 0.2s;
  }

  input[type=range]:hover { opacity: 0.9; }

  input[type=range]::-webkit-slider-thumb {
    -webkit-appearance: none;
    width: 16px; height: 16px;
    border-radius: 50%;
    border: 2px solid var(--bg);
    cursor: pointer;
    box-shadow: 0 0 8px rgba(0,0,0,0.4);
    transition: transform 0.15s;
  }

  input[type=range]::-webkit-slider-thumb:hover { transform: scale(1.2); }

  .thermal-slider { background: linear-gradient(90deg, var(--surface2), var(--thermal)); }
  .thermal-slider::-webkit-slider-thumb { background: var(--thermal); }

  .hydro-slider { background: linear-gradient(90deg, var(--surface2), var(--hydro)); }
  .hydro-slider::-webkit-slider-thumb { background: var(--hydro); }

  .nuclear-slider { background: linear-gradient(90deg, var(--surface2), var(--nuclear)); }
  .nuclear-slider::-webkit-slider-thumb { background: var(--nuclear); }

  .renewable-slider { background: linear-gradient(90deg, var(--surface2), var(--renewable)); }
  .renewable-slider::-webkit-slider-thumb { background: var(--renewable); }

  .central-slider { background: linear-gradient(90deg, var(--surface2), var(--central)); }
  .central-slider::-webkit-slider-thumb { background: var(--central); }

  .state-slider { background: linear-gradient(90deg, var(--surface2), var(--state)); }
  .state-slider::-webkit-slider-thumb { background: var(--state); }

  .range-bounds {
    display: flex;
    justify-content: space-between;
    font-size: 9px;
    color: var(--text3);
    font-family: 'DM Mono', monospace;
  }

  /* NUMBER INPUT */
  .num-row {
    display: flex;
    align-items: center;
    gap: 6px;
    margin-top: 2px;
  }

  .num-row input[type=number] {
    width: 80px;
    height: 28px;
    padding: 0 8px;
    font-size: 12px;
    font-family: 'DM Mono', monospace;
    background: var(--bg3);
    border: 1px solid var(--border2);
    border-radius: 8px;
    color: var(--text);
    outline: none;
    transition: border-color 0.2s;
  }

  .num-row input[type=number]:focus { border-color: var(--accent); }
  .num-row input[type=number]::-webkit-inner-spin-button { opacity: 0.3; }

  .unit-tag {
    font-size: 10px;
    color: var(--text3);
    font-family: 'DM Mono', monospace;
  }

  /* PREDICT BUTTON */
  .predict-btn {
    width: 100%;
    margin-top: 1.75rem;
    height: 52px;
    background: linear-gradient(135deg, #3370e0, #4f8cff, #00d4c8);
    border: none;
    border-radius: 14px;
    font-family: 'Syne', sans-serif;
    font-size: 15px;
    font-weight: 700;
    letter-spacing: 0.04em;
    color: #fff;
    cursor: pointer;
    position: relative;
    overflow: hidden;
    transition: transform 0.15s, box-shadow 0.15s;
    box-shadow: 0 4px 24px rgba(79,140,255,0.3);
  }

  .predict-btn::before {
    content: '';
    position: absolute;
    inset: 0;
    background: linear-gradient(135deg, rgba(255,255,255,0.15), transparent);
    opacity: 0;
    transition: opacity 0.2s;
  }

  .predict-btn:hover { transform: translateY(-2px); box-shadow: 0 8px 32px rgba(79,140,255,0.45); }
  .predict-btn:hover::before { opacity: 1; }
  .predict-btn:active { transform: translateY(0); }

  .btn-inner { display: flex; align-items: center; justify-content: center; gap: 10px; }
  .btn-icon { font-size: 18px; }

  /* RIGHT PANEL - RESULT */
  .result-panel { animation: fadeUp 0.6s 0.15s ease both; }

  .big-result {
    background: linear-gradient(135deg, var(--bg3), var(--surface2));
    border: 1px solid var(--border2);
    border-radius: 16px;
    padding: 1.5rem;
    margin-bottom: 1.25rem;
    text-align: center;
    position: relative;
    overflow: hidden;
  }

  .big-result::before {
    content: '';
    position: absolute;
    top: -30px; left: 50%;
    transform: translateX(-50%);
    width: 200px; height: 200px;
    background: radial-gradient(circle, rgba(79,140,255,0.12) 0%, transparent 70%);
    pointer-events: none;
  }

  .result-label {
    font-size: 10px;
    letter-spacing: 0.14em;
    color: var(--text3);
    text-transform: uppercase;
    font-family: 'DM Mono', monospace;
    margin-bottom: 8px;
  }

  .result-number {
    font-size: 52px;
    font-weight: 800;
    line-height: 1;
    font-family: 'DM Mono', monospace;
    background: linear-gradient(135deg, #ffffff, #4f8cff);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    transition: all 0.3s ease;
  }

  .result-unit {
    font-size: 13px;
    color: var(--text2);
    margin-top: 6px;
    font-family: 'DM Mono', monospace;
  }

  /* CONTRIBUTION BARS */
  .contrib-section { margin-bottom: 1.25rem; }

  .contrib-bar {
    margin-bottom: 10px;
  }

  .bar-meta {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 5px;
  }

  .bar-name {
    font-size: 11px;
    color: var(--text2);
    display: flex;
    align-items: center;
    gap: 6px;
  }

  .bar-val {
    font-size: 11px;
    font-family: 'DM Mono', monospace;
    color: var(--text2);
  }

  .bar-track {
    height: 5px;
    background: var(--bg3);
    border-radius: 3px;
    overflow: hidden;
  }

  .bar-fill {
    height: 100%;
    border-radius: 3px;
    transition: width 0.5s cubic-bezier(0.4,0,0.2,1);
    min-width: 2px;
  }

  /* METRIC CARDS */
  .metric-row {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 8px;
    margin-bottom: 1.25rem;
  }

  .metric-card {
    background: var(--bg3);
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 0.85rem 1rem;
  }

  .metric-card .ml { font-size: 10px; color: var(--text3); letter-spacing: 0.05em; margin-bottom: 4px; }
  .metric-card .mv { font-size: 18px; font-weight: 700; font-family: 'DM Mono', monospace; }

  /* MODEL INFO */
  .model-card {
    background: var(--bg3);
    border: 1px solid var(--border);
    border-radius: 16px;
    padding: 1.25rem;
    margin-top: 1.5rem;
    animation: fadeUp 0.6s 0.3s ease both;
  }

  .model-title {
    font-size: 11px;
    letter-spacing: 0.1em;
    text-transform: uppercase;
    color: var(--text3);
    font-family: 'DM Mono', monospace;
    margin-bottom: 1rem;
    display: flex;
    align-items: center;
    gap: 8px;
  }

  .model-title::after {
    content: '';
    flex: 1;
    height: 1px;
    background: var(--border);
  }

  .coef-row {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 6px 0;
    border-bottom: 1px solid var(--border);
    font-size: 12px;
  }

  .coef-row:last-child { border-bottom: none; }
  .coef-name { color: var(--text2); display: flex; align-items: center; gap: 6px; }
  .coef-val { font-family: 'DM Mono', monospace; color: var(--accent); font-size: 12px; }

  .eq-block {
    background: var(--bg);
    border: 1px solid var(--border);
    border-radius: 10px;
    padding: 0.75rem 1rem;
    font-family: 'DM Mono', monospace;
    font-size: 10.5px;
    color: var(--text2);
    line-height: 1.9;
    margin-top: 0.75rem;
    word-break: break-word;
  }

  .eq-block .eq-var { color: var(--accent); }
  .eq-block .eq-op { color: var(--text3); }
  .eq-block .eq-num { color: var(--accent2); }

  /* LIVE INDICATOR */
  .live-dot {
    display: inline-block;
    width: 7px; height: 7px;
    border-radius: 50%;
    background: var(--accent2);
    animation: livePulse 1.8s infinite;
    margin-right: 5px;
  }

  @keyframes livePulse {
    0%,100% { opacity: 1; box-shadow: 0 0 0 0 rgba(0,229,160,0.5); }
    50% { opacity: 0.6; box-shadow: 0 0 0 5px rgba(0,229,160,0); }
  }

  /* ANIMATIONS */
  @keyframes fadeDown {
    from { opacity: 0; transform: translateY(-20px); }
    to { opacity: 1; transform: translateY(0); }
  }

  @keyframes fadeUp {
    from { opacity: 0; transform: translateY(24px); }
    to { opacity: 1; transform: translateY(0); }
  }

  @keyframes countUp {
    from { opacity: 0.3; }
    to { opacity: 1; }
  }

  .flash { animation: countUp 0.3s ease; }

  /* FOOTER */
  footer {
    text-align: center;
    padding: 2rem 0 1rem;
    font-size: 11px;
    color: var(--text3);
    font-family: 'DM Mono', monospace;
    border-top: 1px solid var(--border);
    margin-top: 2.5rem;
    position: relative;
    z-index: 1;
  }

  /* RESPONSIVE */
  @media (max-width: 820px) {
    .main-grid { grid-template-columns: 1fr; }
    .inputs-grid { grid-template-columns: 1fr; }
    .header-stats { display: none; }
    h1 { font-size: 28px; }
  }
</style>
</head>
<body>

<div class="orb orb1"></div>
<div class="orb orb2"></div>
<div class="orb orb3"></div>

<div class="container">

  <header>
    <div class="logo-area">
      <div class="logo-tag">Indian Power Grid Analytics</div>
      <h1>AI Grid Predictor</h1>
      <p class="subtitle">Linear Regression · Total Consumption Forecast · MU</p>
    </div>
    <div class="header-stats">
      <div class="stat-pill">
        <div class="sv">0.931</div>
        <div class="sl">R² Score</div>
      </div>
      <div class="stat-pill">
        <div class="sv">~70</div>
        <div class="sl">MAE (MU)</div>
      </div>
      <div class="stat-pill">
        <div class="sv">6</div>
        <div class="sl">Features</div>
      </div>
    </div>
  </header>

  <div class="main-grid">

    <!-- LEFT: INPUTS -->
    <div>
      <div class="panel">
        <div class="panel-header">
          <div class="panel-icon" style="background:rgba(79,140,255,0.12)">⚡</div>
          <span class="panel-title">Generation Inputs</span>
        </div>

        <div class="inputs-grid">

          <!-- Thermal -->
          <div class="input-field">
            <div class="input-label">
              <span><span class="dot" style="background:var(--thermal)"></span>Thermal</span>
              <span class="cur-val" id="v-thermal">3200</span>
            </div>
            <input class="thermal-slider" type="range" min="1903" max="4741" value="3200" step="1"
              oninput="sync('thermal',+this.value)" id="r-thermal">
            <div class="range-bounds"><span>1903</span><span>4741 MU</span></div>
            <div class="num-row">
              <input type="number" id="n-thermal" value="3200" min="1903" max="4741"
                oninput="setVal('thermal',+this.value)">
              <span class="unit-tag">MU</span>
            </div>
          </div>

          <!-- Hydro -->
          <div class="input-field">
            <div class="input-label">
              <span><span class="dot" style="background:var(--hydro)"></span>Hydro</span>
              <span class="cur-val" id="v-hydro">950</span>
            </div>
            <input class="hydro-slider" type="range" min="545" max="1345" value="950" step="1"
              oninput="sync('hydro',+this.value)" id="r-hydro">
            <div class="range-bounds"><span>545</span><span>1345 MU</span></div>
            <div class="num-row">
              <input type="number" id="n-hydro" value="950" min="545" max="1345"
                oninput="setVal('hydro',+this.value)">
              <span class="unit-tag">MU</span>
            </div>
          </div>

          <!-- Nuclear -->
          <div class="input-field">
            <div class="input-label">
              <span><span class="dot" style="background:var(--nuclear)"></span>Nuclear</span>
              <span class="cur-val" id="v-nuclear">180</span>
            </div>
            <input class="nuclear-slider" type="range" min="93" max="258" value="180" step="1"
              oninput="sync('nuclear',+this.value)" id="r-nuclear">
            <div class="range-bounds"><span>93</span><span>258 MU</span></div>
            <div class="num-row">
              <input type="number" id="n-nuclear" value="180" min="93" max="258"
                oninput="setVal('nuclear',+this.value)">
              <span class="unit-tag">MU</span>
            </div>
          </div>

          <!-- Renewable -->
          <div class="input-field">
            <div class="input-label">
              <span><span class="dot" style="background:var(--renewable)"></span>Renewable</span>
              <span class="cur-val" id="v-renewable">420</span>
            </div>
            <input class="renewable-slider" type="range" min="126" max="739" value="420" step="1"
              oninput="sync('renewable',+this.value)" id="r-renewable">
            <div class="range-bounds"><span>126</span><span>739 MU</span></div>
            <div class="num-row">
              <input type="number" id="n-renewable" value="420" min="126" max="739"
                oninput="setVal('renewable',+this.value)">
              <span class="unit-tag">MU</span>
            </div>
          </div>

          <!-- Central -->
          <div class="input-field">
            <div class="input-label">
              <span><span class="dot" style="background:var(--central)"></span>Central Sector</span>
              <span class="cur-val" id="v-central">2800</span>
            </div>
            <input class="central-slider" type="range" min="1743" max="3888" value="2800" step="1"
              oninput="sync('central',+this.value)" id="r-central">
            <div class="range-bounds"><span>1743</span><span>3888 MU</span></div>
            <div class="num-row">
              <input type="number" id="n-central" value="2800" min="1743" max="3888"
                oninput="setVal('central',+this.value)">
              <span class="unit-tag">MU</span>
            </div>
          </div>

          <!-- State -->
          <div class="input-field">
            <div class="input-label">
              <span><span class="dot" style="background:var(--state)"></span>State Sector</span>
              <span class="cur-val" id="v-state">1100</span>
            </div>
            <input class="state-slider" type="range" min="502" max="1885" value="1100" step="1"
              oninput="sync('state',+this.value)" id="r-state">
            <div class="range-bounds"><span>502</span><span>1885 MU</span></div>
            <div class="num-row">
              <input type="number" id="n-state" value="1100" min="502" max="1885"
                oninput="setVal('state',+this.value)">
              <span class="unit-tag">MU</span>
            </div>
          </div>

        </div>

        <button class="predict-btn" onclick="predict()">
          <div class="btn-inner">
            <span class="btn-icon">⚡</span>
            <span>Calculate Prediction</span>
          </div>
        </button>
      </div>

      <!-- MODEL INFO -->
      <div class="model-card">
        <div class="model-title">Model Equation</div>
        <div class="eq-block">
          <span class="eq-var">Consumption</span> <span class="eq-op">=</span><br>
          <span class="eq-num">0.5249</span> <span class="eq-op">×</span> <span class="eq-var">Thermal</span> <span class="eq-op">+</span>
          <span class="eq-num">0.4749</span> <span class="eq-op">×</span> <span class="eq-var">Hydro</span> <span class="eq-op">+</span>
          <span class="eq-num">0.3273</span> <span class="eq-op">×</span> <span class="eq-var">Nuclear</span> <span class="eq-op">+</span><br>
          <span class="eq-num">0.4793</span> <span class="eq-op">×</span> <span class="eq-var">Renewable</span> <span class="eq-op">+</span>
          <span class="eq-num">0.5524</span> <span class="eq-op">×</span> <span class="eq-var">Central</span> <span class="eq-op">+</span>
          <span class="eq-num">0.4559</span> <span class="eq-op">×</span> <span class="eq-var">State</span> <span class="eq-op">+</span>
          <span class="eq-num">159.95</span>
        </div>

        <div class="model-title" style="margin-top:1rem">Feature Coefficients</div>
        <div class="coef-row">
          <span class="coef-name"><span class="dot" style="background:var(--thermal)"></span>Thermal Generation</span>
          <span class="coef-val">0.5249</span>
        </div>
        <div class="coef-row">
          <span class="coef-name"><span class="dot" style="background:var(--central)"></span>Central Sector Supply</span>
          <span class="coef-val">0.5524</span>
        </div>
        <div class="coef-row">
          <span class="coef-name"><span class="dot" style="background:var(--hydro)"></span>Hydro Generation</span>
          <span class="coef-val">0.4749</span>
        </div>
        <div class="coef-row">
          <span class="coef-name"><span class="dot" style="background:var(--renewable)"></span>Renewable Generation</span>
          <span class="coef-val">0.4793</span>
        </div>
        <div class="coef-row">
          <span class="coef-name"><span class="dot" style="background:var(--state)"></span>State Sector Supply</span>
          <span class="coef-val">0.4559</span>
        </div>
        <div class="coef-row">
          <span class="coef-name"><span class="dot" style="background:var(--nuclear)"></span>Nuclear Generation</span>
          <span class="coef-val">0.3273</span>
        </div>
        <div class="coef-row">
          <span class="coef-name" style="color:var(--text3)">Intercept (bias)</span>
          <span class="coef-val">159.95</span>
        </div>
      </div>
    </div>

    <!-- RIGHT: RESULTS -->
    <div class="result-panel">

      <div class="big-result">
        <div class="result-label"><span class="live-dot"></span>Predicted Total Consumption</div>
        <div class="result-number" id="res-num">4,748</div>
        <div class="result-unit">Million Units (MU)</div>
      </div>

      <div class="metric-row">
        <div class="metric-card">
          <div class="ml">Total Input</div>
          <div class="mv" id="m-total" style="color:var(--accent)">8,650</div>
        </div>
        <div class="metric-card">
          <div class="ml">Efficiency</div>
          <div class="mv" id="m-eff" style="color:var(--accent2)">54.9%</div>
        </div>
        <div class="metric-card">
          <div class="ml">Est. Losses</div>
          <div class="mv" id="m-loss" style="color:var(--accent3)">3,902</div>
        </div>
        <div class="metric-card">
          <div class="ml">Dominant Source</div>
          <div class="mv" id="m-dom" style="color:var(--thermal);font-size:13px">Thermal</div>
        </div>
      </div>

      <div class="panel" style="padding:1.25rem">
        <div class="panel-header" style="margin-bottom:1rem">
          <div class="panel-icon" style="background:rgba(0,229,160,0.1)">📊</div>
          <span class="panel-title">Contribution Breakdown</span>
        </div>
        <div class="contrib-section" id="bars"></div>
      </div>

    </div>
  </div>

  <footer>
    AI Grid Predictor &nbsp;·&nbsp; sklearn LinearRegression &nbsp;·&nbsp; R² = 0.931 &nbsp;·&nbsp; MAE ≈ 70 MU &nbsp;·&nbsp; Built with ♥
  </footer>

</div>

<script>
  const COEF = { thermal:0.524933, hydro:0.474880, nuclear:0.327313, renewable:0.479343, central:0.552353, state:0.455893 };
  const INTERCEPT = 159.9453;
  const COLORS = { thermal:'var(--thermal)', hydro:'var(--hydro)', nuclear:'var(--nuclear)', renewable:'var(--renewable)', central:'var(--central)', state:'var(--state)' };
  const HEX = { thermal:'#ff6b6b', hydro:'#00e5a0', nuclear:'#4f8cff', renewable:'#ffc94a', central:'#b57bff', state:'#00d4e5' };
  const LABELS = { thermal:'Thermal', hydro:'Hydro', nuclear:'Nuclear', renewable:'Renewable', central:'Central Sector', state:'State Sector' };

  function getVals() {
    return Object.fromEntries(Object.keys(COEF).map(k => [k, +document.getElementById('r-'+k).value]));
  }

  function calc(vals) {
    return Object.keys(COEF).reduce((s,k) => s + COEF[k]*vals[k], INTERCEPT);
  }

  function sync(id, val) {
    val = Math.round(Math.max(+document.getElementById('r-'+id).min, Math.min(+document.getElementById('r-'+id).max, val)));
    document.getElementById('r-'+id).value = val;
    document.getElementById('n-'+id).value = val;
    document.getElementById('v-'+id).textContent = val.toLocaleString();
    update();
  }

  function setVal(id, val) {
    sync(id, val);
  }

  function update() {
    const vals = getVals();
    const cons = calc(vals);
    const totalIn = Object.values(vals).reduce((s,v)=>s+v,0);
    const eff = (cons/totalIn*100).toFixed(1);
    const loss = Math.max(0, totalIn - cons);

    const el = document.getElementById('res-num');
    el.textContent = Math.round(cons).toLocaleString();
    el.classList.remove('flash');
    void el.offsetWidth;
    el.classList.add('flash');

    document.getElementById('m-total').textContent = Math.round(totalIn).toLocaleString();
    document.getElementById('m-eff').textContent = eff + '%';
    document.getElementById('m-loss').textContent = Math.round(loss).toLocaleString();

    const contribs = Object.keys(COEF).map(k => ({ key:k, val: COEF[k]*vals[k] }));
    const maxC = Math.max(...contribs.map(c=>c.val));
    const dom = contribs.reduce((a,b) => a.val>b.val?a:b);
    document.getElementById('m-dom').textContent = LABELS[dom.key];
    document.getElementById('m-dom').style.color = HEX[dom.key];

    const barsEl = document.getElementById('bars');
    barsEl.innerHTML = contribs.map(c => {
      const pct = (c.val/contribs.reduce((s,x)=>s+x.val,0)*100).toFixed(1);
      const barW = (c.val/maxC*100).toFixed(1);
      return `<div class="contrib-bar">
        <div class="bar-meta">
          <span class="bar-name"><span class="dot" style="background:${HEX[c.key]}"></span>${LABELS[c.key]}</span>
          <span class="bar-val">${Math.round(c.val).toLocaleString()} MU &nbsp;<span style="color:var(--text3)">(${pct}%)</span></span>
        </div>
        <div class="bar-track">
          <div class="bar-fill" style="width:${barW}%;background:${HEX[c.key]}"></div>
        </div>
      </div>`;
    }).join('');
  }

  function predict() {
    update();
    // Visual pulse on button click
    const btn = document.querySelector('.predict-btn');
    btn.style.transform = 'scale(0.97)';
    setTimeout(() => btn.style.transform = '', 150);
  }

  // Init
  update();
</script>
</body>
</html>
