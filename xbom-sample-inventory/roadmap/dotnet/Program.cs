// Program.cs
using Newtonsoft.Json;
using Serilog;

Log.Logger = new LoggerConfiguration()
    .WriteTo.Console()
    .CreateLogger();

Log.Information("XBOM .NET Sample Initialized");

var payload = new { Service = "XBOM-Sample", Timestamp = DateTime.UtcNow };
string json = JsonConvert.SerializeObject(payload);
Console.WriteLine(json);
