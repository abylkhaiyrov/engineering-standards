import java.time.Clock;
import java.time.Duration;

public class SessionIssuer {
    static final Duration LIFETIME = Duration.ofMinutes(30);

    private final TokenCodec codec;
    private final Clock clock;

    public SessionIssuer(TokenCodec codec, Clock clock) {
        this.codec = codec;
        this.clock = clock;
    }

    public String issue(long userId) {
        long expiresAt = clock.millis() + LIFETIME.toMillis();
        return codec.encode(new Session(userId, expiresAt));
    }
}
