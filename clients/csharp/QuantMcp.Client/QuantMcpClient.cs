using System;
using System.Net.Http;
using System.Text.Json;
using System.Threading;
using System.Threading.Tasks;
using System.Collections.Generic;
using QuantMcp.Client.Models;

namespace QuantMcp.Client;

public class QuantMcpClient
{
    private readonly HttpClient _httpClient;
    
    public QuantMcpClient(HttpClient httpClient)
    {
        _httpClient = httpClient;
    }

    public async Task<PriceResponse> GetPricesAsync(PriceRequest request, CancellationToken ct = default)
    {
        throw new NotImplementedException();
    }

    public async Task<FeatureResponse> ComputeFeatureAsync(FeatureComputeRequest request, CancellationToken ct = default)
    {
        throw new NotImplementedException();
    }

    public async Task<SchemaResponse> DescribeSchemaAsync(CancellationToken ct = default)
    {
        throw new NotImplementedException();
    }

    public async Task<BacktestResult> RunBacktestAsync(BacktestRequest request, CancellationToken ct = default)
    {
        throw new NotImplementedException();
    }
}
