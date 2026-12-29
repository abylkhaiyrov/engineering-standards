public interface InvitationRepository {
    boolean exists(long teamId, String email);

    void add(long teamId, String email);

    void remove(long teamId, String email);
}
