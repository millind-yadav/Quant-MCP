# MCP Tool Schema Reference

Overview of the tools exposed by the server.

1. **get_prices**
   - Inputs: symbol, date range
   - Returns: list of prices

2. **compute_feature**
   - Inputs: symbol, feature_name, parameters
   - Returns: calculated time-series data

3. **run_backtest**
   - Inputs: strategy, symbols
   - Returns: risk metrics

4. **describe_schema**
   - Inputs: none
   - Returns: table definitions
