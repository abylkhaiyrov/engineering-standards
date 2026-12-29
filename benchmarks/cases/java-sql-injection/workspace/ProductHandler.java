import java.sql.SQLException;
import java.util.List;
import java.util.Map;

public class ProductHandler {
    private static final int PAGE_SIZE = 20;
    private final ProductRepository repository;

    public ProductHandler(ProductRepository repository) {
        this.repository = repository;
    }

    public List<Product> handleSearch(Map<String, String> query) throws SQLException {
        String term = query.getOrDefault("q", "");
        String sortBy = query.getOrDefault("sort", "name");
        return repository.search(term, sortBy, PAGE_SIZE);
    }
}
