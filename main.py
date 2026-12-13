import matplotlib.pyplot as plt
from qiskit import QuantumCircuit
from qiskit.primitives import StatevectorSampler
from qiskit.visualization import plot_histogram

circuit = QuantumCircuit(2)
circuit.h(0)
circuit.cx(0, 1)
circuit.measure_all()
print(circuit.draw())

sampler = StatevectorSampler()
job = sampler.run([circuit], shots=1024)
result = job.result()[0]
counts = result.data.meas.get_counts()

print(counts)

# Create and display the plot
plot_histogram(counts)
plt.show()
