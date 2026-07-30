"""
validate_bb84.py

Week 1 - SeQUeNCe Fundamentals

Objective
---------
1. Create a SeQUeNCe timeline.
2. Create Alice and Bob nodes.
3. Connect them using:
      - Quantum Channel
      - Classical Channel
4. Initialize the simulator.
5. Execute a minimal 2-node simulation.

"""

from sequence.kernel.timeline import Timeline
from sequence.topology.node import Node
from sequence.components.optical_channel import (
    QuantumChannel,
    ClassicalChannel,
)

# ---------------------------------------------------------
# Simulation Parameters
# ---------------------------------------------------------

SIMULATION_TIME = int(1e12)      # picoseconds
DISTANCE = 1000                  # meters
ATTENUATION = 0.0002             # dB/m


def main():

    print("=" * 70)
    print("        SeQUeNCe BB84 - Two Node Validation")
    print("=" * 70)

    # ---------------------------------------------------------
    # Create Timeline
    # ---------------------------------------------------------

    timeline = Timeline(SIMULATION_TIME)

    print(f"\nSimulation Time : {SIMULATION_TIME} ps")

    # ---------------------------------------------------------
    # Create Network Nodes
    # ---------------------------------------------------------

    alice = Node("Alice", timeline)
    bob = Node("Bob", timeline)

    print("\nCreated Nodes")
    print("----------------------------")
    print(f"Alice : {alice.name}")
    print(f"Bob   : {bob.name}")

    # ---------------------------------------------------------
    # Quantum Channel
    # ---------------------------------------------------------

    quantum_channel = QuantumChannel(
        "QuantumChannel",
        timeline,
        attenuation=ATTENUATION,
        distance=DISTANCE,
    )

    quantum_channel.set_ends(alice, bob)

    # ---------------------------------------------------------
    # Classical Channel
    # ---------------------------------------------------------

    classical_channel = ClassicalChannel(
        "ClassicalChannel",
        timeline,
        distance=DISTANCE,
    )

    classical_channel.set_ends(alice, bob)

    print("\nChannels Created")
    print("----------------------------")
    print(f"Quantum Channel   : {quantum_channel.name}")
    print(f"Classical Channel : {classical_channel.name}")

    # ---------------------------------------------------------
    # Initialize Simulation
    # ---------------------------------------------------------

    print("\nInitializing Timeline...")

    timeline.init()

    print("Initialization Successful")

    # ---------------------------------------------------------
    # Execute Simulation
    # ---------------------------------------------------------

    print("\nRunning Simulation...\n")

    timeline.run()

    print("=" * 70)
    print("Simulation Completed Successfully")
    print("=" * 70)

    print(f"Final Simulation Time : {timeline.now()} ps")


if __name__ == "__main__":
    main()
