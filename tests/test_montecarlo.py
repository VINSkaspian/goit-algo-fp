
from tasks.task7_monte_carlo.simulate import roll_two_dice, THEORY

def test_monte_carlo_close_to_theory():
    sim = roll_two_dice(50_000)  # runtime-friendly
    for s in range(2, 13):
        assert abs(sim[s] - THEORY[s]) < 0.02  # <= 2% absolute tolerance
