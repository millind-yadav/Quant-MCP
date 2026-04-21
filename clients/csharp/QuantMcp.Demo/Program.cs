using System;
using System.Net.Http;
using System.Threading.Tasks;
using QuantMcp.Client;
using QuantMcp.Client.Models;

namespace QuantMcp.Demo;

class Program
{
    static async Task Main(string[] args)
    {
        Console.WriteLine("Quant-MCP C# Demo");
        var httpClient = new HttpClient { BaseAddress = new Uri("http://localhost:8000") };
        var client = new QuantMcpClient(httpClient);

        try 
        {
            var request = new PriceRequest 
            { 
                Symbol = "AAPL", 
                StartDate = DateTime.UtcNow.AddDays(-30), 
                EndDate = DateTime.UtcNow 
            };
            var result = await client.GetPricesAsync(request);
            Console.WriteLine($"Got {result.Prices.Count} prices for {result.Symbol}");
        }
        catch (NotImplementedException)
        {
            Console.WriteLine("GetPricesAsync is currently a placeholder.");
        }
    }
}
