import base64
import os
import re

# Read original base64 bird image
with open('/home/user/index.html', 'r') as f:
    orig = f.read()

match = re.search(r'birdImg\.src\s*=\s*[\'\"]([^\'\"]+)[\'\"]', orig)
bird_img_src = match.group(1) if match else ""

print(f"Loaded bird image base64, length = {len(bird_img_src)}")
# Load weed sprite assets base64
weed_sprites_b64 = {}
for asset_name in ['cannabis_leaf', 'beaker_bong', 'og_kush', 'purple_haze', 'joint', 'blunt', 'gummies', 'lighter', 'rasta_hat']:
    with open(f"/home/user/assets/{asset_name}.png", "rb") as f_img:
        weed_sprites_b64[asset_name] = base64.b64encode(f_img.read()).decode("ascii")

# Load 25 cannabis hat sprite assets base64
hat_sprites_b64 = {}
hats_dir = "/home/user/assets/hats"
for f in sorted(os.listdir(hats_dir)):
    if f.endswith(".png"):
        hat_key = f[:-4]
        with open(os.path.join(hats_dir, f), "rb") as hf:
            hat_sprites_b64[hat_key] = base64.b64encode(hf.read()).decode("ascii")

hat_sources_entries = []
for k, v in hat_sprites_b64.items():
    hat_sources_entries.append(f'  {k}: "data:image/png;base64,{v}"')
hat_sources_js = ",\n".join(hat_sources_entries)

# Load 3 trail icon assets base64
trail_sprites_b64 = {}
trails_dir = "/home/user/assets/trails"
for t_name in ['icon_hazy_green', 'icon_leafy_ganja', 'icon_smoke_cloud']:
    with open(f"{trails_dir}/{t_name}.png", "rb") as tf:
        trail_sprites_b64[t_name.replace("icon_", "")] = base64.b64encode(tf.read()).decode("ascii")

trail_sources_entries = []
for k, v in trail_sprites_b64.items():
    trail_sources_entries.append(f'  {k}: "data:image/png;base64,{v}"')
trail_sources_js = ",\n".join(trail_sources_entries)


html_content = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no, viewport-fit=cover">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">
<meta name="apple-mobile-web-app-title" content="Flappy Nate">
<meta name="format-detection" content="telephone=no">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<link rel="manifest" href="manifest.json">
<title>Flappy Nate - Cartoon Weed & Smoke Edition 🎨🍃</title>
<meta name="description" content="Flappy Nate: Cartoon Smoke Lounge Edition! Play online, unlock hats, collect coins, and install on iOS and Android.">
<meta name="theme-color" content="#16a34a">
<meta property="og:title" content="Flappy Nate 🍃">
<meta property="og:description" content="Fly through the Cartoon Smoke Lounge in Flappy Nate! Collect coins, unlock gear, and download for iOS & Android.">
<meta property="og:image" content="/app-icon-512.png">
<meta property="og:type" content="website">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="Flappy Nate 🍃">
<meta name="twitter:description" content="Play Flappy Nate in your browser or install on iPhone, iPad, and Android.">
<meta name="twitter:image" content="/app-icon-512.png">
<style>
  * {{
    margin: 0;
    padding: 0;
    box-sizing: border-box;
    touch-action: none;
    user-select: none;
    -webkit-user-select: none;
    -webkit-touch-callout: none;
  }}
  body {{
    background: #062016;
    display: flex;
    justify-content: center;
    align-items: center;
    min-height: 100vh;
    padding-top: env(safe-area-inset-top, 0px);
    padding-bottom: env(safe-area-inset-bottom, 0px);
    overflow: hidden;
    font-family: 'Segoe UI', -apple-system, BlinkMacSystemFont, Roboto, sans-serif;
    color: #fff;
  }}
  #game-wrapper {{
    position: relative;
    width: 100%;
    max-width: 420px;
    height: 100vh;
    max-height: 680px;
    display: flex;
    justify-content: center;
    align-items: center;
  }}
  #game-container {{
    position: relative;
    width: min(400px, 100vw);
    height: min(600px, 100vh, 100dvh);
    aspect-ratio: 2 / 3;
    touch-action: none;
    user-select: none;
    -webkit-user-select: none;
    box-shadow: 0 20px 50px rgba(0,0,0,0.8), 0 0 35px rgba(34, 197, 94, 0.45);
    border-radius: 20px;
    overflow: hidden;
    background: #000;
  }}
  canvas {{
    display: block;
    width: 100%;
    height: 100%;
    touch-action: none;
    user-select: none;
    -webkit-user-select: none;
  }}

  /* Glassmorphism UI Overlay */
  .ui-overlay {{
    position: absolute;
    top: 0;
    left: 0;
    width: 100%;
    height: 100%;
    pointer-events: none;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    padding: 16px;
    z-index: 10;
  }}

  /* Top HUD */
  .hud-top {{
    display: flex;
    justify-content: space-between;
    align-items: center;
    width: 100%;
  }}
  .hud-group {{
    display: flex;
    align-items: center;
    gap: 8px;
  }}
  .hud-card {{
    background: rgba(6, 32, 22, 0.85);
    backdrop-filter: blur(10px);
    -webkit-backdrop-filter: blur(10px);
    border: 2px solid rgba(34, 197, 94, 0.4);
    padding: 6px 14px;
    border-radius: 20px;
    font-weight: 800;
    font-size: 15px;
    display: flex;
    align-items: center;
    gap: 6px;
    box-shadow: 0 6px 16px rgba(0,0,0,0.4);
  }}
  .coin-icon {{
    color: #fbbf24;
    font-size: 18px;
    filter: drop-shadow(0 0 6px rgba(251, 191, 36, 0.8));
  }}

  /* Score & Level Display */
  .score-container {{
    position: absolute;
    top: 52px;
    left: 50%;
    transform: translateX(-50%);
    display: flex;
    flex-direction: column;
    align-items: center;
    pointer-events: none;
  }}
  #score-num {{
    font-size: 54px;
    font-weight: 900;
    color: #ffffff;
    text-shadow: 0 4px 14px rgba(0,0,0,0.9), 0 0 24px rgba(34, 197, 94, 0.6);
    line-height: 1;
  }}
  .combo-badge {{
    margin-top: 4px;
    font-size: 13px;
    font-weight: 800;
    background: linear-gradient(135deg, #10b981, #ef4444);
    padding: 2px 10px;
    border-radius: 12px;
    box-shadow: 0 2px 8px rgba(16, 185, 129, 0.5);
    display: none;
    animation: pulseCombo 0.4s infinite alternate;
  }}
  @keyframes pulseCombo {{
    from {{ transform: scale(1); }}
    to {{ transform: scale(1.08); }}
  }}

  /* Level Progress Bar */
  .level-progress-wrap {{
    width: 130px;
    height: 8px;
    background: rgba(0,0,0,0.5);
    border-radius: 4px;
    margin-top: 6px;
    overflow: hidden;
    border: 1px solid rgba(34, 197, 94, 0.3);
  }}
  .level-progress-bar {{
    width: 0%;
    height: 100%;
    background: linear-gradient(90deg, #10b981, #facc15);
    transition: width 0.3s ease;
  }}

  /* Action Buttons */
  .btn-icon {{
    pointer-events: auto;
    width: 40px;
    height: 40px;
    border-radius: 50%;
    background: rgba(6, 32, 22, 0.85);
    backdrop-filter: blur(10px);
    border: 2px solid rgba(34, 197, 94, 0.4);
    color: white;
    display: flex;
    justify-content: center;
    align-items: center;
    cursor: pointer;
    font-size: 17px;
    transition: all 0.2s ease;
  }}
  .btn-icon:hover {{
    transform: scale(1.12);
    background: rgba(20, 83, 45, 0.95);
  }}

  /* Active Powerups Tray */
  .powerup-tray {{
    position: absolute;
    top: 115px;
    left: 16px;
    display: flex;
    flex-direction: column;
    gap: 6px;
    pointer-events: none;
  }}
  .powerup-badge {{
    background: rgba(6, 32, 22, 0.9);
    border: 1.5px solid rgba(34, 197, 94, 0.4);
    border-radius: 12px;
    padding: 4px 10px;
    font-size: 11px;
    font-weight: 800;
    display: flex;
    align-items: center;
    gap: 6px;
    backdrop-filter: blur(6px);
  }}


  /* Game Mode Selector */
  .mode-select-wrap {{
    display: flex;
    gap: 8px;
    width: 100%;
    margin-bottom: 12px;
  }}
  .mode-btn {{
    flex: 1;
    padding: 8px 6px;
    background: rgba(15, 23, 42, 0.6);
    border: 1.5px solid rgba(255, 255, 255, 0.15);
    border-radius: 12px;
    color: #94a3b8;
    cursor: pointer;
    transition: all 0.2s ease;
    display: flex;
    flex-direction: column;
    align-items: center;
    gap: 2px;
  }}
  .mode-btn:hover {{
    background: rgba(255, 255, 255, 0.1);
    color: #fff;
  }}
  .mode-btn.active {{
    background: linear-gradient(135deg, rgba(34, 197, 94, 0.3), rgba(16, 185, 129, 0.2));
    border-color: #22c55e;
    color: #fff;
    box-shadow: 0 0 14px rgba(34, 197, 94, 0.35);
  }}
  .mode-btn.mode-btn-norm.active {{
    background: linear-gradient(135deg, rgba(59, 130, 246, 0.3), rgba(14, 165, 233, 0.2));
    border-color: #38bdf8;
    box-shadow: 0 0 14px rgba(56, 189, 248, 0.35);
  }}
  .mode-btn-icon {{
    font-size: 18px;
  }}
  .mode-btn-label {{
    font-size: 11px;
    font-weight: 800;
    letter-spacing: 0.5px;
  }}
  .mode-btn-desc {{
    font-size: 9px;
    opacity: 0.75;
  }}


  /* Mobile Responsive & Touch Layout */
  @media (max-width: 440px), (max-height: 640px) {{
    #game-container {{
      width: 100vw !important;
      height: 100dvh !important;
      border-radius: 0 !important;
      box-shadow: none !important;
    }}
    .hud-top {{
      padding-top: max(4px, env(safe-area-inset-top, 4px));
    }}
  }}

  /* Modal Screens */
  .modal-screen {{
    position: absolute;
    top: 0;
    left: 0;
    width: 100%;
    height: 100%;
    background: rgba(6, 32, 22, 0.88);
    backdrop-filter: blur(10px);
    -webkit-backdrop-filter: blur(10px);
    display: flex;
    flex-direction: column;
    justify-content: center;
    align-items: center;
    padding: 20px;
    pointer-events: auto;
    z-index: 20;
    opacity: 1;
    transition: opacity 0.25s ease;
  }}
  .modal-screen.hidden {{
    opacity: 0 !important;
    pointer-events: none !important;
    display: none !important;
  }}

  .card-panel {{
    background: linear-gradient(145deg, rgba(20, 83, 45, 0.95), rgba(6, 32, 22, 0.98));
    border: 2px solid rgba(34, 197, 94, 0.4);
    border-radius: 22px;
    padding: 22px;
    width: 100%;
    max-width: 320px;
    text-align: center;
    box-shadow: 0 15px 35px rgba(0,0,0,0.7), inset 0 1px 0 rgba(34, 197, 94, 0.3);
    animation: popUp 0.3s cubic-bezier(0.175, 0.885, 0.32, 1.275);
  }}
  @keyframes popUp {{
    from {{ transform: scale(0.85); opacity: 0; }}
    to {{ transform: scale(1); opacity: 1; }}
  }}

  .game-title {{
    font-size: 28px;
    font-weight: 900;
    background: linear-gradient(135deg, #4ade80, #facc15);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    margin-bottom: 2px;
    letter-spacing: -0.5px;
  }}
  .subtitle {{
    font-size: 12px;
    color: #a7f3d0;
    margin-bottom: 14px;
    font-weight: 700;
  }}

  .stats-grid {{
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 10px;
    margin-bottom: 16px;
  }}
  .stat-box {{
    background: rgba(255,255,255,0.05);
    border: 1px solid rgba(255,255,255,0.08);
    border-radius: 12px;
    padding: 10px;
  }}
  .stat-val {{
    font-size: 20px;
    font-weight: 800;
    color: #4ade80;
  }}
  .stat-lbl {{
    font-size: 10px;
    color: #94a3b8;
    text-transform: uppercase;
    letter-spacing: 0.5px;
    margin-top: 2px;
  }}

  .btn-primary {{
    width: 100%;
    padding: 13px;
    font-size: 16px;
    font-weight: 800;
    color: #fff;
    background: linear-gradient(135deg, #15803d, #16a34a);
    border: none;
    border-radius: 14px;
    cursor: pointer;
    box-shadow: 0 6px 20px rgba(22, 163, 74, 0.45);
    transition: all 0.2s ease;
    margin-bottom: 10px;
  }}
  .btn-primary:hover {{
    transform: translateY(-2px);
    box-shadow: 0 8px 25px rgba(22, 163, 74, 0.65);
  }}

  .btn-row {{
    display: flex;
    gap: 8px;
    width: 100%;
  }}
  .btn-secondary {{
    flex: 1;
    padding: 10px;
    font-size: 12px;
    font-weight: 700;
    color: #cbd5e1;
    background: rgba(255,255,255,0.08);
    border: 1px solid rgba(255,255,255,0.15);
    border-radius: 12px;
    cursor: pointer;
    transition: all 0.2s ease;
  }}
  .btn-secondary:hover {{
    background: rgba(255,255,255,0.16);
    color: #fff;
  }}

  /* SHOP SPECIFIC STYLES */
  .shop-preview-box {{
    width: 100%;
    height: 90px;
    background: rgba(6, 32, 22, 0.6);
    border: 1px solid rgba(34, 197, 94, 0.3);
    border-radius: 14px;
    margin-bottom: 12px;
    position: relative;
    overflow: hidden;
    display: flex;
    justify-content: center;
    align-items: center;
  }}
  #shop-preview-canvas {{
    width: 100%;
    height: 100%;
  }}

  .shop-tabs {{
    display: flex;
    gap: 6px;
    margin-bottom: 12px;
  }}
  .tab-btn {{
    flex: 1;
    padding: 7px;
    font-size: 12px;
    font-weight: 700;
    border: 1px solid rgba(255,255,255,0.1);
    background: rgba(255,255,255,0.05);
    color: #94a3b8;
    border-radius: 10px;
    cursor: pointer;
    transition: all 0.2s ease;
  }}
  .tab-btn.active {{
    background: linear-gradient(135deg, #15803d, #16a34a);
    color: #fff;
    border-color: #4ade80;
    box-shadow: 0 4px 12px rgba(22, 163, 74, 0.4);
  }}

  #modal-shop .card-panel {{
    max-height: min(540px, 92vh, 92dvh);
    display: flex;
    flex-direction: column;
    padding: 16px 14px;
    touch-action: pan-y !important;
  }}
  .shop-grid {{
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 8px;
    max-height: 230px;
    flex: 1 1 auto;
    overflow-y: scroll !important;
    overflow-x: hidden !important;
    padding-right: 4px;
    margin-bottom: 12px;
    touch-action: pan-y !important;
    -webkit-overflow-scrolling: touch !important;
    overscroll-behavior-y: contain;
    -webkit-user-select: none;
    user-select: none;
  }}
  .shop-grid::-webkit-scrollbar {{
    width: 6px;
  }}
  .shop-grid::-webkit-scrollbar-track {{
    background: rgba(0, 0, 0, 0.25);
    border-radius: 4px;
  }}
  .shop-grid::-webkit-scrollbar-thumb {{
    background: #22c55e;
    border-radius: 4px;
  }}
  .shop-item, .shop-item * {{
    touch-action: pan-y !important;
    -webkit-user-select: none;
    user-select: none;
    -webkit-touch-callout: none;
  }}
  .shop-item {{
    background: rgba(255,255,255,0.04);
    border: 1px solid rgba(255,255,255,0.1);
    border-radius: 12px;
    padding: 8px 4px;
    display: flex;
    flex-direction: column;
    align-items: center;
    gap: 3px;
    cursor: pointer;
    transition: all 0.2s ease;
    position: relative;
  }}
  .shop-item:hover {{
    border-color: #4ade80;
    background: rgba(74, 222, 128, 0.12);
    transform: translateY(-2px);
  }}
  .shop-item.equipped {{
    border-color: #10b981;
    background: rgba(16, 185, 129, 0.18);
    box-shadow: 0 0 10px rgba(16, 185, 129, 0.3);
  }}
  .shop-icon {{
    font-size: 24px;
  }}
  .shop-name {{
    font-size: 10px;
    font-weight: 700;
    color: #e2e8f0;
  }}
  .shop-cost {{
    font-size: 10px;
    color: #fbbf24;
    font-weight: 800;
  }}
  .shop-item.equipped .shop-cost {{
    color: #34d399;
  }}

  /* Level Banner Overlay */
  #level-banner {{
    position: absolute;
    top: 35%;
    left: 50%;
    transform: translate(-50%, -50%) scale(0.6);
    background: rgba(6, 32, 22, 0.92);
    border: 2px solid #4ade80;
    padding: 12px 24px;
    border-radius: 18px;
    text-align: center;
    box-shadow: 0 0 30px rgba(74, 222, 128, 0.6);
    pointer-events: none;
    opacity: 0;
    transition: all 0.35s cubic-bezier(0.175, 0.885, 0.32, 1.275);
    z-index: 15;
  }}
  #level-banner.show {{
    opacity: 1;
    transform: translate(-50%, -50%) scale(1);
  }}
  .banner-title {{
    font-size: 22px;
    font-weight: 900;
    color: #4ade80;
  }}
  .banner-sub {{
    font-size: 11px;
    color: #cbd5e1;
    margin-top: 2px;
  }}

  /* ---- Flappy Lilly Leaderboard & Overlays ---- */
  .overlay {{
    position: absolute;
    inset: 0;
    z-index: 120;
    display: flex;
    overflow-y: auto;
    background: rgba(6, 24, 16, 0.78);
    backdrop-filter: blur(8px);
    -webkit-backdrop-filter: blur(8px);
    box-sizing: border-box;
    padding: 12px;
  }}
  .overlay > * {{ margin: auto; }}
  .overlay.hidden {{ display: none !important; }}
  .panel {{
    background: linear-gradient(145deg, #134e2b, #062416);
    border: 3px solid #22c55e;
    border-radius: 22px;
    padding: 16px 18px;
    width: min(340px, 92%);
    box-shadow: 0 18px 44px rgba(0,0,0,0.65), inset 0 0 20px rgba(34,197,94,0.12);
    text-align: center;
    color: #f1f5f9;
    box-sizing: border-box;
  }}
  .panel h2 {{
    margin: 0 0 2px;
    font-size: 21px;
    color: #facc15;
    letter-spacing: .05em;
    font-weight: 900;
    text-shadow: 0 2px 8px rgba(0,0,0,0.5);
  }}
  .scope {{
    font-size: 10px;
    color: #86efac;
    margin: 2px 0 10px;
    letter-spacing: .12em;
    text-transform: uppercase;
    font-weight: 700;
  }}
  .scope.live {{ color: #4ade80; }}
  #boardList {{
    list-style: none;
    margin: 0;
    padding: 0;
    max-height: 44vh;
    overflow-y: auto;
    -webkit-overflow-scrolling: touch;
  }}
  .tabs {{
    display: flex;
    gap: 6px;
    justify-content: center;
    margin: 4px 0 10px;
  }}
  .tab {{
    border: 2px solid rgba(34,197,94,0.4);
    background: rgba(6,24,16,0.6);
    color: #86efac;
    border-radius: 999px;
    padding: 5px 12px;
    font-size: 11px;
    font-weight: bold;
    cursor: pointer;
    font-family: inherit;
    letter-spacing: .04em;
    transition: all 0.15s ease;
  }}
  .tab:hover {{ background: rgba(34,197,94,0.22); }}
  .tab.active {{
    background: #16a34a;
    border-color: #4ade80;
    color: #fff;
    box-shadow: 0 2px 10px rgba(34,197,94,0.4);
  }}
  #boardWrap .panel {{ width: min(380px, 92%); }}
  .webnote {{
    font-size: 10px;
    color: #94a3b8;
    margin-top: 8px;
    letter-spacing: .06em;
  }}
  #boardList li {{
    display: flex;
    align-items: center;
    gap: 8px;
    padding: 6px 8px;
    border-radius: 12px;
    font-size: 14px;
    margin-bottom: 3px;
    background: rgba(255,255,255,0.04);
    border: 1px solid rgba(255,255,255,0.06);
    box-sizing: border-box;
  }}
  #boardList li:nth-child(odd) {{ background: rgba(34,197,94,0.08); }}
  #boardList li.me {{
    background: rgba(34,197,94,0.26);
    box-shadow: inset 0 0 0 2px #22c55e, 0 0 14px rgba(34,197,94,0.4);
    border-color: #22c55e;
  }}
  #boardList li.empty {{
    justify-content: center;
    color: #94a3b8;
    font-style: italic;
    padding: 14px;
  }}
  .rk {{
    width: 24px;
    height: 24px;
    border-radius: 50%;
    background: rgba(34,197,94,0.2);
    color: #86efac;
    font-weight: 800;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 11px;
    flex: 0 0 auto;
  }}
  #boardList li:first-child .rk {{
    background: #ffd166;
    color: #7a4d05;
    box-shadow: 0 0 8px rgba(255,209,102,0.6);
  }}
  .md {{
    flex: 0 0 auto;
    font-size: 16px;
    width: 20px;
    text-align: center;
  }}
  .nm {{
    flex: 1;
    text-align: left;
    font-weight: 700;
    color: #fff;
    overflow: hidden;
    text-overflow: ellipsis;
    white-space: nowrap;
  }}
  .sc {{
    font-weight: 900;
    color: #facc15;
    font-size: 16px;
    text-shadow: 0 1px 3px rgba(0,0,0,0.5);
  }}
  .dt {{
    font-size: 9px;
    color: #94a3b8;
    width: 44px;
    text-align: right;
    flex: 0 0 auto;
  }}
  .btn-panel {{
    border: 2px solid #22c55e;
    background: #16a34a;
    color: #fff;
    border-radius: 12px;
    padding: 8px 14px;
    font-weight: 800;
    cursor: pointer;
    font-family: inherit;
    font-size: 14px;
    transition: all 0.15s ease;
  }}
  .btn-panel:hover {{
    background: #22c55e;
    box-shadow: 0 0 12px rgba(34,197,94,0.5);
  }}
  .btn-panel.ghost {{
    background: transparent;
    color: #86efac;
    border-color: rgba(34,197,94,0.4);
  }}
  .btn-panel.ghost:hover {{
    background: rgba(34,197,94,0.18);
    border-color: #22c55e;
    color: #fff;
  }}
  .rowbtns {{
    display: flex;
    gap: 8px;
    justify-content: center;
    margin-top: 12px;
  }}
  .entryrow {{
    display: flex;
    gap: 8px;
    margin-top: 10px;
  }}
  #nameInput {{
    flex: 1;
    min-width: 0;
    border: 2px solid rgba(34,197,94,0.4);
    border-radius: 12px;
    padding: 9px 10px;
    font-size: 15px;
    font-family: inherit;
    color: #fff;
    background: rgba(6,24,16,0.9);
    outline: none;
    text-transform: uppercase;
    font-weight: 700;
  }}
  #nameInput:focus {{
    border-color: #22c55e;
    box-shadow: 0 0 10px rgba(34,197,94,0.4);
  }}
  #toast {{
    position: absolute;
    top: 14px;
    left: 50%;
    transform: translateX(-50%);
    z-index: 150;
    background: #ffd166;
    color: #7a4d05;
    font-weight: 800;
    padding: 7px 18px;
    border-radius: 999px;
    border: 2px solid #e0a21f;
    opacity: 0;
    transition: opacity 0.35s ease;
    pointer-events: none;
    font-size: 13px;
    white-space: nowrap;
    box-shadow: 0 4px 16px rgba(0,0,0,0.5);
    font-family: inherit;
  }}
</style>
</head>
<body>

<div id="game-wrapper">
  <div id="game-container">
    <canvas id="canvas"></canvas>
    <div id="toast"></div>

    <!-- Top & Floating HUD -->
    <div class="ui-overlay">
      <div class="hud-top">
        <div class="hud-group">
          <div class="hud-card">
            <span class="coin-icon">🪙</span>
            <span id="coin-count">0</span>
          </div>
        </div>
        <div class="hud-group">
          <button class="btn-icon" id="btn-leaderboard-top" title="Live Global Leaderboard">🏆</button>
          <button class="btn-icon" id="btn-download-top" title="Download iOS & Android App">📲</button>
          <button class="btn-icon" id="btn-sound" title="Toggle Sound">🔊</button>
          <button class="btn-icon" id="btn-pause" title="Pause Game">⏸️</button>
        </div>
      </div>

      <!-- Center Score -->
      <div class="score-container">
        <div id="score-num">0</div>
        <div class="combo-badge" id="combo-badge">2x COMBO! 🔥</div>
        <div class="level-progress-wrap" id="level-progress-wrap">
          <div class="level-progress-bar" id="level-bar"></div>
        </div>
      </div>

      <!-- Active Powerups Tray -->
      <div class="powerup-tray" id="powerup-tray"></div>


    </div>

    <!-- Level Banner -->
    <div id="level-banner">
      <div class="banner-title" id="banner-level">LEVEL 2</div>
      <div class="banner-sub" id="banner-name">CARTOON SMOKE LOUNGE</div>
    </div>

    <!-- START MENU MODAL -->
    <div class="modal-screen" id="modal-start">
      <div class="card-panel">
        <div class="game-title" id="start-title">FLAPPY NATE</div>
        <div class="subtitle" id="start-sub">CARTOON WEED LOUNGE 🎨🍃</div>

        <!-- 2-MODE SELECTOR -->
        <div class="mode-select-wrap">
          <button class="mode-btn mode-btn-norm" id="mode-btn-normal" type="button">
            <span class="mode-btn-icon">🎮</span>
            <span class="mode-btn-label">NORMAL MODE</span>
            <span class="mode-btn-desc">Classic Retro Flappy</span>
          </button>
          <button class="mode-btn active" id="mode-btn-trippy" type="button">
            <span class="mode-btn-icon">🍃</span>
            <span class="mode-btn-label">SUPER TRIP</span>
            <span class="mode-btn-desc">Weed Lounge Edition</span>
          </button>
        </div>

        <!-- PLAYER NAME BAR -->
        <div style="display: flex; align-items: center; justify-content: space-between; background: rgba(6, 32, 22, 0.75); border: 1px solid rgba(34, 197, 94, 0.35); border-radius: 12px; padding: 7px 12px; margin-bottom: 12px;">
          <span style="font-size: 11px; color: #86efac; font-weight: 800; letter-spacing: 0.5px;">PLAYER:</span>
          <div style="display: flex; align-items: center; gap: 4px; flex: 1; max-width: 180px;">
            <input type="text" id="start-player-name" maxlength="18" placeholder="Enter name..." style="width: 100%; background: transparent; border: none; border-bottom: 1px solid rgba(34, 197, 94, 0.5); color: #fff; font-size: 13px; font-weight: 700; text-align: right; outline: none; padding: 2px 4px;" />
          </div>
        </div>

        <div class="stats-grid">
          <div class="stat-box">
            <div class="stat-val" id="start-best">0</div>
            <div class="stat-lbl" id="start-best-lbl">High Score</div>
          </div>
          <div class="stat-box" id="start-coins-box">
            <div class="stat-val" id="start-coins">0</div>
            <div class="stat-lbl">Total Coins</div>
          </div>
        </div>

        <button class="btn-primary" id="btn-play-start">CHILL & FLY 🍃</button>
        <div class="btn-row">
          <button class="btn-secondary" id="btn-open-shop">🛒 Shop</button>
          <button class="btn-secondary" id="btn-open-leaderboard" style="background: rgba(250, 204, 21, 0.2); border-color: #facc15; color: #fef08a;">🏆 Board</button>
          <button class="btn-secondary" id="btn-open-achieve">🎖️ Badges</button>
          <button class="btn-secondary" id="btn-open-download" style="background: rgba(34, 197, 94, 0.25); border-color: #22c55e;">📲 App</button>
        </div>
      </div>
    </div>

    <!-- GAME OVER MODAL -->
    <div class="modal-screen hidden" id="modal-over">
      <div class="card-panel">
        <div class="game-title" id="over-title" style="background: linear-gradient(135deg, #f43f5e, #fb923c); -webkit-background-clip: text;">HARSH BUZZ!</div>
        <div class="subtitle" id="over-reason">Crashed into a pipe!</div>

        <!-- REPLAY MODE SWITCHER -->
        <div class="mode-select-wrap" style="margin-bottom: 10px;">
          <button class="mode-btn mode-btn-norm" id="over-mode-normal" type="button">
            <span class="mode-btn-label">🎮 NORMAL</span>
          </button>
          <button class="mode-btn active" id="over-mode-trippy" type="button">
            <span class="mode-btn-label">🍃 SUPER TRIP</span>
          </button>
        </div>

        <div class="stats-grid">
          <div class="stat-box">
            <div class="stat-val" id="over-score">0</div>
            <div class="stat-lbl">Score</div>
          </div>
          <div class="stat-box">
            <div class="stat-val" id="over-best">0</div>
            <div class="stat-lbl" id="over-best-lbl">Best</div>
          </div>
        </div>

        <div id="over-coins-box" style="background: rgba(251, 191, 36, 0.1); border: 1px solid rgba(251, 191, 36, 0.3); border-radius: 12px; padding: 8px; margin-bottom: 10px; font-weight: 700; color: #fbbf24; font-size: 13px;">
          +<span id="over-coins-earned">0</span> Coins Collected 🪙
        </div>

        <!-- REAL-TIME LEADERBOARD SUBMISSION -->
        <div id="over-submit-box" style="background: rgba(6, 32, 22, 0.9); border: 1px solid rgba(34, 197, 94, 0.45); border-radius: 12px; padding: 10px; margin-bottom: 12px; text-align: left; box-shadow: 0 4px 12px rgba(0,0,0,0.3);">
          <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 6px;">
            <span style="font-size: 11px; font-weight: 800; color: #86efac; text-transform: uppercase; letter-spacing: 0.5px;">🏆 Live Leaderboard</span>
            <span id="over-rank-tag" style="font-size: 11px; color: #facc15; font-weight: 800;"></span>
          </div>
          <div style="display: flex; gap: 6px;">
            <input type="text" id="input-player-name" placeholder="Enter player name..." maxlength="18" style="flex: 1; min-width: 0; padding: 8px 10px; border-radius: 8px; border: 1px solid rgba(34, 197, 94, 0.4); background: rgba(3, 15, 10, 0.95); color: #fff; font-size: 13px; font-weight: 600; outline: none;" />
            <button id="btn-submit-score" type="button" style="padding: 8px 12px; background: linear-gradient(135deg, #22c55e, #16a34a); color: #fff; border: none; border-radius: 8px; font-weight: 800; font-size: 12px; cursor: pointer; white-space: nowrap; box-shadow: 0 2px 8px rgba(34, 197, 94, 0.4);">SAVE NAME</button>
          </div>
          <div id="submit-status" style="font-size: 11px; color: #cbd5e1; margin-top: 5px; min-height: 14px;"></div>
        </div>

        <button class="btn-primary" id="btn-restart">FLY AGAIN 🍃</button>
        <div class="btn-row">
          <button class="btn-secondary" id="btn-over-leaderboard" style="background: rgba(250, 204, 21, 0.2); border-color: #facc15; color: #fef08a;">🏆 Board</button>
          <button class="btn-secondary" id="btn-over-shop">🛒 Shop</button>
          <button class="btn-secondary" id="btn-over-menu">🏠 Menu</button>
        </div>
      </div>
    </div>

    <!-- PAUSE MODAL -->
    <div class="modal-screen hidden" id="modal-pause">
      <div class="card-panel">
        <div class="game-title">PAUSED</div>
        <div class="subtitle">Chill in the Cartoon Smoke Lounge 🍃</div>
        <button class="btn-primary" id="btn-resume">RESUME</button>
        <button class="btn-secondary" id="btn-pause-menu" style="width: 100%;">QUIT TO MENU</button>
      </div>
    </div>

    <!-- SHOP MODAL -->
    <div class="modal-screen hidden" id="modal-shop">
      <div class="card-panel">
        <div class="game-title">NATE'S SHOP</div>
        <div class="subtitle">Coins: <span id="shop-coins-display" style="color:#fbbf24; font-weight:800;">0</span> 🪙</div>

        <div class="shop-preview-box">
          <canvas id="shop-preview-canvas" width="280" height="90"></canvas>
        </div>

        <div class="shop-tabs">
          <button class="tab-btn active" id="tab-hats">Hats 🎩</button>
          <button class="tab-btn" id="tab-trails">Trails ✨</button>
        </div>

        <div class="shop-grid" id="shop-grid"></div>

        <button class="btn-primary" id="btn-close-shop">DONE</button>
      </div>
    </div>

    <!-- ACHIEVEMENTS MODAL -->
    <div class="modal-screen hidden" id="modal-achieve">
      <div class="card-panel">
        <div class="game-title">BADGES</div>
        <div class="subtitle">Complete Cartoon Smoke Lounge challenges to earn coins!</div>

        <div id="achieve-list" style="max-height: 200px; overflow-y: auto; text-align: left; margin-bottom: 14px; display: flex; flex-direction: column; gap: 6px;"></div>

        <button class="btn-primary" id="btn-close-achieve">BACK</button>
      </div>
    </div>


    <!-- LEADERBOARD OVERLAY (FLAPPY LILLY ARCHITECTURE) -->
    <div id="boardWrap" class="overlay hidden">
      <div class="panel">
        <h2>🏆 Leaderboard</h2>
        <div class="tabs">
          <button class="tab active" id="tabLocal">Lounge · everyone</button>
          <button class="tab" id="tabLb">Leaderboarded</button>
        </div>
        <div id="localPane">
          <div class="scope" id="boardScope">this device</div>
          <ol id="boardList"></ol>
        </div>
        <div id="lbPane" style="display:none;">
          <iframe id="lbBoard" title="Leaderboarded Kush Hunter Brawl" width="100%" height="360"
                  frameborder="0" scrolling="auto"
                  style="width:100%;height:360px;border:none;border-radius:12px;background:#fff;"></iframe>
          <div class="webnote">scores post here live · hosted on leaderboarded.com</div>
        </div>
        <div class="rowbtns"><button class="btn-panel ghost" id="boardClose">Close</button></div>
      </div>
    </div>

    <!-- NAME ENTRY OVERLAY ("YOU MADE THE BOARD!") -->
    <div id="entryWrap" class="overlay hidden">
      <div class="panel">
        <h2>You made the board!</h2>
        <div class="scope" id="entryRank"></div>
        <div class="entryrow">
          <input id="nameInput" maxlength="14" placeholder="YOUR NAME" autocomplete="off" />
          <button class="btn-panel" id="saveBtn">Save</button>
        </div>
        <div class="rowbtns"><button class="btn-panel ghost" id="skipBtn">Skip</button></div>
      </div>
    </div>

    <!-- DOWNLOAD MODAL -->
    <div class="modal-screen hidden" id="modal-download">
      <div class="card-panel" style="max-height: 90vh; overflow-y: auto;">
        <div class="game-title">GET MOBILE APP</div>
        <div class="subtitle">Install on iPhone, iPad, or Android!</div>

        <div style="display: flex; flex-direction: column; gap: 10px; margin-bottom: 16px; text-align: left;">
          <!-- iOS IPA -->
          <a href="FlappyNate.ipa" download="FlappyNate.ipa" style="text-decoration: none; display: flex; align-items: center; justify-content: space-between; padding: 10px 14px; background: rgba(34, 197, 94, 0.2); border: 1px solid #22c55e; border-radius: 12px; color: #fff; font-weight: bold; font-size: 13px;">
            <div>
              <div>🍏 Download iOS (.IPA)</div>
              <div style="font-size: 10px; color: #86efac; font-weight: normal;">AltStore, Sideloadly, TrollStore</div>
            </div>
            <span style="background: #16a34a; padding: 3px 8px; border-radius: 6px; font-size: 10px;">2.5 MB</span>
          </a>

          <!-- iOS 1-Tap Profile -->
          <a href="FlappyNate.mobileconfig" style="text-decoration: none; display: flex; align-items: center; justify-content: space-between; padding: 10px 14px; background: rgba(250, 204, 21, 0.15); border: 1px solid #facc15; border-radius: 12px; color: #fff; font-weight: bold; font-size: 13px;">
            <div>
              <div>📲 1-Tap iOS Profile</div>
              <div style="font-size: 10px; color: #fde047; font-weight: normal;">Direct install to Home Screen</div>
            </div>
            <span style="background: #eab308; color: #000; padding: 3px 8px; border-radius: 6px; font-size: 10px;">Instant</span>
          </a>

          <!-- iOS Xcode ZIP -->
          <a href="FlappyNate-iOS-Xcode.zip" download="FlappyNate-iOS-Xcode.zip" style="text-decoration: none; display: flex; align-items: center; justify-content: space-between; padding: 10px 14px; background: rgba(255, 255, 255, 0.08); border: 1px solid rgba(255, 255, 255, 0.2); border-radius: 12px; color: #fff; font-weight: bold; font-size: 13px;">
            <div>
              <div>💻 Xcode Swift Project</div>
              <div style="font-size: 10px; color: #cbd5e1; font-weight: normal;">Full Swift source code .ZIP</div>
            </div>
            <span style="background: #475569; padding: 3px 8px; border-radius: 6px; font-size: 10px;">576 KB</span>
          </a>

          <!-- Android APK -->
          <a href="FlappyNate.apk" download="FlappyNate.apk" style="text-decoration: none; display: flex; align-items: center; justify-content: space-between; padding: 10px 14px; background: rgba(59, 130, 246, 0.15); border: 1px solid #3b82f6; border-radius: 12px; color: #fff; font-weight: bold; font-size: 13px;">
            <div>
              <div>🤖 Download Android (.APK)</div>
              <div style="font-size: 10px; color: #93c5fd; font-weight: normal;">Direct install on Android phone</div>
            </div>
            <span style="background: #2563eb; padding: 3px 8px; border-radius: 6px; font-size: 10px;">45 KB</span>
          </a>

          <a href="download.html" target="_blank" style="text-align: center; color: #a7f3d0; font-size: 11px; text-decoration: underline; margin-top: 4px;">
            Open Full Download & Install Portal ↗
          </a>
        </div>

        <button class="btn-primary" id="btn-close-download">DONE</button>
      </div>
    </div>

  </div>
</div>

<script>
// Base64 Custom Bird Head
const birdImg = new Image();
birdImg.src = "{bird_img_src}";

// Pixel Art Weed Pickups & Background Leaf Sprites
const weedSprites = {{}};
const WEED_SOURCES = {{
  weed_leaf: "data:image/png;base64,{weed_sprites_b64['cannabis_leaf']}",
  bong: "data:image/png;base64,{weed_sprites_b64['beaker_bong']}",
  og_kush: "data:image/png;base64,{weed_sprites_b64['og_kush']}",
  purple_haze: "data:image/png;base64,{weed_sprites_b64['purple_haze']}",
  joint: "data:image/png;base64,{weed_sprites_b64['joint']}",
  blunt: "data:image/png;base64,{weed_sprites_b64['blunt']}",
  gummies: "data:image/png;base64,{weed_sprites_b64['gummies']}",
  lighter: "data:image/png;base64,{weed_sprites_b64['lighter']}",
  rasta_hat: "data:image/png;base64,{weed_sprites_b64['rasta_hat']}"
}};

for (const [key, src] of Object.entries(WEED_SOURCES)) {{
  const img = new Image();
  img.src = src;
  weedSprites[key] = img;
}}

// Authentic 25 Cannabis Hats from Spritesheet
const HAT_SOURCES = {{
{hat_sources_js}
}};
const hatSprites = {{}};
for (const [key, src] of Object.entries(HAT_SOURCES)) {{
  const img = new Image();
  img.src = src;
  hatSprites[key] = img;
}}
let previewHat = null;
let previewTrail = null;

// Authentic 3 Trails from Spritesheet (Hazy Green, Leafy Ganja, Smoke Cloud)
const TRAIL_SOURCES = {{
{trail_sources_js}
}};

// Canvas & Crisp HiDPI Setup
const canvas = document.getElementById('canvas');
const ctx = canvas.getContext('2d');

const WIDTH = 400;
const HEIGHT = 600;
const DPR = window.devicePixelRatio || 1;

canvas.width = WIDTH * DPR;
canvas.height = HEIGHT * DPR;
ctx.scale(DPR, DPR);

// Shop Preview Canvas
const pCanvas = document.getElementById('shop-preview-canvas');
const pCtx = pCanvas.getContext('2d');

// Game State Variables
let gameState = 'menu';
let score = 0;
let highScore = parseInt(localStorage.getItem('fn_highScore') || '0');
let totalCoins = parseInt(localStorage.getItem('fn_totalCoins') || '0');
let sessionCoins = 0;
let level = 1;
let combo = 0;
let maxCombo = 0;
let frames = 0;

// Physics Config
const GRAVITY = 0.42;
const FLAP = -7.8;
let pipeSpeed = 2.6;
let pipeGap = 155;
const BIRD_SIZE = 42;

// Audio Synth Engine (Web Audio API)
let soundEnabled = true;
let audioCtx = null;

function initAudio() {{
  if (!audioCtx) {{
    const AudioContext = window.AudioContext || window.webkitAudioContext;
    if (AudioContext) audioCtx = new AudioContext();
  }}
  if (audioCtx && audioCtx.state === 'suspended') {{
    audioCtx.resume();
  }}
}}

['pointerdown', 'keydown', 'click'].forEach(evt => {{
  window.addEventListener(evt, () => initAudio(), {{ once: false }});
}});

function playSound(type) {{
  if (!soundEnabled) return;
  initAudio();
  if (!audioCtx || audioCtx.state !== 'running') return;

  try {{
    const now = audioCtx.currentTime;
    const osc = audioCtx.createOscillator();
    const gain = audioCtx.createGain();
    osc.connect(gain);
    gain.connect(audioCtx.destination);

    if (type === 'flap') {{
      if (gameMode === 'normal') {{
        osc.type = 'square';
        osc.frequency.setValueAtTime(320, now);
        osc.frequency.exponentialRampToValueAtTime(680, now + 0.07);
        gain.gain.setValueAtTime(0.14, now);
        gain.gain.exponentialRampToValueAtTime(0.01, now + 0.07);
        osc.start(now);
        osc.stop(now + 0.07);
      }} else {{
        osc.type = 'sine';
        osc.frequency.setValueAtTime(280, now);
        osc.frequency.exponentialRampToValueAtTime(540, now + 0.1);
        gain.gain.setValueAtTime(0.12, now);
        gain.gain.exponentialRampToValueAtTime(0.01, now + 0.1);
        osc.start(now);
        osc.stop(now + 0.1);
      }}
    }} else if (type === 'coin') {{
      if (gameMode === 'normal') {{
        osc.type = 'square';
        osc.frequency.setValueAtTime(1046.5, now);
        osc.frequency.setValueAtTime(1318.5, now + 0.07);
        gain.gain.setValueAtTime(0.18, now);
        gain.gain.exponentialRampToValueAtTime(0.01, now + 0.22);
        osc.start(now);
        osc.stop(now + 0.22);
      }} else {{
        osc.type = 'triangle';
        osc.frequency.setValueAtTime(987.77, now);
        osc.frequency.setValueAtTime(1318.51, now + 0.07);
        gain.gain.setValueAtTime(0.18, now);
        gain.gain.exponentialRampToValueAtTime(0.01, now + 0.22);
        osc.start(now);
        osc.stop(now + 0.22);
      }}
    }} else if (type === 'powerup') {{
      osc.type = 'sine';
      osc.frequency.setValueAtTime(350, now);
      osc.frequency.exponentialRampToValueAtTime(950, now + 0.28);
      gain.gain.setValueAtTime(0.18, now);
      gain.gain.exponentialRampToValueAtTime(0.01, now + 0.28);
      osc.start(now);
      osc.stop(now + 0.28);
    }} else if (type === 'shieldHit') {{
      osc.type = 'sawtooth';
      osc.frequency.setValueAtTime(320, now);
      osc.frequency.exponentialRampToValueAtTime(90, now + 0.18);
      gain.gain.setValueAtTime(0.25, now);
      gain.gain.exponentialRampToValueAtTime(0.01, now + 0.18);
      osc.start(now);
      osc.stop(now + 0.18);
    }} else if (type === 'levelup') {{
      const notes = [440, 554.37, 659.25, 880];
      notes.forEach((freq, i) => {{
        const o = audioCtx.createOscillator();
        const g = audioCtx.createGain();
        o.connect(g);
        g.connect(audioCtx.destination);
        o.type = 'sine';
        o.frequency.value = freq;
        g.gain.setValueAtTime(0.14, now + i * 0.09);
        g.gain.exponentialRampToValueAtTime(0.01, now + i * 0.09 + 0.22);
        o.start(now + i * 0.09);
        o.stop(now + i * 0.09 + 0.22);
      }});
    }} else if (type === 'hit') {{
      osc.type = 'sawtooth';
      osc.frequency.setValueAtTime(140, now);
      osc.frequency.exponentialRampToValueAtTime(30, now + 0.28);
      gain.gain.setValueAtTime(0.35, now);
      gain.gain.exponentialRampToValueAtTime(0.01, now + 0.28);
      osc.start(now);
      osc.stop(now + 0.28);
    }} else if (type === 'click') {{
      osc.type = 'sine';
      osc.frequency.setValueAtTime(500, now);
      osc.frequency.exponentialRampToValueAtTime(250, now + 0.04);
      gain.gain.setValueAtTime(0.08, now);
      gain.gain.exponentialRampToValueAtTime(0.01, now + 0.04);
      osc.start(now);
      osc.stop(now + 0.04);
    }}
  }} catch(e) {{}}
}}

// CARTOON WEED LOUNGE BIOMES
const BIOMES = [
  {{
    name: 'Cartoon Sunset Lounge 🎨',
    skyTop: '#1e1b4b',
    skyMid: '#065f46',
    skyBot: '#10b981',
    pipeColor: '#22c55e',
    pipeCap: '#15803d',
    accentColor: '#4ade80'
  }},
  {{
    name: 'Purple Haze Lounge 💨',
    skyTop: '#2e1065',
    skyMid: '#581c87',
    skyBot: '#a855f7',
    pipeColor: '#c084fc',
    pipeCap: '#7e22ce',
    accentColor: '#e9d5ff'
  }},
  {{
    name: 'Golden Kush Lounge 🌿',
    skyTop: '#451a03',
    skyMid: '#854d0e',
    skyBot: '#eab308',
    pipeColor: '#facc15',
    pipeCap: '#ca8a04',
    accentColor: '#fef08a'
  }},
  {{
    name: 'Emerald Dream 🍃',
    skyTop: '#022c22',
    skyMid: '#065f46',
    skyBot: '#10b981',
    pipeColor: '#34d399',
    pipeCap: '#047857',
    accentColor: '#a7f3d0'
  }},
  {{
    name: 'Psychedelic Cartoon Void 🌌',
    skyTop: '#831843',
    skyMid: '#be185d',
    skyBot: '#f43f5e',
    pipeColor: '#fb7185',
    pipeCap: '#9f1239',
    accentColor: '#fecdd3'
  }}
];

// Expanded Customizations / Shop Config
let equippedHat = localStorage.getItem('fn_equippedHat') || 'weed_sprout';
if (equippedHat === 'sunglasses') equippedHat = 'baked_shades';
if (equippedHat === 'rasta') equippedHat = 'rasta_beanie';
if (equippedHat === 'crown') equippedHat = 'kush_crown';
if (equippedHat === 'visor') equippedHat = 'bong_helmet';
if (equippedHat === 'cowboy' || equippedHat === 'party' || equippedHat === 'viking') equippedHat = 'weed_sprout';
let unlockedHats = JSON.parse(localStorage.getItem('fn_unlockedHats') || '["none", "weed_sprout", "rasta_beanie"]');
if (!unlockedHats.includes('weed_sprout')) unlockedHats.push('weed_sprout');
if (!unlockedHats.includes('rasta_beanie')) unlockedHats.push('rasta_beanie');
if (!unlockedHats.includes('none')) unlockedHats.push('none');
let equippedTrail = localStorage.getItem('fn_equippedTrail') || 'hazy_green';
if (equippedTrail === 'rainbow' || equippedTrail === 'default' || equippedTrail === 'golden') equippedTrail = 'hazy_green';
if (equippedTrail === 'leaf') equippedTrail = 'weed_leaf';

let unlockedTrails = JSON.parse(localStorage.getItem('fn_unlockedTrails') || '["hazy_green", "weed_leaf", "smoke"]');
if (!unlockedTrails.includes('hazy_green')) unlockedTrails.push('hazy_green');
if (!unlockedTrails.includes('weed_leaf')) unlockedTrails.push('weed_leaf');
unlockedTrails = unlockedTrails.filter(t => t !== 'rainbow' && t !== 'default' && t !== 'golden');

const SHOP_ITEMS = {{
  hats: [
    {{ id: 'none', name: 'Original Beanie', icon: '🧢', cost: 0 }},
    {{ id: 'weed_sprout', name: 'Weed Sprout', icon: '🌱', cost: 0, sprite: 'weed_leaf' }},
    {{ id: 'hemp_snapback', name: 'Hemp Snapback', icon: '🧢', cost: 20, hatSprite: 'hemp_snapback' }},
    {{ id: 'rasta_beanie', name: 'Rasta Knit Tam', icon: '🇯🇲', cost: 25, hatSprite: 'rasta_beanie' }},
    {{ id: 'cannabis_cap', name: 'Cannabis Ballcap', icon: '🧢', cost: 30, hatSprite: 'cannabis_cap' }},
    {{ id: 'joint_ear', name: 'Behind-Ear Joint', icon: '🚬', cost: 35, sprite: 'joint' }},
    {{ id: 'bucket_leaf', name: 'Leaf Bucket Hat', icon: '🪖', cost: 40, hatSprite: 'bucket_leaf' }},
    {{ id: 'baked_shades', name: 'Red-Eye Shades', icon: '🕶️', cost: 45 }},
    {{ id: 'kush_beanie', name: 'Kush Beanie', icon: '🟢', cost: 50, hatSprite: 'kush_beanie' }},
    {{ id: 'camo_pot_leaf', name: 'Camo Leaf Cap', icon: '🌿', cost: 55, hatSprite: 'camo_pot_leaf' }},
    {{ id: 'blunt_mouth', name: 'Smoking Blunt', icon: '💨', cost: 60, sprite: 'blunt' }},
    {{ id: 'hemp_fedora', name: 'Hemp Fedora', icon: '🕵️', cost: 65, hatSprite: 'hemp_fedora' }},
    {{ id: 'straw_hat_leaf', name: 'Straw Leaf Hat', icon: '👒', cost: 70, hatSprite: 'straw_hat_leaf' }},
    {{ id: 'weed_cowboy', name: 'Weed Cowboy', icon: '🤠', cost: 75, hatSprite: 'weed_cowboy' }},
    {{ id: 'artist_beret', name: 'Red Hemp Beret', icon: '🎨', cost: 80, hatSprite: 'artist_beret' }},
    {{ id: 'trucker_420', name: '420 Trucker', icon: '🚚', cost: 85, hatSprite: 'trucker_420' }},
    {{ id: 'hat_420', name: '420 Gambler', icon: '🎩', cost: 90, hatSprite: 'hat_420' }},
    {{ id: 'kush_crown', name: 'Emerald Kush Crown', icon: '👑', cost: 95, hatSprite: 'kush_crown' }},
    {{ id: 'leaf_visor', name: 'Green Leaf Visor', icon: '🎾', cost: 100, hatSprite: 'leaf_visor' }},
    {{ id: 'gold_leaf', name: 'Gold Leaf Cap', icon: '✨', cost: 110, hatSprite: 'gold_leaf' }},
    {{ id: 'leaf_beanie', name: 'Ribbed Leaf Beanie', icon: '🧦', cost: 120, hatSprite: 'leaf_beanie' }},
    {{ id: 'chef_hat', name: 'Pot Chef Hat', icon: '👨‍🍳', cost: 130, hatSprite: 'chef_hat' }},
    {{ id: 'top_hat_weed', name: 'High Top Hat', icon: '🎩', cost: 140, hatSprite: 'top_hat_weed' }},
    {{ id: 'bong_helmet', name: 'Gas Mask Bong', icon: '🥽', cost: 145 }},
    {{ id: 'grey_leaf', name: 'Slate Leaf Cap', icon: '🧢', cost: 150, hatSprite: 'grey_leaf' }},
    {{ id: 'sticker_hat', name: 'Blue Dope Beanie', icon: '🔵', cost: 160, hatSprite: 'sticker_hat' }},
    {{ id: 'camo_pot', name: 'Military Camo Cap', icon: '🪖', cost: 170, hatSprite: 'camo_pot' }},
    {{ id: 'weed_bandana', name: 'Weed Bandana', icon: '🧣', cost: 180, hatSprite: 'weed_bandana' }},
    {{ id: 'neon_leaf', name: 'Cyber Neon Visor', icon: '🕶️', cost: 190, hatSprite: 'neon_leaf' }},
    {{ id: 'pot_leaf_hat', name: 'Charcoal Kush Beanie', icon: '🖤', cost: 200, hatSprite: 'pot_leaf_hat' }},
    {{ id: 'marijuana_sombrero', name: 'Marijuana Sombrero', icon: '🪅', cost: 220, hatSprite: 'marijuana_sombrero' }}
  ],
  trails: [
    {{ id: 'hazy_green', name: 'Hazy Green', icon: '✨', trailSprite: 'hazy_green', cost: 0, desc: 'Sinuous glowing vapor with embers & stars' }},
    {{ id: 'leafy_ganja', name: 'Leafy Ganja', icon: '🌿', trailSprite: 'leafy_ganja', cost: 40, desc: 'Cascading cannabis leaves, burning embers & stars' }},
    {{ id: 'smoke_cloud', name: 'Smoke Cloud', icon: '☁️', trailSprite: 'smoke_cloud', cost: 75, desc: 'Billowing 3-tone cartoon smoke with gold stars' }},
    {{ id: 'weed_leaf', name: 'Weed Leaves', icon: '🍃', sprite: 'weed_leaf', cost: 0 }},
    {{ id: 'purple_leaf', name: 'Purple Haze Leaves', icon: '💜', sprite: 'weed_leaf', cost: 45, tint: 'purple' }},
    {{ id: 'golden_leaf', name: 'Golden Kush Leaves', icon: '✨', sprite: 'weed_leaf', cost: 85, tint: 'golden' }},
    {{ id: 'smoke', name: 'Weed Smoke', icon: '💨', cost: 0 }},
    {{ id: 'flame', name: 'Fire Trail', icon: '🔥', cost: 60 }}
  ]
}};

// Achievements Config
let achievements = JSON.parse(localStorage.getItem('fn_achievements') || '{{}}');
const ACHIEVE_LIST = [
  {{ id: 'first_flight', title: 'First Flight', desc: 'Reach a score of 5', reward: 20, check: () => score >= 5 }},
  {{ id: 'coin_hunter', title: 'Coin Hunter', desc: 'Collect 25 total coins', reward: 30, check: () => totalCoins >= 25 }},
  {{ id: 'sunset_soarer', title: 'Sunset Soarer', desc: 'Reach Level 2 (Score 10)', reward: 50, check: () => score >= 10 }},
  {{ id: 'cyber_master', title: 'Cyber Master', desc: 'Reach Level 3 (Score 20)', reward: 100, check: () => score >= 20 }},
  {{ id: 'combo_king', title: 'Combo King', desc: 'Get a 5x Combo multiplier', reward: 80, check: () => maxCombo >= 5 }}
];

// Bird Object
let bird = {{
  x: 80,
  y: HEIGHT / 2,
  vy: 0,
  rotation: 0,
  squashX: 1,
  squashY: 1,
  shield: false,
  invincibleTimer: 0,
  slowMoTimer: 0,
  shrinkTimer: 0,
  magnetTimer: 0
}};

let pipes = [];
let particles = [];
let floatingTexts = [];
let collectibles = [];
let bgOffset = 0;
let screenShake = 0;

// ANIMATED CARTOON WEED SMOKE & LEAF PARTICLES
let smokeParticles = [];
let floatingWeedLeaves = [];
let cartoonClouds = [];

for (let i = 0; i < 20; i++) {{
  smokeParticles.push({{
    x: Math.random() * WIDTH,
    y: Math.random() * HEIGHT,
    radius: Math.random() * 32 + 18,
    vx: Math.random() * 0.4 + 0.1,
    vy: -Math.random() * 0.3 - 0.1,
    opacity: Math.random() * 0.25 + 0.15,
    color: Math.random() > 0.5 ? 'rgba(255, 255, 255,' : 'rgba(167, 243, 208,'
  }});
}}

for (let i = 0; i < 24; i++) {{
  floatingWeedLeaves.push({{
    x: Math.random() * WIDTH,
    y: Math.random() * (HEIGHT - 80),
    size: Math.random() * 18 + 14,
    vx: -Math.random() * 0.75 - 0.35,
    vy: (Math.random() - 0.5) * 0.3,
    rotation: Math.random() * Math.PI * 2,
    vRot: (Math.random() - 0.5) * 0.04,
    opacity: Math.random() * 0.4 + 0.5,
    phase: Math.random() * Math.PI * 2,
    swaySpeed: Math.random() * 0.03 + 0.015
  }});
}}

for (let i = 0; i < 6; i++) {{
  cartoonClouds.push({{
    x: Math.random() * WIDTH,
    y: Math.random() * 140 + 20,
    width: Math.random() * 60 + 70,
    speed: Math.random() * 0.3 + 0.1
  }});
}}

let previewParticles = [];
let previewPhase = 0;

// 2 MODES CONFIGURATION: Normal (Classic) vs Super Trip
let gameMode = localStorage.getItem('fn_game_mode') || 'trippy'; // 'normal' | 'trippy'
let bestNormal = parseInt(localStorage.getItem('fn_best_normal') || '0', 10);
let bestTrippy = parseInt(localStorage.getItem('fn_best_trippy') || localStorage.getItem('fn_highScore') || '0', 10);
highScore = gameMode === 'normal' ? bestNormal : bestTrippy;

function saveStorage() {{
  if (gameMode === 'normal') {{
    localStorage.setItem('fn_best_normal', bestNormal.toString());
  }} else {{
    localStorage.setItem('fn_best_trippy', bestTrippy.toString());
    localStorage.setItem('fn_highScore', bestTrippy.toString());
  }}
  localStorage.setItem('fn_game_mode', gameMode);
  localStorage.setItem('fn_totalCoins', totalCoins.toString());
  localStorage.setItem('fn_equippedHat', equippedHat);
  localStorage.setItem('fn_equippedTrail', equippedTrail);
  localStorage.setItem('fn_unlockedHats', JSON.stringify(unlockedHats));
  localStorage.setItem('fn_unlockedTrails', JSON.stringify(unlockedTrails));
  localStorage.setItem('fn_achievements', JSON.stringify(achievements));
}}

function isAnyModalOpen() {{
  if (typeof boardOpen !== 'undefined' && boardOpen) return true;
  if (typeof entryOpen !== 'undefined' && entryOpen) return true;
  const modals = ['modal-start', 'modal-over', 'modal-pause', 'modal-shop', 'modal-achieve', 'modal-download'];
  return modals.some(id => {{
    const el = document.getElementById(id);
    return el && !el.classList.contains('hidden') && el.style.display !== 'none';
  }});
}}

// Mobile Haptics & Touch Visuals
let touchRipples = [];

function triggerHaptic(type = 'light') {{
  if (!navigator.vibrate) return;
  try {{
    if (type === 'light') navigator.vibrate(12);
    else if (type === 'medium') navigator.vibrate(24);
    else if (type === 'heavy') navigator.vibrate(60);
    else if (type === 'coin') navigator.vibrate([10, 25, 15]);
  }} catch (e) {{}}
}}

function addTouchRipple(x, y, color = '#22c55e') {{
  touchRipples.push({{
    x: x,
    y: y,
    radius: 8,
    maxRadius: 44,
    color: color,
    opacity: 0.75
  }});
}}



function triggerShake(intensity = 6) {{
  screenShake = intensity;
}}

function addFloatingText(text, x, y, color = '#ffffff', font = '700 17px Segoe UI') {{
  floatingTexts.push({{
    text: text,
    x: x,
    y: y,
    vy: -1.8,
    opacity: 1,
    color: color,
    font: font,
    life: 40
  }});
}}

function spawnParticles(x, y, count, color, speed = 3, size = 3) {{
  for (let i = 0; i < count; i++) {{
    const angle = Math.random() * Math.PI * 2;
    const vel = Math.random() * speed + 0.5;
    particles.push({{
      x: x,
      y: y,
      vx: Math.cos(angle) * vel,
      vy: Math.sin(angle) * vel,
      life: 28 + Math.random() * 20,
      maxLife: 48,
      color: color,
      size: Math.random() * size + 1.5
    }});
  }}
}}


// ==========================================
// CANNABIS SPRITESHEET TRAILS RENDERERS
// ==========================================
function drawCrossStar(targetCtx, x, y, size, color, glowColor = null) {{
  const s = Math.max(2, Math.round(size));
  if (glowColor) {{
    targetCtx.fillStyle = glowColor;
    targetCtx.beginPath();
    targetCtx.arc(x, y, s * 1.6, 0, Math.PI * 2);
    targetCtx.fill();
  }}
  targetCtx.fillStyle = color;
  targetCtx.fillRect(x - s, y - 1, s * 2 + 1, 2);
  targetCtx.fillRect(x - 1, y - s, 2, s * 2 + 1);
  targetCtx.fillStyle = '#ffffff';
  targetCtx.fillRect(x - 0.5, y - 0.5, 1.5, 1.5);
}}

function drawBurningEmber(targetCtx, x, y, size, alpha) {{
  targetCtx.fillStyle = `rgba(234, 88, 12, ${{alpha * 0.45}})`;
  targetCtx.beginPath();
  targetCtx.arc(x, y, size * 2.2, 0, Math.PI * 2);
  targetCtx.fill();
  targetCtx.fillStyle = `rgba(249, 115, 22, ${{alpha * 0.95}})`;
  targetCtx.beginPath();
  targetCtx.arc(x, y, size * 1.2, 0, Math.PI * 2);
  targetCtx.fill();
  targetCtx.fillStyle = `rgba(254, 240, 138, ${{alpha}})`;
  targetCtx.beginPath();
  targetCtx.arc(x, y, size * 0.5, 0, Math.PI * 2);
  targetCtx.fill();
}}

function drawHazyWisp(targetCtx, pt, alpha) {{
  const curSize = pt.size * (1 + (1 - alpha) * 0.55);
  targetCtx.fillStyle = `rgba(101, 163, 13, ${{alpha * 0.28}})`;
  targetCtx.beginPath();
  targetCtx.arc(pt.x, pt.y, curSize * 1.35, 0, Math.PI * 2);
  targetCtx.fill();
  targetCtx.fillStyle = `rgba(163, 230, 53, ${{alpha * 0.65}})`;
  targetCtx.beginPath();
  targetCtx.arc(pt.x, pt.y, curSize * 0.85, 0, Math.PI * 2);
  targetCtx.fill();
  targetCtx.fillStyle = `rgba(238, 252, 200, ${{alpha * 0.92}})`;
  targetCtx.beginPath();
  targetCtx.arc(pt.x, pt.y, curSize * 0.42, 0, Math.PI * 2);
  targetCtx.fill();
}}

function drawSmokeCloud(targetCtx, pt, alpha) {{
  const r = (pt.size + (pt.maxLife - pt.life) * pt.growth) * Math.min(1, alpha * 1.4);
  const rot = pt.rot || 0;
  
  targetCtx.fillStyle = `rgba(20, 83, 45, ${{alpha * 0.88}})`;
  targetCtx.beginPath();
  targetCtx.arc(pt.x, pt.y, r, 0, Math.PI * 2);
  const ox = pt.x + Math.cos(rot) * (r * 0.45);
  const oy = pt.y + Math.sin(rot) * (r * 0.45);
  targetCtx.arc(ox, oy, r * 0.72, 0, Math.PI * 2);
  targetCtx.fill();

  targetCtx.fillStyle = `rgba(34, 197, 94, ${{alpha * 0.92}})`;
  targetCtx.beginPath();
  targetCtx.arc(pt.x - r * 0.12, pt.y - r * 0.12, r * 0.80, 0, Math.PI * 2);
  targetCtx.arc(ox - r * 0.10, oy - r * 0.10, r * 0.58, 0, Math.PI * 2);
  targetCtx.fill();

  targetCtx.fillStyle = `rgba(134, 239, 172, ${{alpha * 0.96}})`;
  targetCtx.beginPath();
  targetCtx.arc(pt.x - r * 0.24, pt.y - r * 0.24, r * 0.45, 0, Math.PI * 2);
  targetCtx.arc(ox - r * 0.20, oy - r * 0.20, r * 0.32, 0, Math.PI * 2);
  targetCtx.fill();
}}

function renderParticleItem(pt, targetCtx) {{
  const alpha = Math.max(0, pt.life / pt.maxLife);
  targetCtx.save();

  if (pt.type === 'hazy_green') {{
    if (pt.sub === 'wisp') {{
      drawHazyWisp(targetCtx, pt, alpha);
    }} else if (pt.sub === 'ember') {{
      drawBurningEmber(targetCtx, pt.x, pt.y, pt.size, alpha);
    }} else if (pt.sub === 'star') {{
      drawCrossStar(targetCtx, pt.x, pt.y, pt.size * alpha, pt.color, `rgba(254, 240, 138, ${{alpha * 0.35}})`);
    }}
  }} else if (pt.type === 'leafy_ganja') {{
    if (pt.sub === 'leaf') {{
      drawCannabisLeaf(pt.x, pt.y, pt.size, pt.rotation || 0, alpha, targetCtx, pt.tint);
    }} else if (pt.sub === 'ember') {{
      drawBurningEmber(targetCtx, pt.x, pt.y, pt.size, alpha);
    }} else if (pt.sub === 'star') {{
      drawCrossStar(targetCtx, pt.x, pt.y, pt.size * alpha, pt.color, `rgba(220, 252, 231, ${{alpha * 0.35}})`);
    }}
  }} else if (pt.type === 'smoke_cloud') {{
    if (pt.sub === 'cloud') {{
      drawSmokeCloud(targetCtx, pt, alpha);
    }} else if (pt.sub === 'star') {{
      drawCrossStar(targetCtx, pt.x, pt.y, pt.size * alpha, pt.color, `rgba(253, 224, 71, ${{alpha * 0.38}})`);
    }}
  }} else if (pt.isLeaf) {{
    const tint = pt.leafType === 'purple_leaf' ? 'purple' : (pt.leafType === 'golden_leaf' ? 'golden' : null);
    drawCannabisLeaf(pt.x, pt.y, pt.size, pt.rotation || 0, alpha, targetCtx, tint);
  }} else {{
    targetCtx.globalAlpha = alpha;
    targetCtx.fillStyle = pt.color;
    targetCtx.beginPath();
    targetCtx.arc(pt.x, pt.y, pt.size * alpha, 0, Math.PI * 2);
    targetCtx.fill();
  }}

  targetCtx.restore();
}}

function spawnTrailParticles(targetArray, x, y, trailType, isBurst = false) {{
  if (trailType === 'hazy_green') {{
    // 1. HAZY GREEN: Sinuous glowing green vapor wisp + floating embers + stars
    const count = isBurst ? 4 : 1;
    for (let i = 0; i < count; i++) {{
      targetArray.push({{
        type: 'hazy_green',
        sub: 'wisp',
        x: x - 10,
        y: y + (Math.random() - 0.5) * 8,
        vx: -Math.random() * 1.8 - 1.0,
        vy: (Math.random() - 0.5) * 0.8,
        size: Math.random() * 6 + 10,
        phase: Math.random() * Math.PI * 2,
        freq: 0.12,
        amp: 1.5,
        life: 28 + Math.random() * 16,
        maxLife: 44
      }});
    }}
    if (Math.random() < (isBurst ? 0.9 : 0.4)) {{
      targetArray.push({{
        type: 'hazy_green',
        sub: 'ember',
        x: x - 8,
        y: y + (Math.random() - 0.5) * 12,
        vx: -Math.random() * 2.2 - 0.6,
        vy: -Math.random() * 1.0 - 0.2,
        size: Math.random() * 2.5 + 2,
        color: Math.random() > 0.5 ? '#f59e0b' : '#f97316',
        life: 22 + Math.random() * 14,
        maxLife: 36
      }});
    }}
    if (Math.random() < (isBurst ? 0.8 : 0.35)) {{
      targetArray.push({{
        type: 'hazy_green',
        sub: 'star',
        x: x - 12 + (Math.random() - 0.5) * 14,
        y: y + (Math.random() - 0.5) * 18,
        vx: -Math.random() * 1.5 - 0.5,
        vy: (Math.random() - 0.5) * 0.8,
        size: Math.random() * 2 + 3,
        color: Math.random() > 0.3 ? '#fef08a' : '#86efac',
        life: 18 + Math.random() * 12,
        maxLife: 30
      }});
    }}
  }} else if (trailType === 'leafy_ganja') {{
    // 2. LEAFY GANJA: Cascading shower of rotating cannabis leaves + burning embers + stars
    const leafCount = isBurst ? 3 : 1;
    for (let i = 0; i < leafCount; i++) {{
      targetArray.push({{
        type: 'leafy_ganja',
        sub: 'leaf',
        isLeaf: true,
        leafType: 'leafy_ganja',
        x: x - 10,
        y: y + (Math.random() - 0.5) * 14,
        vx: -Math.random() * 2.4 - 1.2,
        vy: (Math.random() - 0.5) * 1.8 + 0.4,
        rotation: Math.random() * Math.PI * 2,
        vRot: (Math.random() - 0.5) * 0.16,
        size: Math.random() * 10 + 11,
        tint: Math.random() > 0.7 ? 'lime' : 'sativa',
        life: 30 + Math.random() * 18,
        maxLife: 48
      }});
    }}
    if (Math.random() < (isBurst ? 0.95 : 0.5)) {{
      targetArray.push({{
        type: 'leafy_ganja',
        sub: 'ember',
        x: x - 8,
        y: y + (Math.random() - 0.5) * 16,
        vx: -Math.random() * 2.0 - 0.8,
        vy: (Math.random() - 0.5) * 1.2 - 0.3,
        size: Math.random() * 3 + 2.5,
        life: 24 + Math.random() * 14,
        maxLife: 38
      }});
    }}
    if (Math.random() < (isBurst ? 0.85 : 0.4)) {{
      targetArray.push({{
        type: 'leafy_ganja',
        sub: 'star',
        x: x - 12 + (Math.random() - 0.5) * 16,
        y: y + (Math.random() - 0.5) * 20,
        vx: -Math.random() * 1.6 - 0.6,
        vy: (Math.random() - 0.5) * 1.0,
        size: Math.random() * 2.5 + 3,
        color: Math.random() > 0.4 ? '#ffffff' : (Math.random() > 0.5 ? '#dcfce7' : '#fde047'),
        life: 20 + Math.random() * 14,
        maxLife: 34
      }});
    }}
  }} else if (trailType === 'smoke_cloud') {{
    // 3. SMOKE CLOUD: Billowing 3-tone green cartoon smoke puffs with gold stars
    const count = isBurst ? 3 : 1;
    for (let i = 0; i < count; i++) {{
      targetArray.push({{
        type: 'smoke_cloud',
        sub: 'cloud',
        x: x - 12,
        y: y + (Math.random() - 0.5) * 12,
        vx: -Math.random() * 1.8 - 0.8,
        vy: (Math.random() - 0.5) * 1.0 - 0.2,
        size: Math.random() * 6 + 12,
        growth: 0.35,
        rot: Math.random() * Math.PI * 2,
        vRot: (Math.random() - 0.5) * 0.03,
        life: 30 + Math.random() * 16,
        maxLife: 46
      }});
    }}
    if (Math.random() < (isBurst ? 0.85 : 0.45)) {{
      targetArray.push({{
        type: 'smoke_cloud',
        sub: 'star',
        x: x - 14 + (Math.random() - 0.5) * 16,
        y: y + (Math.random() - 0.5) * 16,
        vx: -Math.random() * 1.5 - 0.6,
        vy: (Math.random() - 0.5) * 0.8,
        size: Math.random() * 2.5 + 3.5,
        color: Math.random() > 0.3 ? '#fde047' : '#fef08a',
        life: 22 + Math.random() * 14,
        maxLife: 36
      }});
    }}
  }} else if (trailType === 'weed_leaf' || trailType === 'purple_leaf' || trailType === 'golden_leaf' || trailType === 'leaf') {{
    const count = isBurst ? 3 : 1;
    for (let i = 0; i < count; i++) {{
      targetArray.push({{
        x: x - 8,
        y: y + (Math.random() - 0.5) * 14,
        vx: -Math.random() * 2.5 - 1.2,
        vy: (Math.random() - 0.5) * 2.2,
        rotation: Math.random() * Math.PI * 2,
        vRot: (Math.random() - 0.5) * 0.12,
        life: 28 + Math.random() * 16,
        maxLife: 44,
        isLeaf: true,
        leafType: trailType,
        size: Math.random() * 10 + 13
      }});
    }}
  }} else {{
    let color = 'rgba(255,255,255,0.7)';
    if (trailType === 'smoke') color = Math.random() > 0.5 ? 'rgba(255,255,255,0.6)' : 'rgba(167,243,208,0.6)';
    else if (trailType === 'flame') color = Math.random() > 0.5 ? '#f97316' : '#ef4444';

    const count = isBurst ? 5 : 2;
    for (let i = 0; i < count; i++) {{
      targetArray.push({{
        x: x - 5,
        y: y + (Math.random() - 0.5) * 16,
        vx: -Math.random() * 2.5 - 1,
        vy: (Math.random() - 0.5) * 2,
        life: 22 + Math.random() * 15,
        maxLife: 35,
        color: color,
        size: Math.random() * 5 + 2
      }});
    }}
  }}
}}

function spawnFlapTrail() {{
  spawnTrailParticles(particles, bird.x - 10, bird.y, equippedTrail, true);
}}

function resetGame() {{
  bird.x = 80;
  bird.y = HEIGHT / 2;
  bird.vy = 0;
  bird.rotation = 0;
  bird.squashX = 1;
  bird.squashY = 1;
  bird.shield = false;
  bird.invincibleTimer = 0;
  bird.slowMoTimer = 0;
  bird.shrinkTimer = 0;
  bird.magnetTimer = 0;

  pipes = [];
  particles = [];
  floatingTexts = [];
  collectibles = [];
  score = 0;
  sessionCoins = 0;
  level = 1;
  combo = 0;
  maxCombo = 0;
  frames = 0;
  pipeSpeed = 2.6;
  pipeGap = 155;
  screenShake = 0;

  updateHUD();
}}

function flap() {{
  initAudio();
  if (gameState !== 'playing') return;

  bird.vy = FLAP;
  bird.squashX = 0.72;
  bird.squashY = 1.32;
  playSound('flap');
  spawnFlapTrail();
  triggerHaptic('light');
}}

function startGameRun() {{
  initAudio();
  resetGame();
  gameState = 'playing';
  hideModals();
    bird.vy = FLAP * 0.7;
  playSound('flap');
}}

// Input Handlers
window.addEventListener('keydown', e => {{
  if (e.code === 'KeyL') {{
    e.preventDefault();
    if (typeof boardOpen !== 'undefined' && boardOpen) closeBoard();
    else openBoard();
    return;
  }}

  if (e.code === 'Escape') {{
    e.preventDefault();
    if (typeof boardOpen !== 'undefined' && boardOpen) {{
      closeBoard();
    }} else if (typeof entryOpen !== 'undefined' && entryOpen) {{
      skipScore();
    }} else if (document.getElementById('modal-shop') && !document.getElementById('modal-shop').classList.contains('hidden')) {{
      closeShop();
    }} else if (document.getElementById('modal-achieve') && !document.getElementById('modal-achieve').classList.contains('hidden')) {{
      closeAchieve();
    }} else if (document.getElementById('modal-download') && !document.getElementById('modal-download').classList.contains('hidden')) {{
      closeDownload();
    }} else {{
      togglePause();
    }}
    return;
  }}

  if (e.code === 'Space' || e.code === 'ArrowUp' || e.code === 'KeyW') {{
    e.preventDefault();
    if (typeof boardOpen !== 'undefined' && boardOpen) return;
    if (typeof entryOpen !== 'undefined' && entryOpen) return;
    if (gameState === 'playing') {{
      flap();
    }} else if (gameState === 'menu' && !document.getElementById('modal-start').classList.contains('hidden')) {{
      startGameRun();
    }} else if (gameState === 'over' && !document.getElementById('modal-over').classList.contains('hidden')) {{
      startGameRun();
    }}
    return;
  }}

  if (e.code === 'KeyP') {{
    e.preventDefault();
    togglePause();
    return;
  }}
}});

function getCanvasCoords(clientX, clientY) {{
  const rect = canvas.getBoundingClientRect();
  const scaleX = WIDTH / rect.width;
  const scaleY = HEIGHT / rect.height;
  return {{
    x: (clientX - rect.left) * scaleX,
    y: (clientY - rect.top) * scaleY
  }};
}}

function handleGameTap(e) {{
  if (typeof boardOpen !== 'undefined' && boardOpen) return;
  if (typeof entryOpen !== 'undefined' && entryOpen) return;
  if (e.target.closest('button, .btn-icon, .mode-btn, .shop-item, .card-panel, .panel, .overlay, input')) return;

  const clientX = e.clientX || (e.touches && e.touches[0] ? e.touches[0].clientX : bird.x);
  const clientY = e.clientY || (e.touches && e.touches[0] ? e.touches[0].clientY : bird.y);
  const coords = getCanvasCoords(clientX, clientY);

  if (gameState === 'playing') {{
    e.preventDefault();
    flap();
    addTouchRipple(coords.x, coords.y, gameMode === 'normal' ? '#38bdf8' : '#22c55e');
  }} else if (gameState === 'menu' && !document.getElementById('modal-start').classList.contains('hidden')) {{
    e.preventDefault();
    startGameRun();
  }} else if (gameState === 'over' && !document.getElementById('modal-over').classList.contains('hidden')) {{
    e.preventDefault();
    startGameRun();
  }}
}}

canvas.addEventListener('pointerdown', handleGameTap);
canvas.addEventListener('touchstart', handleGameTap, {{ passive: false }});
document.getElementById('game-container').addEventListener('pointerdown', handleGameTap);



document.getElementById('btn-pause').addEventListener('click', e => {{
  e.stopPropagation();
  togglePause();
}});

document.getElementById('btn-sound').addEventListener('click', e => {{
  e.stopPropagation();
  soundEnabled = !soundEnabled;
  document.getElementById('btn-sound').textContent = soundEnabled ? '🔊' : '🔇';
  playSound('click');
}});

function togglePause() {{
  if (gameState === 'playing') {{
    gameState = 'paused';
    screenShake = 0;
    showModal('modal-pause');
  }} else if (gameState === 'paused') {{
    gameState = 'playing';
    document.getElementById('modal-pause').classList.add('hidden');
  }}
}}

function hideModals() {{
  document.querySelectorAll('.modal-screen').forEach(m => m.classList.add('hidden'));
}}

function showModal(id) {{
  hideModals();
  const el = document.getElementById(id);
  if (el) el.classList.remove('hidden');
}}

// Menu Navigation
document.getElementById('btn-play-start').addEventListener('click', () => {{ playSound('click'); startGameRun(); }});
document.getElementById('btn-restart').addEventListener('click', () => {{ playSound('click'); startGameRun(); }});
document.getElementById('btn-resume').addEventListener('click', () => togglePause());

document.getElementById('mode-btn-normal').addEventListener('click', () => setGameMode('normal'));
document.getElementById('mode-btn-trippy').addEventListener('click', () => setGameMode('trippy'));
document.getElementById('over-mode-normal').addEventListener('click', () => setGameMode('normal'));
document.getElementById('over-mode-trippy').addEventListener('click', () => setGameMode('trippy'));

function escapeHtml(str) {{
  return String(str || '').replace(/[&<>"']/g, m => ({{ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#039;' }})[m]);
}}

// Leaderboard Navigation & Controls (Clean & Guarded)
if (document.getElementById('btn-leaderboard-top')) {{
  document.getElementById('btn-leaderboard-top').addEventListener('click', () => openLeaderboard());
}}
if (document.getElementById('btn-open-leaderboard')) {{
  document.getElementById('btn-open-leaderboard').addEventListener('click', () => openLeaderboard());
}}
if (document.getElementById('btn-over-leaderboard')) {{
  document.getElementById('btn-over-leaderboard').addEventListener('click', () => openLeaderboard());
}}

// Player Name inputs across modals
function savePlayerScore(name, runScore) {{
  const clean = cleanName(name) || 'Nate';
  setStoredPlayerName(clean);
  try {{ localStorage.setItem('flappyNateName', clean); }} catch(e) {{}}
  return Board.submit(clean, Number(runScore) || 0, gameMode, typeof equippedHat !== 'undefined' ? equippedHat : 'no_hat');
}}

function fetchLeaderboardScores() {{
  return Board.load().then(() => {{
    if (boardOpen) renderBoard(lastSaved);
  }});
}}

function submitScoreToLeaderboard() {{
  const inp = document.getElementById('input-player-name');
  const val = inp ? inp.value : getStoredPlayerName();
  if (val) onNameChange(val);
}}

const onNameChange = (name) => {{
  const clean = cleanName(name) || 'Nate';
  setStoredPlayerName(clean);
  try {{
    localStorage.setItem('flappyNateName', clean);
    localStorage.setItem('flappy_player_name', clean);
  }} catch(e) {{}}
  const inp = document.getElementById('nameInput');
  if (inp) inp.value = clean;
  const startInp = document.getElementById('start-player-name');
  if (startInp) startInp.value = clean;
  const overInp = document.getElementById('input-player-name');
  if (overInp) overInp.value = clean;

  savePlayerScore(clean, score).then(res => {{
    const rank = res && typeof res.rank === 'number' ? res.rank : -1;
    let msg = rank >= 0 && rank < 10 ? 'Saved! #' + (rank + 1) + ' on the board' : 'Score saved!';
    showToast(msg);
    if (document.getElementById('submit-status')) {{
      document.getElementById('submit-status').innerHTML = `<span style="color: #86efac; font-weight: 700;">✅ Playing as <b>${{escapeHtml(clean)}}</b> (${{msg}})</span>`;
    }}
    if (document.getElementById('over-rank-tag')) {{
      document.getElementById('over-rank-tag').textContent = rank >= 0 ? `Rank #${{rank + 1}}` : '';
    }}
    if (boardOpen) renderBoard(lastSaved);
  }}).catch(() => {{
    if (document.getElementById('submit-status')) {{
      document.getElementById('submit-status').innerHTML = `<span style="color: #86efac; font-weight: 700;">✅ Playing as <b>${{escapeHtml(clean)}}</b></span>`;
    }}
  }});
}};

if (document.getElementById('start-player-name')) {{
  document.getElementById('start-player-name').value = getStoredPlayerName();
  document.getElementById('start-player-name').addEventListener('change', (e) => onNameChange(e.target.value));
}}

if (document.getElementById('btn-submit-score')) {{
  document.getElementById('btn-submit-score').addEventListener('click', () => {{
    const val = document.getElementById('input-player-name') ? document.getElementById('input-player-name').value : '';
    onNameChange(val);
  }});
}}

if (document.getElementById('input-player-name')) {{
  document.getElementById('input-player-name').addEventListener('keydown', (e) => {{
    if (e.key === 'Enter') {{
      e.preventDefault();
      onNameChange(e.target.value);
    }}
  }});
}}

document.getElementById('btn-open-shop').addEventListener('click', () => openShop());
document.getElementById('btn-over-shop').addEventListener('click', () => openShop());
document.getElementById('btn-close-shop').addEventListener('click', () => closeShop());

document.getElementById('btn-open-achieve').addEventListener('click', () => openAchieve());
document.getElementById('btn-close-achieve').addEventListener('click', () => closeAchieve());

document.getElementById('btn-open-download').addEventListener('click', () => openDownload());
document.getElementById('btn-download-top').addEventListener('click', () => openDownload());
document.getElementById('btn-close-download').addEventListener('click', () => closeDownload());

document.getElementById('btn-pause-menu').addEventListener('click', () => goMenu());
document.getElementById('btn-over-menu').addEventListener('click', () => goMenu());

function goMenu() {{
  playSound('click');
  gameState = 'menu';
    screenShake = 0;
  hideModals();
  showModal('modal-start');
  updateStatsDisplays();
updateModeUI();
}}

function updateStatsDisplays() {{
  const pName = getStoredPlayerName();
  if (document.getElementById('start-player-name')) document.getElementById('start-player-name').value = pName;
  if (document.getElementById('input-player-name')) document.getElementById('input-player-name').value = pName;
  if (document.getElementById('lb-input-name')) document.getElementById('lb-input-name').value = pName;
  const curBest = gameMode === 'normal' ? bestNormal : bestTrippy;
  if (document.getElementById('start-best')) document.getElementById('start-best').textContent = curBest;
  if (document.getElementById('start-coins')) document.getElementById('start-coins').textContent = totalCoins;
  if (document.getElementById('shop-coins-display')) document.getElementById('shop-coins-display').textContent = totalCoins;
  if (document.getElementById('coin-count')) document.getElementById('coin-count').textContent = totalCoins;
  if (document.getElementById('over-best')) document.getElementById('over-best').textContent = curBest;
}}

function updateModeUI() {{
  const isNorm = gameMode === 'normal';
  if (document.getElementById('mode-btn-normal')) {{
    document.getElementById('mode-btn-normal').classList.toggle('active', isNorm);
  }}
  if (document.getElementById('mode-btn-trippy')) {{
    document.getElementById('mode-btn-trippy').classList.toggle('active', !isNorm);
  }}
  if (document.getElementById('over-mode-normal')) {{
    document.getElementById('over-mode-normal').classList.toggle('active', isNorm);
  }}
  if (document.getElementById('over-mode-trippy')) {{
    document.getElementById('over-mode-trippy').classList.toggle('active', !isNorm);
  }}

  if (document.getElementById('start-title')) document.getElementById('start-title').textContent = 'FLAPPY NATE';
  if (document.getElementById('start-sub')) document.getElementById('start-sub').textContent = isNorm ? 'CLASSIC RETRO FLAPPY 🎮' : 'CARTOON WEED LOUNGE 🎨🍃';
  if (document.getElementById('btn-play-start')) document.getElementById('btn-play-start').textContent = isNorm ? 'FLAP & FLY 🎮' : 'CHILL & FLY 🍃';
  if (document.getElementById('btn-restart')) document.getElementById('btn-restart').textContent = isNorm ? 'PLAY AGAIN 🎮' : 'FLY AGAIN 🍃';
  if (document.getElementById('over-title')) document.getElementById('over-title').textContent = isNorm ? 'GAME OVER' : 'HARSH BUZZ!';
  
  if (document.getElementById('start-best-lbl')) {{
    document.getElementById('start-best-lbl').textContent = isNorm ? 'Classic Best' : 'Trippy Best';
  }}
  if (document.getElementById('over-best-lbl')) {{
    document.getElementById('over-best-lbl').textContent = isNorm ? 'Classic Best' : 'Trippy Best';
  }}

  const barWrap = document.querySelector('.level-progress-wrap');
  if (barWrap) barWrap.style.display = isNorm ? 'none' : 'block';
  
  const coinCard = document.getElementById('coin-count') ? document.getElementById('coin-count').parentElement : null;
  if (coinCard) coinCard.style.display = 'flex';

  const overCoinsBox = document.getElementById('over-coins-box');
  if (overCoinsBox) overCoinsBox.style.display = 'block';



  updateStatsDisplays();
}}

function setGameMode(mode) {{
  gameMode = mode;
  highScore = gameMode === 'normal' ? bestNormal : bestTrippy;
  if (gameState !== 'playing') {{
    pipes = [];
    collectibles = [];
  }}
  saveStorage();
  updateModeUI();
  playSound('click');
}}

// SHOP SYSTEM
document.getElementById('tab-hats').addEventListener('click', () => switchShopTab('hats'));
document.getElementById('tab-trails').addEventListener('click', () => switchShopTab('trails'));

let activeShopTab = 'hats';

function openShop() {{
  playSound('click');
  screenShake = 0;
  hideModals();
  showModal('modal-shop');
  document.getElementById('shop-coins-display').textContent = totalCoins;
  renderShop();
}}

function closeShop() {{
  playSound('click');
  screenShake = 0;
  saveStorage();
  updateStatsDisplays();
updateModeUI();
  hideModals();
  if (gameState === 'over') {{
    showModal('modal-over');
  }} else {{
    showModal('modal-start');
  }}
}}

function switchShopTab(tab) {{
  playSound('click');
  activeShopTab = tab;
  document.getElementById('tab-hats').classList.toggle('active', tab === 'hats');
  document.getElementById('tab-trails').classList.toggle('active', tab === 'trails');
  renderShop();
}}

function renderShop() {{
  const grid = document.getElementById('shop-grid');
  grid.innerHTML = '';
  const items = SHOP_ITEMS[activeShopTab];

  // Direct tactile touch drag scrolling for mobile devices & webviews
  let gridTouchStartY = 0;
  let gridScrollStartY = 0;
  let isDraggingGrid = false;

  grid.ontouchstart = (e) => {{
    if (e.touches && e.touches[0]) {{
      gridTouchStartY = e.touches[0].clientY;
      gridScrollStartY = grid.scrollTop;
      isDraggingGrid = true;
    }}
  }};

  grid.ontouchmove = (e) => {{
    if (!isDraggingGrid || !e.touches || !e.touches[0]) return;
    const deltaY = e.touches[0].clientY - gridTouchStartY;
    grid.scrollTop = gridScrollStartY - deltaY;
  }};

  grid.ontouchend = () => {{
    isDraggingGrid = false;
  }};

  items.forEach(item => {{
    const isUnlocked = activeShopTab === 'hats' ? unlockedHats.includes(item.id) : unlockedTrails.includes(item.id);
    const isEquipped = activeShopTab === 'hats' ? equippedHat === item.id : equippedTrail === item.id;

    let iconContent = item.icon;
    if (item.hatSprite && HAT_SOURCES[item.hatSprite]) {{
      iconContent = `<img src="${{HAT_SOURCES[item.hatSprite]}}" style="width: 44px; height: 30px; object-fit: contain; filter: drop-shadow(0 2px 4px rgba(0,0,0,0.6)); image-rendering: pixelated;">`;
    }} else if (item.trailSprite && TRAIL_SOURCES[item.trailSprite]) {{
      iconContent = `<img src="${{TRAIL_SOURCES[item.trailSprite]}}" style="width: 44px; height: 32px; object-fit: contain; filter: drop-shadow(0 2px 4px rgba(0,0,0,0.6)); image-rendering: pixelated;">`;
    }} else if (item.sprite && WEED_SOURCES[item.sprite]) {{
      let filterStyle = '';
      if (item.tint === 'purple') filterStyle = 'filter: hue-rotate(240deg) saturate(1.8) drop-shadow(0 2px 4px rgba(0,0,0,0.5));';
      else if (item.tint === 'golden') filterStyle = 'filter: hue-rotate(45deg) saturate(2.5) brightness(1.2) drop-shadow(0 2px 4px rgba(0,0,0,0.5));';
      else filterStyle = 'filter: drop-shadow(0 2px 4px rgba(0,0,0,0.5));';
      iconContent = `<img src="${{WEED_SOURCES[item.sprite]}}" style="width: 28px; height: 36px; object-fit: contain; ${{filterStyle}}">`;
    }}

    const div = document.createElement('div');
    div.className = `shop-item ${{isEquipped ? 'equipped' : ''}}`;
    div.innerHTML = `
      <div class="shop-icon">${{iconContent}}</div>
      <div class="shop-name">${{item.name}}</div>
      <div class="shop-cost">${{isEquipped ? 'EQUIPPED ✅' : (isUnlocked ? 'SELECT' : item.cost + ' 🪙')}}</div>
    `;

    // Track touch movement to differentiate between scrolling swipe vs tap
    let isTouchScroll = false;
    let touchStartY = 0;
    let touchStartX = 0;

    div.addEventListener('touchstart', (e) => {{
      if (e.touches && e.touches[0]) {{
        touchStartX = e.touches[0].clientX;
        touchStartY = e.touches[0].clientY;
        isTouchScroll = false;
      }}
    }}, {{ passive: true }});

    div.addEventListener('touchmove', (e) => {{
      if (e.touches && e.touches[0]) {{
        const dx = Math.abs(e.touches[0].clientX - touchStartX);
        const dy = Math.abs(e.touches[0].clientY - touchStartY);
        if (dy > 6 || dx > 6) {{
          isTouchScroll = true;
        }}
      }}
    }}, {{ passive: true }});

    div.addEventListener('click', (e) => {{
      if (isTouchScroll) {{
        isTouchScroll = false;
        return;
      }}
      if (isUnlocked) {{
        if (activeShopTab === 'hats') {{
          equippedHat = item.id;
          previewHat = item.id;
        }} else {{
          equippedTrail = item.id;
          previewTrail = item.id;
        }}
        playSound('click');
      }} else if (totalCoins >= item.cost) {{
        totalCoins -= item.cost;
        if (activeShopTab === 'hats') {{
          unlockedHats.push(item.id);
          equippedHat = item.id;
          previewHat = item.id;
        }} else {{
          unlockedTrails.push(item.id);
          equippedTrail = item.id;
          previewTrail = item.id;
        }}
        playSound('powerup');
        saveStorage();
      }} else {{
        if (activeShopTab === 'hats') {{
          previewHat = item.id;
        }} else {{
          previewTrail = item.id;
        }}
        playSound('hit');
        div.style.animation = 'none';
        div.offsetHeight;
        div.style.animation = 'popUp 0.2s ease';
      }}
      document.getElementById('shop-coins-display').textContent = totalCoins;
      document.getElementById('coin-count').textContent = totalCoins;
      renderShop();
    }});

    grid.appendChild(div);
  }});
}}

// Live Shop Preview
function updateShopPreview() {{
  if (document.getElementById('modal-shop').classList.contains('hidden')) return;

  pCtx.clearRect(0, 0, pCanvas.width, pCanvas.height);
  previewPhase += 0.08;

  const bx = 140;
  const by = 45 + Math.sin(previewPhase) * 12;

  const curTrail = previewTrail || equippedTrail;
  if (Math.random() < 0.85) {{
    spawnTrailParticles(previewParticles, bx - 12, by, curTrail, false);
  }}

  for (let i = previewParticles.length - 1; i >= 0; i--) {{
    const pt = previewParticles[i];
    pt.x += pt.vx;
    pt.y += pt.vy;
    if (pt.phase !== undefined) {{
      pt.y += Math.sin(pt.phase) * pt.amp;
      pt.phase += pt.freq;
    }}
    if (pt.vRot) {{
      pt.rotation = (pt.rotation || 0) + pt.vRot;
      if (pt.rot !== undefined) pt.rot += pt.vRot;
    }}
    pt.life--;
    if (pt.life <= 0) {{
      previewParticles.splice(i, 1);
      continue;
    }}
    renderParticleItem(pt, pCtx);
  }}
  pCtx.globalAlpha = 1;

  pCtx.save();
  pCtx.translate(bx, by);

  const drawSize = 36;
  if (birdImg.complete) {{
    pCtx.drawImage(birdImg, -drawSize / 2, -drawSize / 2, drawSize, drawSize);
  }} else {{
    pCtx.fillStyle = '#facc15';
    pCtx.beginPath();
    pCtx.arc(0, 0, drawSize / 2, 0, Math.PI * 2);
    pCtx.fill();
  }}

  drawHat(previewHat || equippedHat, drawSize, pCtx);

  pCtx.restore();
}}

// Achievements Screen
function openAchieve() {{
  playSound('click');
  screenShake = 0;
  hideModals();
  showModal('modal-achieve');
  renderAchieve();
}}

function closeAchieve() {{
  playSound('click');
  screenShake = 0;
  saveStorage();
  updateStatsDisplays();
updateModeUI();
  hideModals();
  if (gameState === 'over') {{
    showModal('modal-over');
  }} else {{
    showModal('modal-start');
  }}
}}

function openDownload() {{
  playSound('click');
  screenShake = 0;
  hideModals();
  showModal('modal-download');
}}

function closeDownload() {{
  playSound('click');
  screenShake = 0;
  hideModals();
  if (gameState === 'over') {{
    showModal('modal-over');
  }} else {{
    showModal('modal-start');
  }}
}}

function renderAchieve() {{
  const list = document.getElementById('achieve-list');
  list.innerHTML = '';

  ACHIEVE_LIST.forEach(a => {{
    const isClaimed = achievements[a.id];
    const isReady = a.check();

    const div = document.createElement('div');
    div.style.cssText = `
      background: rgba(255,255,255,0.05);
      border: 1px solid rgba(255,255,255,0.1);
      border-radius: 12px;
      padding: 8px 10px;
      display: flex;
      justify-content: space-between;
      align-items: center;
    `;

    div.innerHTML = `
      <div>
        <div style="font-weight:700; font-size:12px; color:#fff;">${{a.title}} ${{isClaimed ? '✅' : ''}}</div>
        <div style="font-size:10px; color:#94a3b8;">${{a.desc}}</div>
      </div>
      <div>
        ${{isClaimed ? 
          '<span style="font-size:10px; color:#10b981; font-weight:700;">DONE</span>' : 
          `<button style="background:#15803d; border:none; color:#fff; padding:5px 8px; border-radius:8px; font-weight:700; font-size:10px; cursor:pointer;" class="btn-claim">+${{a.reward}} 🪙</button>`
        }}
      </div>
    `;

    if (!isClaimed) {{
      const btn = div.querySelector('.btn-claim');
      btn.addEventListener('click', () => {{
        if (isReady) {{
          achievements[a.id] = true;
          totalCoins += a.reward;
          saveStorage();
          playSound('powerup');
          updateStatsDisplays();
updateModeUI();
          renderAchieve();
        }} else {{
          playSound('hit');
        }}
      }});
    }}

    list.appendChild(div);
  }});
}}

// Game Spawning
function spawnPipe() {{
  const isNorm = gameMode === 'normal';
  const effectiveGap = isNorm ? 144 : pipeGap;
  const minTop = 60;
  const maxTop = HEIGHT - effectiveGap - 130;
  const topHeight = Math.floor(Math.random() * (maxTop - minTop + 1)) + minTop;

  const isMoving = !isNorm && level >= 2 && Math.random() < 0.35;
  const hasLaser = !isNorm && level >= 3 && Math.random() < 0.25;

  const pipe = {{
    x: WIDTH,
    top: topHeight,
    bottom: topHeight + effectiveGap,
    width: isNorm ? 56 : 68,
    scored: false,
    moving: isMoving,
    moveDir: 1,
    originTop: topHeight,
    hasLaser: hasLaser,
    laserPhase: 0
  }};

  pipes.push(pipe);

  // COLLECTIBLES: IN NORMAL MODE, ONLY SPAWN RETRO GOLD COINS!
  if (isNorm) {{
    if (Math.random() < 0.85) {{
      const coinY = topHeight + effectiveGap / 2 + (Math.random() - 0.5) * (effectiveGap * 0.38);
      collectibles.push({{
        x: WIDTH + 28,
        y: coinY,
        type: 'classic_coin',
        radius: 13,
        renderWidth: 26,
        renderHeight: 26,
        glowColor: '#facc15',
        bobPhase: Math.random() * Math.PI * 2,
        spinPhase: Math.random() * Math.PI * 2,
        collected: false
      }});
    }}
    return;
  }}

  // IN SUPER TRIP MODE: Spawn Authentic Pixel Art Weed Pickups in Pipe Gap
  if (Math.random() < 0.90) {{
    const pickupY = topHeight + pipeGap / 2 + (Math.random() - 0.5) * (pipeGap * 0.45);
    const roll = Math.random();
    let pType, rw, rh, rad, glow;

    if (roll < 0.35) {{
      // 35%: Cannabis Leaf (+3 Coins)
      pType = 'weed_leaf';
      rad = 14; rw = 26; rh = 34; glow = '#22c55e';
    }} else if (roll < 0.58) {{
      // 23%: Pre-Roll Joint (+5 Coins)
      pType = 'joint';
      rad = 14; rw = 32; rh = 24; glow = '#e2e8f0';
    }} else if (roll < 0.73) {{
      // 15%: Blunt (+8 Coins)
      pType = 'blunt';
      rad = 15; rw = 32; rh = 24; glow = '#d97706';
    }} else if (roll < 0.82) {{
      // 9%: OG Kush Jar (+15 Coins, Magnet Powerup)
      pType = 'og_kush';
      rad = 16; rw = 26; rh = 32; glow = '#facc15';
    }} else if (roll < 0.89) {{
      // 7%: Purple Haze Jar (+20 Coins, Slow-Mo Chill)
      pType = 'purple_haze';
      rad = 16; rw = 26; rh = 32; glow = '#c084fc';
    }} else if (roll < 0.94) {{
      // 5%: Beaker Bong (Bong Bubble Shield)
      pType = 'bong';
      rad = 16; rw = 24; rh = 34; glow = '#38bdf8';
    }} else if (roll < 0.97) {{
      // 3%: Gummy Bears (Munchie Shrink)
      pType = 'gummies';
      rad = 16; rw = 30; rh = 24; glow = '#fb7185';
    }} else {{
      // 3%: Red Lighter (Spark Obstacle Clear)
      pType = 'lighter';
      rad = 15; rw = 22; rh = 32; glow = '#ef4444';
    }}

    collectibles.push({{
      x: WIDTH + 35,
      y: pickupY,
      type: pType,
      radius: rad,
      renderWidth: rw,
      renderHeight: rh,
      glowColor: glow,
      bobPhase: Math.random() * Math.PI * 2,
      collected: false
    }});
  }}
}}

function updateLevel() {{
  const newLevel = Math.min(5, Math.floor(score / 10) + 1);
  if (newLevel !== level) {{
    level = newLevel;
    playSound('levelup');
    triggerShake(12);
    spawnParticles(WIDTH / 2, HEIGHT / 2, 35, BIOMES[level - 1].accentColor, 6);

    const banner = document.getElementById('level-banner');
    document.getElementById('banner-level').textContent = `LEVEL ${{level}}`;
    document.getElementById('banner-name').textContent = BIOMES[level - 1].name.toUpperCase();
    banner.classList.add('show');
    setTimeout(() => banner.classList.remove('show'), 1800);

    pipeSpeed = 2.6 + (level - 1) * 0.35;
    pipeGap = Math.max(128, 155 - (level - 1) * 6);
  }}

  ACHIEVE_LIST.forEach(a => {{
    if (!achievements[a.id] && a.check()) {{
      achievements[a.id] = true;
      totalCoins += a.reward;
      saveStorage();
      addFloatingText(`🏆 BADGE: ${{a.title}}!`, WIDTH / 2 - 70, 180, '#fbbf24');
      playSound('powerup');
    }}
  }});
}}

function updateHUD() {{
  document.getElementById('score-num').textContent = score;
  const isNorm = gameMode === 'normal';

  const coinEl = document.getElementById('coin-count');
  const coinCard = coinEl ? coinEl.parentElement : null;
  if (coinCard) coinCard.style.display = 'flex';

  const barWrap = document.getElementById('level-progress-wrap');
  if (barWrap) barWrap.style.display = isNorm ? 'none' : 'block';

  if (isNorm) {{

    document.getElementById('combo-badge').style.display = 'none';
    document.getElementById('powerup-tray').innerHTML = '';
    return;
  }}

  document.getElementById('coin-count').textContent = totalCoins;


  const scoreInLevel = level >= 5 ? 10 : (score % 10);
  document.getElementById('level-bar').style.width = `${{(scoreInLevel / 10) * 100}}%`;

  const comboEl = document.getElementById('combo-badge');
  if (combo >= 2) {{
    comboEl.style.display = 'block';
    comboEl.textContent = `${{combo}}x COMBO! 🔥`;
  }} else {{
    comboEl.style.display = 'none';
  }}

  const tray = document.getElementById('powerup-tray');
  tray.innerHTML = '';
  if (bird.shield) tray.innerHTML += `<div class="powerup-badge">🫧 Bong Shield</div>`;
  if (bird.slowMoTimer > 0) tray.innerHTML += `<div class="powerup-badge">⏱️ Slow-Mo (${{Math.ceil(bird.slowMoTimer/60)}}s)</div>`;
  if (bird.shrinkTimer > 0) tray.innerHTML += `<div class="powerup-badge">🧪 Mini Nate (${{Math.ceil(bird.shrinkTimer/60)}}s)</div>`;
  if (bird.magnetTimer > 0) tray.innerHTML += `<div class="powerup-badge">🧲 Magnet (${{Math.ceil(bird.magnetTimer/60)}}s)</div>`;
}}

function gameOver(reason = 'Crashed into a pipe!') {{
  if (gameState === 'over') return;
  gameState = 'over';
    playSound('hit');
  triggerShake(15);
  triggerHaptic('heavy');
  spawnParticles(bird.x, bird.y, 45, '#ef4444', 7, 4);

  if (gameMode === 'normal') {{
    if (score > bestNormal) bestNormal = score;
    highScore = bestNormal;
  }} else {{
    if (score > bestTrippy) bestTrippy = score;
    highScore = bestTrippy;
  }}

  saveStorage();

  document.getElementById('over-reason').textContent = reason;
  document.getElementById('over-score').textContent = score;
  document.getElementById('over-best').textContent = highScore;
  document.getElementById('over-coins-earned').textContent = sessionCoins;

    // Flappy Lilly Flow: prompt for name if score qualifies, otherwise show over screen
  if (score > 0 && typeof Board !== 'undefined' && Board.qualifies(score)) {{
    setTimeout(() => {{
      screenShake = 0;
      updateStatsDisplays();
      updateModeUI();
      showEntry();
    }}, 600);
  }} else {{
    setTimeout(() => {{
      screenShake = 0;
      showModal('modal-over');
      updateStatsDisplays();
      updateModeUI();
    }}, 500);
  }}
}}

function update() {{
  updateShopPreview();

  // Always update background clouds, smoke & floating weed leaves
  smokeParticles.forEach(sp => {{
    sp.x += sp.vx;
    sp.y += sp.vy;
    if (sp.y < -50) {{ sp.y = HEIGHT + 50; sp.x = Math.random() * WIDTH; }}
    if (sp.x > WIDTH + 50) {{ sp.x = -50; }}
  }});

  floatingWeedLeaves.forEach(leaf => {{
    leaf.x += leaf.vx;
    leaf.phase = (leaf.phase || 0) + (leaf.swaySpeed || 0.02);
    leaf.y += leaf.vy + Math.sin(leaf.phase) * 0.45;
    leaf.rotation += leaf.vRot;
    if (leaf.x < -40) {{
      leaf.x = WIDTH + 40;
      leaf.y = Math.random() * (HEIGHT - 90);
    }}
    if (leaf.y < -40) leaf.y = HEIGHT - 90;
    if (leaf.y > HEIGHT - 70) leaf.y = -20;
  }});

  cartoonClouds.forEach(c => {{
    c.x -= c.speed;
    if (c.x < -c.width - 20) c.x = WIDTH + 20;
  }});

  if (gameState !== 'playing') {{
    screenShake = 0;
    return;
  }}

  frames++;
  bgOffset += 0.5;

  if (frames % 2 === 0) {{
    spawnTrailParticles(particles, bird.x - 12, bird.y, equippedTrail, false);
  }}

  if (bird.invincibleTimer > 0) bird.invincibleTimer--;
  if (bird.slowMoTimer > 0) bird.slowMoTimer--;
  if (bird.shrinkTimer > 0) bird.shrinkTimer--;
  if (bird.magnetTimer > 0) bird.magnetTimer--;

  const currentSpeed = bird.slowMoTimer > 0 ? pipeSpeed * 0.55 : pipeSpeed;
  const currentGravity = bird.slowMoTimer > 0 ? GRAVITY * 0.6 : GRAVITY;

  bird.vy += currentGravity;
  bird.y += bird.vy;
  bird.rotation = Math.min(Math.max(bird.vy * 4.2, -25), 85);

  bird.squashX += (1 - bird.squashX) * 0.12;
  bird.squashY += (1 - bird.squashY) * 0.12;

  if (screenShake > 0) screenShake *= 0.88;

  const spawnInterval = Math.max(65, Math.floor(100 - (level - 1) * 5));
  if (frames % spawnInterval === 0) {{
    spawnPipe();
  }}

  for (let i = pipes.length - 1; i >= 0; i--) {{
    const p = pipes[i];
    p.x -= currentSpeed;

    if (p.moving) {{
      p.top += p.moveDir * 1.2;
      if (p.top < 50) {{ p.top = 50; p.moveDir = 1; }}
      if (p.top > HEIGHT - pipeGap - 90) {{ p.top = HEIGHT - pipeGap - 90; p.moveDir = -1; }}
      if (Math.abs(p.top - p.originTop) > 35) p.moveDir *= -1;
      p.bottom = p.top + pipeGap;
    }}

    if (p.hasLaser) p.laserPhase += 0.08;

    if (!p.scored && p.x + p.width < bird.x) {{
      p.scored = true;
      const isNorm = gameMode === 'normal';

      if (isNorm) {{
        score += 1;
        playSound('coin');
        addFloatingText('+1', bird.x + 20, bird.y - 20, '#ffffff');
        spawnParticles(bird.x + 20, bird.y, 6, '#73bf2e', 2.5);
        updateHUD();
      }} else {{
        combo++;
        if (combo > maxCombo) maxCombo = combo;

        const points = 1 * (combo >= 3 ? 2 : 1);
        score += points;
        playSound('coin');
        addFloatingText(`+${{points}}`, bird.x + 20, bird.y - 20, '#4ade80');
        spawnParticles(bird.x + 20, bird.y, 8, '#4ade80', 3);

        updateLevel();
        updateHUD();
      }}
    }}

    if (p.x + p.width < -10) pipes.splice(i, 1);
  }}

  const currentRadius = bird.shrinkTimer > 0 ? BIRD_SIZE * 0.32 : BIRD_SIZE * 0.46;

  for (let i = collectibles.length - 1; i >= 0; i--) {{
    const c = collectibles[i];
    c.x -= currentSpeed;
    c.bobPhase = (c.bobPhase || 0) + 0.07;
    c.spinPhase = (c.spinPhase || 0) + 0.08;

    // Check classic coin collection in normal mode
    if (c.type === 'classic_coin') {{
      const bobY = c.y + Math.sin(c.bobPhase) * 4;
      const dist = Math.hypot(bird.x - c.x, bird.y - bobY);
      if (dist < currentRadius + c.radius) {{
        c.collected = true;
        sessionCoins += 1;
        totalCoins += 1;
        playSound('coin');
        addFloatingText('+1 COIN 🪙', c.x, c.y, '#facc15');
        spawnParticles(c.x, c.y, 14, '#facc15', 3.8);
        triggerHaptic('coin');
        saveStorage();
        updateHUD();
        collectibles.splice(i, 1);
        continue;
      }}
      if (c.x < -40) {{
        collectibles.splice(i, 1);
        continue;
      }}
      continue;
    }}

    // Magnet attracts all weed items towards Nate
    if (bird.magnetTimer > 0) {{
      const dx = bird.x - c.x;
      const dy = bird.y - c.y;
      const dist = Math.hypot(dx, dy);
      if (dist < 210) {{
        c.x += (dx / dist) * 8.2;
        c.y += (dy / dist) * 8.2;
      }}
    }}

    const bobY = c.y + Math.sin(c.bobPhase) * 4;
    const dist = Math.hypot(bird.x - c.x, bird.y - bobY);
    if (dist < currentRadius + c.radius) {{
      c.collected = true;

      if (c.type === 'weed_leaf') {{
        sessionCoins += 3;
        totalCoins += 3;
        playSound('coin');
        addFloatingText('+3 LEAF! 🍃', c.x, c.y, '#22c55e');
        spawnParticles(c.x, c.y, 14, '#22c55e', 4);
      }} else if (c.type === 'joint') {{
        sessionCoins += 5;
        totalCoins += 5;
        playSound('coin');
        addFloatingText('+5 FAT JOINT! 🚬', c.x, c.y, '#ffffff');
        spawnParticles(c.x, c.y, 16, '#f8fafc', 4);
      }} else if (c.type === 'blunt') {{
        sessionCoins += 8;
        totalCoins += 8;
        playSound('coin');
        addFloatingText('+8 FRESH BLUNT! 💨', c.x, c.y, '#f59e0b');
        spawnParticles(c.x, c.y, 18, '#d97706', 4.5);
      }} else if (c.type === 'og_kush') {{
        sessionCoins += 15;
        totalCoins += 15;
        bird.magnetTimer = 500;
        playSound('powerup');
        addFloatingText('OG KUSH MAGNET! 🏺✨', c.x, c.y, '#facc15');
        spawnParticles(c.x, c.y, 25, '#facc15', 5.5);
      }} else if (c.type === 'purple_haze') {{
        sessionCoins += 20;
        totalCoins += 20;
        bird.slowMoTimer = 420;
        playSound('powerup');
        addFloatingText('PURPLE HAZE CHILL! 💜⏱️', c.x, c.y, '#c084fc');
        spawnParticles(c.x, c.y, 25, '#c084fc', 5.5);
      }} else if (c.type === 'bong') {{
        bird.shield = true;
        sessionCoins += 5;
        totalCoins += 5;
        playSound('powerup');
        addFloatingText('BONG SHIELD! 🫧🛡️', c.x, c.y, '#38bdf8');
        spawnParticles(c.x, c.y, 25, '#38bdf8', 5.5);
      }} else if (c.type === 'gummies') {{
        bird.shrinkTimer = 450;
        sessionCoins += 10;
        totalCoins += 10;
        playSound('powerup');
        addFloatingText('MUNCHIES MINI! 🍬🧪', c.x, c.y, '#fb7185');
        spawnParticles(c.x, c.y, 25, '#fb7185', 5.5);
      }} else if (c.type === 'lighter') {{
        sessionCoins += 10;
        totalCoins += 10;
        playSound('levelup');
        triggerShake(10);
        addFloatingText('SPARK IT UP! 🔥💥', c.x, c.y, '#ef4444');
        spawnParticles(c.x, c.y, 35, '#ef4444', 6);
        pipes.forEach(p => {{
          if (p.x > bird.x && p.x < bird.x + 220) {{
            p.passed = true;
            score += 1;
          }}
        }});
      }}

      saveStorage();
      updateHUD();
      collectibles.splice(i, 1);
      continue;
    }}

    if (c.x < -50) collectibles.splice(i, 1);
  }}

  if (bird.y + currentRadius > HEIGHT - 70) {{
    gameOver('Hit the ground!');
  }}
  if (bird.y - currentRadius < 0) {{
    gameOver('Flew too high!');
  }}

  if (bird.invincibleTimer <= 0) {{
    for (const p of pipes) {{
      const inX = bird.x + currentRadius > p.x && bird.x - currentRadius < p.x + p.width;
      const hitPipes = bird.y - currentRadius < p.top || bird.y + currentRadius > p.bottom;
      const hitLaser = p.hasLaser && inX && Math.sin(p.laserPhase) > 0.2;

      if (inX && (hitPipes || hitLaser)) {{
        if (bird.shield) {{
          bird.shield = false;
          bird.invincibleTimer = 40;
          playSound('shieldHit');
          triggerShake(10);
          addFloatingText('SHIELD SHATTERED!', bird.x, bird.y - 30, '#ef4444');
          spawnParticles(bird.x, bird.y, 30, '#38bdf8', 6);
          updateHUD();
        }} else {{
          combo = 0;
          updateHUD();
          gameOver(hitLaser ? 'Zapped by Cyber Laser!' : 'Crashed into a pipe!');
        }}
      }}
    }}
  }}

  for (let i = particles.length - 1; i >= 0; i--) {{
    const pt = particles[i];
    pt.x += pt.vx;
    pt.y += pt.vy;
    if (pt.phase !== undefined) {{
      pt.y += Math.sin(pt.phase) * pt.amp;
      pt.phase += pt.freq;
    }}
    if (pt.vRot) {{
      pt.rotation = (pt.rotation || 0) + pt.vRot;
      if (pt.rot !== undefined) pt.rot += pt.vRot;
    }}
    pt.life--;
    if (pt.life <= 0) particles.splice(i, 1);
  }}

  for (let i = floatingTexts.length - 1; i >= 0; i--) {{
    const ft = floatingTexts[i];
    ft.y += ft.vy;
    ft.opacity = ft.life / 40;
    ft.life--;
    if (ft.life <= 0) floatingTexts.splice(i, 1);
  }}
}}

// PURE CARTOON PARALLAX BACKGROUND RENDERER
function drawCustomParallaxCartoon() {{
  const bm = BIOMES[level - 1];

  // 1. CARTOON SKY GRADIENT
  const skyGrad = ctx.createLinearGradient(0, 0, 0, HEIGHT * 0.75);
  skyGrad.addColorStop(0, bm.skyTop);
  skyGrad.addColorStop(0.5, bm.skyMid);
  skyGrad.addColorStop(1, bm.skyBot);
  ctx.fillStyle = skyGrad;
  ctx.fillRect(0, 0, WIDTH, HEIGHT);

  // 2. CARTOON SUN / MOON WITH RAYS
  ctx.save();
  ctx.translate(320, 80);
  ctx.fillStyle = '#fef08a';
  ctx.shadowColor = '#facc15';
  ctx.shadowBlur = 20;
  ctx.beginPath();
  ctx.arc(0, 0, 32, 0, Math.PI * 2);
  ctx.fill();

  // Sunbeams / Rays
  ctx.strokeStyle = 'rgba(254, 240, 138, 0.25)';
  ctx.lineWidth = 3;
  for (let i = 0; i < 8; i++) {{
    ctx.beginPath();
    ctx.moveTo(0, 0);
    ctx.lineTo(Math.cos(i * Math.PI / 4) * 70, Math.sin(i * Math.PI / 4) * 70);
    ctx.stroke();
  }}
  ctx.restore();

  // 3. CARTOON PUFFY CLOUDS (PARALLAX LAYER 1 - Speed 0.15x)
  ctx.fillStyle = 'rgba(255, 255, 255, 0.85)';
  cartoonClouds.forEach(c => {{
    ctx.beginPath();
    ctx.arc(c.x, c.y, c.width * 0.25, 0, Math.PI * 2);
    ctx.arc(c.x + c.width * 0.2, c.y - c.width * 0.12, c.width * 0.3, 0, Math.PI * 2);
    ctx.arc(c.x + c.width * 0.45, c.y, c.width * 0.25, 0, Math.PI * 2);
    ctx.fill();
  }});

  // 4. CARTOON SKYLINE & CN TOWER (PARALLAX LAYER 2 - Speed 0.4x)
  ctx.save();
  const skyScroll = (bgOffset * 0.4) % 360;
  ctx.translate(-skyScroll, 0);

  for (let repeat = 0; repeat < 3; repeat++) {{
    const offsetX = repeat * 360;

    // Cartoon CN Tower Silhouette
    ctx.fillStyle = '#1e293b';
    ctx.strokeStyle = '#0f172a';
    ctx.lineWidth = 2.5;

    // Tower Base & Shaft
    ctx.beginPath();
    ctx.moveTo(offsetX + 160, 480);
    ctx.lineTo(offsetX + 172, 210);
    ctx.lineTo(offsetX + 188, 210);
    ctx.lineTo(offsetX + 200, 480);
    ctx.fill(); ctx.stroke();

    // Observation Pod
    ctx.fillStyle = '#334155';
    ctx.beginPath();
    ctx.roundRect(offsetX + 152, 220, 56, 28, 10);
    ctx.fill(); ctx.stroke();

    // Antenna & Glowing Tip
    ctx.strokeStyle = '#94a3b8';
    ctx.lineWidth = 3;
    ctx.beginPath();
    ctx.moveTo(offsetX + 180, 210);
    ctx.lineTo(offsetX + 180, 140);
    ctx.stroke();

    ctx.fillStyle = '#ef4444';
    ctx.beginPath();
    ctx.arc(offsetX + 180, 140, 4, 0, Math.PI * 2);
    ctx.fill();

    // Cartoon Buildings Grid
    const bldgs = [
      {{ x: 20, w: 45, h: 180, c: '#0f172a' }},
      {{ x: 70, w: 35, h: 220, c: '#1e293b' }},
      {{ x: 110, w: 42, h: 160, c: '#334155' }},
      {{ x: 215, w: 50, h: 240, c: '#1e293b' }},
      {{ x: 270, w: 38, h: 190, c: '#0f172a' }},
      {{ x: 312, w: 40, h: 150, c: '#334155' }}
    ];

    bldgs.forEach(b => {{
      ctx.fillStyle = b.c;
      ctx.strokeStyle = '#020617';
      ctx.lineWidth = 2;
      ctx.beginPath();
      ctx.rect(offsetX + b.x, 480 - b.h, b.w, b.h);
      ctx.fill(); ctx.stroke();

      // Lit Windows
      ctx.fillStyle = '#facc15';
      for (let wy = 480 - b.h + 15; wy < 460; wy += 22) {{
        for (let wx = offsetX + b.x + 8; wx < offsetX + b.x + b.w - 8; wx += 12) {{
          if (Math.sin(wx + wy) > -0.2) {{
            ctx.fillRect(wx, wy, 6, 8);
          }}
        }}
      }}
    }});
  }}
  ctx.restore();

  // 5. CARTOON GO TRAIN & HIGHWAY (PARALLAX LAYER 3 - Speed 0.8x)
  ctx.save();
  const hwScroll = (bgOffset * 0.8) % 400;
  ctx.translate(-hwScroll, 0);

  for (let repeat = 0; repeat < 3; repeat++) {{
    const offsetX = repeat * 400;

    // Concrete Highway Deck
    ctx.fillStyle = '#475569';
    ctx.strokeStyle = '#0f172a';
    ctx.lineWidth = 3;
    ctx.beginPath();
    ctx.rect(offsetX, 420, 400, 22);
    ctx.fill(); ctx.stroke();

    // Yellow Highway Lines
    ctx.fillStyle = '#facc15';
    for (let lx = offsetX + 10; lx < offsetX + 400; lx += 30) {{
      ctx.fillRect(lx, 430, 15, 3);
    }}

    // Cute Cartoon Green GO Train
    const trainX = offsetX + 60;
    ctx.fillStyle = '#15803d';
    ctx.strokeStyle = '#052e16';
    ctx.lineWidth = 3;
    ctx.beginPath();
    ctx.roundRect(trainX, 392, 110, 28, 8);
    ctx.fill(); ctx.stroke();

    // GO Train Windows
    ctx.fillStyle = '#38bdf8';
    for (let wx = trainX + 12; wx < trainX + 90; wx += 20) {{
      ctx.beginPath();
      ctx.roundRect(wx, 398, 14, 12, 3);
      ctx.fill();
    }}
    // Yellow Stripe
    ctx.fillStyle = '#facc15';
    ctx.fillRect(trainX, 412, 110, 4);
  }}
  ctx.restore();

  // 6. CARTOON TTC STREETCAR & TOWN (PARALLAX LAYER 4 - Speed 1.4x)
  ctx.save();
  const ttcScroll = (bgOffset * 1.4) % 420;
  ctx.translate(-ttcScroll, 0);

  for (let repeat = 0; repeat < 3; repeat++) {{
    const offsetX = repeat * 420;

    // Cartoon Red TTC Streetcar
    const scX = offsetX + 180;
    ctx.fillStyle = '#dc2626';
    ctx.strokeStyle = '#450a0a';
    ctx.lineWidth = 3;
    ctx.beginPath();
    ctx.roundRect(scX, 442, 95, 32, 10);
    ctx.fill(); ctx.stroke();

    // Streetcar White Roof & Windows
    ctx.fillStyle = '#f8fafc';
    ctx.fillRect(scX + 5, 442, 85, 6);
    ctx.fillStyle = '#bae6fd';
    for (let wx = scX + 10; wx < scX + 80; wx += 16) {{
      ctx.fillRect(wx, 452, 11, 12);
    }}

    // Fluffy Cartoon Trees
    const treePositions = [OFFSETX => OFFSETX + 30, OFFSETX => OFFSETX + 140, OFFSETX => OFFSETX + 320];
    treePositions.forEach(getPos => {{
      const tx = getPos(offsetX);
      ctx.fillStyle = '#b45309';
      ctx.fillRect(tx + 12, 450, 8, 30);

      ctx.fillStyle = '#22c55e';
      ctx.beginPath();
      ctx.arc(tx + 16, 445, 20, 0, Math.PI * 2);
      ctx.fill();
    }});
  }}
  ctx.restore();

  // 7. CARTOON LAKE ONTARIO WATER & PIER (PARALLAX LAYER 5 - Ground Speed 2.2x)
  ctx.fillStyle = '#0284c7';
  ctx.fillRect(0, 490, WIDTH, HEIGHT - 490);

  // Wavy Water Top
  ctx.fillStyle = '#38bdf8';
  ctx.beginPath();
  ctx.moveTo(0, 490);
  for (let x = 0; x <= WIDTH; x += 20) {{
    ctx.lineTo(x, 488 + Math.sin((bgOffset + x) * 0.08) * 4);
  }}
  ctx.lineTo(WIDTH, 530);
  ctx.lineTo(0, 530);
  ctx.fill();

  // Cartoon Wooden Pier Boardwalk
  ctx.fillStyle = '#78350f';
  ctx.strokeStyle = '#451a03';
  ctx.lineWidth = 3;
  ctx.fillRect(0, 530, WIDTH, 70);

  // Wooden Planks Grid
  ctx.strokeStyle = '#a16207';
  ctx.lineWidth = 2;
  const plankScroll = (bgOffset * 2.2) % 25;
  for (let px = -plankScroll; px < WIDTH; px += 25) {{
    ctx.beginPath();
    ctx.moveTo(px, 530);
    ctx.lineTo(px, 600);
    ctx.stroke();
  }}

  // Pier Posts
  ctx.fillStyle = '#451a03';
  for (let px = -plankScroll; px < WIDTH; px += 50) {{
    ctx.fillRect(px + 4, 520, 8, 12);
  }}
}}

// DRAW DYNAMIC WEED-THEMED HEADWEAR & ACCESSORIES
const HAT_OFFSETS = {{
  marijuana_sombrero: {{ dy: 2, scale: 1.0 }},
  weed_bandana: {{ dy: 3, scale: 1.0 }},
  leaf_visor: {{ dy: 2, scale: 1.0 }},
  neon_leaf: {{ dy: 2, scale: 1.0 }},
  kush_crown: {{ dy: 1, scale: 1.0 }},
  pot_leaf_hat: {{ dy: 2, scale: 1.0 }},
  kush_beanie: {{ dy: 2, scale: 1.0 }},
  sticker_hat: {{ dy: 2, scale: 1.0 }},
  leaf_beanie: {{ dy: 2, scale: 1.0 }},
  straw_hat_leaf: {{ dy: 2, scale: 1.0 }},
  weed_cowboy: {{ dy: 1, scale: 1.0 }},
  top_hat_weed: {{ dy: 1, scale: 1.0 }},
  chef_hat: {{ dy: 1, scale: 1.0 }},
  hat_420: {{ dy: 1, scale: 1.0 }}
}};

function drawHat(hatId, drawSize, targetCtx) {{
  if (!hatId || hatId === 'none') return;
  targetCtx.save();

  if (hatSprites[hatId] && hatSprites[hatId].complete) {{
    const hatImg = hatSprites[hatId];
    const cfg = HAT_OFFSETS[hatId] || {{ dy: 0, scale: 1.0 }};
    const scale = (drawSize / 152.0) * (cfg.scale || 1.0);
    const hw = hatImg.naturalWidth * scale;
    const hh = hatImg.naturalHeight * scale;
    const hx = -hw / 2;
    const hy = -drawSize * 0.203 - hh + (cfg.dy ? cfg.dy * (drawSize / 128.0) : 0);

    if (hatId === 'neon_leaf') {{
      targetCtx.shadowColor = '#22d3ee';
      targetCtx.shadowBlur = 8;
      targetCtx.drawImage(hatImg, hx, hy, hw, hh);
      targetCtx.shadowBlur = 0;
    }} else if (hatId === 'gold_leaf') {{
      targetCtx.shadowColor = '#facc15';
      targetCtx.shadowBlur = 6;
      targetCtx.drawImage(hatImg, hx, hy, hw, hh);
      targetCtx.shadowBlur = 0;
    }} else if (hatId === 'kush_crown') {{
      targetCtx.shadowColor = '#4ade80';
      targetCtx.shadowBlur = 6;
      targetCtx.drawImage(hatImg, hx, hy, hw, hh);
      targetCtx.shadowBlur = 0;
    }} else {{
      targetCtx.drawImage(hatImg, hx, hy, hw, hh);
    }}
  }} else if (hatId === 'weed_sprout') {{
    // Fresh green cannabis leaf sprouting from top of beanie
    if (weedSprites.weed_leaf && weedSprites.weed_leaf.complete) {{
      const lw = drawSize * 0.44;
      const lh = lw * 1.33;
      targetCtx.drawImage(weedSprites.weed_leaf, -lw / 2, -drawSize * 0.42 - lh + 4, lw, lh);
    }} else {{
      targetCtx.font = `${{drawSize * 0.48}}px Segoe UI`;
      targetCtx.textAlign = 'center';
      targetCtx.fillText('🌱', 0, -drawSize * 0.42);
    }}
  }} else if (hatId === 'joint_ear') {{
    // Fresh pre-roll joint tucked behind ear
    if (weedSprites.joint && weedSprites.joint.complete) {{
      targetCtx.save();
      targetCtx.translate(drawSize * 0.18, -drawSize * 0.16);
      targetCtx.rotate(-0.35);
      const jw = drawSize * 0.48;
      const jh = jw * 0.78;
      targetCtx.drawImage(weedSprites.joint, -jw / 2, -jh / 2, jw, jh);
      targetCtx.restore();
    }} else {{
      targetCtx.font = `${{drawSize * 0.44}}px Segoe UI`;
      targetCtx.textAlign = 'center';
      targetCtx.fillText('🚬', drawSize * 0.22, -drawSize * 0.16);
    }}
  }} else if (hatId === 'blunt_mouth') {{
    // Lit blunt hanging from mouth with smoke
    if (weedSprites.blunt && weedSprites.blunt.complete) {{
      targetCtx.save();
      targetCtx.translate(drawSize * 0.14, drawSize * 0.08);
      targetCtx.rotate(0.24);
      const bw = drawSize * 0.46;
      const bh = bw * 0.78;
      targetCtx.drawImage(weedSprites.blunt, -bw / 2, -bh / 2, bw, bh);
      // Glowing orange cherry ember
      targetCtx.fillStyle = '#ff5722';
      targetCtx.beginPath();
      targetCtx.arc(bw / 2 - 2, 0, 3, 0, Math.PI * 2);
      targetCtx.fill();
      targetCtx.restore();
    }} else {{
      targetCtx.font = `${{drawSize * 0.44}}px Segoe UI`;
      targetCtx.textAlign = 'center';
      targetCtx.fillText('💨', drawSize * 0.18, drawSize * 0.12);
    }}
  }} else if (hatId === 'baked_shades') {{
    // Dark sunglasses hiding red baked eyes
    targetCtx.fillStyle = 'rgba(15, 23, 42, 0.95)';
    targetCtx.strokeStyle = '#22c55e';
    targetCtx.lineWidth = 1.6;
    // Left lens
    targetCtx.beginPath();
    targetCtx.roundRect(-drawSize * 0.24, -drawSize * 0.13, drawSize * 0.20, drawSize * 0.13, 3);
    targetCtx.fill();
    targetCtx.stroke();
    // Right lens
    targetCtx.beginPath();
    targetCtx.roundRect(drawSize * 0.04, -drawSize * 0.13, drawSize * 0.20, drawSize * 0.13, 3);
    targetCtx.fill();
    targetCtx.stroke();
    // Bridge
    targetCtx.beginPath();
    targetCtx.moveTo(-drawSize * 0.04, -drawSize * 0.08);
    targetCtx.lineTo(drawSize * 0.04, -drawSize * 0.08);
    targetCtx.stroke();
    // Cute weed leaf sticker on side
    targetCtx.fillStyle = '#4ade80';
    targetCtx.font = `${{drawSize * 0.13}}px Segoe UI`;
    targetCtx.fillText('🍃', drawSize * 0.18, -drawSize * 0.13);
  }} else if (hatId === 'bong_helmet') {{
    // Gas Mask Bong Visor
    targetCtx.font = `${{drawSize * 0.54}}px Segoe UI`;
    targetCtx.textAlign = 'center';
    targetCtx.fillText('🥽', 0, -drawSize * 0.14);
    // Green smoke filter chambers
    targetCtx.fillStyle = 'rgba(34, 197, 94, 0.45)';
    targetCtx.beginPath();
    targetCtx.arc(-drawSize * 0.22, 0, drawSize * 0.12, 0, Math.PI * 2);
    targetCtx.arc(drawSize * 0.22, 0, drawSize * 0.12, 0, Math.PI * 2);
    targetCtx.fill();
  }}

  targetCtx.restore();
}}

// ==========================================
// CLASSIC RETRO FLAPPY BIRD RENDERERS
// ==========================================
function drawClassicFlappyBackground() {{
  // 1. Classic Sky Blue Gradient
  const sky = ctx.createLinearGradient(0, 0, 0, HEIGHT - 70);
  sky.addColorStop(0, '#4ec0ca');
  sky.addColorStop(0.75, '#8de5f0');
  sky.addColorStop(1, '#c8f5fb');
  ctx.fillStyle = sky;
  ctx.fillRect(0, 0, WIDTH, HEIGHT);

  // 2. Retro Fluffy Clouds
  ctx.fillStyle = 'rgba(255, 255, 255, 0.95)';
  const cloudScroll = (bgOffset * 0.3) % 240;
  for (let i = -1; i < 3; i++) {{
    const cx = i * 220 - cloudScroll;
    ctx.beginPath();
    ctx.arc(cx + 40, 160, 26, 0, Math.PI * 2);
    ctx.arc(cx + 68, 148, 36, 0, Math.PI * 2);
    ctx.arc(cx + 98, 156, 28, 0, Math.PI * 2);
    ctx.arc(cx + 124, 164, 20, 0, Math.PI * 2);
    ctx.fill();
  }}

  // 3. Retro Distant City Skyline Silhouette
  ctx.fillStyle = '#83d5a3';
  const bldScroll = (bgOffset * 0.5) % 260;
  for (let i = -1; i < 3; i++) {{
    const bx = i * 260 - bldScroll;
    ctx.fillRect(bx, HEIGHT - 180, 30, 110);
    ctx.fillRect(bx + 34, HEIGHT - 215, 38, 145);
    ctx.fillRect(bx + 76, HEIGHT - 170, 26, 100);
    ctx.fillRect(bx + 106, HEIGHT - 195, 36, 125);
    ctx.fillRect(bx + 146, HEIGHT - 165, 30, 95);
    ctx.fillRect(bx + 180, HEIGHT - 205, 42, 135);
    ctx.fillRect(bx + 226, HEIGHT - 175, 28, 105);
  }}

  // 4. Retro Green Bush Ridge
  ctx.fillStyle = '#5ee270';
  const bushScroll = (bgOffset * 0.9) % 180;
  for (let i = -1; i < 4; i++) {{
    const bx = i * 160 - bushScroll;
    ctx.beginPath();
    ctx.arc(bx + 30, HEIGHT - 85, 28, 0, Math.PI * 2);
    ctx.arc(bx + 75, HEIGHT - 92, 34, 0, Math.PI * 2);
    ctx.arc(bx + 120, HEIGHT - 84, 26, 0, Math.PI * 2);
    ctx.fill();
  }}
}}

function drawClassicPipes() {{
  for (const p of pipes) {{
    const pw = p.width;
    const px = p.x;
    drawRetroPipe(px, 0, pw, p.top, true);
    drawRetroPipe(px, p.bottom, pw, HEIGHT - 70 - p.bottom, false);
  }}
}}

function drawRetroPipe(x, y, w, h, isTop) {{
  ctx.save();
  ctx.fillStyle = '#73bf2e';
  ctx.strokeStyle = '#558022';
  ctx.lineWidth = 3;
  ctx.fillRect(x, y, w, h);
  ctx.strokeRect(x, y, w, h);

  // Highlight stripe
  ctx.fillStyle = '#9ce659';
  ctx.fillRect(x + 4, y, 7, h);

  // Dark shadow stripe
  ctx.fillStyle = '#558022';
  ctx.fillRect(x + w - 9, y, 6, h);

  // Pipe Lip Cap
  const capH = 26;
  const capW = w + 8;
  const capX = x - 4;
  const capY = isTop ? y + h - capH : y;

  ctx.fillStyle = '#73bf2e';
  ctx.fillRect(capX, capY, capW, capH);
  ctx.strokeRect(capX, capY, capW, capH);

  ctx.fillStyle = '#9ce659';
  ctx.fillRect(capX + 4, capY, 7, capH);
  ctx.fillStyle = '#558022';
  ctx.fillRect(capX + capW - 9, capY, 6, capH);

  ctx.restore();
}}

function drawClassicCoins() {{
  for (const c of collectibles) {{
    if (c.type !== 'classic_coin') continue;
    ctx.save();
    const bobY = c.y + Math.sin(c.bobPhase || 0) * 4;
    ctx.translate(c.x, bobY);

    // 3D spinning horizontal compression: Math.abs(Math.cos(c.spinPhase))
    const spinScale = Math.max(0.18, Math.abs(Math.cos(c.spinPhase || 0)));
    const r = c.radius;

    // Glowing aura
    ctx.shadowColor = '#facc15';
    ctx.shadowBlur = 10;

    // Outer gold border
    ctx.fillStyle = '#b45309';
    ctx.beginPath();
    ctx.ellipse(0, 0, r * spinScale, r, 0, 0, Math.PI * 2);
    ctx.fill();

    // Inner bright gold
    ctx.fillStyle = '#facc15';
    ctx.beginPath();
    ctx.ellipse(0, 0, (r - 2) * spinScale, r - 2, 0, 0, Math.PI * 2);
    ctx.fill();

    // Gleaming specular crescent reflection
    ctx.fillStyle = '#fef08a';
    ctx.beginPath();
    ctx.ellipse(-2 * spinScale, -2, (r * 0.45) * spinScale, r * 0.55, 0, 0, Math.PI * 2);
    ctx.fill();

    // Classic $ symbol if visible
    if (spinScale > 0.5) {{
      ctx.fillStyle = '#92400e';
      ctx.font = 'bold 12px sans-serif';
      ctx.textAlign = 'center';
      ctx.textBaseline = 'middle';
      ctx.fillText('$', 0, 0.5);
    }}

    ctx.restore();
  }}
}}

function drawClassicGround() {{
  const gy = HEIGHT - 70;
  const gh = 70;

  // Top bright green grass line
  ctx.fillStyle = '#73bf2e';
  ctx.fillRect(0, gy, WIDTH, 12);
  ctx.fillStyle = '#558022';
  ctx.fillRect(0, gy + 12, WIDTH, 3);

  // Tan dirt ground
  ctx.fillStyle = '#ded895';
  ctx.fillRect(0, gy + 15, WIDTH, gh - 15);

  // Diagonal hash lines on grass
  const scroll = (bgOffset * 2.2) % 18;
  ctx.fillStyle = '#9ce659';
  for (let x = -20; x < WIDTH + 20; x += 18) {{
    ctx.beginPath();
    ctx.moveTo(x - scroll, gy);
    ctx.lineTo(x - scroll + 8, gy + 12);
    ctx.lineTo(x - scroll + 4, gy + 12);
    ctx.lineTo(x - scroll - 4, gy);
    ctx.fill();
  }}
}}

// DRAW AUTHENTIC PIXEL ART CANNABIS LEAF (Supports Target Context & Tints)
function drawCannabisLeaf(x, y, size, angle, opacity = 1, targetCtx = ctx, tint = null) {{
  targetCtx.save();
  targetCtx.translate(x, y);
  targetCtx.rotate(angle);
  targetCtx.globalAlpha = opacity;
  if (weedSprites.weed_leaf && weedSprites.weed_leaf.complete) {{
    const w = size;
    const h = size * 1.33; // 75x100 aspect ratio
    if (tint === 'purple') {{
      targetCtx.filter = 'hue-rotate(240deg) saturate(1.8)';
    }} else if (tint === 'golden') {{
      targetCtx.filter = 'hue-rotate(45deg) saturate(2.5) brightness(1.2)';
    }}
    targetCtx.drawImage(weedSprites.weed_leaf, -w / 2, -h / 2, w, h);
  }} else {{
    targetCtx.fillStyle = tint === 'purple' ? '#c084fc' : (tint === 'golden' ? '#fbbf24' : '#22c55e');
    targetCtx.beginPath();
    targetCtx.arc(0, 0, size * 0.4, 0, Math.PI * 2);
    targetCtx.fill();
  }}
  targetCtx.restore();
}}

// MAIN RENDERER
function draw() {{
  ctx.save();

  if (gameState === 'playing' && screenShake > 0.5) {{
    const rx = (Math.random() - 0.5) * screenShake;
    const ry = (Math.random() - 0.5) * screenShake;
    ctx.translate(rx, ry);
  }}

  if (gameMode === 'normal') {{
    // 1. CLASSIC RETRO FLAPPY BIRD BACKGROUND
    drawClassicFlappyBackground();

    // 2. CLASSIC RETRO GREEN PIPES
    drawClassicPipes();

    // 3. CLASSIC RETRO GOLD COINS (ONLY IN NORMAL MODE)
    drawClassicCoins();

    // 4. CLASSIC RETRO DIRT & GRASS GROUND
    drawClassicGround();
  }} else {{
    // SUPER TRIP MODE:
    const currentBiome = BIOMES[level - 1];

    // 1. CARTOON MULTI-LAYER PARALLAX BACKGROUND
    drawCustomParallaxCartoon();

    // 2. ANIMATED CARTOON SWIRLING SMOKE CLOUDS OVERLAY
    smokeParticles.forEach(sp => {{
      ctx.save();
      ctx.fillStyle = `${{sp.color}}${{sp.opacity}})`;
      ctx.beginPath();
      ctx.arc(sp.x, sp.y, sp.radius, 0, Math.PI * 2);
      ctx.fill();
      ctx.restore();
    }});

    // 3. FLOATING CARTOON CANNABIS / WEED LEAVES OVERLAY
    floatingWeedLeaves.forEach(leaf => {{
      drawCannabisLeaf(leaf.x, leaf.y, leaf.size, leaf.rotation, leaf.opacity);
    }});

    // 4. WEED LOUNGE PIPES & HAZARDS
    for (const p of pipes) {{
    const pipeGrad = ctx.createLinearGradient(p.x, 0, p.x + p.width, 0);
    pipeGrad.addColorStop(0, currentBiome.pipeCap);
    pipeGrad.addColorStop(0.3, currentBiome.pipeColor);
    pipeGrad.addColorStop(1, currentBiome.pipeCap);

    ctx.fillStyle = pipeGrad;
    ctx.strokeStyle = '#062016';
    ctx.lineWidth = 3.5;
    ctx.lineJoin = 'round';

    // Top Pipe Body
    ctx.beginPath();
    ctx.rect(p.x, 0, p.width, p.top);
    ctx.fill();
    ctx.stroke();

    // Bottom Pipe Body
    ctx.beginPath();
    ctx.rect(p.x, p.bottom, p.width, HEIGHT - 70 - p.bottom);
    ctx.fill();
    ctx.stroke();

    // Pipe Caps
    ctx.fillStyle = currentBiome.pipeColor;

    ctx.beginPath();
    ctx.roundRect(p.x - 5, p.top - 24, p.width + 10, 24, 6);
    ctx.fill();
    ctx.stroke();

    ctx.beginPath();
    ctx.roundRect(p.x - 5, p.bottom, p.width + 10, 24, 6);
    ctx.fill();
    ctx.stroke();

    // Glossy White Highlight
    ctx.fillStyle = 'rgba(255, 255, 255, 0.45)';
    ctx.fillRect(p.x + 6, 0, 7, p.top - 24);
    ctx.fillRect(p.x + 6, p.bottom + 24, 7, HEIGHT - 70 - p.bottom - 24);

    // Laser Barrier
    if (p.hasLaser) {{
      const laserSin = Math.sin(p.laserPhase);
      const isFiring = laserSin > 0.2;
      ctx.save();
      if (isFiring) {{
        ctx.fillStyle = 'rgba(34, 197, 94, 0.85)';
        ctx.shadowColor = '#22c55e';
        ctx.shadowBlur = 16;
        ctx.fillRect(p.x + 10, p.top, p.width - 20, pipeGap);
      }} else {{
        ctx.fillStyle = 'rgba(34, 197, 94, 0.2)';
        ctx.fillRect(p.x + 28, p.top, 12, pipeGap);
      }}
      ctx.restore();
    }}
  }}

  // 5. AUTHENTIC PIXEL ART WEED PICKUPS
  for (const c of collectibles) {{
    ctx.save();
    const bobY = c.y + Math.sin(c.bobPhase || 0) * 4;
    ctx.translate(c.x, bobY);

    // Glowing aura ring
    ctx.save();
    ctx.shadowColor = c.glowColor || '#22c55e';
    ctx.shadowBlur = 14;
    ctx.fillStyle = c.glowColor || '#22c55e';
    ctx.globalAlpha = 0.22;
    ctx.beginPath();
    ctx.arc(0, 0, c.radius + 6, 0, Math.PI * 2);
    ctx.fill();
    ctx.restore();

    // Draw authentic pixel-art weed sprite
    const spr = weedSprites[c.type];
    if (spr && spr.complete) {{
      ctx.drawImage(spr, -c.renderWidth / 2, -c.renderHeight / 2, c.renderWidth, c.renderHeight);
    }} else {{
      ctx.fillStyle = c.glowColor || '#22c55e';
      ctx.beginPath();
      ctx.arc(0, 0, c.radius, 0, Math.PI * 2);
      ctx.fill();
    }}
    ctx.restore();
  }}

  }} // End Super Trip Mode block

  // TOUCH RIPPLES (Visual feedback for mobile taps)
  for (let i = touchRipples.length - 1; i >= 0; i--) {{
    const r = touchRipples[i];
    ctx.save();
    ctx.strokeStyle = r.color;
    ctx.lineWidth = 2.5;
    ctx.globalAlpha = r.opacity;
    ctx.beginPath();
    ctx.arc(r.x, r.y, r.radius, 0, Math.PI * 2);
    ctx.stroke();
    ctx.restore();

    r.radius += 2.4;
    r.opacity -= 0.05;
    if (r.opacity <= 0 || r.radius >= r.maxRadius) {{
      touchRipples.splice(i, 1);
    }}
  }}

  // 6. PARTICLES
  for (const pt of particles) {{
    renderParticleItem(pt, ctx);
  }}
  ctx.globalAlpha = 1;

  // 7. BIRD (NATE)
  ctx.save();
  ctx.translate(bird.x, bird.y);
  ctx.rotate((bird.rotation * Math.PI) / 180);

  const drawSize = bird.shrinkTimer > 0 ? BIRD_SIZE * 0.65 : BIRD_SIZE;
  ctx.scale(bird.squashX, bird.squashY);

  if (bird.invincibleTimer > 0 && Math.floor(bird.invincibleTimer / 4) % 2 === 0) {{
    ctx.globalAlpha = 0.4;
  }}

  if (birdImg.complete) {{
    ctx.drawImage(birdImg, -drawSize / 2, -drawSize / 2, drawSize, drawSize);
  }} else {{
    ctx.fillStyle = '#facc15';
    ctx.beginPath();
    ctx.arc(0, 0, drawSize / 2, 0, Math.PI * 2);
    ctx.fill();
  }}

  drawHat(equippedHat, drawSize, ctx);

  if (bird.shield) {{
    ctx.strokeStyle = '#4ade80';
    ctx.lineWidth = 3.5;
    ctx.shadowColor = '#4ade80';
    ctx.shadowBlur = 14;
    ctx.beginPath();
    ctx.arc(0, 0, drawSize * 0.72, 0, Math.PI * 2);
    ctx.stroke();
  }}

  ctx.restore();

  // 8. FLOATING TEXT
  for (const ft of floatingTexts) {{
    ctx.save();
    ctx.globalAlpha = ft.opacity;
    ctx.fillStyle = ft.color;
    ctx.font = ft.font;
    ctx.shadowColor = 'rgba(0,0,0,0.85)';
    ctx.shadowBlur = 6;
    ctx.fillText(ft.text, ft.x, ft.y);
    ctx.restore();
  }}

  ctx.restore();
}}

function loop() {{
  update();
  draw();
  requestAnimationFrame(loop);
}}

updateStatsDisplays();
updateModeUI();
loop();

// ==========================================
// REAL-TIME LEADERBOARD: HIGHEST SCORE RANKING
// ==========================================

window.onmessage = (e) => {{
  if (e && e.data && (typeof e.data === 'object') && e.data.hasOwnProperty("frameHeight")) {{
    const el = document.getElementById("iframe-" + e.data.board_token);
    if (el) el.style.height = `${{e.data.frameHeight + 40}}px`;
  }}
}};

let leaderboardPlayers = [];
let lbPollingInterval = null;

function getStoredPlayerName() {{
  return localStorage.getItem('flappy_player_name') || 'Nate';
}}

function setStoredPlayerName(name) {{
  const clean = String(name || '').trim();
  if (clean) {{
    localStorage.setItem('flappy_player_name', clean);
    if (document.getElementById('start-player-name')) document.getElementById('start-player-name').value = clean;
    if (document.getElementById('input-player-name')) document.getElementById('input-player-name').value = clean;
    if (document.getElementById('lb-input-name')) document.getElementById('lb-input-name').value = clean;
    if (document.getElementById('lb-my-name')) document.getElementById('lb-my-name').textContent = clean;
  }}
}}

function getStoredLeaderboard() {{
  try {{
    const raw = localStorage.getItem('flappy_highest_scores_roster');
    if (raw) {{
      const parsed = JSON.parse(raw);
      if (Array.isArray(parsed)) return dedupePlayerScores(parsed);
    }}
  }} catch (e) {{}}
  return [];
}}

function saveStoredLeaderboard(data) {{
  try {{
    const clean = dedupePlayerScores(data);
    localStorage.setItem('flappy_highest_scores_roster', JSON.stringify(clean));
    return clean;
  }} catch (e) {{
    return data;
  }}
}}

/* ------------------------------ FLAPPY LILLY LEADERBOARD ENGINE ------------------------------ */
function apiJSON(path, opts) {{
  if (typeof fetch !== 'function') return Promise.reject(new Error('no fetch'));
  const o = Object.assign({{ headers: {{ 'Content-Type': 'application/json' }} }}, opts || {{}});
  if (typeof AbortController !== 'undefined') {{
    const c = new AbortController();
    o.signal = c.signal;
    setTimeout(() => c.abort(), 2500);
  }}
  return fetch(path, o).then(r => {{
    if (!r.ok) throw new Error('http ' + r.status);
    return r.json();
  }});
}}

function cleanName(n) {{
  return String(n == null ? '' : n).replace(/[<>&"']/g, '').replace(/\\s+/g, ' ').trim().slice(0, 14);
}}

function medalEmoji(s) {{
  return s >= 45 ? '💠' : s >= 30 ? '🥇' : s >= 18 ? '🥈' : s >= 8 ? '🥉' : '';
}}

function fmtDate(ts) {{
  try {{
    return new Date(ts).toLocaleDateString(undefined, {{ month: 'short', day: 'numeric' }});
  }} catch(e) {{
    return '';
  }}
}}

const API_PATHS = ['/api/scores', '/.netlify/functions/scores'];
function apiScores() {{
  const tryPath = i => {{
    if (i >= API_PATHS.length) return Promise.reject(new Error('no scores api'));
    return apiJSON(API_PATHS[i]).then(j => {{
      Board.apiBase = API_PATHS[i];
      return j;
    }}, () => tryPath(i + 1));
  }};
  return Board.apiBase ? apiJSON(Board.apiBase) : tryPath(0);
}}

const Board = {{
  entries: [],
  source: 'this device',
  ready: false,
  apiBase: null,
  key: 'flappyNateBoard',
  queueKey: 'flappyNateQueue',
  load() {{
    return apiScores().then(j => {{
      const list = (j && j.scores) || (j && j.players);
      if (Array.isArray(list)) {{
        this.source = 'all players';
        this.set(list);
        this.flushQueue();
      }} else {{
        this.loadLocal();
      }}
    }}).catch(() => this.loadLocal());
  }},
  set(list) {{
    // Deduplicate by player name, keeping highest score, sorted descending
    const byName = {{}};
    (Array.isArray(list) ? list : []).forEach(item => {{
      if (!item || !item.name) return;
      const k = String(item.name).trim().toLowerCase();
      if (!k) return;
      const sc = parseInt(item.score, 10) || 0;
      const itemTs = item.ts || (item.date ? new Date(item.date).getTime() : Date.now());
      if (!byName[k] || sc > (byName[k].score || 0)) {{
        byName[k] = {{
          name: String(item.name).trim(),
          score: sc,
          mode: item.mode || 'trippy',
          hat: item.hat || 'no_hat',
          ts: itemTs,
          date: item.date || new Date(itemTs).toISOString()
        }};
      }}
    }});
    const arr = Object.values(byName);
    arr.sort((a, b) => (b.score - a.score) || (a.ts - b.ts));
    this.entries = arr.slice(0, 100);
    this.ready = true;
  }},
  queue() {{
    try {{
      return JSON.parse(localStorage.getItem(this.queueKey) || '[]');
    }} catch(e) {{
      return [];
    }}
  }},
  queuePush(entry) {{
    try {{
      const q = this.queue();
      q.push(entry);
      localStorage.setItem(this.queueKey, JSON.stringify(q.slice(-50)));
    }} catch(e) {{}}
  }},
  flushQueue() {{
    if (this.source !== 'all players') return Promise.resolve();
    const q = this.queue();
    if (!q.length) return Promise.resolve();
    const remaining = q.slice();
    const storeRest = () => {{
      try {{
        if (remaining.length) localStorage.setItem(this.queueKey, JSON.stringify(remaining));
        else localStorage.removeItem(this.queueKey);
      }} catch(e) {{}}
    }};
    const step = () => {{
      if (!remaining.length) {{
        storeRest();
        return Promise.resolve();
      }}
      const e = remaining[0];
      return apiJSON(this.apiBase || API_PATHS[0], {{
        method: 'POST',
        body: JSON.stringify({{
          name: e.name,
          score: e.score,
          mode: e.mode || 'trippy',
          hat: e.hat || 'no_hat'
        }})
      }}).then(() => {{
        remaining.shift();
        step();
      }}).catch(() => {{
        storeRest();
      }});
    }};
    return step();
  }},
  loadLocal() {{
    let arr = [];
    try {{
      arr = JSON.parse(localStorage.getItem(this.key) || '[]');
    }} catch(e) {{
      arr = [];
    }}
    this.set(arr);
    this.source = 'this device';
  }},
  qualifies(score) {{
    return score > 0;
  }},
  submit(name, score, mode, hat) {{
    const entry = {{
      name: name,
      score: score,
      mode: mode || 'trippy',
      hat: hat || 'no_hat',
      ts: Date.now()
    }};
    const finishLocal = () => {{
      let idx = this.entries.findIndex(e => e.name.toLowerCase() === name.toLowerCase());
      if (idx !== -1) {{
        if (score > this.entries[idx].score) {{
          this.entries[idx].score = score;
          this.entries[idx].ts = entry.ts;
          this.entries[idx].mode = entry.mode;
          this.entries[idx].hat = entry.hat;
        }}
      }} else {{
        this.entries.push(entry);
      }}
      this.entries.sort((a, b) => (b.score - a.score) || (a.ts - b.ts));
      this.entries = this.entries.slice(0, 100);
      try {{
        localStorage.setItem(this.key, JSON.stringify(this.entries));
      }} catch(e) {{}}
      this.queuePush(entry);
      const myRank = this.entries.findIndex(e => e.name.toLowerCase() === name.toLowerCase());
      return {{ rank: myRank, ts: entry.ts }};
    }};

    if (this.source === 'all players') {{
      return apiJSON(this.apiBase || API_PATHS[0], {{
        method: 'POST',
        body: JSON.stringify(entry)
      }}).then(j => {{
        const list = (j && j.scores) || (j && j.players);
        if (Array.isArray(list)) {{
          this.set(list);
          if (typeof j.rank === 'number' && j.rank >= 0) {{
            return {{ rank: j.rank, ts: entry.ts, lb: j.lb || null }};
          }}
          const myRank = this.entries.findIndex(e => e.name.toLowerCase() === entry.name.toLowerCase());
          return {{ rank: myRank, ts: entry.ts, lb: j.lb || null }};
        }}
        return finishLocal();
      }}).catch(() => {{
        this.source = 'this device';
        return finishLocal();
      }});
    }}
    return Promise.resolve(finishLocal());
  }}
}};
window.Board = Board;
Board.load();

/* ---- leaderboard UI ---- */
const boardWrap = document.getElementById('boardWrap');
const entryWrap = document.getElementById('entryWrap');
const boardList = document.getElementById('boardList');
const boardScope = document.getElementById('boardScope');
const entryRank = document.getElementById('entryRank');
const nameInput = document.getElementById('nameInput');
const toastEl = document.getElementById('toast');
let boardOpen = false;
let entryOpen = false;
let lastSaved = null;

function showToast(msg) {{
  if (!toastEl) return;
  toastEl.textContent = msg;
  toastEl.style.opacity = '1';
  clearTimeout(showToast._t);
  showToast._t = setTimeout(() => {{
    if (toastEl) toastEl.style.opacity = '0';
  }}, 2400);
}}

function renderBoard(me) {{
  if (!boardList) return;
  const live = Board.source === 'all players';
  if (boardScope) {{
    boardScope.className = live ? 'scope live' : 'scope';
    boardScope.textContent = live ? 'live · all players · shared lounge' : 'this device only';
  }}
  boardList.innerHTML = '';
  if (!Board.entries.length) {{
    const li = document.createElement('li');
    li.className = 'empty';
    li.textContent = 'No scores yet — be the first!';
    boardList.appendChild(li);
    return;
  }}
  const myName = (me ? me.name : (localStorage.getItem('flappyNateName') || getStoredPlayerName() || '')).trim().toLowerCase();
  Board.entries.forEach((e, i) => {{
    const li = document.createElement('li');
    if (myName && e.name && e.name.trim().toLowerCase() === myName) {{
      li.className = 'me';
    }}
    const rk = document.createElement('span');
    rk.className = 'rk';
    rk.textContent = String(i + 1);

    const md = document.createElement('span');
    md.className = 'md';
    md.textContent = medalEmoji(e.score || 0);

    const nm = document.createElement('span');
    nm.className = 'nm';
    nm.textContent = e.name || 'ANON';

    const sc = document.createElement('span');
    sc.className = 'sc';
    sc.textContent = String(e.score);

    const dt = document.createElement('span');
    dt.className = 'dt';
    dt.textContent = e.ts ? fmtDate(e.ts) : (e.date ? fmtDate(e.date) : '—');

    li.appendChild(rk);
    li.appendChild(md);
    li.appendChild(nm);
    li.appendChild(sc);
    li.appendChild(dt);
    boardList.appendChild(li);
  }});
}}

function openBoard() {{
  if (gameState === 'playing') {{
    togglePause();
  }}
  renderBoard(lastSaved);
  if (boardWrap) {{
    boardWrap.classList.remove('hidden');
    boardWrap.style.display = 'flex';
  }}
  boardOpen = true;
}}

function closeBoard() {{
  if (boardWrap) {{
    boardWrap.classList.add('hidden');
    boardWrap.style.display = 'none';
  }}
  boardOpen = false;
  if (gameState === 'over') {{
    showModal('modal-over');
  }} else if (gameState === 'menu') {{
    showModal('modal-start');
  }}
}}

function showEntry() {{
  let saved = '';
  try {{
    saved = localStorage.getItem('flappyNateName') || localStorage.getItem('flappy_player_name') || '';
  }} catch(e) {{}}
  if (nameInput) nameInput.value = saved;
  if (entryRank) entryRank.textContent = 'score ' + score + ' · join the board';
  if (entryWrap) {{
    entryWrap.classList.remove('hidden');
    entryWrap.style.display = 'flex';
  }}
  entryOpen = true;
  if (nameInput) setTimeout(() => {{ try {{ nameInput.focus(); }} catch(e) {{}} }}, 60);
}}

function hideEntry() {{
  if (entryWrap) {{
    entryWrap.classList.add('hidden');
    entryWrap.style.display = 'none';
  }}
  entryOpen = false;
}}

function saveScore() {{
  if (!entryOpen) return;
  const name = cleanName(nameInput ? nameInput.value : '') || 'NATE';
  try {{
    localStorage.setItem('flappyNateName', name);
    localStorage.setItem('flappy_player_name', name);
  }} catch(e) {{}}
  const curScore = score;
  hideEntry();
  lastSaved = {{ name: name, score: curScore }};

  // Show over modal so user has replay / shop / menu buttons
  showModal('modal-over');

  Board.submit(name, curScore, gameMode, typeof equippedHat !== 'undefined' ? equippedHat : 'no_hat').then(res => {{
    const rank = res && typeof res.rank === 'number' ? res.rank : -1;
    let msg = rank >= 0 && rank < 10 ? 'Saved! #' + (rank + 1) + ' on the board' : 'Score saved!';
    const extras = [];
    if (res && res.lb && res.lb.detail) extras.push(res.lb.detail);
    if (extras.length) msg += ' · ' + extras.join(' · ');
    showToast(msg);
    if (boardOpen) renderBoard(lastSaved);
  }}).catch(() => {{
    showToast('Score saved on this device');
  }});
}}

function skipScore() {{
  hideEntry();
  showModal('modal-over');
}}

// Aliases for compatibility with other triggers
function openLeaderboard() {{ openBoard(); }}
function closeLeaderboard() {{ closeBoard(); }}
window.openBoard = openBoard;
window.closeBoard = closeBoard;
window.showEntry = showEntry;
window.hideEntry = hideEntry;

// Event listeners
if (document.getElementById('boardClose')) {{
  document.getElementById('boardClose').addEventListener('click', e => {{ e.stopPropagation(); closeBoard(); }});
}}
if (document.getElementById('saveBtn')) {{
  document.getElementById('saveBtn').addEventListener('click', e => {{ e.stopPropagation(); saveScore(); }});
}}
if (document.getElementById('skipBtn')) {{
  document.getElementById('skipBtn').addEventListener('click', e => {{ e.stopPropagation(); skipScore(); }});
}}
if (nameInput) {{
  nameInput.addEventListener('keydown', e => {{
    if (e.key === 'Enter') {{
      e.preventDefault();
      e.stopPropagation();
      saveScore();
    }}
    e.stopPropagation();
  }});
}}

/* ---- Leaderboard tabs & Leaderboarded embed ---- */
const LB_BOARD_URL = 'https://leaderboarded.com/embed/ljcmmgjzgkwkr/';
const LB_TOKEN = 'ljcmmgjzgkwkr';
const tabLocal = document.getElementById('tabLocal');
const tabLb = document.getElementById('tabLb');
const localPane = document.getElementById('localPane');
const lbPane = document.getElementById('lbPane');
const lbBoard = document.getElementById('lbBoard');

function showPane(which) {{
  if (tabLocal) tabLocal.className = which === 'local' ? 'tab active' : 'tab';
  if (tabLb) tabLb.className = which === 'lb' ? 'tab active' : 'tab';
  if (localPane) localPane.style.display = which === 'local' ? '' : 'none';
  if (lbPane) lbPane.style.display = which === 'lb' ? '' : 'none';
  if (which === 'lb' && lbBoard && !lbBoard.src) {{
    lbBoard.src = LB_BOARD_URL;
  }}
}}

if (tabLocal) tabLocal.addEventListener('click', e => {{ e.stopPropagation(); showPane('local'); }});
if (tabLb) tabLb.addEventListener('click', e => {{ e.stopPropagation(); showPane('lb'); }});

// Leaderboarded embed dynamic resizing
window.addEventListener('message', e => {{
  if (e.origin !== 'https://leaderboarded.com') return;
  const d = e.data;
  if (d && Object.prototype.hasOwnProperty.call(d, 'frameHeight') && d.board_token === LB_TOKEN) {{
    if (lbBoard) lbBoard.style.height = Math.min(d.frameHeight + 40, 440) + 'px';
  }}
}});

// Keyboard shortcuts consolidated in main keydown listener

// Live updates polling: keep leaderboard fresh while open or in menu/over
if (typeof setInterval === 'function') {{
  setInterval(() => {{
    const worth = boardOpen || gameState === 'over' || gameState === 'start';
    if (!worth) return;
    Board.load().then(() => {{
      if (boardOpen) renderBoard(lastSaved);
    }});
  }}, 4000);
}}
</script>
</body>
</html>
"""

with open('/home/user/index.html', 'w') as f:
    f.write(html_content)

with open('/home/user/uploads/flappy-bird.html', 'w') as f:
    f.write(html_content)

with open('/home/user/flappy-bird.html', 'w') as f:
    f.write(html_content)

print("Cartoon Weed Lounge Edition created successfully!")
