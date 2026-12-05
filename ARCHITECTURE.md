
# NEXUS AI — System Architecture

Version: 1.0
Environment: DEMO ONLY
Strategy: Adaptive Hybrid

## 1. Project objective

NEXUS is a modular AI-assisted trading system
for monitoring and analysing financial markets
and eventually executing approved demo trades
through Weltrade MetaTrader 5.

## 2. Supported markets

- EURUSD
- GBPUSD
- XAUUSD
- BTCUSD

## 3. System modules

### A. Market Data Engine
- Receive verified market prices and candles.
- Validate timestamps and missing data.
- Monitor data freshness.
- Reject incomplete or stale market data.

### B. Hybrid Strategy Engine
- EMA 20 and EMA 50 on M15.
- EMA 50 and EMA 200 on H1.
- RSI analysis.
- MACD analysis.
- ATR volatility analysis.
- Trend, range and breakout classification.
- Produce BUY, SELL or WAIT proposals.

### C. Independent Risk Engine
- Risk per trade: 0.25%.
- Daily loss limit: 1%.
- Maximum open positions: 2.
- Maximum combined planned risk: 0.5%.
- Minimum reward/risk: 1:1.5.
- Mandatory stop-loss.
- No martingale.
- No grid trading.
- No doubling losing positions.

The risk engine can reject any strategy proposal.

### D. Secure Communication Server
- Authenticate connected components.
- Validate every incoming signal.
- Reject expired commands.
- Prevent duplicate order requests.
- Store execution and security logs.
- Keep credentials outside the public repository.

### E. MT5 Execution Bridge
- Operate through an MT5 Expert Advisor.
- Accept approved commands only.
- Verify demo-account status.
- Check symbol and volume limits.
- Apply stop-loss and take-profit.
- Report order results and errors.
- Reject commands when the emergency stop is active.

### F. Android Dashboard
- Display market signals.
- Display account balance and equity.
- Display open positions and profit/loss.
- Display risk exposure.
- Display connection health.
- Provide emergency-stop controls.

## 4. Safety rules

1. Demo trading only.
2. No execution without risk approval.
3. No execution with stale market data.
4. No execution without a valid stop-loss.
5. Reject duplicate commands.
6. Emergency stop blocks new orders.
7. Never store broker passwords or API secrets
   in GitHub source files.
8. Log all proposed, approved and rejected trades.

## 5. Trading configuration

Entry timeframe: M15
Trend timeframe: H1
Strategy: Adaptive hybrid

Risk per trade: 0.25%
Daily loss limit: 1%
Maximum positions: 2
Maximum aggregate planned risk: 0.5%
Reward/risk target: 1:1.5

## 6. Development stages

1. Architecture and security foundation.
2. Market data integration.
3. Hybrid strategy development.
4. Risk management implementation.
5. Secure backend development.
6. MT5 Expert Advisor development.
7. Android dashboard integration.
8. Backtesting and demo validation.

## 7. Deployment restrictions

The GitHub Pages website is a dashboard only.

A separate backend service is required for secure
communication and persistent processing.

A compatible Windows MT5 terminal is required
for Expert Advisor execution.

Live trading remains disabled throughout
development and initial testing.
