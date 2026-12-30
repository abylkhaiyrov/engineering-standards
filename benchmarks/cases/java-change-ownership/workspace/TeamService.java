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
}
