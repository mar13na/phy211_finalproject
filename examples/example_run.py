import numpy as np
from transitmodel import model, run_sim

# Transit model
time = np.linspace(0, 30, 1000)
flux = model(time, 0.05, 5, 0.5, 2)
print("First 5 flux values:", flux[:5])

# Example of run_sim function
run_sim(5, 2, 0.05, 0.5, "Run 1")