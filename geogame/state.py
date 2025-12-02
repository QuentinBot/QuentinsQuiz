"""In-memory state for the geography quiz: teams, answers, and current question."""
current_question_id = None
teams = {}   # team_name -> {"score": int}
answers = {} # question_id -> {team_name: {"lat": float, "lon": float, "time": iso_str}}
