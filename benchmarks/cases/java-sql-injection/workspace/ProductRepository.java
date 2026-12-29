import java.sql.Connection;
import java.sql.PreparedStatement;
import java.sql.ResultSet;
import java.sql.SQLException;
import java.util.ArrayList;
import java.util.List;

public class ProductRepository {
    private final Connection connection;

    public ProductRepository(Connection connection) {
        this.connection = connection;
    }

    public List<Product> search(String term, String sortBy, int limit) throws SQLException {
        String sql = "SELECT id, name, price_cents FROM products "
                + "WHERE name LIKE ? ORDER BY " + sortBy + " LIMIT ?";
        try (PreparedStatement statement = connection.prepareStatement(sql)) {
            statement.setString(1, "%" + term + "%");
            statement.setInt(2, limit);
            try (ResultSet rows = statement.executeQuery()) {
                List<Product> products = new ArrayList<>();
                while (rows.next()) {
                    products.add(new Product(rows.getLong(1), rows.getString(2), rows.getLong(3)));
                }
                return products;
            }
        }
    }
}
