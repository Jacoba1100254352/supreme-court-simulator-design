package constitutionalreview.institution;

import constitutionalreview.model.EmergencyMeritsFollowThrough;
import constitutionalreview.model.ReviewCase;
import constitutionalreview.util.Values;

/** The same event-level equation is used for live feedback and fixed-history rescoring. */
public record DisruptionWeights(double reasons, double acceleration, double automatic, boolean includeLaterEvents) {
    public static final DisruptionWeights ORIGINAL = scaled(1.0, 1.0, 1.0);
    public static final DisruptionWeights ZERO = scaled(0.0, 0.0, 0.0);
    public static final DisruptionWeights NO_FOLLOW_THROUGH = new DisruptionWeights(0, 0, 0, false);

    public DisruptionWeights {
        if (!Double.isFinite(reasons + acceleration + automatic)
                || reasons < 0 || acceleration < 0 || automatic < 0) {
            throw new IllegalArgumentException("Weights must be finite and nonnegative");
        }
    }

    public static DisruptionWeights scaled(double reasons, double acceleration, double automatic) {
        return new DisruptionWeights(0.08 * reasons, 0.10 * acceleration, 0.08 * automatic, true);
    }

    public double rescore(ReviewCase matter, CourtDecision decision, EmergencyDocketRule rule) {
        if (!decision.emergencyOrder()) {
            return 0.0;
        }
        return score(matter, decision.emergencyOrderDetail(), decision.shadowRelief(),
                decision.reasonedEmergencyOrder(), decision.meritsAccelerated(), rule);
    }

    double score(ReviewCase matter, EmergencyOrder order, boolean shadowRelief,
                 boolean reasoned, boolean accelerated, EmergencyDocketRule rule) {
        double effect = matter.emergencyPressure() * 0.18
                + matter.requestedEmergencyRelief() * 0.12
                + matter.governmentNoncomplianceRisk() * 0.12
                + matter.emergencyOpportunism() * 0.14
                + (order.granted() ? 0.12 : 0.02)
                + (shadowRelief ? 0.18 : 0.0)
                + (order.granted() ? 0.06 : 0.0)
                - (reasoned ? reasons : 0.0)
                - (accelerated ? acceleration : 0.0);
        if (includeLaterEvents) {
            if (order.meritsFollowThrough() == EmergencyMeritsFollowThrough.LATER_MERITS_REVERSED) {
                effect += 0.10;
            } else if (order.meritsFollowThrough() != EmergencyMeritsFollowThrough.NONE) {
                effect -= 0.04;
            }
        }
        if (rule == EmergencyDocketRule.AUTOMATIC_MERITS_FOLLOW_UP) {
            effect -= automatic;
        }
        return Values.clamp01(effect);
    }
}
