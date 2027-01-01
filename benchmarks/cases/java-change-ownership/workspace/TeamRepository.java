import java.util.Optional;

public interface TeamRepository {
    Optional<Team> find(long teamId);

    void save(Team team);
}
