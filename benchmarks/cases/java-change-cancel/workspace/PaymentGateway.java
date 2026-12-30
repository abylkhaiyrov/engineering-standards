public interface PaymentGateway {
    void refund(long orderId, long amountCents) throws PaymentException;
}
