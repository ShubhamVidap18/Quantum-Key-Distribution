"""
Step 03 - Quantum Channel Creation

Goal:
    1. Create simulation timeline
    2. Create Alice node
    3. Create Bob node
    4. Create a quantum channel
    5. Connect Alice -> Bob
    6. Initialize and validate the topology
"""

from sequence.kernel.timeline import Timeline
from sequence.topology.node import Node
from sequence.components.optical_channel import QuantumChannel


SIMULATION_TIME = 1e12

# Fiber parameters
DISTANCE = 10_000          # meters (10 km)
ATTENUATION = 0.2 / 1000   # dB per meter (0.2 dB/km)


def main():

    print("=" * 60)
    print("Creating Timeline")
    print("=" * 60)

    timeline = Timeline(SIMULATION_TIME)

    print("Timeline created.")

    print("\nCreating Nodes...")

    alice = Node("Alice", timeline)
    bob = Node("Bob", timeline)

    print(f"✓ {alice.name}")
    print(f"✓ {bob.name}")

    print("\nCreating Quantum Channel...")

    qchannel = QuantumChannel(
        "Alice_Bob_QChannel",
        timeline,
        attenuation=ATTENUATION,
        distance=DISTANCE
    )

    print(f"✓ Quantum Channel : {qchannel.name}")

    print("\nConnecting Alice --> Bob")

    qchannel.set_ends(alice, bob)

    print("✓ Quantum channel connected")

    print("\nInitializing simulation...")

    alice.init()
    bob.init()
    qchannel.init()

    timeline.init()

    print("\nRunning simulation...")

    timeline.run()

    print("\nSimulation completed successfully.")

    print(f"Simulation Time : {timeline.now()}")


if __name__ == "__main__":
    main()
