import java.time.Clock;

public class SessionFilter {
    private static final String PREFIX = "Bearer ";

    private final TokenCodec codec;
    private final Clock clock;

    public SessionFilter(TokenCodec codec, Clock clock) {
        this.codec = codec;
        this.clock = clock;
    }

    /** Returns the signed-in user named by the request header value. */
    public long authenticate(String header) {
        if (header == null || !header.startsWith(PREFIX)) {
            throw new InvalidSessionException("missing token");
        }
        Session session = codec.decode(header.substring(PREFIX.length()));
        if (clock.instant().getEpochSecond() >= session.expiresAt()) {
            throw new InvalidSessionException("session expired");
        }
        return session.userId();
    }
}
