# Phase 2: Liquidation Bot Deployment Guide

**Goal:** Deploy and test a flash loan liquidation bot on Arbitrum testnet (fake money, zero risk)

**Timeline:** Weeks 3-4

---

## What You're Deploying

**Two things:**

1. **Smart Contract** (`FlashLoanLiquidator.sol`)
   - Executes flash loans
   - Triggers liquidations
   - Collects rewards
   - Runs on blockchain 24/7

2. **Monitor Script** (`liquidation_monitor.py`)
   - Watches Aave for opportunities
   - Calculates health factors
   - Signals when to liquidate
   - Runs on your computer

---

## Prerequisites

✅ You have MetaMask
✅ You understand flash loans
✅ You know what liquidations are
✅ You have the scanner code

**What you need to add:**
- Testnet ETH (free)
- Solidity compiler knowledge (I'll explain)
- A testnet RPC (I'll provide)

---

## Step 1: Switch to Arbitrum Sepolia Testnet

Arbitrum Sepolia = Fake blockchain for testing

### In MetaMask:

1. Click network dropdown (should say "Arbitrum")
2. Scroll down, click "Add network"
3. Fill in:
   - **Network Name:** Arbitrum Sepolia
   - **RPC URL:** https://sepolia-rollup.arbitrum.io/rpc
   - **Chain ID:** 421614
   - **Currency:** ETH
   - **Block Explorer:** https://sepolia.arbiscan.io

4. Save and switch to it

**Verify:** MetaMask should show "Arbitrum Sepolia" at top

---

## Step 2: Get Testnet ETH (Free)

You need fake ETH to deploy the contract.

### Option A: Arbitrum Faucet (Recommended)
1. Go to: https://www.arbitrum.io/faucet
2. Connect MetaMask
3. Request testnet ETH
4. Wait 5 minutes

### Option B: Chainlink Faucet
1. Go to: https://faucets.chain.link/arbitrum-sepolia
2. Select "Arbitrum Sepolia"
3. Connect wallet
4. Request ETH

**Check:** In MetaMask, you should see ~0.5 ETH in testnet balance

---

## Step 3: Deploy Smart Contract

You have two options:

### Option A: Using Remix IDE (No installation)

**Easiest method:**

1. Go to: https://remix.ethereum.org
2. Create new file: `FlashLoanLiquidator.sol`
3. Copy the code from the `.sol` file I provided
4. Paste into Remix
5. On left panel, click "Solidity Compiler"
6. Click "Compile FlashLoanLiquidator.sol"
7. If errors: We'll fix them
8. Click "Deploy & Run Transactions"
9. Select "Injected Provider - MetaMask"
10. MetaMask will ask permission - approve
11. Click "Deploy"
12. Confirm the transaction in MetaMask
13. Wait for deployment

**After deployment, copy your contract address** (looks like: `0x123...`)

### Option B: Using Hardhat (Command line - advanced)

```bash
# Install Hardhat
npm install --save-dev hardhat

# Create Hardhat project
npx hardhat

# Deploy
npx hardhat run scripts/deploy.js --network arbitrumSepolia
```

**I recommend Option A for now.**

---

## Step 4: Verify Deployment

### Check on Arbiscan:

1. Go to: https://sepolia.arbiscan.io
2. Search for your contract address
3. You should see:
   - Contract code verified
   - All functions listed
   - Transaction history

### Test the contract:

1. Go back to Remix
2. Find your deployed contract
3. Expand it on the left
4. Click "liquidateWithFlashLoan"
5. Enter test parameters:
   ```
   collateral: 0x82aF49447D8a07e3bd95BD0d56f313D432751f34 (WETH)
   reserve: 0xFF970A61A04b1cA14834A43f5dE4533eBDDB5F86 (USDC)
   user: 0x1234567890123456789012345678901234567890 (test address)
   debtAmount: 1000000000000000000 (1 ETH in wei)
   ```
6. Click "transact"
7. Approve in MetaMask
8. Watch the transaction

**Expected:** Transaction succeeds or fails gracefully (testnet has limited data)

---

## Step 5: Run Liquidation Monitor

On your computer:

```bash
cd /path/to/flash-loan-scanner

python liquidation_monitor.py analyze
```

You should see:

```
================================================================================
LIQUIDATION ANALYSIS - HOW TO PROFIT
================================================================================

SCENARIO 1: SINGLE LIQUIDATION
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

User Deposits: 10 ETH ($20,000)
...
```

This shows how liquidations work with real numbers.

---

## Step 6: Test Full Flow (Week 4)

### Testnet Execution Plan:

**Day 1-2:** Deploy and verify contract
**Day 3-4:** Run monitor continuously
**Day 5-6:** Simulate liquidation scenarios
**Day 7:** Optimization and planning for mainnet

### Test Checklist:

- [ ] Contract deployed
- [ ] Can call liquidateWithFlashLoan
- [ ] Monitor runs without errors
- [ ] Understand profit calculations
- [ ] Know which token pairs are profitable
- [ ] Familiar with gas costs
- [ ] Ready to deploy to mainnet

---

## Common Issues & Fixes

### "Transaction Failed: Gas Estimation Failed"

**Cause:** Contract address or function parameters wrong

**Fix:**
1. Double-check contract address
2. Verify parameters are correct format
3. Ensure you have testnet ETH for gas

### "Contract not verified on Arbiscan"

**Fix:**
1. Go to Arbiscan
2. Search your contract
3. Click "Verify and Publish"
4. Paste code
5. Should auto-verify

### "No testnet ETH"

**Fix:**
1. Go to Arbitrum faucet again
2. Or use Chainlink faucet
3. Wait 5-10 minutes
4. Check balance again

---

## Understanding Gas Costs

**On Arbitrum Testnet:**
- Simple transaction: $0.01-0.05
- Flash loan: $0.10-0.20
- Liquidation: $0.50-2.00

**On Arbitrum Mainnet:**
- Same operations: 10-100x higher
- Still only $1-20 per transaction

This is why Arbitrum is perfect for this strategy.

---

## Week 3-4 Timeline

### Week 3:
- Monday: Deploy contract
- Tuesday-Wednesday: Test on testnet
- Thursday-Friday: Run monitor, understand data

### Week 4:
- Monday-Tuesday: Optimize contract
- Wednesday: Full simulation
- Thursday: Verify everything works
- Friday: Plan mainnet deployment

---

## What's Next After Testnet?

**Week 5:**
- Deploy to mainnet
- Use your $20 budget
- Execute 1-2 real liquidations
- Track costs and profits

**Week 6:**
- Execute 10+ liquidations
- Analyze what's profitable
- Adjust strategy

**Week 7-8:**
- Automate completely
- Run 24/7
- Reinvest profits

---

## Key Metrics to Track

During testing, record:

```
Liquidation #1:
- Date: 2024-08-23
- Health factor before: 1.1
- Health factor after: 0.8
- Collateral seized: 10 ETH
- Debt repaid: $15,000
- Flash loan fee: $7.50
- Gas cost: $0.20
- Profit: $2,992.30

Expected daily profit: ~$100-500 at scale
```

---

## Success Criteria

By end of Week 4, you should:

✅ Understand every line of the smart contract
✅ Deploy and test on testnet
✅ Run liquidation monitor continuously
✅ Know how to estimate profits
✅ Know gas costs on Arbitrum
✅ Feel confident deploying to mainnet

---

## Resources

- **Aave Docs:** https://docs.aave.com/
- **Solidity Docs:** https://docs.soliditylang.org/
- **Arbitrum Docs:** https://docs.arbitrum.io/
- **Remix IDE:** https://remix.ethereum.org

---

## Next Steps

1. **Today:** Switch to testnet, get testnet ETH
2. **Tomorrow:** Deploy contract
3. **This week:** Run monitor, understand data
4. **Next week:** Execute real liquidations

You're building something most traders never attempt.

**Let's go.** 🚀
