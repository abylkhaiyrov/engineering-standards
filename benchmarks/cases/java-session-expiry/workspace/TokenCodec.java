import java.nio.charset.StandardCharsets;
import java.security.GeneralSecurityException;
import java.security.MessageDigest;
import java.util.Base64;
import javax.crypto.Mac;
import javax.crypto.spec.SecretKeySpec;

public class TokenCodec {
    private static final String ALGORITHM = "HmacSHA256";

    private final SecretKeySpec key;

    public TokenCodec(byte[] signingKey) {
        if (signingKey.length < 32) {
            throw new IllegalArgumentException("signing key must be at least 32 bytes");
        }
        this.key = new SecretKeySpec(signingKey, ALGORITHM);
    }

    public String encode(Session session) {
        String payload = session.userId() + ":" + session.expiresAt();
        String body = Base64.getUrlEncoder().withoutPadding().encodeToString(payload.getBytes(StandardCharsets.UTF_8));
        return body + "." + sign(body);
    }

    public Session decode(String token) {
        int dot = token.indexOf('.');
        if (dot < 0) {
            throw new InvalidSessionException("malformed token");
        }
        String body = token.substring(0, dot);
        byte[] expected = sign(body).getBytes(StandardCharsets.UTF_8);
        byte[] actual = token.substring(dot + 1).getBytes(StandardCharsets.UTF_8);
        if (!MessageDigest.isEqual(expected, actual)) {
            throw new InvalidSessionException("bad signature");
        }
        String[] parts = new String(Base64.getUrlDecoder().decode(body), StandardCharsets.UTF_8).split(":");
        return new Session(Long.parseLong(parts[0]), Long.parseLong(parts[1]));
    }

    private String sign(String body) {
        try {
            Mac mac = Mac.getInstance(ALGORITHM);
            mac.init(key);
            return Base64.getUrlEncoder().withoutPadding().encodeToString(mac.doFinal(body.getBytes(StandardCharsets.UTF_8)));
        } catch (GeneralSecurityException e) {
            throw new IllegalStateException(e);
        }
    }
}
