import random

def sphere_function(position):
    """Objective function to minimize: sum of squares (global minimum at 0)."""
    return sum(x ** 2 for x in position)

def run_pso(particles=30, iterations=100, w=0.7, c1=1.5, c2=1.5, dimensions=2, bounds=(-10.0, 10.0)):
    """
    Runs Particle Swarm Optimization and returns the best position and best fitness score.
    """
    low, high = bounds
    
    # Initialize particle positions and velocities
    positions = [[random.uniform(low, high) for _ in range(dimensions)] for _ in range(particles)]
    velocities = [[random.uniform(-1.0, 1.0) for _ in range(dimensions)] for _ in range(particles)]
    
    # Personal bests
    pbest_positions = [list(pos) for pos in positions]
    pbest_scores = [sphere_function(pos) for pos in positions]
    
    # Global best
    best_idx = pbest_scores.index(min(pbest_scores))
    gbest_position = list(pbest_positions[best_idx])
    gbest_score = pbest_scores[best_idx]
    
    # Main PSO Loop
    for _ in range(iterations):
        for i in range(particles):
            for d in range(dimensions):
                r1 = random.random()
                r2 = random.random()
                
                cognitive = c1 * r1 * (pbest_positions[i][d] - positions[i][d])
                social = c2 * r2 * (gbest_position[d] - positions[i][d])
                velocities[i][d] = (w * velocities[i][d]) + cognitive + social
                
                # Update position and clamp within bounds
                positions[i][d] += velocities[i][d]
                positions[i][d] = max(low, min(high, positions[i][d]))
            
            # Evaluate fitness
            score = sphere_function(positions[i])
            if score < pbest_scores[i]:
                pbest_scores[i] = score
                pbest_positions[i] = list(positions[i])
                
                if score < gbest_score:
                    gbest_score = score
                    gbest_position = list(positions[i])
                    
    # Round values for clean JSON output
    clean_position = [round(val, 6) for val in gbest_position]
    clean_score = round(gbest_score, 8)
    
    return clean_position, clean_score