"""
Quantum Cognition Exploration Framework
Investigates quantum mechanical aspects of human cognition
Author: Pranay M
"""

import ollama
import json
import math
import cmath
import random
from datetime import datetime
from pathlib import Path
from dataclasses import dataclass, field
from typing import List, Dict, Tuple, Complex
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.prompt import Prompt, Confirm
from rich.progress import Progress, SpinnerColumn, TextColumn
import sys

console = Console()
MODEL = "llama3.2"
DATA_DIR = Path("quantum_cog_data")
DATA_DIR.mkdir(exist_ok=True)


# ============= Quantum State Representations =============

class QuantumCognitiveState:
    """Represent cognitive states as quantum superpositions"""
    
    def __init__(self, dimensions: int = 2):
        self.dimensions = dimensions
        self.amplitudes = [complex(1/math.sqrt(dimensions), 0)] * dimensions
        self.basis_labels = [f"state_{i}" for i in range(dimensions)]
    
    def set_basis(self, labels: List[str]):
        """Set meaningful labels for basis states"""
        self.basis_labels = labels[:self.dimensions]
        self.dimensions = len(self.basis_labels)
        self.amplitudes = [complex(1/math.sqrt(self.dimensions), 0)] * self.dimensions
    
    def set_amplitudes(self, amplitudes: List[complex]):
        """Set state amplitudes (auto-normalizes)"""
        norm = math.sqrt(sum(abs(a)**2 for a in amplitudes))
        self.amplitudes = [a/norm for a in amplitudes]
    
    def get_probabilities(self) -> Dict[str, float]:
        """Get measurement probabilities"""
        return {label: abs(amp)**2 for label, amp in zip(self.basis_labels, self.amplitudes)}
    
    def measure(self) -> str:
        """Simulate quantum measurement (collapse)"""
        probs = self.get_probabilities()
        r = random.random()
        cumulative = 0
        for label, prob in probs.items():
            cumulative += prob
            if r <= cumulative:
                # Collapse to this state
                idx = self.basis_labels.index(label)
                self.amplitudes = [complex(0, 0)] * self.dimensions
                self.amplitudes[idx] = complex(1, 0)
                return label
        return self.basis_labels[-1]
    
    def apply_rotation(self, theta: float, axis: int = 0):
        """Apply rotation (like belief update)"""
        if self.dimensions != 2:
            return
        cos_t = math.cos(theta/2)
        sin_t = math.sin(theta/2)
        a, b = self.amplitudes
        if axis == 0:  # X rotation
            self.amplitudes = [
                cos_t * a - 1j * sin_t * b,
                -1j * sin_t * a + cos_t * b
            ]
        elif axis == 2:  # Z rotation
            self.amplitudes = [
                cmath.exp(-1j * theta/2) * a,
                cmath.exp(1j * theta/2) * b
            ]


class QuantumDecisionModel:
    """Quantum model of decision making"""
    
    def __init__(self, options: List[str]):
        self.options = options
        self.state = QuantumCognitiveState(len(options))
        self.state.set_basis(options)
        self.context_history = []
    
    def apply_context(self, context: str, influence_strengths: Dict[str, float]):
        """Apply contextual influence (non-commutative)"""
        self.context_history.append(context)
        
        # Modify amplitudes based on context influence
        new_amps = []
        for i, opt in enumerate(self.options):
            influence = influence_strengths.get(opt, 0)
            phase_shift = influence * math.pi / 4
            new_amps.append(self.state.amplitudes[i] * cmath.exp(1j * phase_shift))
        
        self.state.set_amplitudes(new_amps)
    
    def get_decision_probs(self) -> Dict[str, float]:
        """Get current decision probabilities"""
        return self.state.get_probabilities()
    
    def decide(self) -> str:
        """Make a decision (measurement)"""
        return self.state.measure()


# ============= Quantum Cognition Tests =============

class OrderEffectsTester:
    """Test for quantum-like order effects in cognition"""
    
    def design_experiment(self, topic: str) -> str:
        """Design an order effects experiment"""
        prompt = f"""Design a psychological experiment to test quantum-like order effects for:

TOPIC: {topic}

In quantum cognition, asking questions A then B can give different results than B then A.
This violates classical probability.

Design:
1. **Question A**: A judgment or decision question
2. **Question B**: A related question
3. **Prediction**: How should order affect responses?
4. **Control Group**: What baseline is needed?
5. **Quantum Interpretation**: How does QC explain predicted effects?
6. **Classical Alternative**: What would classical probability predict?

Format as a rigorous experimental protocol."""

        response = ollama.generate(model=MODEL, prompt=prompt)
        return response['response']
    
    def analyze_results(self, ab_results: Dict, ba_results: Dict) -> str:
        """Analyze results for order effects"""
        prompt = f"""Analyze these results for quantum-like order effects:

ORDER A→B RESULTS: {json.dumps(ab_results)}
ORDER B→A RESULTS: {json.dumps(ba_results)}

Calculate and interpret:
1. **QQ Equality Test**: Does P(yes,A) + P(yes,B|no_A) = P(yes,B) + P(yes,A|no_B)?
2. **Effect Size**: How large is the order effect?
3. **Quantum Model Fit**: Does a quantum model explain this better than classical?
4. **Interference Terms**: Evidence for quantum interference?
5. **Conclusions**: Support for quantum cognition?"""

        response = ollama.generate(model=MODEL, prompt=prompt)
        return response['response']


class ConjunctionFallacyAnalyzer:
    """Analyze conjunction fallacy through quantum lens"""
    
    def analyze_scenario(self, description: str, events: List[str]) -> str:
        """Analyze a potential conjunction fallacy scenario"""
        prompt = f"""Analyze this scenario for conjunction fallacy through quantum cognition:

SCENARIO: {description}
EVENTS TO JUDGE: {json.dumps(events)}

The conjunction fallacy is when P(A∧B) > P(B), violating classical probability.
Quantum cognition explains this through interference.

Analyze:
1. **Classical Analysis**: What should probabilities be classically?
2. **Observed Pattern**: What do people typically judge?
3. **Quantum Model**: How does superposition explain the fallacy?
4. **Interference Terms**: How do event representations interfere?
5. **Similarity Space**: How are events embedded in cognitive space?"""

        response = ollama.generate(model=MODEL, prompt=prompt)
        return response['response']


class QuantumConsciousnessProbe:
    """Explore quantum theories of consciousness"""
    
    def analyze_theory(self, theory_name: str) -> str:
        """Analyze a quantum consciousness theory"""
        prompt = f"""Analyze this quantum theory of consciousness:

THEORY: {theory_name}

Provide rigorous analysis:
1. **Core Claims**: What does the theory propose?
2. **Quantum Mechanisms**: What quantum effects are invoked?
3. **Biological Plausibility**: Can quantum effects persist in warm, wet brains?
4. **Experimental Predictions**: What would confirm or refute it?
5. **Decoherence Problem**: How does it address environmental decoherence?
6. **Competing Explanations**: What classical alternatives exist?
7. **Scientific Status**: Current evidence and consensus

Be balanced and scientifically rigorous."""

        response = ollama.generate(model=MODEL, prompt=prompt)
        return response['response']
    
    def compare_theories(self) -> str:
        """Compare major quantum consciousness theories"""
        prompt = """Compare major quantum theories of consciousness:

1. **Orchestrated Objective Reduction (Orch-OR)**: Penrose-Hameroff
2. **Quantum Brain Dynamics**: Umezawa, Vitiello
3. **Quantum Cognition** (not consciousness): Busemeyer, Bruza
4. **Holonomic Brain Theory**: Pribram

For each:
- Key claims
- Quantum mechanisms
- Evidence for/against
- Scientific reception

Then provide overall assessment of quantum approaches to mind."""

        response = ollama.generate(model=MODEL, prompt=prompt)
        return response['response']


class QuantumProbabilityCalculator:
    """Calculate quantum probabilities for cognitive scenarios"""
    
    def calculate_interference(self, path_a: float, path_b: float, phase_diff: float) -> dict:
        """Calculate quantum interference effects"""
        # Classical probability
        classical = path_a + path_b
        
        # Quantum probability with interference
        interference = 2 * math.sqrt(path_a * path_b) * math.cos(phase_diff)
        quantum = path_a + path_b + interference
        
        return {
            "classical_probability": round(classical, 4),
            "quantum_probability": round(min(1, max(0, quantum)), 4),
            "interference_term": round(interference, 4),
            "phase_difference": round(phase_diff, 4),
            "constructive": interference > 0,
            "effect_size": round(abs(quantum - classical), 4)
        }


# ============= Simulation Framework =============

class QuantumCognitionSimulator:
    """Simulate quantum cognitive processes"""
    
    def simulate_decision(self, scenario: str, options: List[str], contexts: List[str]) -> str:
        """Simulate quantum decision making"""
        prompt = f"""Simulate quantum decision making:

SCENARIO: {scenario}
OPTIONS: {json.dumps(options)}
CONTEXTS TO APPLY (in order): {json.dumps(contexts)}

Model the decision process quantum-mechanically:
1. **Initial Superposition**: Equal superposition of options
2. **Context Effects**: How each context rotates the state
3. **Order Dependence**: How order matters
4. **Final State**: Resulting probability distribution
5. **Measurement**: Simulated decision outcome
6. **Classical Comparison**: How would classical model differ?

Show the mathematical evolution if possible."""

        response = ollama.generate(model=MODEL, prompt=prompt)
        return response['response']


# ============= CLI Interface =============

def show_banner():
    banner = """
╔══════════════════════════════════════════════════════════════╗
║       ⚛️ Quantum Cognition Exploration Framework ⚛️          ║
║          Quantum Mechanics of Human Thought                  ║
║                    Author: Pranay M                          ║
╚══════════════════════════════════════════════════════════════╝
    """
    console.print(Panel(banner, style="bold cyan"))


def show_menu():
    table = Table(title="Quantum Cognition Tools", show_header=False, box=None)
    table.add_column("Option", style="cyan")
    table.add_column("Description")
    
    table.add_row("1", "🎲 Quantum Decision Model")
    table.add_row("2", "📊 Order Effects Experiment")
    table.add_row("3", "🎯 Conjunction Fallacy Analysis")
    table.add_row("4", "🧠 Quantum Consciousness Theories")
    table.add_row("5", "🌊 Calculate Interference")
    table.add_row("6", "🔬 Simulate Decision Process")
    table.add_row("7", "📈 Compare Theories")
    table.add_row("0", "🚪 Exit")
    
    console.print(table)


def quantum_decision():
    console.print("\n[cyan]Quantum Decision Model[/cyan]")
    options_input = Prompt.ask("Decision options (comma-separated)", default="accept,reject")
    options = [o.strip() for o in options_input.split(",")]
    
    model = QuantumDecisionModel(options)
    console.print(f"Initial probabilities: {model.get_decision_probs()}")
    
    while True:
        context = Prompt.ask("Add context (or 'decide')", default="decide")
        if context.lower() == 'decide':
            break
        
        influences = {}
        for opt in options:
            inf = float(Prompt.ask(f"  Influence on {opt} (-1 to 1)", default="0"))
            influences[opt] = inf
        
        model.apply_context(context, influences)
        console.print(f"Updated probabilities: {model.get_decision_probs()}")
    
    decision = model.decide()
    console.print(f"\n[green]Decision: {decision}[/green]")
    console.print(f"Context order: {model.context_history}")


def order_effects():
    topic = Prompt.ask("Topic for order effects experiment", default="political attitudes")
    
    tester = OrderEffectsTester()
    
    with Progress(SpinnerColumn(), TextColumn("Designing experiment...")) as progress:
        task = progress.add_task("", total=None)
        experiment = tester.design_experiment(topic)
    
    console.print(Panel(experiment, title="Order Effects Experiment Design"))


def conjunction_fallacy():
    description = Prompt.ask("Describe scenario", default="Linda is a bank teller")
    events_input = Prompt.ask("Events to judge (comma-separated)", 
                              default="bank teller,feminist bank teller")
    events = [e.strip() for e in events_input.split(",")]
    
    analyzer = ConjunctionFallacyAnalyzer()
    
    with Progress(SpinnerColumn(), TextColumn("Analyzing...")) as progress:
        task = progress.add_task("", total=None)
        analysis = analyzer.analyze_scenario(description, events)
    
    console.print(Panel(analysis, title="Conjunction Fallacy Analysis"))


def quantum_consciousness():
    theory = Prompt.ask("Theory to analyze", 
                       default="Orchestrated Objective Reduction (Orch-OR)")
    
    probe = QuantumConsciousnessProbe()
    
    with Progress(SpinnerColumn(), TextColumn("Analyzing theory...")) as progress:
        task = progress.add_task("", total=None)
        analysis = probe.analyze_theory(theory)
    
    console.print(Panel(analysis, title=f"Analysis: {theory}"))


def calculate_interference():
    console.print("\n[cyan]Quantum Interference Calculator[/cyan]")
    path_a = float(Prompt.ask("Probability amplitude path A", default="0.5"))
    path_b = float(Prompt.ask("Probability amplitude path B", default="0.5"))
    phase = float(Prompt.ask("Phase difference (radians)", default="0"))
    
    calc = QuantumProbabilityCalculator()
    result = calc.calculate_interference(path_a, path_b, phase)
    
    table = Table(title="Interference Calculation")
    table.add_column("Measure", style="cyan")
    table.add_column("Value", style="green")
    
    for key, value in result.items():
        table.add_row(key.replace("_", " ").title(), str(value))
    
    console.print(table)


def simulate_decision():
    scenario = Prompt.ask("Decision scenario", default="choosing a vacation destination")
    options_input = Prompt.ask("Options (comma-separated)", default="beach,mountains,city")
    options = [o.strip() for o in options_input.split(",")]
    contexts_input = Prompt.ask("Contexts to apply (comma-separated)", 
                                default="budget concerns,adventure seeking")
    contexts = [c.strip() for c in contexts_input.split(",")]
    
    simulator = QuantumCognitionSimulator()
    
    with Progress(SpinnerColumn(), TextColumn("Simulating...")) as progress:
        task = progress.add_task("", total=None)
        simulation = simulator.simulate_decision(scenario, options, contexts)
    
    console.print(Panel(simulation, title="Quantum Decision Simulation"))


def compare_all_theories():
    probe = QuantumConsciousnessProbe()
    
    with Progress(SpinnerColumn(), TextColumn("Comparing theories...")) as progress:
        task = progress.add_task("", total=None)
        comparison = probe.compare_theories()
    
    console.print(Panel(comparison, title="Quantum Consciousness Theories Comparison"))


def main():
    show_banner()
    
    try:
        ollama.list()
    except Exception:
        console.print("[red]Error: Ollama not running. Start with: ollama serve[/red]")
        sys.exit(1)
    
    while True:
        show_menu()
        choice = Prompt.ask("\nSelect option", default="0")
        
        actions = {
            "1": quantum_decision, "2": order_effects, "3": conjunction_fallacy,
            "4": quantum_consciousness, "5": calculate_interference,
            "6": simulate_decision, "7": compare_all_theories
        }
        
        if choice == "0":
            console.print("[yellow]Think quantumly! ⚛️[/yellow]")
            break
        elif choice in actions:
            actions[choice]()
        else:
            console.print("[red]Invalid option[/red]")
        
        console.print("\n" + "="*60 + "\n")


if __name__ == "__main__":
    main()
