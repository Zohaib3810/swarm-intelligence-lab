from flask import Flask, request, jsonify
from pso import run_pso

app = Flask(__name__)

@app.get("/pso/run")
def pso_get():
    try:
        particles = int(request.args.get("particles", 30))
        iterations = int(request.args.get("iterations", 100))
        w = float(request.args.get("w", 0.7))
        c1 = float(request.args.get("c1", 1.5))
        c2 = float(request.args.get("c2", 1.5))
    except ValueError:
        return jsonify({
            "error": "Invalid parameter type. All query parameters (particles, iterations, w, c1, c2) must be valid numbers."
        }), 400

    if particles <= 0 or iterations <= 0:
        return jsonify({
            "error": "particles and iterations must be positive integers greater than 0."
        }), 400

    best_pos, best_score = run_pso(
        particles=particles,
        iterations=iterations,
        w=w,
        c1=c1,
        c2=c2
    )

    return jsonify({
        "best_position": best_pos,
        "best_score": best_score,
        "parameters_used": {
            "particles": particles,
            "iterations": iterations,
            "w": w,
            "c1": c1,
            "c2": c2
        }
    }), 200


@app.post("/pso/run")
def pso_post():
    data = request.get_json(silent=True)
    if not data or not isinstance(data, dict):
        return jsonify({
            "error": "Request body must be a valid JSON object."
        }), 400

    try:
        particles = int(data.get("particles", 30))
        iterations = int(data.get("iterations", 100))
        w = float(data.get("w", 0.7))
        c1 = float(data.get("c1", 1.5))
        c2 = float(data.get("c2", 1.5))
        dimensions = int(data.get("dimensions", 2))
    except (ValueError, TypeError):
        return jsonify({
            "error": "Invalid field value. particles, iterations, dimensions, w, c1, and c2 must be numeric."
        }), 400

    if particles <= 0 or iterations <= 0 or dimensions <= 0:
        return jsonify({
            "error": "particles, iterations, and dimensions must be greater than 0."
        }), 400

    best_pos, best_score = run_pso(
        particles=particles,
        iterations=iterations,
        w=w,
        c1=c1,
        c2=c2,
        dimensions=dimensions
    )

    return jsonify({
        "message": f"PSO optimization completed successfully in {iterations} iterations across {dimensions} dimensions.",
        "best_position": best_pos,
        "best_score": best_score,
        "parameters_used": {
            "particles": particles,
            "iterations": iterations,
            "w": w,
            "c1": c1,
            "c2": c2,
            "dimensions": dimensions
        }
    }), 200


if __name__ == "__main__":
    app.run(debug=True, port=5000)