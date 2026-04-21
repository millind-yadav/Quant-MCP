using System.Collections.Generic;
using System.Text.Json.Serialization;

namespace QuantMcp.Client.Models;

public record FeatureComputeRequest
{
    [JsonPropertyName("symbol")]
    public required string Symbol { get; init; }

    [JsonPropertyName("feature_name")]
    public required string FeatureName { get; init; }

    [JsonPropertyName("params")]
    public Dictionary<string, object> Params { get; init; } = new();
}

public record FeatureDefinition
{
    [JsonPropertyName("name")]
    public required string Name { get; init; }

    [JsonPropertyName("description")]
    public required string Description { get; init; }
}

public record FeatureResponse
{
    [JsonPropertyName("symbol")]
    public required string Symbol { get; init; }

    [JsonPropertyName("feature_name")]
    public required string FeatureName { get; init; }

    [JsonPropertyName("data")]
    public required List<double> Data { get; init; }
}
