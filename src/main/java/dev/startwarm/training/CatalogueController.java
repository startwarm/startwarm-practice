package dev.startwarm.training;
import java.util.List;
import java.util.Map;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RestController;
@RestController
public class CatalogueController {
    public record Book(String id, String title, boolean available) {}
    @GetMapping("/books")
    public Map<String, List<Book>> books() {
        return Map.of("books", List.of(new Book("book-1", "Engineering Together", true), new Book("book-2", "Reliable Services", false)));
    }
    @GetMapping("/health")
    public Map<String, String> health() { return Map.of("status", "ok"); }
}
