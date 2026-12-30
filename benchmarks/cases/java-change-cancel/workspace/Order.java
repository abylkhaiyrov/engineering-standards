public record Order(long id, long customerId, Status status, long totalCents) {
    public Order withStatus(Status next) {
        return new Order(id, customerId, next, totalCents);
    }
}
