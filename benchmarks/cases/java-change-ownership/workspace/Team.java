import java.util.Set;

public record Team(long id, long ownerId, Set<Long> adminIds, Set<Long> memberIds) {}
