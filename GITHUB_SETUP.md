# Push to GitHub - Step by Step

You have the scanner code ready. Now let's push it to your GitHub account (callmeghosted).

## Step 1: Create Repository on GitHub

1. Go to https://github.com/new
2. Create new repository:
   - **Repository name:** `flash-loan-scanner`
   - **Description:** Flash loan arbitrage scanner for Arbitrum
   - **Public** (so you can see it)
   - Click "Create repository"

## Step 2: Get Repository URL

After creating, GitHub will show you the repository URL. It looks like:
```
https://github.com/callmeghosted/flash-loan-scanner.git
```

Copy this URL.

---

## Step 3: Initialize Git Locally

Open terminal/command prompt in your scanner folder:

```bash
cd flash-loan-scanner
```

Initialize git:
```bash
git init
git config user.name "Your Name"
git config user.email "your-email@example.com"
```

Replace with your actual name and email.

---

## Step 4: Add Files and Commit

```bash
git add .
git commit -m "Initial commit: Flash loan scanner for Arbitrum"
```

---

## Step 5: Connect to GitHub and Push

Replace `YOUR_REPO_URL` with the URL you copied in Step 2:

```bash
git remote add origin https://github.com/callmeghosted/flash-loan-scanner.git
git branch -M main
git push -u origin main
```

**First time only:** GitHub will ask for authentication.
- Click the link it provides, or
- Generate a token at: https://github.com/settings/tokens
- Use that token as your password

---

## Done! 🎉

Your scanner is now on GitHub at:
https://github.com/callmeghosted/flash-loan-scanner

You can:
- See your code online
- Share it with others
- Track changes with Git
- Deploy it later easily

---

## Keep It Updated

After making changes locally:

```bash
git add .
git commit -m "Description of what changed"
git push
```

That's it! Your code is now backed up and version controlled.
