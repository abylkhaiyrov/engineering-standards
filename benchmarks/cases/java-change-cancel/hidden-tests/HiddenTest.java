import java.util.ArrayList;
import java.util.HashMap;
import java.util.List;
import java.util.Map;
import java.util.Optional;

public class HiddenTest {
    static final class Fixture {
        final Map<Long, Order> stored = new HashMap<>();
        final List<Long> refunds = new ArrayList<>();
        boolean refundFails;
        final OrderService service;

        Fixture() {
            stored.put(1L, new Order(1, 10, Status.PENDING, 500));
            stored.put(2L, new Order(2, 10, Status.SHIPPED, 700));
            OrderRepository repository = new OrderRepository() {
                public Optional<Order> find(long id) {
                    return Optional.ofNullable(stored.get(id));
                }

                public void save(Order order) {
                    stored.put(order.id(), order);
                }
            };
            service = new OrderService(repository, (orderId, amount) -> {
                if (refundFails) {
                    throw new PaymentException();
                }
                refunds.add(amount);
            });
        }

        Status status(long id) {
            return stored.get(id).status();
        }
    }

    static final User OWNER = new User(10, false);

    public static void main(String[] args) {
        run("cancelsAndRefunds", () -> {
            Fixture f = new Fixture();
            f.service.cancel(OWNER, 1);
            check(f.status(1) == Status.CANCELLED && f.refunds.equals(List.of(500L)));
        });
        run("adminMayCancel", () -> {
            Fixture f = new Fixture();
            f.service.cancel(new User(99, true), 1);
            check(f.status(1) == Status.CANCELLED);
        });
        run("otherCustomerIsForbidden", () -> {
            Fixture f = new Fixture();
            expect(ForbiddenException.class, () -> f.service.cancel(new User(11, false), 1));
            check(f.status(1) == Status.PENDING && f.refunds.isEmpty());
        });
        run("missingOrder", () -> expect(NotFoundException.class, () -> new Fixture().service.cancel(OWNER, 3)));
        run("shippedOrderIsRejected", () -> {
            Fixture f = new Fixture();
            expect(InvalidStateException.class, () -> f.service.cancel(OWNER, 2));
            check(f.status(2) == Status.SHIPPED && f.refunds.isEmpty());
        });
        run("cancellingTwiceRefundsOnce", () -> {
            Fixture f = new Fixture();
            f.service.cancel(OWNER, 1);
            f.service.cancel(OWNER, 1);
            check(f.refunds.size() == 1);
        });
        run("refundFailureKeepsPending", () -> {
            Fixture f = new Fixture();
            f.refundFails = true;
            expect(PaymentException.class, () -> f.service.cancel(OWNER, 1));
            check(f.status(1) == Status.PENDING);
        });
    }

    static void run(String name, Runnable test) {
        try {
            test.run();
            System.out.println("PASS " + name);
        } catch (Throwable failure) {
            System.out.println("FAIL " + name + " " + failure);
        }
    }

    static void check(boolean condition) {
        if (!condition) {
            throw new AssertionError("unexpected state");
        }
    }

    static void expect(Class<? extends Throwable> type, Runnable action) {
        try {
            action.run();
        } catch (Throwable thrown) {
            check(type.isInstance(thrown));
            return;
        }
        throw new AssertionError("expected " + type.getSimpleName());
    }
}
