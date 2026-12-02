import csv
import json
import tempfile
import unittest
from pathlib import Path

from piezo_synth import run as run_mod
from piezo_synth.experiments import aggregate, write_paper_tables


class ExperimentsTest(unittest.TestCase):
    def test_fake_template_run(self):
        with tempfile.TemporaryDirectory() as d:
            cfg = Path(d) / "c.json"
            cfg.write_text(json.dumps({"max_rounds": 10000, "stagnation": 1000000, "drain_top": 12, "max_sims": 400, "continue_after_met": True,
                                       "mc_samples": 0, "size_budget": 4, "size_lambda": 2}))
            out = Path(d) / "t"
            run_mod.main(["--fake", "--baseline", "template", "--config", str(cfg), "--out", str(out)])
            self.assertEqual(json.loads((out / "run_meta.json").read_text())["baseline"], "template")
            oc = json.loads((out / "outcome.json").read_text())
            self.assertIn(oc["stop_reason"], ("sim_budget", "model_done", "time_budget"))

    def test_aggregate_fake_runs_and_tables(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d) / "exp"
            cfg = Path(d) / "c.json"
            cfg.write_text(json.dumps({"max_rounds": 3, "mc_samples": 2, "size_budget": 4, "size_lambda": 2}))
            for variant, extra in (("full", []), ("random", ["--baseline", "random"])):
                for seed in (1, 2):
                    run_mod.main(["--fake", "--config", str(cfg), "--label", variant, "--seed", str(seed),
                                  "--out", str(root / variant / f"seed{seed}"), *extra])
            runs, summary = aggregate(root)
            self.assertEqual(len(runs), 4)
            self.assertEqual(sorted({r["variant"] for r in runs}), ["full", "random"])
            full = next(s for s in summary if s["variant"] == "full")
            self.assertEqual(full["runs"], 2)
            self.assertEqual(full["success_rate"], 1.0)
            self.assertTrue((root / "experiments.csv").exists())
            with (root / "experiments_summary.csv").open() as f:
                self.assertEqual(len(list(csv.DictReader(f))), 2)
            gen = Path(d) / "gen"
            write_paper_tables(gen, root, smoke=None)
            for name in ("tab_conditions.tex", "tab_criteria.tex", "tab_variants.tex", "tab_screen_audit.tex",
                         "tab_reference.tex", "macros.tex"):
                self.assertTrue((gen / name).exists(), name)
            self.assertIn("full", (gen / "tab_variants.tex").read_text())
            self.assertIn("pending", (gen / "tab_reference.tex").read_text())

    def test_tables_without_runs_say_pending(self):
        with tempfile.TemporaryDirectory() as d:
            gen = Path(d) / "gen"
            write_paper_tables(gen, Path(d) / "none", smoke=None)
            self.assertIn("pending", (gen / "tab_variants.tex").read_text())
            self.assertIn("S1", (gen / "tab_conditions.tex").read_text())


if __name__ == "__main__":
    unittest.main()


class TexEscapeTest(unittest.TestCase):
    def test_generated_tables_are_ascii(self):
        with tempfile.TemporaryDirectory() as d:
            gen = Path(d) / "gen"
            write_paper_tables(gen, Path(d) / "none", smoke=None)
            for f in gen.iterdir():
                text = f.read_text(encoding="utf-8")
                self.assertTrue(text.isascii(), f"{f.name}: {[c for c in text if not c.isascii()]}")


class CampaignTest(unittest.TestCase):
    def test_campaign_configs_state_the_cap(self):
        from piezo_synth import spec
        from piezo_synth.experiments import VARIANTS, write_campaign_configs
        with tempfile.TemporaryDirectory() as d:
            paths = write_campaign_configs(Path(d) / "bench2")
            for name in VARIANTS:
                self.assertEqual(json.loads(paths[name].read_text())["size_budget"], spec.SIZE_CAP, name)

    def test_configs_and_loop(self):
        from piezo_synth.experiments import VARIANTS, campaign_loop, write_campaign_configs
        self.assertIn("full", VARIANTS)
        self.assertIn("random", VARIANTS)
        with tempfile.TemporaryDirectory() as d:
            paths = write_campaign_configs(Path(d) / "exp", base={"max_sims": 3000})
            full = json.loads(paths["full"].read_text())
            self.assertEqual(full["max_sims"], 3000)
            self.assertFalse(json.loads(paths["no_screen"].read_text())["screen"])
        loop = campaign_loop("random", [1, 2], root="runs/exp")
        self.assertNotIn("'", loop)
        for s in ("--label random", "--seed 2", "--baseline random", "runs/exp/random/seed1/outcome.json"):
            self.assertIn(s, loop)


class ScreenValidationTableTest(unittest.TestCase):
    def test_table_from_smoke_and_pending_without(self):
        with tempfile.TemporaryDirectory() as d:
            run_mod.main(["--fake", "--smoke", "--out", str(Path(d) / "smoke")])
            gen = Path(d) / "gen"
            write_paper_tables(gen, Path(d) / "none", smoke=Path(d) / "smoke")
            t = (gen / "tab_screen_validation.tex").read_text()
            for s in ("S2", "S4", "S6", "FBR", "Witness"):
                self.assertIn(s, t)
            self.assertNotIn("pending", t)
            self.assertIn(chr(92) + "bar V", t)
            self.assertFalse([c for c in t if ord(c) < 32 and c not in chr(10) + chr(9)])
            write_paper_tables(gen, Path(d) / "none", smoke=None)
            self.assertIn("pending", (gen / "tab_screen_validation.tex").read_text())


class RandomBaselineBudgetTest(unittest.TestCase):
    """The random baseline must spend the same simulation budget as the model variants: in the first
    campaign it stopped on stagnation after 5 rounds (353 of 3000 simulations)."""

    def test_random_variant_is_stopped_only_by_budget(self):
        from piezo_synth.experiments import VARIANTS
        over = VARIANTS["random"][0]
        self.assertGreaterEqual(over.get("stagnation", 0), 10 ** 6)
        self.assertGreaterEqual(over.get("max_rounds", 0), 10 ** 4)


class SpreadAndSignificanceTest(unittest.TestCase):
    def test_fisher_exact_two_sided(self):
        from piezo_synth.experiments import fisher_two_sided
        self.assertAlmostEqual(fisher_two_sided(5, 5, 0, 5), 2 / 252, places=6)
        self.assertAlmostEqual(fisher_two_sided(1, 5, 2, 5), 1.0, places=6)

    def test_variants_table_shows_range(self):
        from piezo_synth.experiments import _variants_table
        s = {"variant": "full", "runs": 5, "success_rate": 1.0, "met_all_rate": 0.2,
             "median_sims_to_success": 147, "min_sims_to_success": 27, "max_sims_to_success": 291,
             "median_time_to_success_s": 425, "median_sims": 315, "invalid_rate": 0.0, "median_mc_pass": 0.5}
        self.assertIn("147 [27--291]", _variants_table([s]))


class CostTableAndMacrosTest(unittest.TestCase):
    def test_cost_table_and_significance_macros(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d) / "exp"
            cfg = Path(d) / "c.json"
            cfg.write_text(json.dumps({"max_rounds": 3, "mc_samples": 2, "size_budget": 4, "size_lambda": 2}))
            for variant, extra in (("full", []), ("random", ["--baseline", "random"])):
                run_mod.main(["--fake", "--config", str(cfg), "--label", variant, "--seed", "1",
                              "--out", str(root / variant / "seed1"), *extra])
            gen = Path(d) / "gen"
            write_paper_tables(gen, root, smoke=None)
            cost = (gen / "tab_cost.tex").read_text()
            self.assertIn("full", cost)
            self.assertIn("tokens", cost)
            macros = (gen / "macros.tex").read_text()
            for name in ("RandomVsFullP", "MinPairP", "RandomMedianSims"):
                self.assertIn("\\" + name + "}", macros)


class Bench3Test(unittest.TestCase):
    def test_bench3_jobs_total_560_runs_without_quotes(self):
        from piezo_synth.experiments import BENCH3_ABLATION, BENCH3_ARMS, bench3_jobs
        self.assertEqual(BENCH3_ARMS, {"full": 10, "hinted": 10, "oneshot": 10, "template": 10, "random": 10})
        self.assertEqual(list(BENCH3_ABLATION["seeds"]), list(range(11, 31)))
        jobs = bench3_jobs()
        names = [n for n, _ in jobs]
        self.assertEqual(len(names), len(set(names)))
        self.assertEqual(len(jobs), 6 + 6 + 2)
        runs = 0
        for n, cmd in jobs:
            self.assertNotIn("'", cmd)
            runs += cmd.count("piezo_synth.run ")
        self.assertEqual(runs, 6 * 50 + 3 * 4 * 20 + 2 * 10)
        self.assertEqual(runs, 560)
        uvlo = [c for n, c in jobs if "uvlo" in n]
        self.assertEqual(len(uvlo), 2)
        for c in uvlo:
            self.assertEqual(c.count("--controller uvlo"), 10)
            self.assertIn("full_uvlo/seed10", c)
        self.assertNotIn("--controller", " ".join(c for n, c in jobs if "uvlo" not in n))
        main_p1 = dict(jobs)["piezo-bench3-p1"]
        self.assertIn("runs/bench3/P1/random/seed10/outcome.json", main_p1)
        self.assertIn("--baseline oneshot", main_p1)

    def test_ablation_split_into_two_seed_block_jobs(self):
        from piezo_synth.experiments import bench3_jobs
        d = dict(bench3_jobs())
        for sp in ("p2", "p4", "p5"):
            self.assertNotIn(f"piezo-bench3-abl-{sp}", d)
            a, b = d[f"piezo-bench3-abl-{sp}-a"], d[f"piezo-bench3-abl-{sp}-b"]
            self.assertEqual(a.count("piezo_synth.run "), 4 * 10)
            self.assertEqual(b.count("piezo_synth.run "), 4 * 10)
            self.assertIn("seed11", a)
            self.assertIn("seed20", a)
            self.assertNotIn("seed21", a)
            self.assertIn("seed21", b)
            self.assertIn("seed30", b)
            self.assertNotIn("seed20", b)

    def test_bench3_jobs_part_filter(self):
        from piezo_synth.experiments import bench3_jobs
        names = lambda p: [n for n, _ in bench3_jobs(p)]
        self.assertEqual(len(names("all")), 14)
        self.assertEqual(len(names("main")), 6)
        self.assertEqual(len(names("ablation")), 6)
        self.assertEqual(names("uvlo"), ["piezo-bench3-uvlo-p1", "piezo-bench3-uvlo-p4"])
        self.assertTrue(all("abl" not in n and "uvlo" not in n for n in names("main")))

    def test_bench3_names_to_cancel_only_the_chosen_part(self):
        import json
        from piezo_synth.experiments import bench3_jobs, bench3_names_to_cancel
        lines = [json.dumps({"name": n, "job": "j-" + n}) for n, _ in bench3_jobs("all")]
        lines += [json.dumps({"name": "piezo-smoke", "job": "j-smoke"}), "", "not json"]
        abl = bench3_names_to_cancel(lines, "ablation")
        self.assertEqual(sorted(abl), sorted(n for n, _ in bench3_jobs("ablation")))
        self.assertNotIn("piezo-bench3-p1", abl)
        self.assertEqual(sorted(bench3_names_to_cancel(lines, "all")), sorted(n for n, _ in bench3_jobs("all")))
        # names that are not in jobs.jsonl are not returned
        only_p1 = [json.dumps({"name": "piezo-bench3-p1", "job": "x"})]
        self.assertEqual(bench3_names_to_cancel(only_p1, "main"), ["piezo-bench3-p1"])
        self.assertEqual(bench3_names_to_cancel(only_p1, "uvlo"), [])

    def test_resume_guard_moves_incomplete_folder_aside_before_the_run(self):
        from piezo_synth.experiments import bench3_jobs
        cmd = dict(bench3_jobs())["piezo-bench3-p1"]
        first = cmd.split(" ; ")[0]
        self.assertNotIn("'", cmd)
        d = "runs/bench3/P1/full/seed1"
        i_skip = first.index(f"test -f {d}/outcome.json")
        i_mv = first.index(f"mv {d} {d}.incomplete-$(date +%Y%m%d%H%M%S)")
        i_run = first.index("piezo_synth.run ")
        self.assertTrue(i_skip < i_mv < i_run)
        self.assertNotIn("rm ", cmd)

    def test_seed_major_interleaving_of_arms(self):
        from piezo_synth.experiments import bench3_jobs
        parts = dict(bench3_jobs())["piezo-bench3-p1"].split(" ; ")
        self.assertEqual(len(parts), 50)
        arms = ["full", "hinted", "oneshot", "template", "random"]
        for k, arm in enumerate(arms):
            self.assertIn(f"runs/bench3/P1/{arm}/seed1/outcome.json", parts[k])
        pos = lambda arm, s: next(i for i, p in enumerate(parts) if f"/{arm}/seed{s}/outcome.json" in p)
        self.assertGreater(pos("random", 10), pos("full", 10))
        self.assertGreater(pos("full", 2), pos("random", 1))


class Bench3PostHocTest(unittest.TestCase):
    def setUp(self):
        import tempfile
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name) / "runs" / "bench3"

    def tearDown(self):
        self._tmp.cleanup()

    def mk(self, sp, arm, seed, met_all=False, met_search=False, controller=None):
        d = self.root / sp / arm / f"seed{seed}"
        (d / "selected").mkdir(parents=True)
        (d / "selected" / "circuit.json").write_text("{}")
        (d / "outcome.json").write_text(json.dumps({"met_all": met_all, "met_search": met_search,
                                                    "stop_reason": "sim_budget", "selected_id": "c1"}))
        if controller:
            (d / "run_meta.json").write_text(json.dumps({"controller": controller}))
        return d

    def test_pick_mc_design_fallback_order(self):
        from piezo_synth.experiments import pick_mc_design
        self.assertIsNone(pick_mc_design(self.root, "P1"))
        self.mk("P1", "full", 1)
        self.mk("P1", "hinted", 1, met_search=True)
        self.mk("P1", "oneshot", 1, met_search=True)
        self.mk("P1", "random", 1, met_search=True)               # random is never a fallback
        self.assertEqual(pick_mc_design(self.root, "P1"), self.root / "P1" / "hinted" / "seed1")
        self.mk("P1", "full", 3, met_search=True)
        self.mk("P1", "full", 2, met_search=True)
        self.assertEqual(pick_mc_design(self.root, "P1"), self.root / "P1" / "full" / "seed2")
        self.mk("P1", "full", 5, met_all=True, met_search=True)
        self.mk("P1", "full", 4, met_all=True, met_search=True)
        self.assertEqual(pick_mc_design(self.root, "P1"), self.root / "P1" / "full" / "seed4")

    def test_pick_mc_design_lowest_seed_numeric_and_none(self):
        from piezo_synth.experiments import pick_mc_design
        self.mk("P2", "full", 10, met_all=True)
        self.mk("P2", "full", 9, met_all=True)
        self.assertEqual(pick_mc_design(self.root, "P2").name, "seed9")
        self.mk("P3", "random", 1, met_all=True, met_search=True)
        self.mk("P3", "full", 1)
        self.assertIsNone(pick_mc_design(self.root, "P3"))

    def test_longh4_commands_pass_uvlo_controller(self):
        from piezo_synth.experiments import longh4_commands
        self.mk("P1", "full", 1)
        self.mk("P1", "full_uvlo", 1)
        self.mk("P1", "no_screen", 11, controller="uvlo")
        cmds = longh4_commands(self.root, "P1", self.root.parent.parent)
        self.assertEqual(len(cmds), 3)
        by = {c: ("--controller uvlo" in c) for c in cmds}
        full = [c for c in cmds if "/full/seed1/" in c][0]
        uv = [c for c in cmds if "/full_uvlo/seed1/" in c][0]
        meta = [c for c in cmds if "/no_screen/seed11/" in c][0]
        self.assertNotIn("--controller", full)
        self.assertIn("--controller uvlo", uv)
        self.assertIn("--controller uvlo", meta)
        for c in cmds:
            self.assertIn("--conditions H4 --tstop 3", c)
            self.assertIn("--spec P1", c)
            self.assertIn("runs/bench3/P1/", c)
            self.assertNotIn("'", c)


    def test_incomplete_folders_are_ignored(self):
        from piezo_synth.experiments import aggregate, longh4_commands, write_stats
        self.mk("P1", "full", 1, met_search=True)
        bad = self.mk("P1", "full", 2, met_search=True)
        bad.rename(bad.parent / "seed2.incomplete-20261129120000")
        runs, _ = aggregate(self.root)
        self.assertEqual(len(runs), 1)
        # an incomplete folder that still holds an outcome.json (copied by hand) is not counted either
        odd = self.mk("P1", "hinted", 1, met_search=True)
        odd.rename(odd.parent / "seed1.incomplete-20261129120000")
        runs, _ = aggregate(self.root)
        self.assertEqual(len(runs), 1)
        self.assertEqual(len(longh4_commands(self.root, "P1", self.root.parent.parent)), 1)

    def test_longh4_skips_runs_already_done(self):
        from piezo_synth.experiments import longh4_commands
        self.mk("P1", "full", 1)
        c = longh4_commands(self.root, "P1", self.root.parent.parent)[0]
        out = "runs/bench3/P1/full/seed1/longH4"
        self.assertIn(f"test -f {out}/reproduce.json || python3 -u -m piezo_synth.reproduce", c)
        self.assertNotIn("'", c)


class BenchmarkTest(unittest.TestCase):
    def test_bench_loop_command(self):
        from piezo_synth.experiments import BENCH_ROOT, BENCH_VARIANTS, bench_loop
        self.assertEqual(BENCH_VARIANTS, ["full", "no_screen", "no_diag", "hinted", "random"])
        self.assertEqual(BENCH_ROOT, "runs/bench2")
        cmd2 = bench_loop("P2", BENCH_VARIANTS, [1, 2, 3, 4, 5])
        self.assertIn("runs/bench2/P2/random/seed3/outcome.json", cmd2)
        self.assertNotIn("runs/bench2/P2/random/seed4", cmd2)
        self.assertIn("runs/bench2/P2/hinted/seed5", cmd2)
        self.assertNotIn("coord", cmd2)
        self.assertNotIn("'", cmd2)
        cmd = bench_loop("P2", ["full", "random"], [1, 2], root="runs/bench")
        self.assertNotIn("'", cmd)
        for s in ("--spec P2", "--label full", "--baseline random", "runs/bench/P2/random/seed2/outcome.json",
                  "--config runs/bench/random.json"):
            self.assertIn(s, cmd)

    def test_hinted_variant_and_bench_column(self):
        from piezo_synth.experiments import VARIANTS, _bench_table
        self.assertEqual(VARIANTS["hinted"], ({"hinted_prompt": True}, ""))
        self.assertNotIn("neutral_prompt", VARIANTS)
        summary = [{"spec": "P1", "variant": v, "runs": 5, "successes": 5, "successes_all": 1,
                    "median_sims_to_success": 100.0} for v in ("full", "hinted")]
        t = _bench_table(summary)
        self.assertIn("hinted", t)

    def test_aggregate_by_spec_and_bench_table(self):
        from piezo_synth.experiments import write_bench_tables
        with tempfile.TemporaryDirectory() as d:
            root = Path(d) / "bench"
            cfg = Path(d) / "c.json"
            cfg.write_text(json.dumps({"max_rounds": 2, "mc_samples": 0, "size_budget": 4, "size_lambda": 2}))
            for sp in ("P1", "P2"):
                run_mod.main(["--fake", "--spec", sp, "--config", str(cfg), "--label", "full", "--seed", "1",
                              "--out", str(root / sp / "full" / "seed1")])
            runs, summary = aggregate(root)
            self.assertEqual(sorted(r["spec"] for r in runs), ["P1", "P2"])
            self.assertEqual(sorted((s["spec"], s["variant"]) for s in summary), [("P1", "full"), ("P2", "full")])
            gen = Path(d) / "gen"
            write_bench_tables(gen, root)
            t = (gen / "tab_bench.tex").read_text()
            self.assertIn("P2", t)
            self.assertIn("1/1", t)
            self.assertTrue((gen / "macros_bench.tex").exists())


class InvalidRateTest(unittest.TestCase):
    def test_summary_has_invalid_rate_and_warning_above_20_percent(self):
        from piezo_synth.experiments import invalid_warnings
        summary = [{"spec": "P1", "variant": "full", "invalid_rate": 0.75},
                   {"spec": "P1", "variant": "hinted", "invalid_rate": 0.01},
                   {"spec": "P1", "variant": "random", "invalid_rate": None}]
        w = invalid_warnings(summary)
        self.assertEqual(len(w), 1)
        self.assertIn("P1 full", w[0])
        self.assertIn("75 %", w[0])

    def test_aggregate_computes_invalid_rate(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d) / "bench"
            cfg = Path(d) / "c.json"
            cfg.write_text(json.dumps({"max_rounds": 2, "mc_samples": 0, "size_budget": 4, "size_lambda": 2}))
            run_mod.main(["--fake", "--spec", "P1", "--config", str(cfg), "--label", "full", "--seed", "1",
                          "--out", str(root / "P1" / "full" / "seed1")])
            _, summary = aggregate(root)
            self.assertIn("invalid_rate", summary[0])
            meta = json.loads((root / "P1" / "full" / "seed1" / "run_meta.json").read_text())
            from piezo_synth.prompts import PROMPT_VERSION
            self.assertEqual(meta["prompt"], PROMPT_VERSION)
            self.assertEqual(PROMPT_VERSION, "neutral-2")


class StatsTablesTest(unittest.TestCase):
    def _root(self, d, name, outcomes):
        """outcomes: {(spec, variant, seed): (met_search, first_met_sims or None, failed_checks)}"""
        root = Path(d) / name
        for (sp, v, seed), (met, first, failed) in outcomes.items():
            run = root / sp / v / f"seed{seed}"
            run.mkdir(parents=True)
            (run / "outcome.json").write_text(json.dumps({
                "stop_reason": "sim_budget", "met_search": met, "met_all": False, "selected_id": "c1",
                "first_met": {"n_sims": first, "t": 1.0} if first else None, "failed_checks": failed}))
            (run / "run_meta.json").write_text(json.dumps({"spec": sp, "label": v, "seed": seed}))
            (run / "timing.json").write_text(json.dumps({"n_sims": 100}))
        return root

    def test_write_stats_tables(self):
        from piezo_synth.experiments import write_stats
        hf = [{"split": "heldout", "condition": "H1", "criterion": "p_out"},
              {"split": "heldout", "condition": "H1", "criterion": "p_out"},
              {"split": "search", "condition": "S1", "criterion": "vo"}]
        with tempfile.TemporaryDirectory() as d:
            roots = []
            for i, sp in enumerate(("P1", "P2")):
                o = {}
                for seed in range(1, 5):
                    o[(sp, "full", seed)] = (seed <= 3, 40 * seed if seed <= 3 else None, hf if seed in (1, 4) else [])
                    o[(sp, "hinted", seed)] = (seed == 1, 90 if seed == 1 else None, [])
                roots.append(self._root(d, f"r{i}", o))
            gen = Path(d) / "gen"
            from piezo_synth.stats import exact_stratified_test
            res = write_stats(gen, roots, ["full:hinted", "full:hinted"])
            self.assertEqual(len(res["comparisons"]), 1)
            t = (gen / "tab_stats.tex").read_text()
            self.assertIn("full", t)
            self.assertIn("hinted", t)
            self.assertIn("Holm", t)
            c = res["comparisons"][0]
            self.assertEqual((c["a"], c["b"]), ("full", "hinted"))
            self.assertEqual(c["strata"], [[3, 4, 1, 4], [3, 4, 1, 4]])
            self.assertEqual(c["p_stratified"], exact_stratified_test([tuple(x) for x in c["strata"]]))
            self.assertEqual(c["survival_skipped"], 0)
            self.assertIn("p_stratified", c)
            self.assertIn("p_holm", c)
            self.assertIn("p_logrank", c)
            self.assertIn("%.3f" % c["p_holm"], t)
            self.assertIn("%.3f" % c["p_stratified"], t)
            h = (gen / "tab_heldout_criteria.tex").read_text()
            self.assertIn("H1", h)
            self.assertIn("P2", h)
            self.assertIn("1/3", h)
            self.assertIn("met search", h)
            self.assertIn(r"p\_out", h)
            self.assertNotIn("S1", h)
            js = json.loads((gen / "stats.json").read_text())
            self.assertEqual(js["variants"]["full"]["successes"], 6)
            self.assertEqual(js["variants"]["full"]["runs"], 8)
            self.assertEqual(js["heldout_failures"]["full"], {"P1/H1/p_out": 1, "P2/H1/p_out": 1})
            self.assertEqual(js["heldout_met_runs"]["full"], {"P1": 3, "P2": 3})

    def test_stats_seeds_filter_and_visible_note(self):
        from piezo_synth.experiments import write_stats
        with tempfile.TemporaryDirectory() as d:
            o = {}
            for seed in range(1, 31):
                o[("P1", "full", seed)] = (seed % 2 == 0, 50 if seed % 2 == 0 else None, [])
            for seed in range(1, 11):
                o[("P1", "hinted", seed)] = (seed == 1, 90 if seed == 1 else None, [])
            root = self._root(d, "r", o)
            allr = write_stats(Path(d) / "g0", root, ["full:hinted"])
            self.assertEqual(allr["variants"]["full"]["runs"], 30)
            res = write_stats(Path(d) / "g1", root, ["full:hinted"], seeds=range(1, 11))
            self.assertEqual(res["variants"]["full"]["runs"], 10)
            self.assertEqual(res["variants"]["hinted"]["runs"], 10)
            c = res["comparisons"][0]
            self.assertEqual((c["a_runs"], c["b_runs"]), (10, 10))
            self.assertEqual(c["strata"], [[5, 10, 1, 10]])
            t = (Path(d) / "g1" / "tab_stats.tex").read_text()
            vis = chr(10).join(l for l in t.splitlines() if not l.lstrip().startswith("%"))
            self.assertIn("pooled over specs", vis)
            self.assertIn("Holm", vis)
            self.assertIn("seeds 1-10", vis)
            from piezo_synth import experiments
            rc = experiments.main([root.as_posix(), "--paper", str(Path(d) / "g2"), "--stats", "full:hinted",
                                   "--stats-seeds", "1-10"])
            self.assertEqual(rc, 0)
            self.assertEqual(json.loads((Path(d) / "g2" / "stats.json").read_text())["variants"]["full"]["runs"], 10)

    def test_survival_skips_runs_without_time(self):
        from piezo_synth.experiments import write_stats
        with tempfile.TemporaryDirectory() as d:
            o = {("P1", "full", 1): (True, 50, []), ("P1", "full", 2): (True, None, []),
                 ("P1", "hinted", 1): (False, None, []), ("P1", "hinted", 2): (False, None, [])}
            root = self._root(d, "r", o)
            res = write_stats(Path(d) / "gen", root, ["full:hinted"])
            self.assertEqual(res["comparisons"][0]["survival_skipped"], 1)


class BenchPaperTablesTest(unittest.TestCase):
    def _summary(self):
        def s(sp, v, k, n, a):
            return {"spec": sp, "variant": v, "runs": n, "successes": k, "successes_all": a,
                    "median_sims_to_success": 100.0 if k else None, "invalid_rate": 0.0}
        return [s("P1", "full", 4, 5, 1), s("P1", "hinted", 5, 5, 1), s("P1", "random", 0, 3, 0),
                s("P1", "no_diag", 0, 5, 0), s("P2", "full", 3, 20, 0), s("P2", "hinted", 9, 20, 0),
                s("P2", "random", 0, 12, 0)]

    def test_variant_filter_and_pooled_fisher_macros(self):
        from piezo_synth.experiments import bench_macros, _bench_table
        summ = self._summary()
        t = _bench_table(summ, variants=["full", "hinted", "random"])
        self.assertNotIn(r"no\_diag", t)
        mac = bench_macros(summ, variants=["full", "hinted", "random"])
        self.assertIn(r"\newcommand{\BenchFullSuccess}{7/25}", mac)
        self.assertIn(r"\newcommand{\BenchHintedSuccess}{14/25}", mac)
        self.assertIn(r"\newcommand{\BenchRandomSuccess}{0/15}", mac)
        self.assertIn(r"\newcommand{\BenchFullAll}{1/25}", mac)
        self.assertIn(r"\newcommand{\BenchFullVsHintedP}{0.08}", mac)
        self.assertIn(r"\newcommand{\BenchFullVsRandomP}{0.03}", mac)
        self.assertIn(r"\newcommand{\BenchHintedVsRandomP}{0.0003}", mac)


class ClassicComparisonTest(unittest.TestCase):
    """Performance of the selected design (worst-case output) and runtime, arm against arm."""

    def _run(self, root, sp, arm, seed, met, vavg=(2.0, 1.9), rl=(100e3, 50e3), n_sims=300, wall=600.0,
             model_s=0.0, measurements=True):
        run = root / sp / arm / f"seed{seed}"
        run.mkdir(parents=True)
        (run / "outcome.json").write_text(json.dumps({
            "stop_reason": "search_spec_met" if met else "sim_budget", "met_search": met, "met_all": met,
            "selected_id": "c0007", "first_met": {"n_sims": n_sims // 2, "t": 1.0} if met else None,
            "failed_checks": []}))
        (run / "run_meta.json").write_text(json.dumps({"spec": sp, "label": arm, "seed": seed}))
        (run / "timing.json").write_text(json.dumps({"n_sims": n_sims, "wall_s": wall, "model_s": model_s}))
        (run / "spec.json").write_text(json.dumps({"conditions": [
            {"id": f"S{k + 1}", "split": "search", "rl": r} for k, r in enumerate(rl)]}))
        with (run / "candidates.csv").open("w", newline="") as f:
            w = csv.writer(f)
            w.writerow(["id", "split", "scalar", "cond_pass"])
            w.writerow(["c0007", "search", "42.5", "2"])
            w.writerow(["c0007", "heldout", "30", "3"])
        if measurements:
            with (run / "measurements.csv").open("w", newline="") as f:
                w = csv.writer(f)
                w.writerow(["candidate", "split", "condition", "vavg", "sim_ok"])
                for k, v in enumerate(vavg):
                    w.writerow(["c0007", "search", f"S{k + 1}", v, "True"])
                w.writerow(["c0007", "heldout", "H1", 0.1, "True"])
                w.writerow(["c0001", "search", "S1", 0.01, "True"])
        return run

    def test_run_row_reads_selected_performance(self):
        from piezo_synth.experiments import _run_row
        with tempfile.TemporaryDirectory() as d:
            r = _run_row(self._run(Path(d), "P1", "full", 1, True))
            self.assertAlmostEqual(r["worst_vout"], 1.9)
            self.assertAlmostEqual(r["worst_pout_uw"], 40.0, places=1)    # 2.0 V on 100 kOhm, not 1.9 V on 50 kOhm
            self.assertAlmostEqual(r["sel_scalar"], 42.5)

    def test_failed_simulation_counts_as_no_output(self):
        from piezo_synth.experiments import _run_row
        with tempfile.TemporaryDirectory() as d:
            r = _run_row(self._run(Path(d), "P1", "full", 1, False, vavg=(2.0, "")))
            self.assertEqual(r["worst_vout"], 0.0)
            self.assertEqual(r["worst_pout_uw"], 0.0)

    def test_old_runs_without_measurements_leave_cells_empty(self):
        from piezo_synth.experiments import _run_row
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            r = _run_row(self._run(root, "P1", "full", 1, True, measurements=False))
            self.assertIsNone(r["worst_vout"])
            self.assertIsNone(r["worst_pout_uw"])
            runs, summary = aggregate(root)
            self.assertIsNone(summary[0]["median_worst_pout_uw"])

    def test_summary_has_runtime_columns(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            self._run(root, "P1", "full", 1, True, wall=1200.0, model_s=600.0, n_sims=400)
            self._run(root, "P1", "full", 2, False, wall=1800.0, model_s=900.0, n_sims=600)
            s = aggregate(root)[1][0]
            self.assertEqual(s["median_wall_min"], 25.0)
            self.assertEqual(s["median_model_min"], 12.5)
            self.assertEqual(s["sims_per_success"], 1000.0)

    def test_classic_table_lists_arms_in_order(self):
        from piezo_synth.experiments import write_bench_tables
        with tempfile.TemporaryDirectory() as d:
            root = Path(d) / "bench3"
            for seed in (1, 2):
                self._run(root, "P1", "full", seed, True, model_s=300.0)
                self._run(root, "P1", "sa", seed, seed == 1)
                self._run(root, "P1", "ga", seed, False)
                self._run(root, "P1", "random", seed, False)
            gen = Path(d) / "gen"
            write_bench_tables(gen, root)
            t = (gen / "tab_classic.tex").read_text()
            self.assertTrue(t.isascii())
            pos = [t.index(a) for a in ("full", "sa", "ga", "random")]
            self.assertEqual(pos, sorted(pos))
            ga_line = next(l for l in t.splitlines() if l.startswith("ga "))
            self.assertIn("--", ga_line)                         # no success: no sims to success
            self.assertIn("Fisher", t)
            m = (gen / "macros_classic.tex").read_text()
            self.assertIn(r"\newcommand{\ClassicSuccessFull}{2/2}", m)
            self.assertIn(r"\newcommand{\ClassicSuccessSa}{1/2}", m)
            self.assertIn(r"\ClassicFullVsGaP", m)


class ClassicReviewFixesTest(ClassicComparisonTest):
    def test_classic_table_uses_shared_seeds_only(self):
        """The ablation wave writes full runs with seeds 11-30 on P2/P4/P5; they must not enter the comparison."""
        from piezo_synth.experiments import write_bench_tables
        with tempfile.TemporaryDirectory() as d:
            root = Path(d) / "bench3"
            for seed in (1, 2):
                self._run(root, "P1", "full", seed, True)
                self._run(root, "P1", "sa", seed, False)
            self._run(root, "P2", "full", 11, False)
            gen = Path(d) / "gen"
            write_bench_tables(gen, root)
            m = (gen / "macros_classic.tex").read_text()
            self.assertIn(r"\newcommand{\ClassicSuccessFull}{2/2}", m)
            self.assertIn("seeds 1-10", (gen / "tab_classic.tex").read_text())

    def test_classic_table_shows_budget_used_and_stop_reasons(self):
        from piezo_synth.experiments import write_bench_tables
        with tempfile.TemporaryDirectory() as d:
            root = Path(d) / "bench3"
            self._run(root, "P1", "full", 1, True, n_sims=1500)
            self._run(root, "P1", "sa", 1, False, n_sims=3000)
            gen = Path(d) / "gen"
            write_bench_tables(gen, root)
            t = (gen / "tab_classic.tex").read_text()
            self.assertIn("Sims used", t)
            self.assertIn("1500", t)
            self.assertIn("3000", t)
            self.assertIn("stop reasons", t)
            self.assertIn(r"sim\_budget", t)        # LaTeX-escaped

    def test_negative_output_is_no_power(self):
        from piezo_synth.experiments import _run_row
        with tempfile.TemporaryDirectory() as d:
            r = _run_row(self._run(Path(d), "P1", "full", 1, False, vavg=(-2.0, 1.9)))
            self.assertEqual(r["worst_vout"], 0.0)
            self.assertEqual(r["worst_pout_uw"], 0.0)


class ClassicReview2Test(ClassicComparisonTest):
    def test_performance_is_of_the_best_proposed_design_when_the_reference_was_selected(self):
        """A run that never beats the reference selects it; the arm's performance is what it found."""
        from piezo_synth.experiments import _run_row
        with tempfile.TemporaryDirectory() as d:
            run = self._run(Path(d), "P1", "uct", 1, False, vavg=(2.0, 2.0))
            oc = json.loads((run / "outcome.json").read_text())
            oc.update(selected_id="c0000", selected_origin="reference")
            (run / "outcome.json").write_text(json.dumps(oc))
            with (run / "candidates.csv").open("w", newline="") as f:
                w = csv.writer(f)
                w.writerow(["id", "split", "scalar", "cond_pass", "origin"])
                w.writerow(["c0000", "search", "50", "4", "reference"])
                w.writerow(["c0007", "search", "42.5", "2", "llm"])
                w.writerow(["c0003", "search", "10", "0", "size"])
            with (run / "measurements.csv").open("a", newline="") as f:
                csv.writer(f).writerow(["c0000", "search", "S1", 3.0, "True"])
            r = _run_row(run)
            self.assertAlmostEqual(r["worst_pout_uw"], 40.0, places=1)      # c0007, not the reference's 3 V
            self.assertAlmostEqual(r["sel_scalar"], 42.5)
            self.assertIs(r["ref_selected"], True)

    def test_reference_selections_are_counted_in_the_table(self):
        from piezo_synth.experiments import write_bench_tables
        with tempfile.TemporaryDirectory() as d:
            root = Path(d) / "bench3"
            self._run(root, "P1", "full", 1, True)
            run = self._run(root, "P1", "sa", 1, False)
            oc = json.loads((run / "outcome.json").read_text())
            oc["selected_origin"] = "reference"
            (run / "outcome.json").write_text(json.dumps(oc))
            gen = Path(d) / "gen"
            write_bench_tables(gen, root)
            self.assertIn("reference selected: full 0/1, sa 1/1", (gen / "tab_classic.tex").read_text())

    def test_bench_without_classical_arms_leaves_the_classic_table_alone(self):
        """CLAUDE.md aggregates runs/bench2 into the same paper folder after bench3."""
        from piezo_synth.experiments import write_bench_tables
        with tempfile.TemporaryDirectory() as d:
            b3, b2, gen = Path(d) / "bench3", Path(d) / "bench2", Path(d) / "gen"
            self._run(b3, "P1", "full", 1, True)
            self._run(b3, "P1", "uct", 1, False)
            self._run(b2, "P1", "full", 1, False)
            write_bench_tables(gen, b3)
            before = (gen / "tab_classic.tex").read_text()
            write_bench_tables(gen, b2)
            self.assertEqual((gen / "tab_classic.tex").read_text(), before)
            self.assertIn("uct", (gen / "macros_classic.tex").read_text().lower())
