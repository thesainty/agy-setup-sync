# Agy & Yeto — Antigravity Two-Way Setup Sync

Portable Antigravity configuration synced between Home PC and Office PC (no admin access required):
- `GEMINI.md` — Personal preferences & nicknames (Yeto & Agy)
- `skills/` — All installed Antigravity skills (no secrets or machine-local configs included)
- `convos/` — Merged Markdown transcripts of recent chats from both PCs (secrets auto-redacted)

## Two-Button Daily Routine (Home & Office PC)
Copy `agy-pull.bat` and `agy-push.bat` onto the Desktop of **both** PCs:

- **When you sit down at a PC:** double-click **`agy-pull.bat`** (clones automatically on first run, then pulls the latest `GEMINI.md`, skills, and merged convos).
- **When you finish on a PC:** double-click **`agy-push.bat`** (exports your latest chats, updates `GEMINI.md` and skills, and pushes to GitHub).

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
