# Agy & Yeto — Antigravity Setup Sync

Portable Antigravity configuration synced from Home PC to Office PC:
- `GEMINI.md` — Personal preferences & nicknames (Yeto & Agy)
- `skills/` — All 201 installed Antigravity skills (no secrets or machine-local configs included)

## Home PC (Push Updates)
Whenever you install new skills or update `GEMINI.md` at home, run:
```powershell
.\push-from-home.ps1
```

## Office PC (First-Time Setup)
1. Clone this private repo:
   ```powershell
   git clone <YOUR_PRIVATE_REPO_URL> "$env:USERPROFILE\Documents\agy-setup-sync"
   ```
2. Run the sync script:
   ```powershell
   cd "$env:USERPROFILE\Documents\agy-setup-sync"
   .\pull-to-office.ps1
   ```
3. To pull future updates on your office PC, just run `.\pull-to-office.ps1` again!

## Marketplace Plugins to Install on Office PC
Plugins store machine-local auth/sidecars and are installed via the Antigravity Plugins Manager. Your Home PC currently has these 15 plugins installed:
- `android-cli-plugin`
- `cad` (CAD and Simulation)
- `canva` (Canva)
- `data-agent-kit-plugin`
- `designkit` (Designkit)
- `figma` (Figma)
- `invideo` (invideo)
- `kling-ai` (Kling AI)
- `mobbin` (Mobbin)
- `netlify` (Netlify)
- `stitch` (Stitch Design)
- `supabase` (Supabase)
- `vercel-plugin` (Vercel)
- `wixel` (Wixel)
- `zapier` (Zapier)
