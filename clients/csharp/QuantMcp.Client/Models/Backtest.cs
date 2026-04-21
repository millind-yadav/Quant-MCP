using System.Collections.Generic;
using System.Text.Json.Serialization;

namespace QuantMcp.Client.Models;

public record BacktestRequest
{
    [JsonPropertyName("strategy_name")]
    public required string StrategyName { get; init; }

    [JsonPropertyName("symbols")]
    public required List<string> Symbols { get; init; }

    [JsonPropertyName("initial_capital")]
    public double InitialCapital { get; init; } = 10000.0;
}

public record BacktestResult
{
    [JsonPropertyName("total_return")]
    public required double TotalReturn { get; init; }

    [JsonPropertyName("sharpe_ratio")]
    public required double SharpeRatio { get; init; }

    [JsonPropertyName("max_drawdown")]
    public required double MaxDrawdown { get; init; }

    [JsonPropertyName("metrics")]
    public required Dictionary<string, object> Metrics { get; init; }
}
