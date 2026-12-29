public interface Mailer {
    void sendInvitation(String email, long teamId) throws MailException;
}
