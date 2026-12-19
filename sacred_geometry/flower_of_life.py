import sys
import math

def phi_progression(steps=20):
    print(f"[flower_of_life] Calculating Phi (ϕ) sacred geometry progression over {steps} steps:")
    phi = (1 + math.sqrt(5)) / 2
    current = 1.0
    for i in range(steps):
        current *= phi
        print(f"  Step {i+1}: value = {current:.4f}")

if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "phi"
    steps = int(sys.argv[2]) if len(sys.argv) > 2 else 20
    if mode == "phi":
        phi_progression(steps)
