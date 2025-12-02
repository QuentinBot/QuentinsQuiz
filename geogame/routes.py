from flask import Blueprint, render_template, request, session, jsonify, redirect, url_for
from datetime import datetime

from .config import QUESTIONS, MASTER_PASSWORD
from . import state
from .utils import haversine


bp = Blueprint("geogame", __name__)


@bp.route("/")
def index():
    return render_template("index.html", questions=QUESTIONS)


@bp.route("/play", methods=["GET", "POST"])
def play():
    if request.method == "POST":
        team = request.form.get("team", "").strip()
        if team:
            session["team"] = team
            if team not in state.teams:
                state.teams[team] = {"score": 0}
            return redirect(url_for("geogame.play"))
    team = session.get("team")
    return render_template("play.html", team=team)


@bp.route("/master", methods=["GET", "POST"])
def master():
    """Show master login page or the master UI when authenticated.

    POST accepts a form field `password` and sets session['master']=True on success.
    """
    # login attempt
    if request.method == "POST":
        pw = request.form.get("password", "")
        if pw == MASTER_PASSWORD:
            session["master"] = True
            return redirect(url_for("geogame.master"))
        else:
            return render_template("master_login.html", error="Invalid password")

    # require master session to view the control UI
    if not session.get("master"):
        return render_template("master_login.html")

    return render_template("master.html", questions=QUESTIONS, current_question_id=state.current_question_id)


@bp.route("/api/current_question")
def api_current_question():
    if state.current_question_id is None:
        return jsonify({"id": None})
    q = next((q for q in QUESTIONS if q["id"] == state.current_question_id), None)
    if not q:
        return jsonify({"id": None})
    return jsonify({"id": q["id"], "text": q["text"]})


@bp.route("/api/set_question", methods=["POST"])
def api_set_question():
    data = request.get_json(force=True)
    qid = int(data["question_id"])
    if not any(q["id"] == qid for q in QUESTIONS):
        return jsonify({"error": "Unknown question id"}), 400
    # only the quizmaster can set the current question
    if not session.get("master"):
        return jsonify({"error": "Unauthorized"}), 403
    state.current_question_id = qid
    state.answers.setdefault(qid, {})
    state.answers[qid].clear()
    return jsonify({"status": "ok", "current_question_id": state.current_question_id})


@bp.route("/api/answer", methods=["POST"])
def api_answer():
    data = request.get_json(force=True)
    team = session.get("team")
    if not team:
        return jsonify({"error": "No team set in this session."}), 400
    qid = data.get("question_id")
    if qid is None or not any(q["id"] == qid for q in QUESTIONS):
        return jsonify({"error": "Invalid question id."}), 400
    lat = float(data["lat"])
    lon = float(data["lon"])
    state.answers.setdefault(qid, {})
    state.answers[qid][team] = {
        "lat": lat,
        "lon": lon,
        "time": datetime.utcnow().isoformat() + "Z",
    }
    state.teams.setdefault(team, {"score": 0})
    return jsonify({"status": "ok"})


@bp.route("/api/answers")
def api_answers():
    qid = request.args.get("question_id", type=int)
    if qid is None:
        return jsonify({})
    return jsonify(state.answers.get(qid, {}))


@bp.route("/api/grade", methods=["POST"])
def api_grade():
    data = request.get_json(force=True)
    qid = int(data.get("question_id"))
    q = next((q for q in QUESTIONS if q["id"] == qid), None)
    if not q:
        return jsonify({"error": "Unknown question id"}), 400
    # only the quizmaster can grade / award points
    if not session.get("master"):
        return jsonify({"error": "Unauthorized"}), 403
    q_answers = state.answers.get(qid, {})
    if not q_answers:
        return jsonify({"error": "No answers for this question yet."}), 400

    distances = []
    for team, ans in q_answers.items():
        d = haversine(ans["lat"], ans["lon"], q["lat"], q["lon"])
        distances.append({"team": team, "distance_km": d})

    if not distances:
        return jsonify({"error": "No answers for this question yet."}), 400

    min_d = min(d["distance_km"] for d in distances)
    winners = [d["team"] for d in distances if abs(d["distance_km"] - min_d) < 1e-6]

    for w in winners:
        state.teams.setdefault(w, {"score": 0})
        state.teams[w]["score"] += 1

    return jsonify({
        "correct": {"lat": q["lat"], "lon": q["lon"]},
        "distances": distances,
        "winners": winners,
    })


@bp.route("/api/scores")
def api_scores():
    return jsonify(state.teams)

