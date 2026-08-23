# Flash Loan Arbitrage Scanner - Arbitrum

A Python-based scanner that monitors Arbitrum DEXes for arbitrage opportunities in real-time. This is an **educational tool** to help you understand how flash loan opportunities work without requiring capital.

## What This Does

- ✅ Monitors popular token pairs on Arbitrum (USDC/ETH, USDC/ARB, ETH/ARB)
- ✅ Fetches real-time liquidity and volume data from The Graph API
- ✅ Calculates estimated gas costs and flash loan fees
- ✅ Runs continuously, scanning every 5 minutes
- ✅ **Zero capital required** - just observation and learning

## What This DOES NOT Do (Yet)

- ❌ Execute actual trades
- ❌ Compare prices across multiple DEXes (Phase 2)
- ❌ Deploy smart contracts (Phase 2)
- ❌ Risk any real money

## Prerequisites

**System Requirements:**
- Python 3.8 or higher
- pip (Python package manager)
- Git
- ~100MB disk space

**Check if you have Python:**
```bash
python --version
# or
python3 --version
```

If not installed, download from: https://www.python.org/downloads/

## Installation

### Step 1: Clone the Repository

```bash
git clone https://github.com/callmeghosted/flash-loan-scanner.git
cd flash-loan-scanner
```

### Step 2: Create Virtual Environment (Recommended)

**On Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**On Mac/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

You should see `(venv)` at the start of your terminal line.

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

This installs:
- `requests` - for API calls
- `web3` - for blockchain interaction
- `python-dotenv` - for environment variables

## Usage

### Quick Scan (Test It Once)

Run a single scan to see if everything works:

```bash
python scanner.py quick
```

**Expected output:**
```
FLASH LOAN SCANNER - QUICK SCAN
================================================================================

Scanning USDC/ETH...
{
  "pair": "USDC/ETH",
  "token0_price": 0.00045,
  "token1_price": 2200.5,
  "liquidity": 5000000,
  "volume_24h": 15000000.00,
  "timestamp": "2024-01-15T10:30:45.123456"
}
```

If this works, you're good to go!

### Continuous Monitoring

Run the scanner continuously (it will keep running until you stop it):

```bash
python scanner.py
```

**What you'll see:**
```
================================================================================
FLASH LOAN ARBITRAGE SCANNER - ARBITRUM
================================================================================
Starting at 2024-01-15 10:30:45.123456
Monitoring token pairs for arbitrage opportunities...

--- SCAN #1 at 10:30:45 ---

Checking USDC/ETH... ✅ Found
   Volume 24h: $15,234,567.89
   Liquidity: 5000000
   Estimated cost for $10k trade: $0.15
   Minimum spread needed: 0.0015%

Checking USDC/ARB... ✅ Found
   Volume 24h: $8,567,234.12
   Liquidity: 3000000
   Estimated cost for $10k trade: $0.15
   Minimum spread needed: 0.0015%

✨ Found 2 opportunities to investigate

Waiting 5 minutes before next scan...
```

**To stop the scanner:** Press `Ctrl+C` (on Windows/Mac/Linux)

## Understanding the Output

### Key Metrics

**Volume 24h:** Total trading volume in the last 24 hours
- Higher volume = more liquidity, easier to execute trades
- Target: Look for pairs with >$1M volume

**Liquidity:** Total liquidity in the pool
- Higher liquidity = larger trades possible
- Target: Look for pools with >$1M liquidity

**Estimated Cost:** What a flash loan trade would cost
- Gas cost on Arbitrum: ~$0.10-0.20 per transaction
- Flash loan fee: 0.05% of borrowed amount
- Total: Gas + (borrowed amount × 0.0005)

**Minimum Spread:** The price difference needed to profit
- Example: For a $10k trade, you need >0.0015% spread
- This means buying at $100 and selling at $100.0015

### Example: Real Trade Calculation

```
Scenario: $10,000 arbitrage on USDC/ETH

Borrowed: $10,000
Gas cost: $0.10
Flash loan fee (0.05%): $5.00
Total cost: $5.10

Spread needed: $5.10 / $10,000 = 0.051%

If you buy at $2,200.00 and sell at $2,201.12
Profit: ($2,201.12 - $2,200.00) × (10000 / $2,200) = $50.45
Net profit: $50.45 - $5.10 = $45.35
ROI: 0.45%
```

## Next Steps (Phase 2 - Week 3-4)

Once you're comfortable with this scanner:

1. **Set up testnet trading** - Deploy contracts on Arbitrum testnet
2. **Create smart contracts** - Write Solidity contracts for flash loans
3. **Test execution** - Practice on fake money
4. **Deploy on mainnet** - Execute real trades with small amounts

## Troubleshooting

### "ModuleNotFoundError: No module named 'requests'"

**Solution:** Install dependencies again
```bash
pip install -r requirements.txt
```

### "Connection timeout / No data returned"

**Possible causes:**
- The Graph API is temporarily down
- Your internet connection is unstable
- Arbitrum RPC is slow

**Solution:** 
- Wait a few minutes and try again
- Check your internet connection
- The scanner will retry automatically

### "python: command not found"

**Solution:** Use `python3` instead
```bash
python3 scanner.py quick
```

## Learning Resources

While the scanner runs, read these to deepen your understanding:

1. **Flash Loans Basics:** https://docs.aave.com/developers/guides/flash-loans
2. **Arbitrage Strategies:** https://ethereum.org/en/developers/docs/dapps/defi/
3. **Uniswap V3:** https://docs.uniswap.org/contracts/v3/overview
4. **Solidity Smart Contracts:** https://docs.soliditylang.org/

## Important Notes

⚠️ **This is educational software. Do not:**
- Use this to make trading decisions
- Assume opportunities shown are actually profitable
- Deploy capital until you understand MEV and gas costs completely
- Expect instant returns

✅ **Do:**
- Learn from what the data shows
- Understand how opportunities form
- Test thoroughly before risking any money
- Ask questions and iterate

## Support

If you hit issues:
1. Check the troubleshooting section above
2. Review the code comments
3. Let me know what error you see and I'll help debug

## Next Week

Once you're comfortable running this scanner and understanding the data, we move to **Phase 2: Testnet Trading**. You'll write a smart contract and execute fake trades.

Good luck! 🚀
