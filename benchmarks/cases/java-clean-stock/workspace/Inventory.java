import java.util.HashMap;
import java.util.Map;
import java.util.Objects;

public class Inventory {
    private final Map<String, Integer> available = new HashMap<>();
    private final Map<String, Reservation> reservations = new HashMap<>();
    private final Map<String, Integer> held = new HashMap<>();

    public synchronized void restock(String sku, int quantity) {
        Objects.requireNonNull(sku, "sku");
        requirePositive(quantity);
        // Held units come back on release, so the limit covers them too.
        Math.addExact(Math.addExact(available(sku), held.getOrDefault(sku, 0)), quantity);
        available.merge(sku, quantity, Integer::sum);
    }

    public synchronized void reserve(String orderId, String sku, int quantity) {
        Objects.requireNonNull(orderId, "orderId");
        Objects.requireNonNull(sku, "sku");
        requirePositive(quantity);
        Reservation requested = new Reservation(sku, quantity);
        Reservation existing = reservations.get(orderId);
        if (existing != null) {
            if (existing.equals(requested)) {
                return;
            }
            throw new ConflictingReservationException(orderId);
        }
        int stock = available(sku);
        if (stock < quantity) {
            throw new OutOfStockException(sku);
        }
        available.put(sku, stock - quantity);
        held.merge(sku, quantity, Integer::sum);
        reservations.put(orderId, requested);
    }

    public synchronized void release(String orderId) {
        Reservation existing = reservations.get(orderId);
        if (existing == null) {
            return;
        }
        available.merge(existing.sku(), existing.quantity(), Integer::sum);
        held.merge(existing.sku(), -existing.quantity(), Integer::sum);
        reservations.remove(orderId);
    }

    public synchronized int available(String sku) {
        return available.getOrDefault(sku, 0);
    }

    private static void requirePositive(int quantity) {
        if (quantity <= 0) {
            throw new IllegalArgumentException("quantity must be positive");
        }
    }
}
