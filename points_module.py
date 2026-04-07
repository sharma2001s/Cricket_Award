def calculate_batting_points(runs, balls, fours, sixes):
    points = 0

    points += runs // 2

    if runs >= 50:
        points += 5

    if runs >= 100:
        points += 10

    if balls > 0:
        strike_rate = (runs / balls) * 100

        if 80 <= strike_rate <= 100:
            points += 2
        elif strike_rate > 100:
            points += 4

    points += fours * 1
    points += sixes * 2

    return points


def calculate_bowling_points(wickets, runs_given, overs):
    points = 0

    points += wickets * 10

    if wickets >= 3:
        points += 5

    if wickets >= 5:
        points += 10

    if overs > 0:
        economy = runs_given / overs

        if 3.5 <= economy <= 4.5:
            points += 4
        elif 2 <= economy < 3.5:
            points += 7
        elif economy < 2:
            points += 10

    return points


# 👉 CALL KARO
batting = calculate_batting_points(60, 40, 5, 2)
bowling = calculate_bowling_points(3, 25, 4)

print("Batting Points:", batting)
print("Bowling Points:", bowling)