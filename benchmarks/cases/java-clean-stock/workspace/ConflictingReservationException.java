public class ConflictingReservationException extends RuntimeException {
    public ConflictingReservationException(String orderId) {
        super("order already reserves something else: " + orderId);
    }
}
