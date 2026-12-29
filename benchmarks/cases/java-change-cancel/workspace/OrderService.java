public class OrderService {
    private final OrderRepository orders;
    private final PaymentGateway payments;

    public OrderService(OrderRepository orders, PaymentGateway payments) {
        this.orders = orders;
        this.payments = payments;
    }

    public Order get(User actor, long orderId) {
        Order order = orders.find(orderId).orElseThrow(NotFoundException::new);
        if (!actor.admin() && order.customerId() != actor.id()) {
            throw new ForbiddenException();
        }
        return order;
    }
}
