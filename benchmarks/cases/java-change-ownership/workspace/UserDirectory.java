import java.util.Optional;

public interface UserDirectory {
    Optional<User> find(long userId);
}
