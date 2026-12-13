# quantum-bell-state
Hello Wrold in quantum computing using qiskit library to create a quantum entanglement between two qubits

Sigh!

A minimal, beginner-friendly implementation of the \(\vert{}\Phi^+\rangle\) quantum Bell state using pure **Qiskit** (without `qiskit-aer`). The script constructs a 2-qubit entangled circuit, simulates 1,024 measurement shots using `StatevectorSampler`, and generates a 3-panel visualization combining the quantum circuit, Statevector Q-sphere, and measurement probability histogram.

![Bell State Results](bell_state_results.png)

## How It Works

1. **Superposition (`H` gate):** A Hadamard gate is applied to qubit \(q_0\), placing it into an equal superposition of \(\vert{}0\rangle\) and \(\vert{}1\rangle\).
2. **Entanglement (`CNOT` gate):** A Controlled-NOT gate entangles \(q_0\) (control) and \(q_1\) (target), producing the maximally entangled Bell state:
   \[\vert{}\Phi^+\rangle = \frac{\vert{}00\rangle + \vert{}11\rangle}{\sqrt{2}}\]
3. **Statevector & Measurement:** Before measurement, the Q-sphere shows equal probability amplitudes at \(\vert{}00\rangle\) and \(\vert{}11\rangle\) with matching phase. Upon measurement across 1,024 shots, both qubits collapse to either `'00'` or `'11'` with ~50% probability each.

## Visual Breakdown

* **Left — Bell State Circuit:** The 2-qubit circuit diagram showing the Hadamard gate, CNOT gate, barrier, and classical measurement registers.
* **Center — Statevector Q-Sphere:** Multi-qubit visualization of the pre-measurement quantum state, displaying equal nodes at the north (\(\vert{}00\rangle\)) and south (\(\vert{}11\rangle\)) poles.
* **Right — Measurement Probabilities:** Histogram of simulated outcomes from `StatevectorSampler` across 1,024 shots.

## Project Structure

```text
quantum-bell-state/
├── main.py                  # experimenting
├── bell_state_results.png   # image of the bell-state
├── bell.py                  # the actual thing
└── README.md                # just a readme
```

## Setup & Usage

1. **Clone the repository:**
   ```bash
   git clone https://github.com<your-username>/quantum-bell-state.git
   cd quantum-bell-state
   ```

2. **Create and activate a virtual environment:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install qiskit matplotlib qiskit[visualization]
   ```

4. **Run the script:**
   ```bash
   python3 main.py
   ```
   Running `main.py` prints the circuit and measurement counts to the terminal.
   Running `bell.py` gives the more graphical view
