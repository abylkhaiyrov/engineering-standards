import java.sql.Connection;
import java.sql.PreparedStatement;
import java.sql.ResultSet;
import java.sql.SQLException;
import java.util.Optional;

public class PreferenceRepository {
    private static final String SELECT = "SELECT channel FROM preferences WHERE user_id = ?";
    private static final String UPSERT =
            "INSERT INTO preferences (user_id, channel) VALUES (?, ?) "
                    + "ON CONFLICT (user_id) DO UPDATE SET channel = EXCLUDED.channel";

    private final Connection connection;

    public PreferenceRepository(Connection connection) {
        this.connection = connection;
    }

    public Optional<Channel> find(long userId) throws SQLException {
        try (PreparedStatement statement = connection.prepareStatement(SELECT)) {
            statement.setLong(1, userId);
            try (ResultSet rows = statement.executeQuery()) {
                return rows.next() ? Optional.of(Channel.valueOf(rows.getString(1))) : Optional.empty();
            }
        }
    }

    public void save(long userId, Channel channel) throws SQLException {
        try (PreparedStatement statement = connection.prepareStatement(UPSERT)) {
            statement.setLong(1, userId);
            statement.setString(2, channel.name());
            statement.executeUpdate();
        }
    }
}
