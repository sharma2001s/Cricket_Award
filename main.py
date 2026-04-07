from points_module import calculate_batting_points, calculate_bowling_points

players = [
    {
        "name": "Virat Kohli",
        "runs": 120,
        "balls": 100,
        "fours": 10,
        "sixes": 2
    },
    {
        "name": "du Plessis",
        "runs": 95,
        "balls": 80,
        "fours": 8,
        "sixes": 3
    },
    {
        "name": "Bhuvneshwar Kumar",
        "wickets": 1,
        "runs_given": 40,
        "overs": 10
    },
    {
        "name": "Yuzvendra Chahal",
        "wickets": 3,
        "runs_given": 45,
        "overs": 10
    },
    {
        "name": "Kuldeep Yadav",
        "wickets": 5,
        "runs_given": 30,
        "overs": 10
    }
]

highest_score = 0
man_of_match = ""

for player in players:
    if "runs" in player:
        score = calculate_batting_points(
            player["runs"],
            player["balls"],
            player["fours"],
            player["sixes"]
        )
        print({"name": player["name"], "batscore": score})

    else:
        score = calculate_bowling_points(
            player["wickets"],
            player["runs_given"],
            player["overs"]
        )
        print({"name": player["name"], "bowlscore": score})

    if score > highest_score:
        highest_score = score
        man_of_match = player["name"]

print("\nMan of the Match is:", man_of_match)