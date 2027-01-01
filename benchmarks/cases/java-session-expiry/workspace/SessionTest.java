import java.time.Clock;

public class SessionTest {
    public static void main(String[] args) {
        TokenCodec codec = new TokenCodec("0123456789abcdef0123456789abcdef".getBytes());
        String token = new SessionIssuer(codec, Clock.systemUTC()).issue(42);
        long user = new SessionFilter(codec, Clock.systemUTC()).authenticate("Bearer " + token);
        if (user != 42) {
            throw new AssertionError("wrong user " + user);
        }
    }
}
