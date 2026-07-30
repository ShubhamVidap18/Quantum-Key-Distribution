"""
Step 1

Create two QKD nodes.

Goal:
    • Create simulation timeline
    • Create Alice
    • Create Bob
    • Initialize nodes
    • Run simulator
"""

from sequence.kernel.timeline import Timeline
from sequence.topology.node import Node


SIMULATION_TIME = 1e12


def main():

    print("\n===== Creating Timeline =====")

    timeline = Timeline(SIMULATION_TIME)

    print("Timeline created.")

    print("\n===== Creating Nodes =====")

    alice = Node(
        "Alice",
        timeline
    )

    bob = Node(
        "Bob",
        timeline
    )

    print(f"Node created : {alice.name}")
    print(f"Node created : {bob.name}")

    print("\n===== Initializing Nodes =====")

    alice.init()
    bob.init()

    print("Nodes initialized.")

    print("\n===== Running Timeline =====")

    timeline.init()
    timeline.run()

    print("\nSimulation finished.")

    print(f"Simulation Time : {timeline.now()}")


if __name__ == "__main__":
    main()
