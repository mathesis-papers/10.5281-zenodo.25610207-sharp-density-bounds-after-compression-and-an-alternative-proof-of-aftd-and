def ceil_ratio(numerator, denominator):
    return (numerator + denominator - 1) // denominator


def fold(period, team_period, team_count):
    return ceil_ratio(period * (team_period - team_count), team_period)


def check_finite_ranges():
    pair_count = 0
    prefix_count = 0
    early_count = 0
    late_count = 0
    short_count = 0
    exceptions = {(2, 3, 5, 1, 1, 1), (3, 5, 7, 1, 3, 1)}
    found_exceptions = set()
    for first in range(2, 14):
        for second in range(first + 1, 15):
            for first_count in range(1, first):
                second_folded = fold(second, first, first_count)
                for second_count in range(1, second_folded):
                    pair_count += 1
                    partial_slope = (first - first_count) * (second_folded - second_count)
                    partial_error = ((first - 1) * (second_folded - second_count)
                                     + first * (second_folded - 1))
                    partial_den = first * second_folded
                    budget = 946 * first * second - 840 * (first_count * second + second_count * first)
                    bound = 24 * second * (35 * partial_slope + partial_error)
                    if budget * second_folded < bound:
                        raise ValueError(('large-third inequality', first, second, first_count, second_count))

                    def twice(period):
                        return fold(fold(period, first, first_count), second_folded, second_count)

                    for third in range(second + 1, 35):
                        third_folded = twice(third)
                        for third_count in range(1, third_folded):
                            prefix_count += 1
                            prefix = (first, second, third, first_count, second_count, third_count)
                            if prefix in exceptions:
                                found_exceptions.add(prefix)
                                continue
                            density_den = 120 * first * second * third
                            residual = (139 * first * second * third - 120 * (
                                first_count * second * third + second_count * first * third
                                + third_count * first * second))
                            affine_den = partial_den * third_folded
                            slope = partial_slope * (third_folded - third_count)
                            error = partial_error * (third_folded - third_count)
                            margin = residual * affine_den - density_den * slope
                            if density_den * error <= margin * (third + 1):
                                early_count += 1
                                continue
                            if density_den * error > margin * max(33, third + 1):
                                raise ValueError(('late endpoint inequality', prefix))
                            late_count += 1
                            for fourth in range(third + 1, 33):
                                short_count += 1
                                final_folded = fold(twice(fourth), third_folded, third_count)
                                if (final_folded - 1) * density_den >= residual * fourth:
                                    raise ValueError(('direct fourth-period inequality', prefix, fourth))
    if found_exceptions != exceptions:
        raise ValueError(('missing explicit prefix', exceptions - found_exceptions))
    print(f'Large-third inequality holds for {pair_count:,} unsaturated pairs.')
    print(f'Small-third ranges contain {prefix_count:,} unsaturated prefixes.')
    print(f'Early endpoint holds for {early_count:,} prefixes.')
    print(f'Late endpoint holds for {late_count:,} prefixes with {short_count:,} direct inequalities.')
    print(f'Explicit schedules cover the other {len(found_exceptions)} prefixes.')


def check_word():
    team_word = 'ABBABCBABBABR'
    next_label = 0
    labelled_word = []
    for team in team_word * 3:
        if team == 'B':
            labelled_word.append(f'B{next_label}')
            next_label = (next_label + 1) % 3
        else:
            labelled_word.append(team)
    periods = {'A': 3, 'B0': 5, 'B1': 5, 'B2': 5, 'C': 7, 'R': 13}
    for label, period in periods.items():
        positions = [position for position, symbol in enumerate(labelled_word) if symbol == label]
        following = positions[1:] + [positions[0] + len(labelled_word)]
        gaps = [right - left for left, right in zip(positions, following)]
        if min(gaps) < period or (label == 'R' and set(gaps) != {13}):
            raise ValueError(('cyclic spacing', label, gaps))
    print('The 39-slot labelled cycle meets all short-agent gaps and has reserved slots 13 apart.')


def check_density_bounds():
    from fractions import Fraction as F

    def cutoff(spacing, count):
        return (sum(F(1, spacing * 2**j + 1) for j in range(count - 1))
                + F(1, spacing * 2**(count - 1)))

    if (F(14, 15) + cutoff(7, 2), F(14, 15) + cutoff(7, 3)) != (F(949, 840), F(65, 56)):
        raise ValueError('seven-slot cutoffs')
    for spacing in range(3, 65):
        for count in range(3, 33):
            rho = F(5, 2 * spacing + 1)
            rest = cutoff(2, count) - F(1, 3) - F(1, 5)
            lower = F(spacing - 2, 2 * spacing + 1) * (F(1, 3 * (spacing + 1)) - rest / spacing)
            if not cutoff(spacing, count) - rho * cutoff(2, count) >= lower > 0:
                raise ValueError(('weight comparison', spacing, count))
    print('The two seven-slot cutoffs and the comparison for 3 <= L <= 64, 3 <= r <= 32 hold.')

    # For each first multiplicity, use the largest second multiplicity
    # with x/A + y/B < 1, and the smallest periods rounding to A,B.
    for spacing in (2, 3, 4, 7, 8, 16, 32):
        for a in range(2, 50):
            p = (a - 1) * spacing + 1
            for b in range(a, 120):
                q = (b - 1) * spacing + 1
                for x in range(1, a):
                    y = ((a - x) * b - 1) // a
                    if y and (x*q + y*p) * spacing*a*p >= (spacing*a*(a-1) + p) * p*q:
                        raise ValueError(('two-team bound', spacing, a, b, x, y))
    print('The two-team bound g(A-1) holds for 2 <= A <= 49, A <= B <= 119')
    print('and L in {2,3,4,7,8,16,32} at every maximal failing positive multiplicity.')


if __name__ == '__main__':
    check_finite_ranges()
    check_word()
    check_density_bounds()
