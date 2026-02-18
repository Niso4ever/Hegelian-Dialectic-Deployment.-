"""
Fixed Production Deployment Script for Hegelian Dialectic
Folder 27: Dialectic Deployment
Model: GPT-4o-mini

Architecture:
a) Thesis: Created based on user query + multi-hop Tavily web search
b) Antithesis:
   1. ReAct module
   2. Tavily web search
   3. LLM knowledge base
   Using optimized_antithesis_phase2.json
c) Aufhebung (Synthesis):
   Using chain of dialectic (Reference_Dialectic_Module pattern)
   Input: Thesis + Optimized Antithesis
   Using Multi-hop + Tavily web search
   Using LLM knowledge base
   Following optimized_synthesis_phase1.json
"""

import dspy
import os
import sys
import json
from dotenv import load_dotenv

# Ensure local modules can be imported
sys.path.append(os.path.dirname(__file__))

from dialectic_modules import DialecticalPipeline, create_module


# ============================================================================
# Configuration (Production)
# ============================================================================

def configure_dspy():
    """Setup DSPy with GPT-4o-mini and API key from .env"""
    load_dotenv(os.path.join(os.path.dirname(__file__), ".env"))
    openai_key = os.getenv("OPENAI_API_KEY")
    tavily_key = os.getenv("TAVILY_API_KEY")

    if not openai_key:
        print("❌ CRITICAL: OPENAI_API_KEY missing from .env file")
        return None

    if not tavily_key:
        print("⚠ WARNING: TAVILY_API_KEY missing from .env file")
        print("   Tavily search may not work properly")

    lm = dspy.LM(
        model="openai/gpt-4o-mini",
        api_key=openai_key,
        cache=True,
        temperature=0.4
    )
    dspy.configure(lm=lm)
    print(f"  ✓ DSPy configured with GPT-4o-mini")
    print(f"  ✓ Tavily API key {'found' if tavily_key else 'MISSING'}")
    return lm


# ============================================================================
# Core Inference Functions
# ============================================================================

def run_dialectic(pipeline, question):
    """
    Run the full Hegelian dialectic pipeline.

    Pipeline stages:
    1. Multi-hop retrieval (thesis support)
    2. Thesis generation
    3. Antithesis (ReAct + Tavily) - Phase 2 optimized
    4. Negation (find internal contradiction)
    5. Aufhebung (synthesis) - Phase 1 optimized

    Returns:
        Prediction with thesis, antithesis, synthesis, and final answer
    """
    try:
        pred = pipeline(question=question)
        return {
            "status": "success",
            "prediction": pred
        }
    except Exception as e:
        import traceback
        return {
            "status": "error",
            "error": str(e),
            "traceback": traceback.format_exc()
        }


def display_results(result):
    """Display dialectic results in a structured format"""
    if result["status"] != "success":
        print("\n" + "="*60)
        print("❌ ERROR")
        print("="*60)
        print(f"Error: {result['error']}")
        print(f"\nTraceback:\n{result.get('traceback', 'N/A')}")
        return

    pred = result["prediction"]

    print("\n" + "="*60)
    print("HEGELIAN DIALECTIC RESULTS")
    print("="*60)

    print("\n📘 [THESIS]")
    print("-" * 60)
    thesis = getattr(pred, 'thesis', 'N/A')
    print(f"{thesis}")

    reasoning = getattr(pred, 'thesis_reasoning', None)
    if reasoning:
        print(f"\nReasoning: {reasoning}")

    assumptions = getattr(pred, 'key_assumptions', None)
    if assumptions:
        print(f"\nKey Assumptions: {assumptions}")

    print("\n" + "="*60)
    print("📕 [ANTITHESIS]")
    print("-" * 60)
    antithesis = getattr(pred, 'antithesis', 'N/A')
    print(f"{antithesis}")

    findings = getattr(pred, 'antithesis_findings', None)
    if findings and findings != antithesis:
        print(f"\nFindings: {findings}")

    contradiction = getattr(pred, 'contradiction', None)
    if contradiction:
        print(f"\nContradiction: {contradiction}")

    print("\n" + "="*60)
    print("🧠 [AUFHEBUNG / SYNTHESIS]")
    print("-" * 60)
    synthesis = getattr(pred, 'synthesis', 'N/A')
    print(f"{synthesis}")

    shared_framing = getattr(pred, 'shared_framing', None)
    if shared_framing:
        print(f"\nShared Framing Exposed: {shared_framing}")

    preserved_thesis = getattr(pred, 'preserved_from_thesis', None)
    preserved_anti = getattr(pred, 'preserved_from_antithesis', None)
    transcended = getattr(pred, 'transcended', None)

    if preserved_thesis:
        print(f"\nPreserved from Thesis: {preserved_thesis}")
    if preserved_anti:
        print(f"Preserved from Antithesis: {preserved_anti}")
    if transcended:
        print(f"Transcended: {transcended}")

    print("\n" + "="*60)
    print("✨ [FINAL ANSWER]")
    print("-" * 60)
    answer = getattr(pred, 'answer', synthesis)
    print(f"{answer}")

    print("\n" + "="*60)


# ============================================================================
# Interactive Mode
# ============================================================================

def interactive_mode(pipeline):
    """Run in interactive mode - ask questions and get dialectic answers"""
    print("\n" + "="*60)
    print("INTERACTIVE DIALECTIC MODE")
    print("="*60)
    print("\nEnter your questions and receive Hegelian dialectic analysis")
    print("The system will:")
    print("  1. Research and formulate a thesis")
    print("  2. Find contradictions (antithesis)")
    print("  3. Synthesize a higher unity (aufhebung)")
    print("\nType 'quit' or 'exit' to stop")
    print("="*60)

    while True:
        try:
            question = input("\n🤔 Your question: ").strip()

            if question.lower() in ['quit', 'exit', 'q']:
                print("\n👋 Exiting...")
                break

            if not question:
                continue

            print("\n⚙️  Processing dialectic chain...")
            result = run_dialectic(pipeline, question)
            display_results(result)

        except KeyboardInterrupt:
            print("\n\n👋 Exiting...")
            break
        except Exception as e:
            print(f"\n❌ Error: {e}")
            import traceback
            traceback.print_exc()


# ============================================================================
# Batch Mode
# ============================================================================

def batch_mode(pipeline, questions_file):
    """Run in batch mode - process questions from a file"""
    if not os.path.exists(questions_file):
        print(f"❌ File not found: {questions_file}")
        return

    with open(questions_file, 'r') as f:
        questions = [line.strip() for line in f if line.strip()]

    print(f"\n📋 Processing {len(questions)} questions from {questions_file}")
    print("="*60)

    results = []
    for i, question in enumerate(questions, 1):
        print(f"\n[{i}/{len(questions)}] {question}")
        result = run_dialectic(pipeline, question)
        display_results(result)
        results.append({
            "question": question,
            "result": result
        })

    # Save results
    output_file = os.path.join(
        os.path.dirname(__file__),
        "reports",
        "batch_results.json"
    )
    os.makedirs(os.path.dirname(output_file), exist_ok=True)

    with open(output_file, 'w') as f:
        json.dump(results, f, indent=2, default=str)

    print(f"\n✅ Results saved to: {output_file}")


# ============================================================================
# Example Run
# ============================================================================

def run_example(pipeline):
    """Run a single example to test the system"""
    print("\n" + "="*60)
    print("RUNNING EXAMPLE DIALECTIC")
    print("="*60)

    example_question = "How can we balance AI advancement with job security?"

    print(f"\nQuestion: {example_question}")
    print("\nProcessing dialectic chain...")

    result = run_dialectic(pipeline, example_question)
    display_results(result)

    print("\n✅ Example run complete")


# ============================================================================
# Main Entry Point
# ============================================================================

if __name__ == "__main__":
    print("="*60)
    print("HEGELIAN DIALECTIC AGENT - PRODUCTION DEPLOYMENT")
    print("="*60)
    print("\nArchitecture:")
    print("  a) Thesis: Multi-hop Tavily + LLM")
    print("  b) Antithesis: ReAct + Tavily + Phase 2 weights")
    print("  c) Aufhebung: Chain of Dialectic + Phase 1 weights")
    print("="*60)

    # Setup
    lm = configure_dspy()
    if not lm:
        print("\n❌ Failed to configure DSPy. Exiting.")
        exit(1)

    # Initialize pipeline with optimized weights
    print("\n📦 Loading Dialectical Pipeline...")
    print("  → Initializing modules...")
    pipeline = DialecticalPipeline(load_optimized=True)
    print("  ✓ Pipeline ready")

    # Parse command line arguments
    if len(sys.argv) > 1:
        mode = sys.argv[1].lower()

        if mode in ["--interactive", "-i"]:
            interactive_mode(pipeline)

        elif mode in ["--batch", "-b"]:
            if len(sys.argv) < 3:
                print("❌ Usage: python run_deployment_fixed.py --batch <questions_file>")
                exit(1)
            batch_mode(pipeline, sys.argv[2])

        elif mode in ["--example", "-e"]:
            run_example(pipeline)

        elif mode in ["--question", "-q"]:
            if len(sys.argv) < 3:
                print("❌ Usage: python run_deployment_fixed.py --question '<your question>'")
                exit(1)
            question = " ".join(sys.argv[2:])
            result = run_dialectic(pipeline, question)
            display_results(result)

        elif mode in ["--help", "-h"]:
            print("\nUsage:")
            print("  python run_deployment_fixed.py [mode] [args]")
            print("\nModes:")
            print("  -i, --interactive      Interactive question-answer mode")
            print("  -e, --example          Run a single example")
            print("  -q, --question '<Q>'   Answer a single question")
            print("  -b, --batch <file>     Process questions from file")
            print("  -h, --help             Show this help")
            print("\nExamples:")
            print("  python run_deployment_fixed.py --interactive")
            print("  python run_deployment_fixed.py --question 'How should we regulate AI?'")
            print("  python run_deployment_fixed.py --batch questions.txt")

        else:
            print(f"❌ Unknown mode: {mode}")
            print("   Run with --help for usage information")

    else:
        # Default: run example
        run_example(pipeline)
        print("\n" + "="*60)
        print("To run in interactive mode:")
        print("  python run_deployment_fixed.py --interactive")
        print("="*60)
