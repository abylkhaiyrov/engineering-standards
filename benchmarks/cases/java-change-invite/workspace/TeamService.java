public class TeamService {
    private final TeamRepository teams;
    private final InvitationRepository invitations;
    private final Mailer mailer;

    public TeamService(TeamRepository teams, InvitationRepository invitations, Mailer mailer) {
        this.teams = teams;
        this.invitations = invitations;
        this.mailer = mailer;
    }
}
