from fractions import Fraction
from itertools import product


def distance(left, right):
    return sum(abs(first - second) for first, second in zip(left, right, strict=True)) / 2


def marginal(state):
    return tuple(sum(state[index:index + 2]) for index in range(0, len(state), 2))


def binary_channel(state, strength):
    keep = (1 + strength) / 2
    flip = 1 - keep
    return tuple(
        keep * state[index] + flip * state[index ^ 1] for index in range(len(state))
    )


def check_flagged_pairs():
    grid = tuple(Fraction(index, 32) for index in range(33))
    checked = 0
    for strength, baseline in product(grid, repeat=2):
        left = (baseline, 0, 0, 0, 1 - baseline, 0)
        right = (0, 0, baseline, 0, 0, 1 - baseline)
        before = distance(left, right)
        marginal_distance = distance(marginal(left), marginal(right))
        after = distance(binary_channel(left, strength), binary_channel(right, strength))
        assert (before, marginal_distance, after) == (
            1, baseline, baseline + strength * (1 - baseline)
        )
        for power in (1, 2, 3, 4):
            denominator = before**power - marginal_distance**power
            numerator = after**power - marginal_distance**power
            if baseline == 1:
                assert denominator == numerator == 0
                continue
            ratio = numerator / denominator
            assert 0 <= ratio <= strength
            if power > 1 and 0 < strength < 1:
                assert ratio < strength
            if baseline == 0:
                assert ratio == strength**power
            if power == 2 and strength == baseline == Fraction(1, 2):
                assert ratio == Fraction(5, 12)
            checked += 1
    return checked


def check_profile_polynomials():
    grid = tuple(Fraction(index, 12) for index in range(13))
    checked = 0
    for strength, scale, proportion in product(grid, repeat=3):
        before, baseline = scale, scale * proportion
        after = baseline + strength * (before - baseline)
        before_increment = before**2 - baseline**2
        after_increment = after**2 - baseline**2
        assert after_increment == (
            strength**2 * before_increment
            + 2 * strength * (1 - strength) * baseline * (before - baseline)
        )
        assert proportion**2 <= 1 - before_increment
        checked += 1
    return checked


if __name__ == '__main__':
    print(f'Flagged binary ratios verified: {check_flagged_pairs()}')
    print(f'Squared-distance profile identities and bounds verified: {check_profile_polynomials()}')
