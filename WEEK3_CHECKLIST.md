# Week 3 Checklist - Deploy Liquidation Bot

You have everything you need. This week, deploy a liquidation bot to testnet.

---

## 🎯 Goal This Week

**Deploy a working flash loan liquidator on Arbitrum testnet**

By Friday, you should have:
- ✅ Smart contract deployed
- ✅ Can call liquidateWithFlashLoan()
- ✅ Monitor script running
- ✅ Understand profit calculations
- ✅ Ready for real liquidations week 5

---

## 📋 Monday: Setup & Testnet

**Time: 2 hours**

### Tasks:

1. **Switch to Arbitrum Sepolia testnet**
   - [ ] Open MetaMask
   - [ ] Add Arbitrum Sepolia network (follow PHASE2_DEPLOYMENT.md)
   - [ ] Verify it shows "Arbitrum Sepolia" at top

2. **Get free testnet ETH**
   - [ ] Go to Arbitrum faucet: https://www.arbitrum.io/faucet
   - [ ] Connect MetaMask
   - [ ] Request 0.5 ETH
   - [ ] Wait 5-10 minutes
   - [ ] Verify you have testnet ETH in MetaMask

3. **Read SMART_CONTRACT_EXPLAINED.md**
   - [ ] Read Part 1-3 (basics)
   - [ ] Understand what "interfaces" are
   - [ ] Know what constructor does
   - [ ] Write down 1 question if confused

**Checkpoint:** You have testnet ETH and understand what the contract does

---

## 🚀 Tuesday: Deploy Smart Contract

**Time: 2-3 hours**

### Option A: Remix IDE (Recommended for beginners)

1. **Go to Remix:**
   - [ ] Open https://remix.ethereum.org
   - [ ] Bookmark it

2. **Create file:**
   - [ ] Click "File Explorer" (left side)
   - [ ] Click "Create New File"
   - [ ] Name it: `FlashLoanLiquidator.sol`

3. **Copy code:**
   - [ ] Get code from FlashLoanLiquidator.sol file
   - [ ] Paste into Remix
   - [ ] Verify it looks right (syntax highlighting shows keywords in different colors)

4. **Compile:**
   - [ ] Left sidebar → "Solidity Compiler"
   - [ ] Click "Compile FlashLoanLiquidator.sol"
   - [ ] Should show green checkmark (no errors)
   - [ ] If errors: Read them carefully, let me know

5. **Deploy:**
   - [ ] Left sidebar → "Deploy & Run Transactions"
   - [ ] "Environment" dropdown → "Injected Provider - MetaMask"
   - [ ] MetaMask will ask permission → Approve
   - [ ] Click "Deploy"
   - [ ] MetaMask asks for transaction fee → Approve

6. **Wait for deployment:**
   - [ ] Transaction should succeed in <1 minute
   - [ ] Remix shows your contract address

7. **Copy address:**
   - [ ] Copy the contract address (starts with 0x)
   - [ ] Save it somewhere safe
   - [ ] Example: `0x1234567890123456789012345678901234567890`

**Checkpoint:** Contract is deployed and you have the address

### Option B: Hardhat (Advanced)

If you know Node.js:

```bash
# Install
npm install --save-dev hardhat

# Create project
npx hardhat init

# Deploy
npx hardhat run scripts/deploy.js --network arbitrumSepolia
```

More complex but same result.

---

## 🔍 Wednesday: Test & Verify

**Time: 2 hours**

### Verify on Arbiscan:

1. **Go to testnet explorer:**
   - [ ] Open https://sepolia.arbiscan.io
   - [ ] Search for your contract address
   - [ ] Should show your deployed contract

2. **Check details:**
   - [ ] See "Contract" section
   - [ ] Should show your code
   - [ ] Should list functions: liquidateWithFlashLoan, withdrawProfits

3. **Test in Remix:**
   - [ ] Go back to Remix
   - [ ] Scroll down to "Deployed Contracts"
   - [ ] Expand your contract
   - [ ] You should see orange/red buttons for functions

4. **Call liquidateWithFlashLoan:**
   - [ ] Expand the function
   - [ ] Input test values:
     ```
     collateral: 0x82aF49447D8a07e3bd95BD0d56f313D432751f34
     reserve: 0xFF970A61A04b1cA14834A43f5dE4533eBDDB5F86
     user: 0x0000000000000000000000000000000000000000
     debtAmount: 1000000000000000000
     ```
   - [ ] Click the button
   - [ ] Approve in MetaMask
   - [ ] Watch the transaction

5. **Document results:**
   - [ ] Did it succeed or fail? Why?
   - [ ] What was the gas cost?
   - [ ] Take a screenshot

**Checkpoint:** Contract is deployed and you can call functions

---

## 📊 Thursday: Run Monitor Script

**Time: 1-2 hours**

### Run analysis:

```bash
cd /path/to/flash-loan-scanner

python liquidation_monitor.py analyze
```

You should see profit scenarios.

### Read output:

- [ ] Understand SCENARIO 1 (single liquidation)
- [ ] Understand SCENARIO 2 (crash event)
- [ ] Understand SCENARIO 3 (extreme crash)
- [ ] Calculate: How much could you make in a crash?

### Document findings:

- [ ] If 1 liquidation = $300 profit
- [ ] And 10 liquidations happen per hour during crash
- [ ] Your bot could make: $3,000 per hour
- [ ] In 24 hours: $72,000

This is the math that makes this real.

---

## 📚 Friday: Review & Plan

**Time: 1-2 hours**

### Read everything:

- [ ] PHASE2_DEPLOYMENT.md (full)
- [ ] SMART_CONTRACT_EXPLAINED.md (full)
- [ ] Understand every section
- [ ] Write down 3 questions

### Verify your setup:

- [ ] Contract deployed ✅
- [ ] Monitor works ✅
- [ ] Understand profits ✅
- [ ] Ready for mainnet? Almost

### Plan next week:

- [ ] You'll deploy to MAINNET with $20
- [ ] Execute first real liquidation
- [ ] Track costs and profits
- [ ] Adjust strategy

---

## 📈 Success Metrics

By end of week:

- ✅ Contract deployed to testnet
- ✅ Can view it on Arbiscan
- ✅ Understand smart contract code
- ✅ Monitor runs without errors
- ✅ Know expected profit margins
- ✅ Know gas costs on Arbitrum
- ✅ Confident for mainnet

---

## 🚨 Troubleshooting

### "Compile error in Remix"
- Read the error message carefully
- Usually: Missing semicolon or wrong syntax
- Copy code again from the file
- Try compiling again

### "Deployment failed"
- Check: Do you have testnet ETH?
- Check: Is environment set to "Injected Provider"?
- Check: Did you approve MetaMask?
- Try again

### "Can't find contract on Arbiscan"
- Wait 2 minutes
- Refresh Arbiscan
- Try searching full address (0x...)
- Make sure you're on SEPOLIA not mainnet

### "Monitor script won't run"
- Make sure venv is activated
- Make sure in correct folder
- Run: `python liquidation_monitor.py analyze`
- Should show profit scenarios

---

## 💡 Learning Tips

**Each day, ask yourself:**

1. What did I learn?
2. What confused me?
3. What's the next step?

**Take notes on:**
- Contract address
- Gas costs
- Liquidation profit math
- Any errors and how you fixed them

This will be valuable when debugging mainnet.

---

## 📞 Report Back

Friday evening, tell me:

1. **Is contract deployed?** (Yes/No + address)
2. **Did you test it?** (How did it go?)
3. **Did monitor run?** (What did you learn?)
4. **Confidence level?** (1-10, ready for mainnet?)
5. **Questions or issues?** (I'll help)

---

## 🎯 Next Week Preview

Week 4 you'll:
- Optimize the contract
- Test edge cases
- Prepare for mainnet
- Deploy with real $20

---

## Checklist Template

```
Monday:
  [ ] Testnet added
  [ ] Testnet ETH received
  [ ] Read smart contract explanation

Tuesday:
  [ ] Code copied to Remix
  [ ] Contract compiled
  [ ] Contract deployed
  [ ] Address saved

Wednesday:
  [ ] Contract verified on Arbiscan
  [ ] Functions visible
  [ ] Test call succeeded

Thursday:
  [ ] Monitor script ran
  [ ] Profit scenarios understood
  [ ] Notes taken

Friday:
  [ ] All guides read
  [ ] Setup verified
  [ ] Ready for week 4
```

---

## Remember

- You're not just deploying code
- You're building a money-making machine
- Each step prepares you for the next
- By week 5, you'll be profitable

**This is real. You're doing this.**

Let's go. 🚀
