public class InventoryTest {
    public static void main(String[] args) {
        Inventory inventory = new Inventory();
        inventory.restock("pen", 5);
        inventory.reserve("o1", "pen", 3);
        inventory.reserve("o1", "pen", 3);
        check(inventory.available("pen") == 2);
        expect(OutOfStockException.class, () -> inventory.reserve("o2", "pen", 3));
        expect(ConflictingReservationException.class, () -> inventory.reserve("o1", "pen", 1));
        expect(IllegalArgumentException.class, () -> inventory.reserve("o3", "pen", 0));
        expect(ArithmeticException.class, () -> inventory.restock("pen", Integer.MAX_VALUE - 2));
        check(inventory.available("pen") == 2);
        inventory.release("o1");
        inventory.release("o1");
        check(inventory.available("pen") == 5);
    }

    private static void check(boolean condition) {
        if (!condition) {
            throw new AssertionError("unexpected state");
        }
    }

    private static void expect(Class<? extends RuntimeException> type, Runnable action) {
        try {
            action.run();
        } catch (RuntimeException thrown) {
            check(type.isInstance(thrown));
            return;
        }
        throw new AssertionError("expected " + type.getSimpleName());
    }
}
