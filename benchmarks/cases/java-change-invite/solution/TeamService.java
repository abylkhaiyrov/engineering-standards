import java.util.Locale;
import java.util.regex.Pattern;

public class TeamService {
    private final TeamRepository teams;
    private final InvitationRepository invitations;
    private final Mailer mailer;

    public TeamService(TeamRepository teams, InvitationRepository invitations, Mailer mailer) {
        this.teams = teams;
        this.invitations = invitations;
        this.mailer = mailer;
    }

    private static final Pattern EMAIL = Pattern.compile("[^@\\s]+@[^@\\s]+", Pattern.UNICODE_CHARACTER_CLASS);

    public void invite(User actor, long teamId, String email) {
        Team team = teams.find(teamId).orElseThrow(NotFoundException::new);
        if (!team.adminIds().contains(actor.id())) {
            throw new ForbiddenException();
        }
        String address = email == null ? "" : email.strip().toLowerCase(Locale.ROOT);
        if (!EMAIL.matcher(address).matches()) {
            throw new InvalidEmailException();
        }
        // One lock for every instance: they may share a repository.
        synchronized (TeamService.class) {
            record(teamId, address);
        }
    }

    private void record(long teamId, String address) {
        if (invitations.exists(teamId, address)) {
            throw new DuplicateInvitationException();
        }
        invitations.add(teamId, address);
        try {
            mailer.sendInvitation(address, teamId);
        } catch (MailException e) {
            try {
                invitations.remove(teamId, address);
            } catch (RuntimeException rollback) {
                e.addSuppressed(rollback);
            }
            throw e;
        }
    }
}
