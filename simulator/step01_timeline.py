"""
validate_bb84.py

Week 1
Basic SeQUeNCe Validation

Goal:
1. Create a simulation timeline.
2. Initialize the simulator.
3. Run an empty simulation.
4. Verify SeQUeNCe installation.
"""

from sequence.kernel.timeline import Timeline


SIMULATION_TIME = 1e12  # picoseconds


def main():

    print("=" * 60)
    print("Initializing SeQUeNCe Timeline")
    print("=" * 60)

    timeline = Timeline(SIMULATION_TIME)

    print(f"Simulation stop time : {SIMULATION_TIME}")
    print(f"Current simulation time : {timeline.now()}")

    print("\nRunning simulation...\n")

    timeline.init()
    timeline.run()

    print("Simulation completed successfully.")
    print(f"Final simulation time : {timeline.now()}")


if __name__ == "__main__":
    main()
