public class OutOfStockException extends RuntimeException {
    public OutOfStockException(String sku) {
        super("not enough stock for " + sku);
    }
}
