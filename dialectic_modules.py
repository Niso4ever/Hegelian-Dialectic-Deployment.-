"""
Fixed Dialectic Modules for Deployment
Includes: DialecticModule (synthesis), AntithesisModule with Tavily, FullPipeline

Updated to use Tavily web search (working API key) and proper chain of dialectic
"""

import dspy
import os
from dotenv import load_dotenv
from tavily import TavilyClient

# Load environment variables
load_dotenv(os.path.join(os.path.dirname(__file__), ".env"))
tavily_api_key = os.getenv("TAVILY_API_KEY")

from enhanced_signatures import (
    DialecticSignature,
    AntithesisSearch,
    InternalKnowledgeSignature,
    GenerateSearchQuery,
    SummarySignature
)


# ============================================================================
# Tavily Search Tool (Replaces Google Search)
# ============================================================================

def tavily_search_tool(query: str) -> str:
    """
    Search the web using Tavily for up-to-date information, facts, and context.
    This is the tool used by ReAct for antithesis generation.
    """
    try:
        client = TavilyClient(api_key=tavily_api_key)
        response = client.search(
            query=query,
            search_depth="advanced",
            max_results=3,
            include_answer=True
        )
        results = []

        if response.get("answer"):
            results.append(f"Summary: {response['answer']}")

        for res in response.get("results", []):
            title = res.get('title', 'N/A')
            content = res.get('content', 'N/A')
            url = res.get('url', 'N/A')
            results.append(f"Title: {title}\nContent: {content}\nSource: {url}")

        return "\n\n".join(results) if results else "No results found"

    except Exception as e:
        return f"Tavily search error: {str(e)}"


# ============================================================================
# Multi-Hop Retrieval Module (for Thesis Support)
# ============================================================================

class MultiHopRetriever(dspy.Module):
    """
    Multi-hop web search to build thesis support with Tavily.
    Performs iterative searches to gather comprehensive context.
    """
    def __init__(self, max_hops=2):
        super().__init__()
        self.max_hops = max_hops
        self.generate_query = dspy.ChainOfThought("question, knowledge_so_far -> query")
        self.extract_info = dspy.ChainOfThought("question, search_result -> info")

    def forward(self, question):
        context = []
        for i in range(self.max_hops):
            # Generate next search query based on what we know so far
            q_pred = self.generate_query(
                question=question,
                knowledge_so_far="\n".join(context) if context else "No prior knowledge yet"
            )

            # Search using Tavily
            search_res = tavily_search_tool(q_pred.query)

            # Extract relevant information
            info_pred = self.extract_info(question=question, search_result=search_res)
            context.append(f"[Hop {i+1}] {info_pred.info}")

        return "\n\n".join(context)


# ============================================================================
# Synthesis Module (Phase 1 - Optimized)
# ============================================================================

class DialecticModule(dspy.Module):
    """
    Core synthesis module that generates Hegelian dialectical synthesis.
    This is what gets optimized in Phase 1.
    Follows the aufhebung pattern: preserves both thesis and antithesis while transcending.
    """
    def __init__(self):
        super().__init__()
        self.synthesizer = dspy.ChainOfThought(DialecticSignature)

    def forward(self, question, context):
        return self.synthesizer(question=question, context=context)

    def load(self, path):
        """Load optimized weights"""
        try:
            self.load_state_dict(dspy.Experiment.load(path))
        except:
            super().load(path)


# ============================================================================
# Antithesis Module (Phase 2 - Optimized with Tavily)
# ============================================================================

class AntithesisModule(dspy.Module):
    """
    Standalone antithesis module for optimization.
    Uses ReAct with Tavily to find contradictions, risks, and opposing viewpoints.

    This module challenges the thesis by:
    1. Finding counter-evidence via web search
    2. Identifying risks and edge cases
    3. Presenting opposing viewpoints
    """
    def __init__(self, tools=None):
        super().__init__()
        # Use Tavily by default, or provided tools
        if tools is None:
            tools = [tavily_search_tool]

        # ReAct agent for dynamic antithesis generation
        self.antithesis_generator = dspy.ReAct(AntithesisSearch, tools=tools)

    def forward(self, question, **kwargs):
        """
        Generate antithesis that challenges the given question/thesis.

        Args:
            question: The thesis or question to challenge
            **kwargs: Extra fields from dataset (like thesis_evidence)
        """
        # Frame the question to elicit contradiction/opposition
        challenge_prompt = f"Challenge this premise and find contradicting evidence: {question}"
        result = self.antithesis_generator(question=challenge_prompt)
        return result

    def load(self, path):
        """Load optimized weights"""
        try:
            self.load_state_dict(dspy.Experiment.load(path))
        except:
            super().load(path)


# ============================================================================
# Chain of Dialectic Signatures (Following Reference Pattern)
# ============================================================================

class ThesisSignature(dspy.Signature):
    """
    Generate a clear thesis position based on question and context.
    This is the first step in the Hegelian dialectic chain.
    """
    question = dspy.InputField(desc="The question or problem to address")
    context = dspy.InputField(desc="Supporting context, research, and background information")

    thesis = dspy.OutputField(desc="A clear, committed position on the question")
    thesis_reasoning = dspy.OutputField(desc="The logic and evidence supporting this position")
    key_assumptions = dspy.OutputField(desc="2-4 key assumptions this thesis depends on")


class NegationSignature(dspy.Signature):
    """
    Find where the thesis undermines itself - internal contradictions.
    This is the antithesis step in the Hegelian dialectic.
    """
    question = dspy.InputField()
    thesis = dspy.InputField(desc="The thesis position to negate")
    thesis_reasoning = dspy.InputField()
    key_assumptions = dspy.InputField()
    antithesis_evidence = dspy.InputField(desc="External evidence challenging the thesis")

    targeted_assumption = dspy.OutputField(desc="The specific assumption being challenged")
    contradiction = dspy.OutputField(desc="The specific tension or contradiction identified")
    antithesis = dspy.OutputField(desc="The opposing position that emerges")


class SublationSignature(dspy.Signature):
    """
    Aufhebung: Synthesize thesis and antithesis into a higher unity.
    This preserves both while transcending the contradiction.
    """
    question = dspy.InputField()
    thesis = dspy.InputField()
    antithesis = dspy.InputField()
    contradiction = dspy.InputField()

    shared_framing = dspy.OutputField(desc="The hidden assumption both thesis and antithesis share")
    synthesis = dspy.OutputField(desc="A new position that dissolves the contradiction")
    preserved_from_thesis = dspy.OutputField(desc="What insight from thesis survives")
    preserved_from_antithesis = dspy.OutputField(desc="What insight from antithesis survives")
    transcended = dspy.OutputField(desc="What assumption was revealed as inadequate")
    answer = dspy.OutputField(desc="The final answer incorporating the dialectical synthesis")


# ============================================================================
# Full Dialectical Pipeline (Chain of Dialectic Pattern)
# ============================================================================

class DialecticalPipeline(dspy.Module):
    """
    Full dialectical agent pipeline following the Hegelian pattern:
    1. Thesis: Multi-hop retrieval + committed position
    2. Antithesis: ReAct + Tavily web search for contradictions
    3. Aufhebung (Synthesis): Preserve + transcend → higher unity

    This follows the Reference_Dialectic_Module pattern.
    """
    def __init__(self, load_optimized=True):
        super().__init__()

        # Step 1: Multi-Hop Retrieval for context
        self.retriever = MultiHopRetriever(max_hops=2)

        # Step 2: Thesis Generation
        self.thesis_generator = dspy.ChainOfThought(ThesisSignature)

        # Step 3: Antithesis (Optimized Phase 2)
        self.antithesis_module = AntithesisModule(tools=[tavily_search_tool])

        # Step 4: Negation (find internal contradiction)
        self.negation = dspy.ChainOfThought(NegationSignature)

        # Step 5: Sublation/Aufhebung (Optimized Phase 1)
        self.sublation = dspy.ChainOfThought(SublationSignature)

        # Load optimized weights if requested
        if load_optimized:
            self.load_optimized_weights()

    def load_optimized_weights(self):
        """Load optimized weights from Phase 1 and Phase 2"""
        # Phase 1: Synthesis weights
        p1_path = os.path.join(os.path.dirname(__file__), "optimized_synthesis_phase1.json")
        if os.path.exists(p1_path):
            try:
                print(f"  → Loading Phase 1 synthesis weights...")
                # Load into sublation module
                state = dspy.Experiment.load(p1_path)
                # Try to load into sublation
                if hasattr(self, 'sublation'):
                    self.sublation.load_state_dict(state)
                    print(f"  ✓ Phase 1 weights loaded")
            except Exception as e:
                print(f"  ⚠ Could not load Phase 1 weights: {e}")

        # Phase 2: Antithesis weights
        p2_path = os.path.join(os.path.dirname(__file__), "optimized_antithesis_phase2.json")
        if os.path.exists(p2_path):
            try:
                print(f"  → Loading Phase 2 antithesis weights...")
                self.antithesis_module.load(p2_path)
                print(f"  ✓ Phase 2 weights loaded")
            except Exception as e:
                print(f"  ⚠ Could not load Phase 2 weights: {e}")

    def forward(self, question):
        """
        Execute the full Hegelian dialectic chain.

        Returns a Prediction with:
        - thesis, antithesis, synthesis, answer
        - dialectic_history with all steps
        """
        print(f"\n{'='*60}")
        print("HEGELIAN DIALECTIC PIPELINE")
        print(f"{'='*60}")

        # ========================================
        # STEP 1: Multi-Hop Retrieval
        # ========================================
        print("\n[1/5] Multi-Hop Retrieval...")
        context = self.retriever(question)
        print(f"  ✓ Retrieved context ({len(context)} chars)")

        # ========================================
        # STEP 2: Thesis Generation
        # ========================================
        print("\n[2/5] Formulating Thesis...")
        thesis_pred = self.thesis_generator(question=question, context=context)
        thesis = thesis_pred.thesis
        thesis_reasoning = thesis_pred.thesis_reasoning
        key_assumptions = thesis_pred.key_assumptions
        print(f"  ✓ Thesis: {thesis[:100]}...")

        # ========================================
        # STEP 3: Antithesis (Optimized ReAct)
        # ========================================
        print("\n[3/5] Generating Antithesis (ReAct + Tavily)...")
        anti_pred = self.antithesis_module(question=thesis)
        antithesis_findings = getattr(anti_pred, 'antithesis_findings',
                                     getattr(anti_pred, 'reasoning', 'N/A'))
        print(f"  ✓ Antithesis found: {antithesis_findings[:100]}...")

        # ========================================
        # STEP 4: Negation (Internal Contradiction)
        # ========================================
        print("\n[4/5] Finding Internal Contradiction...")
        negation_pred = self.negation(
            question=question,
            thesis=thesis,
            thesis_reasoning=thesis_reasoning,
            key_assumptions=key_assumptions,
            antithesis_evidence=antithesis_findings
        )

        contradiction = negation_pred.contradiction
        antithesis = negation_pred.antithesis
        targeted_assumption = negation_pred.targeted_assumption
        print(f"  ✓ Contradiction: {contradiction[:100]}...")

        # ========================================
        # STEP 5: Aufhebung (Sublation/Synthesis)
        # ========================================
        print("\n[5/5] Aufhebung (Hegelian Synthesis)...")
        synthesis_pred = self.sublation(
            question=question,
            thesis=thesis,
            antithesis=antithesis,
            contradiction=contradiction
        )

        synthesis = synthesis_pred.synthesis
        answer = synthesis_pred.answer
        print(f"  ✓ Synthesis complete")

        print(f"\n{'='*60}\n")

        # Return comprehensive prediction
        return dspy.Prediction(
            # Core outputs
            thesis=thesis,
            thesis_reasoning=thesis_reasoning,
            key_assumptions=key_assumptions,

            antithesis=antithesis,
            antithesis_findings=antithesis_findings,
            contradiction=contradiction,
            targeted_assumption=targeted_assumption,

            synthesis=synthesis,
            shared_framing=synthesis_pred.shared_framing,
            preserved_from_thesis=synthesis_pred.preserved_from_thesis,
            preserved_from_antithesis=synthesis_pred.preserved_from_antithesis,
            transcended=synthesis_pred.transcended,

            answer=answer,

            # Metadata
            context=context,
            dialectic_complete=True
        )

    def load(self, path):
        """Load optimized weights for full pipeline"""
        try:
            self.load_state_dict(dspy.Experiment.load(path))
        except:
            super().load(path)


# ============================================================================
# Module Factory
# ============================================================================

def create_module(module_type="synthesis", tools=None, load_optimized=True):
    """
    Factory function to create the appropriate module.

    Args:
        module_type: One of ["synthesis", "antithesis", "pipeline"]
        tools: Optional tools for ReAct (defaults to Tavily)
        load_optimized: Whether to load optimized weights

    Returns:
        The module instance
    """
    if module_type == "synthesis":
        return DialecticModule()
    elif module_type == "antithesis":
        return AntithesisModule(tools=tools)
    elif module_type == "pipeline":
        return DialecticalPipeline(load_optimized=load_optimized)
    else:
        raise ValueError(f"Unknown module type: {module_type}. Choose from: synthesis, antithesis, pipeline")


if __name__ == "__main__":
    print("="*60)
    print("DIALECTIC MODULES - FIXED VERSION")
    print("="*60)
    print("\nUsing Tavily for web search (not Google)")
    print("Following Reference_Dialectic_Module chain pattern")
    print("\nModule types available:")
    print("  1. synthesis - Core Hegelian synthesis")
    print("  2. antithesis - ReAct + Tavily contradiction finder")
    print("  3. pipeline - Full dialectic chain (thesis → antithesis → aufhebung)")
    print("="*60)
