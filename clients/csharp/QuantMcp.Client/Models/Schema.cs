using System.Collections.Generic;
using System.Text.Json.Serialization;

namespace QuantMcp.Client.Models;

public record TableSchema
{
    [JsonPropertyName("table_name")]
    public required string TableName { get; init; }

    [JsonPropertyName("columns")]
    public required List<string> Columns { get; init; }
}

public record SchemaResponse
{
    [JsonPropertyName("tables")]
    public required List<TableSchema> Tables { get; init; }

    [JsonPropertyName("version")]
    public string? Version { get; init; }
}
