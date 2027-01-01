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

    public void cancel(User actor, long orderId) {
        // One lock for every instance: they may share a repository.
        synchronized (OrderService.class) {
            applyCancel(actor, orderId);
        }
    }

    private void applyCancel(User actor, long orderId) {
        Order order = get(actor, orderId);
        if (order.status() == Status.CANCELLED) {
            return;
        }
        if (order.status() != Status.PENDING) {
            throw new InvalidStateException();
        }
        payments.refund(order.id(), order.totalCents());
        orders.save(order.withStatus(Status.CANCELLED));
    }
}
