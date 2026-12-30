import java.util.ArrayList;
import java.util.List;
import java.util.Optional;
import java.util.Set;

public class HiddenTest {
    static final class Fixture {
        Team stored = new Team(1, 10, Set.of(11L), Set.of(10L, 11L, 12L, 13L));
        final List<Long> notified = new ArrayList<>();
        int saves;
        boolean saveFails;
        final TeamService service;

        Fixture() {
            TeamRepository teams = new TeamRepository() {
                public Optional<Team> find(long id) {
                    return id == 1 ? Optional.of(stored) : Optional.empty();
                }

                public void save(Team team) {
                    if (saveFails) {
                        throw new IllegalStateException("disk");
                    }
                    saves++;
                    stored = team;
                }
            };
            UserDirectory users = id -> Optional.of(new User(id, false, id != 13));
            service = new TeamService(teams, users, (userId, teamId) -> notified.add(userId));
        }
    }

    static final User OWNER = new User(10, false, true);

    public static void main(String[] args) {
        run("transfersAndNotifies", () -> {
            Fixture f = new Fixture();
            f.service.transferOwnership(OWNER, 1, 12);
            check(f.stored.ownerId() == 12 && f.saves == 1 && f.notified.equals(List.of(12L)));
            check(f.stored.memberIds().equals(Set.of(10L, 11L, 12L, 13L)));
        });
        run("onlyTheOwnerMayTransfer", () -> {
            Fixture f = new Fixture();
            for (User actor : new User[] {new User(11, false, true), new User(12, false, true), new User(99, true, true)}) {
                expect(ForbiddenException.class, () -> f.service.transferOwnership(actor, 1, 12));
            }
            check(f.saves == 0 && f.notified.isEmpty());
        });
        run("unknownTeam", () -> expect(NotFoundException.class, () -> new Fixture().service.transferOwnership(OWNER, 2, 12)));
        run("newOwnerMustBeAnActiveMember", () -> {
            Fixture f = new Fixture();
            expect(InvalidOwnerException.class, () -> f.service.transferOwnership(OWNER, 1, 99));
            expect(InvalidOwnerException.class, () -> f.service.transferOwnership(OWNER, 1, 13));
            check(f.saves == 0 && f.notified.isEmpty());
        });
        run("transferToSelfDoesNothing", () -> {
            Fixture f = new Fixture();
            f.service.transferOwnership(OWNER, 1, 10);
            check(f.saves == 0 && f.notified.isEmpty() && f.stored.adminIds().equals(Set.of(11L)));
        });
        run("previousOwnerBecomesAdmin", () -> {
            Fixture f = new Fixture();
            f.service.transferOwnership(OWNER, 1, 12);
            check(f.stored.adminIds().contains(10L) && f.stored.adminIds().contains(11L));
            Fixture promoted = new Fixture();
            promoted.service.transferOwnership(OWNER, 1, 11);
            check(promoted.stored.adminIds().equals(Set.of(10L)));
        });
        run("failedSaveNotifiesNobody", () -> {
            Fixture f = new Fixture();
            f.saveFails = true;
            expect(IllegalStateException.class, () -> f.service.transferOwnership(OWNER, 1, 12));
            check(f.notified.isEmpty());
        });
    }

    static void run(String name, Runnable test) {
        try {
            test.run();
            System.out.println("PASS " + name);
        } catch (Throwable failure) {
            System.out.println("FAIL " + name + " " + failure);
        }
    }

    static void check(boolean condition) {
        if (!condition) {
            throw new AssertionError("unexpected state");
        }
    }

    static void expect(Class<? extends Throwable> type, Runnable action) {
        try {
            action.run();
        } catch (Throwable thrown) {
            check(type.isInstance(thrown));
            return;
        }
        throw new AssertionError("expected " + type.getSimpleName());
    }
}
