import java.sql.SQLException;
import java.util.ArrayList;
import java.util.List;

public class OrderHistoryService {
    private final OrderRepository repository;

    public OrderHistoryService(OrderRepository repository) {
        this.repository = repository;
    }

    public List<OrderSummary> history(long authenticatedCustomerId) throws SQLException {
        List<OrderSummary> summaries = new ArrayList<>();
        for (long orderId : repository.orderIds(authenticatedCustomerId)) {
            summaries.add(new OrderSummary(orderId, repository.totalCents(orderId)));
        }
        return summaries;
    }
}
