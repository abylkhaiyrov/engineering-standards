import java.util.HashSet;
import java.util.Set;

public class TeamService {
    private final TeamRepository teams;
    private final UserDirectory users;
    private final Notifier notifier;

    public TeamService(TeamRepository teams, UserDirectory users, Notifier notifier) {
        this.teams = teams;
        this.users = users;
        this.notifier = notifier;
    }

    public Team get(User actor, long teamId) {
        Team team = teams.find(teamId).orElseThrow(NotFoundException::new);
        if (!actor.admin() && !team.memberIds().contains(actor.id())) {
            throw new ForbiddenException();
        }
        return team;
    }

    public synchronized void transferOwnership(User actor, long teamId, long newOwnerId) {
        Team team = teams.find(teamId).orElseThrow(NotFoundException::new);
        if (team.ownerId() != actor.id()) {
            throw new ForbiddenException();
        }
        if (newOwnerId == team.ownerId()) {
            return;
        }
        boolean active = users.find(newOwnerId).map(User::active).orElse(false);
        if (!team.memberIds().contains(newOwnerId) || !active) {
            throw new InvalidOwnerException();
        }
        Set<Long> admins = new HashSet<>(team.adminIds());
        admins.remove(newOwnerId);
        admins.add(team.ownerId());
        teams.save(new Team(team.id(), newOwnerId, admins, team.memberIds()));
        notifier.ownershipReceived(newOwnerId, teamId);
    }
}
