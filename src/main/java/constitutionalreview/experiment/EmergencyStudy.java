package constitutionalreview.experiment;

import constitutionalreview.importer.LegislativeOutputImporter;
import constitutionalreview.institution.CourtDecision;
import constitutionalreview.institution.DisruptionWeights;
import constitutionalreview.institution.EmergencyDocketRule;
import constitutionalreview.model.ReviewCase;
import constitutionalreview.simulation.Scenario;
import constitutionalreview.simulation.ScenarioCatalog;
import constitutionalreview.simulation.Simulator;
import constitutionalreview.simulation.WorldSpec;

import java.io.BufferedWriter;
import java.io.IOException;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.ArrayList;
import java.util.Collections;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;

import static constitutionalreview.institution.EmergencyDocketRule.*;

/** Paired U.S. emergency-rule diagnostics. One output block is one whole simulated court history. */
public final class EmergencyStudy {
    private static final int RUNS = 60;
    private static final int MATTERS = 48;
    private static final String CURRENT = "current-us-like";
    private static final List<Arm> ARMS = List.of(
            new Arm("current", CURRENT, OPEN_EMERGENCY, false),
            new Arm("writing_only", CURRENT, OPEN_EMERGENCY, true),
            new Arm("written_rule", CURRENT, MANDATORY_WRITTEN_REASONING, false),
            new Arm("automatic_rule", CURRENT, AUTOMATIC_MERITS_FOLLOW_UP, false),
            new Arm("restraint_rule", CURRENT, NO_RELIEF_WITHOUT_MERITS, false),
            new Arm("written_package", "mandatory-written-emergency-reasoning", MANDATORY_WRITTEN_REASONING, false),
            new Arm("automatic_package", "automatic-merits-follow-up", AUTOMATIC_MERITS_FOLLOW_UP, false),
            new Arm("restraint_package", "emergency-restraint-court", NO_RELIEF_WITHOUT_MERITS, false)
    );

    private EmergencyStudy() {}

    private record Arm(String key, String source, EmergencyDocketRule rule, boolean writingOnly) {
        Scenario scenario(DisruptionWeights weights) {
            return ScenarioCatalog.emergencyStudyScenario(source, key, rule, writingOnly, weights);
        }

        // Only a coefficient multiplying an always-absent indicator may reuse a history.
        DisruptionWeights active(DisruptionWeights weights) {
            boolean open = rule == OPEN_EMERGENCY;
            return new DisruptionWeights(
                    open && !writingOnly ? 0 : weights.reasons(),
                    open ? 0 : weights.acceleration(),
                    rule == AUTOMATIC_MERITS_FOLLOW_UP ? weights.automatic() : 0,
                    weights.includeLaterEvents());
        }
    }

    private record Setting(String key, DisruptionWeights weights) {
        static Setting of(int reasons, int acceleration, int automatic) {
            return new Setting(reasons + "_" + acceleration + "_" + automatic,
                    DisruptionWeights.scaled(reasons / 10.0, acceleration / 10.0, automatic / 10.0));
        }
    }

    private static List<Setting> grid() {
        List<Setting> settings = new ArrayList<>();
        int[] levels = {0, 5, 10};
        for (int r : levels) {
            for (int a : levels) {
                for (int f : levels) {
                    settings.add(Setting.of(r, a, f));
                }
            }
        }
        for (int i = 1; i < 10; i++) {
            if (i != 5) settings.add(Setting.of(i, i, i));
        }
        settings.add(new Setting("no_later", DisruptionWeights.NO_FOLLOW_THROUGH));
        return settings;
    }

    private static final List<Setting> SETTINGS = grid();

    private static final class History {
        private int cases, requests, relief, accelerated, triggered, reasons, explanations, reviewed, both;
        private int requestRelief, requestAccelerated, requestReasons, requestReviewed, requestTriggered;
        private int affirmed, reversed, laterCert, deferred, shadow, claimants, noncompliance;
        private int invalidations, disagreements, requestBoth, requestClaimants, requestNoncompliance;
        private double success, equalStaySuccess, protection, compliance, cost, disruption;
        private double requestDisruption, requestCost, requestSuccess, requestCompliance, requestProtection;
        private final double[] fixed = new double[SETTINGS.size()];

        void add(Arm arm, boolean original, ReviewCase matter, CourtDecision decision) {
            boolean eligible = switch (matter.emergencyApplication().reliefRequested()) {
                case STAY, INJUNCTION, VACATUR -> true;
                default -> false;
            };
            boolean granted = decision.emergencyOrderDetail().granted();
            if (granted != decision.temporaryStay() || (granted && !decision.emergencyOrder())
                    || (decision.shadowRelief() && !granted)) {
                throw new IllegalStateException("Emergency stage and relief disagree");
            }
            cases++;
            relief += granted ? 1 : 0;
            accelerated += decision.meritsAccelerated() ? 1 : 0;
            both += granted && decision.meritsAccelerated() ? 1 : 0;
            triggered += decision.emergencyOrder() ? 1 : 0;
            reviewed += decision.meritsReview() ? 1 : 0;
            invalidations += decision.invalidated() ? 1 : 0;
            disagreements += decision.emergencyOrderDetail().publicDisagreementCount() > 0 ? 1 : 0;
            reasons += decision.reasonedEmergencyOrder() ? 1 : 0;
            explanations += decision.emergencyOrderDetail().explanationProvided() ? 1 : 0;
            shadow += decision.shadowRelief() ? 1 : 0;
            switch (decision.emergencyOrderDetail().meritsFollowThrough()) {
                case LATER_MERITS_AFFIRMED -> affirmed++;
                case LATER_MERITS_REVERSED -> reversed++;
                case LATER_CERT_GRANTED -> laterCert++;
                case DEFERRED_TO_ORAL_ARGUMENT -> deferred++;
                case NONE -> { }
                default -> throw new IllegalStateException("Unclassified follow-through event");
            }
            disruption += decision.emergencyDownstreamEffect();
            claimants += decision.rightsClaimantCase() ? 1 : 0;
            success += decision.rightsClaimantSuccess();
            equalStaySuccess += decision.rightsClaimantCase() && granted ? 1.0 : decision.rightsClaimantSuccess();
            protection += decision.rightsProtection();
            compliance += decision.lowerCourtCompliance();
            noncompliance += decision.governmentNoncompliance() ? 1 : 0;
            cost += decision.administrativeCost();
            if (eligible) {
                requests++;
                requestRelief += granted ? 1 : 0;
                requestAccelerated += decision.meritsAccelerated() ? 1 : 0;
                requestReasons += decision.reasonedEmergencyOrder() ? 1 : 0;
                requestReviewed += decision.meritsReview() ? 1 : 0;
                requestTriggered += decision.emergencyOrder() ? 1 : 0;
                requestBoth += granted && decision.meritsAccelerated() ? 1 : 0;
                requestClaimants += decision.rightsClaimantCase() ? 1 : 0;
                requestNoncompliance += decision.governmentNoncompliance() ? 1 : 0;
                requestCompliance += decision.lowerCourtCompliance();
                requestProtection += decision.rightsProtection();
                requestDisruption += decision.emergencyDownstreamEffect();
                requestCost += decision.administrativeCost();
                requestSuccess += decision.rightsClaimantSuccess();
            }
            if (original && decision.emergencyOrder()) {
                for (int i = 0; i < SETTINGS.size(); i++) {
                    fixed[i] += SETTINGS.get(i).weights().rescore(matter, decision, arm.rule());
                }
            }
        }

        static final String FIELDS = "cases,requests,relief,accelerated,both,triggered,reasons,explanations,reviewed,"
                + "requestRelief,requestAccelerated,requestReasons,requestReviewed,requestTriggered,"
                + "affirmed,reversed,laterCert,deferred,shadow,claimants,noncompliance,success,equalStaySuccess,"
                + "protection,compliance,cost,disruption,requestDisruption,requestCost,requestSuccess,"
                + "invalidations,disagreements,requestBoth,requestClaimants,requestNoncompliance,"
                + "requestCompliance,requestProtection";

        String values() {
            return cases + "," + requests + "," + relief + "," + accelerated + "," + both + "," + triggered
                    + "," + reasons + "," + explanations + "," + reviewed + "," + requestRelief
                    + "," + requestAccelerated + "," + requestReasons + "," + requestReviewed + "," + requestTriggered
                    + "," + affirmed + "," + reversed + "," + laterCert + "," + deferred + "," + shadow
                    + "," + claimants + "," + noncompliance + "," + success + "," + equalStaySuccess
                    + "," + protection + "," + compliance + "," + cost + "," + disruption
                    + "," + requestDisruption + "," + requestCost + "," + requestSuccess
                    + "," + invalidations + "," + disagreements + "," + requestBoth + "," + requestClaimants
                    + "," + requestNoncompliance + "," + requestCompliance + "," + requestProtection;
        }
    }

    private record PathSpec(Arm arm, DisruptionWeights weights) {
        boolean original() {
            return weights.equals(arm.active(DisruptionWeights.ORIGINAL));
        }
    }

    private static void checkControls(Simulator simulator, WorldSpec spec, long seed) {
        List<Scenario> original = ARMS.stream().map(arm -> arm.scenario(DisruptionWeights.ORIGINAL)).toList();
        List<Scenario> permutation = new ArrayList<>(original);
        Collections.reverse(permutation);
        permutation.add(original.getFirst());
        var reference = simulator.comparePaired(original, spec, RUNS, seed);
        var permuted = simulator.comparePaired(permutation, spec, RUNS, seed);
        var sameSlot = simulator.comparePaired(List.of(original.getFirst()), spec, RUNS, seed);
        if (!reference.equals(permuted.subList(0, original.size()).reversed())
                || !permuted.getLast().equals(permuted.get(original.size() - 1))
                || !reference.getFirst().equals(sameSlot.getFirst())) {
            throw new IllegalStateException("Paired negative control failed");
        }
    }

    private static void writeBlock(BufferedWriter scores, BufferedWriter details, Map<PathSpec, Integer> slots,
                                   History[] histories, String prefix) throws IOException {
        for (Arm arm : ARMS) {
            History reference = histories[slots.get(new PathSpec(arm, arm.active(DisruptionWeights.ORIGINAL)))];
            String start = prefix + arm.key() + ",";
            for (int i = 0; i < SETTINGS.size(); i++) {
                Setting setting = SETTINGS.get(i);
                DisruptionWeights weights = setting.weights();
                History history = histories[slots.get(new PathSpec(arm, arm.active(weights)))];
                if (history.cases != MATTERS || history.requests != histories[0].requests
                        || history.claimants != histories[0].claimants) {
                    throw new IllegalStateException("Paired pretreatment denominator changed");
                }
                if (weights.equals(DisruptionWeights.ORIGINAL) && history.disruption != reference.fixed[i]) {
                    throw new IllegalStateException("Full-credit fixed score failed to replay");
                }
                scores.write(start + setting.key() + "," + reference.fixed[i] + "," + history.disruption + "\n");
                if (weights.equals(DisruptionWeights.ORIGINAL) || weights.equals(DisruptionWeights.ZERO)
                        || weights.equals(DisruptionWeights.NO_FOLLOW_THROUGH)) {
                    details.write(start + setting.key() + "," + history.values() + "\n");
                }
            }
        }
    }

    public static void main(String[] args) throws IOException {
        var profile = LegislativeOutputImporter.importCsv(Path.of(args[0]));
        var environments = MechanismAblationRunner.selectedCases(MATTERS, profile);
        Path output = Files.createDirectories(Path.of(args[1]));
        int seeds = Integer.parseInt(args[2]);
        Map<PathSpec, Integer> slots = new LinkedHashMap<>();
        for (Arm arm : ARMS) {
            for (Setting setting : SETTINGS) {
                slots.putIfAbsent(new PathSpec(arm, arm.active(setting.weights())), slots.size());
            }
        }
        List<PathSpec> paths = List.copyOf(slots.keySet());
        var scenarios = paths.stream().map(path -> path.arm().scenario(path.weights())).toList();
        Simulator simulator = new Simulator();
        try (var scores = Files.newBufferedWriter(output.resolve("scores.csv"));
             var details = Files.newBufferedWriter(output.resolve("histories.csv"))) {
            String header = "seed,environment,weight,run,arm,setting,";
            scores.write(header + "fixed,live\n");
            details.write(header + History.FIELDS + "\n");
            for (int k = 0; k < seeds; k++) {
                long seed = 20260501L + 10000019L * k;
                for (int e = 0; e < environments.size(); e++) {
                    var environment = environments.get(e);
                    long streamSeed = seed + 10003L * e;
                    checkControls(simulator, environment.worldSpec(), streamSeed);
                    History[][] histories = new History[RUNS][paths.size()];
                    for (History[] row : histories) {
                        for (int i = 0; i < row.length; i++) row[i] = new History();
                    }
                    simulator.observePaired(scenarios, environment.worldSpec(), RUNS, streamSeed,
                            (run, slot, matter, decision) -> {
                                PathSpec path = paths.get(slot);
                                histories[run][slot].add(path.arm(), path.original(), matter, decision);
                            });
                    String prefix = seed + "," + environment.key() + "," + environment.weight() + ",";
                    for (int run = 0; run < RUNS; run++) {
                        writeBlock(scores, details, slots, histories[run], prefix + run + ",");
                    }
                }
                System.out.println("Paired blocks and controls passed for seed " + seed);
            }
        }
    }
}
