using System.Net;
using System.Text.Json;
using Microsoft.AspNetCore.Mvc.Testing;
using Xunit;
public class CatalogueTests : IClassFixture<WebApplicationFactory<Program>> {
    private readonly HttpClient client;
    public CatalogueTests(WebApplicationFactory<Program> factory) { client = factory.CreateClient(); }
    [Fact] public async Task CatalogueHasStableContract() {
        var response = await client.GetAsync("/books"); Assert.Equal(HttpStatusCode.OK, response.StatusCode);
        var body = JsonDocument.Parse(await response.Content.ReadAsStringAsync());
        Assert.Equal(2, body.RootElement.GetProperty("books").GetArrayLength());
        Assert.Equal("book-1", body.RootElement.GetProperty("books")[0].GetProperty("id").GetString());
    }
    [Fact] public async Task MissingRouteIs404() { Assert.Equal(HttpStatusCode.NotFound, (await client.GetAsync("/missing")).StatusCode); }
}
