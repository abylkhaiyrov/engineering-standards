import java.util.Optional;

public interface TeamRepository {
    Optional<Team> find(long teamId);
}
