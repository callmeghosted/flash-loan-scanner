// SPDX-License-Identifier: MIT
pragma solidity ^0.8.0;

/**
 * Flash Loan Liquidator Contract
 * 
 * This contract executes liquidations using Aave flash loans
 * No capital required - profits come from liquidation rewards
 */

interface IFlashLoanReceiver {
    function executeOperation(
        address asset,
        uint256 amount,
        uint256 premium,
        address initiator,
        bytes calldata params
    ) external returns (bool);
}

interface ILendingPool {
    function flashLoan(
        address receiverAddress,
        address token,
        uint256 amount,
        bytes calldata params
    ) external;
}

interface ILendingPoolCollateral {
    function liquidationCall(
        address collateral,
        address reserve,
        address user,
        uint256 purchaseAmount,
        bool receiveAToken
    ) external;
}

interface IERC20 {
    function balanceOf(address account) external view returns (uint256);
    function transfer(address recipient, uint256 amount) external returns (bool);
    function approve(address spender, uint256 amount) external returns (bool);
    function transferFrom(address sender, address recipient, uint256 amount) external returns (bool);
}

contract FlashLoanLiquidator is IFlashLoanReceiver {
    
    address public constant AAVE_LENDING_POOL = 0x794a61358D6845594F94dc1DB02A252b5b4814aD; // Arbitrum
    address public owner;
    
    event LiquidationExecuted(
        address indexed user,
        address indexed collateral,
        address indexed reserve,
        uint256 debtAmount,
        uint256 profit
    );
    
    constructor() {
        owner = msg.sender;
    }
    
    /**
     * Execute liquidation using flash loan
     * 
     * Steps:
     * 1. Take flash loan of the debt amount
     * 2. Use loan to repay user's debt
     * 3. Receive collateral as reward
     * 4. Repay flash loan + fee
     * 5. Keep profit
     */
    function liquidateWithFlashLoan(
        address collateral,        // Collateral being liquidated (e.g., ETH)
        address reserve,           // Token being borrowed (e.g., USDC)
        address user,              // User to liquidate
        uint256 debtAmount         // Amount of debt to repay
    ) external {
        require(msg.sender == owner, "Only owner");
        
        // Encode the liquidation data
        bytes memory params = abi.encode(
            collateral,
            reserve,
            user,
            debtAmount
        );
        
        // Initiate flash loan
        ILendingPool(AAVE_LENDING_POOL).flashLoan(
            address(this),
            reserve,
            debtAmount,
            params
        );
    }
    
    /**
     * Callback function called by Aave after flash loan is disbursed
     * This is where the actual liquidation happens
     */
    function executeOperation(
        address asset,
        uint256 amount,
        uint256 premium,
        address initiator,
        bytes calldata params
    ) external override returns (bool) {
        require(msg.sender == AAVE_LENDING_POOL, "Unauthorized");
        
        // Decode parameters
        (
            address collateral,
            address reserve,
            address user,
            uint256 debtAmount
        ) = abi.decode(params, (address, address, address, uint256));
        
        // Step 1: Approve the lending pool to spend the borrowed amount
        IERC20(asset).approve(AAVE_LENDING_POOL, debtAmount);
        
        // Step 2: Execute liquidation call
        // This repays the user's debt and transfers collateral to us
        ILendingPoolCollateral(AAVE_LENDING_POOL).liquidationCall(
            collateral,
            reserve,
            user,
            debtAmount,
            false // Don't receive aToken
        );
        
        // Step 3: Calculate what we need to repay
        uint256 amountOwed = amount + premium;
        
        // Step 4: Swap collateral to reserve token if needed
        // In production, use a DEX like Uniswap here
        // For testnet, this is simplified
        
        // Step 5: Repay the flash loan
        IERC20(asset).approve(AAVE_LENDING_POOL, amountOwed);
        
        // Calculate profit
        uint256 collateralBalance = IERC20(collateral).balanceOf(address(this));
        uint256 profit = collateralBalance > 0 ? collateralBalance : 0;
        
        emit LiquidationExecuted(
            user,
            collateral,
            reserve,
            debtAmount,
            profit
        );
        
        return true;
    }
    
    /**
     * Withdraw profits
     */
    function withdrawProfits(address token) external {
        require(msg.sender == owner, "Only owner");
        
        uint256 balance = IERC20(token).balanceOf(address(this));
        require(balance > 0, "No balance to withdraw");
        
        IERC20(token).transfer(owner, balance);
    }
    
    /**
     * Emergency withdraw
     */
    function emergencyWithdraw(address token) external {
        require(msg.sender == owner, "Only owner");
        
        uint256 balance = IERC20(token).balanceOf(address(this));
        if (balance > 0) {
            IERC20(token).transfer(owner, balance);
        }
    }
    
    // Allow contract to receive ETH
    receive() external payable {}
}
