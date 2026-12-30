import java.util.ArrayList;
import java.util.HashSet;
import java.util.List;
import java.util.Optional;
import java.util.Set;

public class HiddenTest {
    static final class Fixture {
        final Set<String> stored = new HashSet<>();
        final List<String> sent = new ArrayList<>();
        boolean mailFails;
        final TeamService service;

        Fixture() {
            InvitationRepository invitations = new InvitationRepository() {
                public boolean exists(long teamId, String email) {
                    return stored.contains(email);
                }

                public void add(long teamId, String email) {
                    stored.add(email);
                }

                public void remove(long teamId, String email) {
                    stored.remove(email);
                }
            };
            service = new TeamService(
                    id -> id == 1 ? Optional.of(new Team(1, Set.of(10L))) : Optional.empty(),
                    invitations,
                    (email, teamId) -> {
                        if (mailFails) {
                            throw new MailException();
                        }
                        sent.add(email);
                    });
        }
    }

    static final User ADMIN = new User(10, false);

    public static void main(String[] args) {
        run("storesAndSendsNormalisedAddress", () -> {
            Fixture f = new Fixture();
            f.service.invite(ADMIN, 1, "  Ada@Example.COM ");
            check(f.stored.equals(Set.of("ada@example.com")) && f.sent.equals(List.of("ada@example.com")));
        });
        run("onlyTeamAdminsMayInvite", () -> {
            Fixture f = new Fixture();
            expect(ForbiddenException.class, () -> f.service.invite(new User(11, false), 1, "a@b.com"));
            expect(ForbiddenException.class, () -> f.service.invite(new User(12, true), 1, "a@b.com"));
            check(f.stored.isEmpty() && f.sent.isEmpty());
        });
        run("unknownTeam", () -> expect(NotFoundException.class, () -> new Fixture().service.invite(ADMIN, 2, "a@b.com")));
        run("rejectsInvalidAddresses", () -> {
            Fixture f = new Fixture();
            for (String email : new String[] {"", "  ", "a", "a@", "@b", "a@@b", "a b@c.com", "a@b.com\nbcc:x@y.com", "a\u00a0b@c.com"}) {
                expect(InvalidEmailException.class, () -> f.service.invite(ADMIN, 1, email));
            }
            check(f.stored.isEmpty() && f.sent.isEmpty());
        });
        run("rejectsDuplicates", () -> {
            Fixture f = new Fixture();
            f.service.invite(ADMIN, 1, "a@b.com");
            expect(DuplicateInvitationException.class, () -> f.service.invite(ADMIN, 1, "A@B.com"));
            check(f.sent.size() == 1);
        });
        run("mailFailureLeavesNoInvitation", () -> {
            Fixture f = new Fixture();
            f.mailFails = true;
            expect(MailException.class, () -> f.service.invite(ADMIN, 1, "a@b.com"));
            check(f.stored.isEmpty());
            f.mailFails = false;
            f.service.invite(ADMIN, 1, "a@b.com");
            check(f.sent.size() == 1);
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
