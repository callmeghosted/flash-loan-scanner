# Quick Start Guide - 5 Minutes to Running

Follow these exact steps to get the scanner running in under 5 minutes.

## Step 1: Install Python (if you don't have it)

**Windows:**
- Download from https://www.python.org/downloads/
- During installation, CHECK the box "Add Python to PATH"
- Click Install

**Mac:**
- Install Homebrew: `/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"`
- Then: `brew install python3`

**Linux:**
- `sudo apt update && sudo apt install python3 python3-pip`

**Verify:** Open terminal/command prompt and run:
```
python --version
```

You should see: `Python 3.x.x`

---

## Step 2: Download the Scanner

**Option A: Using Git (Recommended)**

```bash
git clone https://github.com/callmeghosted/flash-loan-scanner.git
cd flash-loan-scanner
```

**Option B: Manual Download**

1. Go to https://github.com/callmeghosted/flash-loan-scanner
2. Click "Code" (green button)
3. Click "Download ZIP"
4. Unzip the folder
5. Open terminal/command prompt in that folder

---

## Step 3: Set Up Environment (1 minute)

### On Windows:
```bash
python -m venv venv
venv\Scripts\activate
```

### On Mac/Linux:
```bash
python3 -m venv venv
source venv/bin/activate
```

✅ You should see `(venv)` at the start of your terminal line.

---

## Step 4: Install Dependencies (1 minute)

```bash
pip install -r requirements.txt
```

Wait for it to finish (you'll see "Successfully installed").

---

## Step 5: Test It Works (1 minute)

```bash
python scanner.py quick
```

✅ If you see JSON data with token prices, you're good!

---

## Step 6: Run It! (Continuous)

```bash
python scanner.py
```

The scanner will now run continuously, checking for opportunities every 5 minutes.

**To stop:** Press `Ctrl+C`

---

## If Something Goes Wrong

### "Command not found: python"
Try: `python3 scanner.py quick`

### "ModuleNotFoundError"
Make sure venv is activated (you see `(venv)` in terminal)
Then: `pip install -r requirements.txt`

### "No internet connection"
Check your WiFi/network, then try again

### "No data returned"
The API might be temporarily down. Try again in 1 minute.

---

## What to Do While It Runs

✅ Read the output - understand what each metric means
✅ Check the README for deeper explanations
✅ Open the scanner.py file and read the comments
✅ Learn about Uniswap and DEXes
✅ Write down interesting patterns you notice

---

## Next Steps (This Week)

- [ ] Run scanner for at least 1 hour
- [ ] Understand what "volume" and "liquidity" mean
- [ ] Understand why arbitrage opportunities exist
- [ ] Read about MEV (Miner Extractable Value)
- [ ] Message me with questions

**You're officially learning DeFi now!** 🚀
