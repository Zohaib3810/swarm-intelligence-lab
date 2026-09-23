import random

random.seed(76)

def f(x):
    return (x - 7) ** 2 + 4

positions = [random.uniform(0, 14) for _ in range(10)]
velocities = [0 for _ in range(10)]

pbest_pos = positions[:]
gbest_pos = min(pbest_pos, key=f)

w, c1, c2 = 0.6, 1.5, 1.5
iterations = 40

for iteration in range(iterations):
    for i in range(10):
        r1 = random.random()
        r2 = random.random()
        
        velocities[i] = (
            w * velocities[i] 
            + c1 * r1 * (pbest_pos[i] - positions[i]) 
            + c2 * r2 * (gbest_pos - positions[i])
        )
        
        positions[i] = positions[i] + velocities[i]
        positions[i] = max(0, min(14, positions[i]))
        
        if f(positions[i]) < f(pbest_pos[i]):
            pbest_pos[i] = positions[i]
            
    gbest_pos = min(pbest_pos, key=f)

print("Roll Number:", 75)
print("Best Position:", gbest_pos)
print("Minimum Function Value:", f(gbest_pos))
print("Expected Minimum Position: 7")
print("Expected Minimum Value: 4")