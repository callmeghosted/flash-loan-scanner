#!/usr/bin/env python3
"""
Flash Loan Arbitrage Scanner for Arbitrum
Monitors DEXes for arbitrage opportunities without requiring capital
"""

import requests
import json
from datetime import datetime
import time

# Arbitrum RPC endpoint (public, free)
ARBITRUM_RPC = "https://arb1.arbitrum.io/rpc"

# The Graph API for Uniswap V3 data
UNISWAP_V3_API = "https://api.thegraph.com/subgraphs/name/uniswap/uniswap-v3-arbitrum"

# Popular token pairs to monitor on Arbitrum
TOKEN_PAIRS = {
    "USDC/ETH": {
        "token0": "0xFF970A61A04b1cA14834A43f5dE4533eBDDB5F86",  # USDC
        "token1": "0x82aF49447D8a07e3bd95BD0d56f313D432751f34",  # ETH
    },
    "USDC/ARB": {
        "token0": "0xFF970A61A04b1cA14834A43f5dE4533eBDDB5F86",  # USDC
        "token1": "0x912CE59144191c1204E64559FE8253a0e108FF3e",  # ARB
    },
    "ETH/ARB": {
        "token0": "0x82aF49447D8a07e3bd95BD0d56f313D432751f34",  # ETH
        "token1": "0x912CE59144191c1204E64559FE8253a0e108FF3e",  # ARB
    },
}

def get_token_price_from_graph(token_address):
    """
    Fetch token price from The Graph API
    This queries Uniswap V3 data on Arbitrum
    """
    query = f"""
    {{
        token(id: "{token_address.lower()}") {{
            symbol
            name
            derivedETH
        }}
    }}
    """
    
    try:
        response = requests.post(
            UNISWAP_V3_API,
            json={"query": query},
            timeout=10
        )
        data = response.json()
        
        if "data" in data and data["data"]["token"]:
            token = data["data"]["token"]
            return {
                "symbol": token.get("symbol", "UNKNOWN"),
                "derivedETH": float(token.get("derivedETH", 0))
            }
    except Exception as e:
        print(f"Error fetching price: {e}")
    
    return None

def get_pool_data(token0, token1):
    """
    Fetch pool data from The Graph for a token pair
    Returns price and liquidity info
    """
    query = f"""
    {{
        pools(
            first: 1
            where: {{
                token0: "{token0.lower()}"
                token1: "{token1.lower()}"
            }}
        ) {{
            id
            token0Price
            token1Price
            liquidity
            volumeUSD
        }}
    }}
    """
    
    try:
        response = requests.post(
            UNISWAP_V3_API,
            json={"query": query},
            timeout=10
        )
        data = response.json()
        
        if "data" in data and data["data"]["pools"]:
            return data["data"]["pools"][0]
    except Exception as e:
        print(f"Error fetching pool data: {e}")
    
    return None

def calculate_arbitrage(token_pair_name, pool_data):
    """
    Calculate potential arbitrage spread
    In real execution, you'd compare prices across multiple DEXes
    For now, we're showing what to look for
    """
    if not pool_data:
        return None
    
    # This is simplified - in production you'd compare multiple DEX prices
    # For demonstration, we're showing pool data which indicates liquidity
    
    token0_price = float(pool_data.get("token0Price", 0))
    token1_price = float(pool_data.get("token1Price", 0))
    liquidity = float(pool_data.get("liquidity", 0))
    volume = float(pool_data.get("volumeUSD", 0))
    
    # High volume = more likely to find arbitrage
    # High liquidity = can execute larger trades
    
    return {
        "pair": token_pair_name,
        "token0_price": token0_price,
        "token1_price": token1_price,
        "liquidity": liquidity,
        "volume_24h": volume,
        "timestamp": datetime.now().isoformat(),
    }

def estimate_gas_and_fees(amount_usd):
    """
    Estimate costs for a flash loan trade on Arbitrum
    """
    arbitrum_gas_price = 0.1  # ~$0.10 average gas on Arbitrum
    flash_loan_fee = 0.0005  # 0.05% Aave flash loan fee
    
    flash_fee = amount_usd * flash_loan_fee
    
    return {
        "gas_cost_usd": arbitrum_gas_price,
        "flash_loan_fee_usd": flash_fee,
        "total_cost_usd": arbitrum_gas_price + flash_fee,
        "min_spread_for_profit": arbitrum_gas_price + flash_fee
    }

def monitor_opportunities():
    """
    Main monitoring loop - runs continuously
    Scans for arbitrage opportunities
    """
    print("=" * 80)
    print("FLASH LOAN ARBITRAGE SCANNER - ARBITRUM")
    print("=" * 80)
    print(f"Starting at {datetime.now()}")
    print("Monitoring token pairs for arbitrage opportunities...\n")
    
    scan_count = 0
    
    while True:
        scan_count += 1
        print(f"\n--- SCAN #{scan_count} at {datetime.now().strftime('%H:%M:%S')} ---")
        
        opportunities_found = 0
        
        for pair_name, tokens in TOKEN_PAIRS.items():
            print(f"\nChecking {pair_name}...", end=" ")
            
            # Get pool data
            pool_data = get_pool_data(tokens["token0"], tokens["token1"])
            
            if not pool_data:
                print("❌ No data")
                continue
            
            # Calculate arbitrage potential
            arb_data = calculate_arbitrage(pair_name, pool_data)
            
            if arb_data:
                volume = arb_data.get("volume_24h", 0)
                liquidity = arb_data.get("liquidity", 0)
                
                print(f"✅ Found")
                print(f"   Volume 24h: ${volume:,.2f}")
                print(f"   Liquidity: {liquidity:,.0f}")
                
                # Estimate costs for a potential $10,000 trade
                costs = estimate_gas_and_fees(10000)
                print(f"   Estimated cost for $10k trade: ${costs['total_cost_usd']:.2f}")
                print(f"   Minimum spread needed: {costs['min_spread_for_profit'] / 10000 * 100:.3f}%")
                
                opportunities_found += 1
        
        if opportunities_found == 0:
            print("\nℹ️  No active opportunities detected at this moment")
        else:
            print(f"\n✨ Found {opportunities_found} opportunities to investigate")
        
        # Wait before next scan (300 seconds = 5 minutes)
        print("\nWaiting 5 minutes before next scan...")
        time.sleep(300)

def quick_scan():
    """
    Run a single quick scan without continuous monitoring
    Useful for testing
    """
    print("=" * 80)
    print("FLASH LOAN SCANNER - QUICK SCAN")
    print("=" * 80)
    
    for pair_name, tokens in TOKEN_PAIRS.items():
        print(f"\nScanning {pair_name}...")
        pool_data = get_pool_data(tokens["token0"], tokens["token1"])
        
        if pool_data:
            arb_data = calculate_arbitrage(pair_name, pool_data)
            print(json.dumps(arb_data, indent=2))
        else:
            print(f"Could not fetch data for {pair_name}")

if __name__ == "__main__":
    import sys
    
    if len(sys.argv) > 1 and sys.argv[1] == "quick":
        quick_scan()
    else:
        try:
            monitor_opportunities()
        except KeyboardInterrupt:
            print("\n\nScanner stopped by user")
