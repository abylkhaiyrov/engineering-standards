import java.util.Optional;

public interface OrderRepository {
    Optional<Order> find(long orderId);

    void save(Order order);
}
