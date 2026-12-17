# Flappy Nate 🍃 • Cartoon Weed Lounge Edition

[![Version](https://img.shields.io/badge/version-2.6.0-22c55e.svg)](https://github.com/)
[![License: MIT](https://img.shields.io/badge/License-MIT-facc15.svg)](LICENSE)
[![Platform](https://img.shields.io/badge/platform-Web%20%7C%20iOS%20%7C%20Android-38bdf8.svg)](download.html)
[![GitHub Pages](https://img.shields.io/badge/deploy-GitHub%20Pages-22c55e.svg)](https://pages.github.com/)

An authentic, ultra-polished arcade flapper game featuring **Flappy Nate** in the Cartoon Smoke Lounge. Play in your browser, host on GitHub Pages, deploy to Netlify, or sideload natively onto your iPhone, iPad, or Android device!

---

## 🌟 Key Features

### 🎮 Dual Game Modes
- **🎮 Normal Mode**: Pure, classic Flappy Bird experience. Retro green pipes, classic physics, clean HUD, and coins only — no weed powerups or hazards.
- **🍃 Super Trip Mode**: Cartoon Weed Lounge with collectibles, weed leaves, pre-rolls, blunts, shatter slabs, THC gummies, bong shields, slow-mo clocks, mini Nate shrink potions, weed coin magnets, and multiplier combo streaks!

### 🏆 Real-Time Flappy Lilly Style Leaderboard
- **"You Made The Board!" Popup**: Automatically triggers when you crash with a qualifying run (`score > 0`), prompting for your player name with instant Save or Skip actions.
- **Dual Tabs**:
  - **`[ Lounge · everyone ]`**: Live player roster with circular rank circles (golden crown for #1), medal tiers (`💠` Platinum 45+, `🥇` Gold 30+, `🥈` Silver 18+, `🥉` Bronze 8+), active player highlight (`.me`), and live updates every 4 seconds.
  - **`[ Leaderboarded ]`**: Official responsive embed (`leaderboarded.com/embed/ljcmmgjzgkwkr/`) with dynamic `postMessage` frame auto-resizing.
- **Offline & Online Dual-Layer Sync**: Tracks each player's highest score deduplicated across all devices. If offline, scores queue locally and flush automatically when back online.
- **Floating Toast Notification**: Sleek floating pill notification (`Saved! #1 on the board`).

### 🎩 25 Cannabis Headgear Items in Shop
Fully animated, pixel-fitted weed hats in the shop catalog:
1. Authentic Rasta Slouchy Knit Tam (Red, Gold & Green)
2. Kush Beanie
3. Leaf Beanie
4. 420 Snapback Cap
5. Trucker 420 Hat
6. Hemp Snapback
7. Hemp Fedora
8. Pot Leaf Fedora
9. Weed Bandana
10. Weed Cowboy Hat
11. Straw Hat with Leaf
12. Top Hat with Green Ribbon
13. Marijuana Sombrero
14. Camo Pot Bucket Hat
15. Camo Pot Leaf Cap
16. Bucket Leaf Hat
17. Cannabis Cap
18. Chef Hat
19. Artist Beret
20. Sticker Hat
21. Grey Leaf Beanie
22. Leaf Visor
23. Gold Leaf Crown
24. Neon Cyan Leaf Crown
25. Kush Emerald Crown

### ✨ 3 Custom Cannabis Particle Trails
- **🍃 Leafy Ganja Trail**: Vibrant floating green weed leaves with gentle rotational flutter.
- **💨 Smoke Cloud Trail**: Billowing puffy cartoon smoke wisps that drift backward.
- **✨ Hazy Green Trail**: Radiant glowing cannabis trichomes and lime green smoke sparks.

### 📱 Native Mobile Support & Sideloading
- **Apple iOS IPA (`FlappyNate.ipa`)**: Genuine ARM64 Mach-O binary packaged for 1-click sideloading via **Sideloadly**, **AltStore**, or **TrollStore**.
- **1-Tap iOS Profile (`FlappyNate.mobileconfig`)**: Instant install directly to the iOS Home Screen without a computer.
- **Android APK (`FlappyNate.apk`)**: Standalone Android package.
- **Progressive Web App (PWA)**: Fullscreen web app with offline caching and native touch gestures.

---

## 🕹️ Controls

| Platform | Action | Control |
| :--- | :--- | :--- |
| **Mobile / Touch** | Flap / Jump | Tap anywhere on screen |
| **Desktop / Keyboard** | Flap / Jump | `Space`, `ArrowUp`, or `W` |
| **Leaderboard** | Toggle Leaderboard | `L` key or tap 🏆 button |
| **Pause** | Toggle Pause | `P` key or tap ⏸️ button |
| **Dismiss / Back** | Close Modals | `Escape` key |

---

## 🚀 Quick Start (Local Run)

Run the Python server locally:

```bash
# Clone the repository
git clone https://github.com/YOUR_USERNAME/flappy-nate.git
cd flappy-nate

# Start the game and real-time scores server
python3 server.py
```

Then open your browser to:
`http://localhost:8080`

---

## 🌐 1-Click Deployment

### Deploy to GitHub Pages
This repository includes a pre-configured GitHub Actions workflow in `.github/workflows/deploy.yml`.

1. Push this repository to GitHub.
2. In your GitHub repository, go to **Settings** → **Pages**.
3. Under **Build and deployment**, set **Source** to **GitHub Actions**.
4. The workflow will automatically deploy the latest build to:
   `https://YOUR_USERNAME.github.io/flappy-nate/`

### Deploy to Netlify
1. Connect this repo to [Netlify](https://www.netlify.com/).
2. The included `netlify.toml` and `netlify/functions/scores.js` configure the web app and serverless score syncing automatically!

---

## 🛠️ Building from Source

All compilers and asset builders are included:

```bash
# Rebuild index.html with all 25 hats, trails, and leaderboard
python3 build_game.py

# Recompile and assemble native iOS Sideloadly IPA
python3 build_ios.py

# Recompile Android APK
python3 build_apk.py
```

---

## 📁 Repository Structure

```text
├── .github/
│   └── workflows/
│       └── deploy.yml          # Automated GitHub Pages CI/CD workflow
├── assets/
│   ├── hats/                  # All 25 authentic cannabis hat sprites
│   ├── trails/                # Custom particle trail textures
│   └── FlappyNate_bin         # Precompiled ARM64 native Mach-O executable
├── netlify/
│   └── functions/
│       └── scores.js          # Netlify serverless API for scores
├── FlappyNate.ipa             # Sideloadly-ready native iOS IPA
├── FlappyNate.mobileconfig    # Instant 1-tap iOS configuration profile
├── FlappyNate.apk             # Android standalone application
├── index.html                 # Complete game deliverable (Weed Lounge Edition)
├── download.html              # Dedicated mobile app installation portal
├── server.py                  # Python HTTP server with real-time score API
├── scores.json                # Live score database store
├── build_game.py              # Master game compiler
├── build_ios.py               # Native iOS IPA packager
├── build_apk.py               # Android APK packager
├── manifest.json              # PWA web manifest
├── netlify.toml               # Netlify configuration
├── .gitignore                 # Git ignore rules
├── LICENSE                    # MIT License
└── README.md                  # Project documentation
```

---

## 📜 License

This project is open source and available under the [MIT License](LICENSE).
