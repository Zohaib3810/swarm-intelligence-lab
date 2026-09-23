import random

random.seed('76')

def f(x):
    return (x - 7) ** 2 + 4

# your roll number
# the function we're minimizing

positions = [random.uniform(0, 14) for _ in range(5)]
velocities = [0 for _ in range(5)]

# each particle's own best so far
pbest_pos = positions[:]
# the swarm's best position
gbest_pos = min(pbest_pos, key=f) 

#w, c1, c2 = 0.6, 1.5, 1.5
#w, c1, c2 = 0.2, 1.5, 1.5
#w, c1, c2 = 0.9, 1.5, 1.5
#w, c1, c2 = 0.6, 0.5, 0.5
#w, c1, c2 = 0.6, 3, 3

# inertia, personal pull, swarm pull (7.000000230143498)
#7.000000019878427
#6.994022736670957
#6.999998754447604
#6.99972713900873
#w, c1, c2 = 0.2, 0.5, 0.5
#w, c1, c2 = 0.2, 3, 3
#w, c1, c2 = 0.9, 0.5, 0.5
w, c1, c2 = 0.9, 3, 3

iterations = 40

#7.000000013752793
#6.9996152665766145
#6.998287373354202
#7.0236465175746625

for it in range(iterations):
    for i in range(5):
        # random numbers assigned to r1 and r2 between 0 to 1
        r1, r2 = random.random(), random.random()
        
        # parameters assigned to velocity
        velocities[i] = w * velocities[i] + c1 * r1 * (pbest_pos[i] - positions[i]) + c2 * r2 * (gbest_pos - positions[i])
        
        # move the particle by its velocity
        positions[i] = positions[i] + velocities[i] 
        
        if f(positions[i]) < f(pbest_pos[i]):
            # remember this new personal best
            pbest_pos[i] = positions[i] 
            
    # the best pbest across the whole swarm
    gbest_pos = min(pbest_pos, key=f) 

print("Swarm converged near x = ", gbest_pos)