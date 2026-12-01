import time
import numpy as np

from src.schemas.v2 import MonteCarloOutcome, MonteCarloRequest, MonteCarloResponse


def _simulate_poisson_fixture(
    home_lambda: float,
    away_lambda: float,
    iterations: int,
    rng: np.random.Generator,
) -> MonteCarloOutcome:
    home_goals = rng.poisson(lam=max(0.05, home_lambda), size=iterations)
    away_goals = rng.poisson(lam=max(0.05, away_lambda), size=iterations)

    win_prob = float(np.mean(home_goals > away_goals))
    draw_prob = float(np.mean(home_goals == away_goals))
    loss_prob = float(np.mean(home_goals < away_goals))

    # Most likely scoreline via joint histogram
    pairs, counts = np.unique(np.column_stack((home_goals, away_goals)), axis=0, return_counts=True)
    best_pair = pairs[int(np.argmax(counts))]

    return MonteCarloOutcome(
        win_prob=round(win_prob * 100.0, 2),
        draw_prob=round(draw_prob * 100.0, 2),
        loss_prob=round(loss_prob * 100.0, 2),
        expected_gf=round(float(np.mean(home_goals)), 2),
        expected_ga=round(float(np.mean(away_goals)), 2),
        most_likely_scoreline=f"{int(best_pair[0])}-{int(best_pair[1])}",
    )


def run_monte_carlo_simulation(req: MonteCarloRequest) -> MonteCarloResponse:
    """Vectorized NumPy 10,000-iteration Monte Carlo fixture simulator (<500ms)."""
    t0 = time.perf_counter()
    rng = np.random.default_rng(seed=42)

    baseline = _simulate_poisson_fixture(req.home_xg_mean, req.away_xg_mean, req.iterations, rng)
    recommended = _simulate_poisson_fixture(
        req.home_xg_mean + req.recommended_xg_boost,
        max(0.1, req.away_xg_mean - req.recommended_xga_reduction),
        req.iterations,
        rng,
    )
    elapsed_ms = (time.perf_counter() - t0) * 1000.0

    return MonteCarloResponse(
        iterations=req.iterations,
        runtime_ms=round(elapsed_ms, 2),
        baseline=baseline,
        recommended=recommended,
        win_prob_delta=round(recommended.win_prob - baseline.win_prob, 2),
    )
