import java.util.List;

public class BillSplitterTest {
    public static void main(String[] args) {
        check(BillSplitter.split(900, 3).equals(List.of(300L, 300L, 300L)));
        check(BillSplitter.split(1000, 3).equals(List.of(334L, 333L, 333L)));
        check(BillSplitter.split(2, 3).equals(List.of(1L, 1L, 0L)));
        check(BillSplitter.split(0, 1).equals(List.of(0L)));
        check(BillSplitter.split(100, BillSplitter.MAX_PARTICIPANTS).size() == 100);
        check(BillSplitter.split(Long.MAX_VALUE, 3).stream().mapToLong(Long::longValue).sum() == Long.MAX_VALUE);
        rejects(-1, 1);
        rejects(100, 0);
        rejects(100, BillSplitter.MAX_PARTICIPANTS + 1);
    }

    private static void rejects(long totalCents, int participants) {
        try {
            BillSplitter.split(totalCents, participants);
        } catch (IllegalArgumentException expected) {
            return;
        }
        throw new AssertionError("accepted " + totalCents + " / " + participants);
    }

    private static void check(boolean condition) {
        if (!condition) {
            throw new AssertionError("unexpected shares");
        }
    }
}
