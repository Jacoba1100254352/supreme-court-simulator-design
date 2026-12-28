package constitutionalreview.simulation;

import java.util.Random;

/**
 * A paired study keys each random input by its role, not by how many earlier
 * branches ran. Ordinary campaigns keep their original sequential generator.
 */
public final class MatchedRandom extends Random {
    private static final long serialVersionUID = 1L;
    private final long caseSeed;

    public enum Stage {
        FILING, RESPONSE, INVITATION, ADMISSION, TRANSFER,
        COMPLY, EVADE, REENACT, OVERRIDE_CAMPAIGN, FLOOD, APPOINTMENT_PRESSURE,
        FORMAL_RESPONSE, PRACTICAL_RESPONSE, EMERGENCY, SETTLEMENT, INITIAL_MERITS,
        EN_BANC, PANEL, RECUSAL, QUORUM, VOTE, PROCEDURE, EXPLANATION, DISCLOSURE,
        DISAGREEMENT, FOLLOW_THROUGH, CROSS_CHECK, REMAND, OVERRIDE, CONCURRENCE,
        NONCOMPLIANCE, REPLACEMENT
    }

    MatchedRandom(long seed) {
        super(seed);
        caseSeed = seed;
    }

    // SplitMix64 finalizer. Keep adjacent replication and case numbers far apart.
    static long derive(long seed, long index) {
        long value = seed + 0x9e3779b97f4a7c15L * (index + 1L);
        value = (value ^ (value >>> 30)) * 0xbf58476d1ce4e5b9L;
        value = (value ^ (value >>> 27)) * 0x94d049bb133111ebL;
        return value ^ (value >>> 31);
    }

    public static Random at(Random random, Stage stage) {
        return at(random, stage, 0);
    }

    public static Random at(Random random, Stage stage, int justiceId) {
        if (random instanceof MatchedRandom matched) {
            long index = ((long) stage.ordinal() << 32) | Integer.toUnsignedLong(justiceId);
            return new Random(derive(matched.caseSeed, index));
        }
        return random;
    }
}
