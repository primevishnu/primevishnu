# Publishing Your Interactive GitHub Profile (`primevishnu/primevishnu`)

Follow these steps to make this profile live at **https://github.com/primevishnu**:

## 1. Create the Special Profile Repository on GitHub
1. Sign in to GitHub as **`primevishnu`**.
2. Create a new **Public** repository named **`primevishnu`** (the exact match with your username makes GitHub display `README.md` at the top of your profile page).
3. Leave it empty (do **not** initialize with a README or license).

## 2. Push With Your Personal Git Identity
> Note: Your global git config currently points to a work identity (`s-vishnu007`). Set repo-local config here so commits belong to your personal GitHub account:

```powershell
git init -b main
git config user.name "primevishnu"
git config user.email "<your-personal-github-email>"
git add .
git commit -m "feat: add interactive animated GitHub profile"
git remote add origin https://github.com/primevishnu/primevishnu.git
git push -u origin main
```

## 3. Activate the Contribution Snake & Daily Live Telemetry
1. On GitHub, open **`https://github.com/primevishnu/primevishnu/settings/actions`**.
2. Under **Workflow permissions**, select **Read and write permissions** and save.
3. Open the **Actions** tab → select **Update Interactive Profile** → click **Run workflow**.
4. In ~25 seconds, the workflow creates the `output` branch containing your animated dark & light Contribution Snake SVGs and refreshes `assets/live-telemetry.svg` + the Live Repository Radar table. From then on, it runs automatically every day!
