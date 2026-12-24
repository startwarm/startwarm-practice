var builder = WebApplication.CreateBuilder(args);
var app = builder.Build();
app.MapGet("/health", () => Results.Ok(new { status = "ok" }));
app.MapGet("/books", () => Results.Ok(new { books = new[] {
    new Book("book-1", "Engineering Together", true), new Book("book-2", "Reliable Services", false)
} }));
app.Run();
public record Book(string Id, string Title, bool Available);
public partial class Program { }
