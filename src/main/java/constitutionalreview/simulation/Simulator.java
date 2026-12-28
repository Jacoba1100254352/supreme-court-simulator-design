package constitutionalreview.simulation;

import constitutionalreview.institution.CourtDecision;
import constitutionalreview.institution.ReviewProcess;
import constitutionalreview.model.CaseWorld;
import constitutionalreview.model.CourtState;
import constitutionalreview.model.ReviewCase;

import java.util.ArrayList;
import java.util.List;
import java.util.Random;

public final class Simulator {
    private final WorldGenerator worldGenerator = new WorldGenerator();

    @FunctionalInterface
    public interface DecisionObserver {
        void accept(int run, int slot, ReviewCase matter, CourtDecision decision);
    }

    private static long mix(long seed, int run, int stream) {
        long value = seed;
        value ^= 0x9E3779B97F4A7C15L + ((long) run << 6) + ((long) run >> 2);
        value ^= 0xBF58476D1CE4E5B9L * (stream + 31L);
        return value;
    }

    public List<ScenarioReport> compare(List<Scenario> scenarios, WorldSpec worldSpec, int runs, long seed) {
        return compare(scenarios, worldSpec, runs, seed, false);
    }

    public List<ScenarioReport> comparePaired(List<Scenario> scenarios, WorldSpec worldSpec, int runs, long seed) {
        return compare(scenarios, worldSpec, runs, seed, true);
    }

    private List<ScenarioReport> compare(
            List<Scenario> scenarios, WorldSpec worldSpec, int runs, long seed, boolean paired
    ) {
        MetricsAccumulator[] accumulators = new MetricsAccumulator[scenarios.size()];
        for (int i = 0; i < accumulators.length; i++) {
            accumulators[i] = new MetricsAccumulator();
        }
        simulate(scenarios, worldSpec, runs, seed, paired,
                (run, slot, matter, decision) -> accumulators[slot].add(decision));
        List<ScenarioReport> reports = new ArrayList<>();
        for (int i = 0; i < scenarios.size(); i++) {
            Scenario scenario = scenarios.get(i);
            reports.add(accumulators[i].toReport(scenario.key(), scenario.name()));
        }
        return reports;
    }

    public void observePaired(List<Scenario> scenarios, WorldSpec worldSpec, int runs, long seed, DecisionObserver observer) {
        simulate(scenarios, worldSpec, runs, seed, true, observer);
    }

    private void simulate(List<Scenario> scenarios, WorldSpec worldSpec, int runs, long seed,
                          boolean paired, DecisionObserver observer) {
        for (int run = 0; run < runs; run++) {
            long runSeed = MatchedRandom.derive(seed, run);
            long worldSeed = paired ? MatchedRandom.derive(runSeed, 0) : mix(seed, run, 17);
            CaseWorld world = worldGenerator.generate(worldSpec, worldSeed);
            for (int slot = 0; slot < scenarios.size(); slot++) {
                long selectionSeed = paired ? MatchedRandom.derive(runSeed, 1) : mix(seed, run, slot + 101);
                Random selection = new Random(selectionSeed);
                ReviewProcess process = scenarios.get(slot).buildProcess(world, selection);
                CourtState state = new CourtState();
                int index = 0;
                for (ReviewCase matter : world.docket()) {
                    Random draws = paired ? new MatchedRandom(MatchedRandom.derive(runSeed, 2 + index)) : selection;
                    CourtDecision decision = process.review(matter, state, draws);
                    if (!matter.id().equals(decision.caseId())) {
                        throw new IllegalStateException("Decision and generated matter differ");
                    }
                    observer.accept(run, slot, matter, decision);
                    index++;
                }
            }
        }
    }
}
