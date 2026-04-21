using System;
using System.Collections.Generic;
using System.Text.Json.Serialization;

namespace QuantMcp.Client.Models;

public record PriceRequest
{
    [JsonPropertyName("symbol")]
    public required string Symbol { get; init; }

    [JsonPropertyName("start_date")]
    public required DateTime StartDate { get; init; }

    [JsonPropertyName("end_date")]
    public required DateTime EndDate { get; init; }
}

public record PricePoint
{
    [JsonPropertyName("date")]
    public required DateTime Date { get; init; }

    [JsonPropertyName("open")]
    public required double Open { get; init; }

    [JsonPropertyName("high")]
    public required double High { get; init; }

    [JsonPropertyName("low")]
    public required double Low { get; init; }

    [JsonPropertyName("close")]
    public required double Close { get; init; }

    [JsonPropertyName("volume")]
    public required int Volume { get; init; }
}

public record PriceResponse
{
    [JsonPropertyName("symbol")]
    public required string Symbol { get; init; }

    [JsonPropertyName("prices")]
    public required List<PricePoint> Prices { get; init; }
}
