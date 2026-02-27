import turtle

# -------------------------
# FILE READING FUNCTIONS
# -------------------------

def get_names(filename):
    """Read and return a list of player names from the leaderboard file."""
    names = []
    try:
        with open(filename, "r") as f:
            for line in f:
                line = line.strip()
                if line:
                    parts = line.split(",")
                    if len(parts) == 2:
                        names.append(parts[0].strip())
    except FileNotFoundError:
        pass  # If file doesn't exist yet, return empty list
    return names


def get_scores(filename):
    """Read and return a sorted (descending) list of scores from the leaderboard file."""
    scores = []
    try:
        with open(filename, "r") as f:
            for line in f:
                line = line.strip()
                if line:
                    parts = line.split(",")
                    if len(parts) == 2:
                        try:
                            scores.append(int(parts[1].strip()))
                        except ValueError:
                            pass
    except FileNotFoundError:
        pass
    return scores


# -------------------------
# FILE WRITING FUNCTION
# -------------------------

def update_leaderboard(filename, names_list, scores_list, new_name, new_score):
    """
    Add the new player's score to the lists, sort them,
    keep only the top 5, and write back to the file.
    """
    names_list.append(new_name)
    scores_list.append(new_score)

    # Pair names and scores, sort by score descending
    combined = list(zip(scores_list, names_list))
    combined.sort(reverse=True)

    # Keep only top 5
    combined = combined[:5]

    # Write to file
    with open(filename, "w") as f:
        for score, name in combined:
            f.write(f"{name}, {score}\n")


# -------------------------
# DISPLAY FUNCTION
# -------------------------

def draw_leaderboard(made_it, names_list, scores_list, spot_turtle, player_score):
    """
    Use a turtle to draw the leaderboard on screen after the game ends.
    
    made_it  - True if the current player made the top 5
    names_list  - list of names (before adding current player)
    scores_list - list of scores (before adding current player)
    spot_turtle - the main game turtle (used to get the screen)
    player_score - the current player's score
    """
    wn = spot_turtle.getscreen()

    # Create a dedicated turtle for the leaderboard display
    lb_writer = turtle.Turtle()
    lb_writer.ht()
    lb_writer.penup()
    lb_writer.color("black")

    # Title
    lb_writer.goto(-150, 200)
    lb_writer.write("TOP 5 LEADERBOARD", font=("Arial", 22, "bold"))

    # Re-read the updated file for display (so it includes the new player if they made it)
    # We'll build a fresh sorted list from what was passed + current player if applicable
    combined = list(zip(scores_list, names_list))
    if made_it:
        # The file was already updated by update_leaderboard, just sort what we have
        pass
    combined.sort(reverse=True)
    combined = combined[:5]

    # Draw each entry
    y_pos = 150
    for i, (score, name) in enumerate(combined):
        rank = i + 1
        lb_writer.goto(-150, y_pos)
        lb_writer.write(
            f"{rank}.  {name}  -  {score}",
            font=("Arial", 18, "normal")
        )
        y_pos -= 40

   
        