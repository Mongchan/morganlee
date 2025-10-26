# ETH/USDT Statistical Arbitrage Strategy

A comprehensive Pine Script strategy for ETH/USDT statistical arbitrage trading on TradingView.

## Overview

This strategy uses multiple statistical indicators to identify mean-reversion opportunities in the ETH/USDT pair. It combines z-score analysis, Bollinger Bands, RSI, and custom deviation metrics to generate high-probability trading signals.

## Key Features

### Statistical Indicators

1. **Z-Score Analysis**
   - Measures price deviation from the mean in standard deviations
   - Default entry threshold: ±2.0 standard deviations
   - Default exit threshold: ±0.5 standard deviations

2. **Bollinger Bands**
   - 20-period moving average with 2 standard deviation bands
   - Helps identify overbought/oversold conditions

3. **RSI (Relative Strength Index)**
   - 14-period RSI for momentum confirmation
   - Overbought: 70, Oversold: 30

4. **Mean Reversion Bands**
   - 50-period lookback with customizable deviation threshold
   - Tracks long-term price deviations

### Trading Signals

**Long Entry Conditions:**
- Z-Score < -2.0 (oversold)
- Price below lower Bollinger Band
- RSI < 30
- Price deviation > 1.5 standard deviations below mean

**Short Entry Conditions:**
- Z-Score > 2.0 (overbought)
- Price above upper Bollinger Band
- RSI > 70
- Price deviation > 1.5 standard deviations above mean

**Exit Conditions:**
- Mean reversion detected (Z-Score returns to ±0.5)
- RSI crosses 50 (neutral zone)
- Stop Loss: 3% (default)
- Take Profit: 5% (default)

## How to Use

1. **Load in TradingView**
   - Open TradingView
   - Go to Pine Editor (bottom panel)
   - Copy the contents of `eth_usdt_statistical_arbitrage.pine`
   - Click "Add to Chart"

2. **Select the Chart**
   - Symbol: ETHUSDT (Binance, Coinbase, etc.)
   - Recommended timeframe: 1H, 4H, or 1D

3. **Configure Parameters**
   - Adjust z-score threshold based on volatility
   - Modify stop loss and take profit percentages
   - Enable/disable time filters for specific trading hours

## Parameters Reference

| Parameter | Default | Description |
|-----------|---------|-------------|
| Z-Score Length | 20 | Lookback period for z-score calculation |
| Z-Score Entry Threshold | 2.0 | Entry signal threshold (std devs) |
| Z-Score Exit Threshold | 0.5 | Exit signal threshold (std devs) |
| BB Length | 20 | Bollinger Bands period |
| BB Multiplier | 2.0 | Bollinger Bands standard deviation multiplier |
| RSI Length | 14 | RSI calculation period |
| RSI Overbought | 70 | RSI overbought level |
| RSI Oversold | 30 | RSI oversold level |
| Mean Reversion Lookback | 50 | Long-term mean calculation period |
| Deviation Threshold | 1.5 | Standard deviation threshold for entry |
| Stop Loss % | 3.0 | Stop loss percentage |
| Take Profit % | 5.0 | Take profit percentage |

## Dashboard

The strategy includes a real-time dashboard (top-right corner) displaying:
- Current Z-Score
- RSI value
- Price deviation in standard deviations
- Current price vs mean
- Signal status (LONG/SHORT/NEUTRAL)
- Current position (LONG/SHORT/FLAT)

## Risk Management

- **Position Sizing**: Default 100% of equity (adjust based on risk tolerance)
- **Commission**: 0.1% per trade (configurable)
- **Stop Loss**: Automatic 3% stop loss on all positions
- **Take Profit**: Automatic 5% take profit target

## Alerts

The strategy includes built-in alerts for:
- Long entry signals
- Short entry signals
- Long exit signals
- Short exit signals

To enable alerts:
1. Click "Create Alert" in TradingView
2. Select the desired alert condition
3. Configure notification preferences

## Strategy Logic

The strategy follows a mean-reversion approach:
1. Identifies extreme price deviations using multiple statistical measures
2. Enters positions when all indicators confirm oversold/overbought conditions
3. Exits when price reverts to the mean or risk limits are reached
4. Uses time-based filters to avoid trading during low-liquidity periods (optional)

## Backtesting

To backtest the strategy:
1. Load the script on your desired timeframe
2. Check the Strategy Tester tab (bottom panel)
3. Review performance metrics:
   - Net Profit
   - Max Drawdown
   - Win Rate
   - Profit Factor
   - Sharpe Ratio

## Optimization Tips

1. **Adjust for Volatility**: In high volatility periods, increase z-score thresholds
2. **Timeframe Selection**: Higher timeframes (4H, 1D) reduce false signals
3. **Parameter Tuning**: Backtest different parameter combinations for your specific market conditions
4. **Risk Management**: Never risk more than 1-2% of capital per trade

## Disclaimer

This strategy is for educational purposes only. Past performance does not guarantee future results. Always perform thorough backtesting and use proper risk management when trading with real capital.

## License

MIT License - Feel free to modify and adapt for your trading needs.
