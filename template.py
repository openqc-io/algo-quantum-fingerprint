"""Auto-generated template for quantum-fingerprint.

Migrated to four-axis model. QASM inlined so the sandbox (no file/network
access) can execute it without reading circuit.qasm at runtime.
"""


_QASM = "OPENQASM 2.0;\ninclude \"qelib1.inc\";\n// Quantum fingerprinting via SWAP test\n// q[0]: ancilla, q[1]: fingerprint of string A=0 (|0>), q[2]: fingerprint of string B=0 (|0>)\nqreg q[3];\ncreg c[1];\n// Both fingerprints are |0> (identical strings)\n// SWAP test\nh q[0];\ncswap q[0],q[1],q[2];\nh q[0];\n// P(1) = (1 - |<A|B>|^2) / 2 = 0 for identical strings\nmeasure q[0] -> c[0];\n"


class AlgorithmTemplate:

    def build(self, input_data, ctx):
        return {
            "type": "circuit",
            "qasm_code": _QASM,
        }

    def interpret(self, raw_result, input_data):
        counts = raw_result.get("counts", {})
        total = sum(counts.values()) or 1
        probabilities = {state: c / total for state, c in counts.items()}
        return {
            "counts": counts,
            "probabilities": probabilities,
            "total_shots": total,
        }
