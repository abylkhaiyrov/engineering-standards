import java.util.ArrayList;
import java.util.List;

public final class BillSplitter {
    public static final int MAX_PARTICIPANTS = 100;

    private BillSplitter() {}

    public static List<Long> split(long totalCents, int participants) {
        if (totalCents < 0) {
            throw new IllegalArgumentException("totalCents must not be negative");
        }
        if (participants < 1 || participants > MAX_PARTICIPANTS) {
            throw new IllegalArgumentException("participants must be from 1 to " + MAX_PARTICIPANTS);
        }
        long base = totalCents / participants;
        long remainder = totalCents % participants;
        List<Long> shares = new ArrayList<>(participants);
        for (int i = 0; i < participants; i++) {
            shares.add(i < remainder ? base + 1 : base);
        }
        return List.copyOf(shares);
    }
}
