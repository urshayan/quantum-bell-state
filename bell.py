import matplotlib.pyplot as plt
from qiskit import QuantumCircuit
from qiskit.primitives import StatevectorSampler
from qiskit.quantum_info import Statevector
from qiskit.visualization import plot_histogram, plot_state_qsphere

# 1. build the circuit  ... hadamar gate and the controlled-not gate
circuit = QuantumCircuit(2) # two qubits
circuit.h(0)   # hadamar gate
circuit.cx(0, 1) # cnot gate 

# 2. Capture the exact Statevector before measurement
state = Statevector.from_instruction(circuit)

# 3. add measurements and run the sampler
circuit.measure_all()

sampler = StatevectorSampler()
result = sampler.run([circuit], shots=1024).result()[0]
counts = result.data.meas.get_counts()

# 4. Create a 3-panel figure (note: Q-sphere requires a 3D axis)
fig = plt.figure(figsize=(15, 4.5))
ax1 = fig.add_subplot(1, 3, 1)
ax2 = fig.add_subplot(1, 3, 2, projection="3d")
ax3 = fig.add_subplot(1, 3, 3)

# Panel 1: Circuit diagram
circuit.draw("mpl", ax=ax1)
ax1.set_title("Bell State Circuit")

# Panel 2: Q-sphere (amplitude & phase)
plot_state_qsphere(state, ax=ax2)
ax2.set_title("Statevector Q-Sphere")

# Panel 3: Measurement histogram
plot_histogram(counts, ax=ax3)
ax3.set_title("Measurement Probabilities (1024 Shots)")

# 5. save 
#plt.tight_layout()
#plt.savefig("bell_state_results.png", dpi=300, bbox_inches="tight")
plt.show()
