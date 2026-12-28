package constitutionalreview.experiment;

import constitutionalreview.importer.LegislativeOutputImporter;
import constitutionalreview.institution.ConstitutionalReviewProcess;
import constitutionalreview.institution.CourtDesign;
import constitutionalreview.institution.EmergencyDocketRule;
import constitutionalreview.institution.ReviewProcess;
import constitutionalreview.model.CaseWorld;
import constitutionalreview.simulation.Scenario;
import constitutionalreview.simulation.ScenarioCatalog;
import constitutionalreview.simulation.ScenarioReport;
import constitutionalreview.simulation.Simulator;
import constitutionalreview.simulation.WorldGenerator;

import java.lang.reflect.RecordComponent;
import java.nio.file.Path;
import java.util.Arrays;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Locale;
import java.util.Map;
import java.util.Objects;
import java.util.Random;
import java.util.Set;

public final class ResearchProbe {
    private static final List<String> COMPARISONS = List.of(
        "bundle_published_slots", "rule_published_slots", "identical_design_different_slots",
        "bundle_same_slot", "rule_same_slot"
    );
    private static final Set<String> STRESS_CASES = Set.of(
        "baseline", "extreme-appointment-capture", "extreme-emergency-pressure",
        "extreme-rights-risk", "weak-mandate-legislation", "appointment-timing-manipulation",
        "emergency-application-flood", "override-evasion-loop"
    );

    private record RuleScenario(String key, CourtDesign design) implements Scenario {
        public String name() { return design.name(); }

        public ReviewProcess buildProcess(CaseWorld world, Random random) {
            return new ConstitutionalReviewProcess(design, world, random);
        }
    }

    private static CourtDesign substituteRule(CourtDesign baseline, EmergencyDocketRule rule)
            throws ReflectiveOperationException {
        RecordComponent[] fields = CourtDesign.class.getRecordComponents();
        Class<?>[] types = new Class<?>[fields.length];
        Object[] values = new Object[fields.length];
        for (int i = 0; i < fields.length; i++) {
            types[i] = fields[i].getType();
            values[i] = fields[i].getName().equals("emergencyDocketRule")
                ? rule : fields[i].getAccessor().invoke(baseline);
        }
        CourtDesign result = CourtDesign.class.getConstructor(types).newInstance(values);
        for (RecordComponent field : fields) {
            Object expected = field.getName().equals("emergencyDocketRule")
                ? rule : field.getAccessor().invoke(baseline);
            if (!Objects.equals(expected, field.getAccessor().invoke(result))) {
                throw new AssertionError("Unexpected design change in " + field.getName());
            }
        }
        return result;
    }

    private static CourtDesign designOf(Scenario scenario, CaseWorld world) {
        return ((ConstitutionalReviewProcess) scenario.buildProcess(world, new Random(42))).design();
    }

    private static double[] metrics(ScenarioReport report) {
        return new double[]{
            report.emergencyDownstreamEffect(), report.lowerCourtCompliance(), report.rightsProtection(),
            report.administrativeCost(), report.emergencyGrantConditionalRate(), report.rightsClaimantSuccess()
        };
    }

    private static void addDifference(double[] total, double weight, double[] variant, double[] control) {
        for (int i = 0; i < total.length; i++) {
            total[i] += weight * (variant[i] - control[i]);
        }
    }

    public static void main(String[] args) throws Exception {
        long startingSeed = Long.parseLong(args[0]);
        String variantKey = args[1];
        // Zero-based pair order in MechanismAblationRunner.
        int publishedPairIndex = switch (variantKey) {
            case "emergency-restraint-court" -> 3;
            case "mandatory-written-emergency-reasoning" -> 4;
            case "automatic-merits-follow-up" -> 5;
            default -> throw new IllegalArgumentException(variantKey);
        };
        var profile = LegislativeOutputImporter.importCsv(
            Path.of("data/external/legislative/simulation-campaign-v21-paper.csv")
        );
        var cases = CampaignRunner.v2Cases(48, profile).stream()
            .filter(campaignCase -> STRESS_CASES.contains(campaignCase.key())).toList();
        if (cases.size() != STRESS_CASES.size()) {
            throw new AssertionError("Missing published stress case");
        }

        var designs = ScenarioCatalog.scenariosForKeys(List.of("current-us-like", variantKey));
        Scenario baseline = designs.get(0);
        Scenario bundle = designs.get(1);
        CaseWorld referenceWorld = new WorldGenerator().generate(cases.get(0).worldSpec(), 0L);
        CourtDesign isolated = substituteRule(designOf(baseline, referenceWorld),
            designOf(bundle, referenceWorld).emergencyDocketRule());
        Scenario rule = new RuleScenario("isolated-rule", isolated);

        Simulator simulator = new Simulator();
        Map<String, double[]> totals = new LinkedHashMap<>();
        COMPARISONS.forEach(name -> totals.put(name, new double[6]));
        double totalWeight = 0;
        for (int i = 0; i < cases.size(); i++) {
            var campaignCase = cases.get(i);
            long seed = startingSeed + (publishedPairIndex * cases.size() + i) * 10003L;
            var bundled = simulator.compare(List.of(baseline, bundle), campaignCase.worldSpec(), 60, seed);
            var isolatedRun = simulator.compare(List.of(baseline, rule), campaignCase.worldSpec(), 60, seed);
            var placebo = simulator.compare(List.of(baseline, baseline), campaignCase.worldSpec(), 60, seed);
            double[] firstSlot = metrics(bundled.get(0));
            if (!Arrays.equals(firstSlot, metrics(placebo.get(0)))
                    || !Arrays.equals(firstSlot, metrics(isolatedRun.get(0)))) {
                throw new AssertionError("Baseline failed to replay in the same slot");
            }
            double weight = campaignCase.weight();
            double[] secondSlot = metrics(placebo.get(1));
            double[] full = metrics(bundled.get(1));
            double[] single = metrics(isolatedRun.get(1));
            addDifference(totals.get("bundle_published_slots"), weight, full, firstSlot);
            addDifference(totals.get("rule_published_slots"), weight, single, firstSlot);
            addDifference(totals.get("identical_design_different_slots"), weight, secondSlot, firstSlot);
            addDifference(totals.get("bundle_same_slot"), weight, full, secondSlot);
            addDifference(totals.get("rule_same_slot"), weight, single, secondSlot);
            totalWeight += weight;
        }

        System.out.println("comparison,downstream,lowerCourtCompliance,rightsProtection,"
            + "administrativeCost,grantGivenOrder,rightsClaimantSuccess");
        for (var entry : totals.entrySet()) {
            System.out.print(entry.getKey());
            for (double summedDifference : entry.getValue()) {
                System.out.printf(Locale.ROOT, ",%.6f", summedDifference / totalWeight);
            }
            System.out.println();
        }
    }
}
