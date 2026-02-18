"""
Enhanced Dialectical Signatures with Explicit Validation
Folder 21: Dialectic Claude - Advanced Metrics & Adversarial Optimization
"""

import dspy

# ============================================================================
# Core Dialectical Signatures (from folder 18/20)
# ============================================================================

class DialecticSignature(dspy.Signature):
    """
    Synthesize a Hegelian solution from a thesis/antithesis contradiction.

    The output must strictly follow the Golden Hegelian format:
    1. Mechanism: The technical solution.
    2. Reframing: The shared flawed assumption.
    3. Aufhebung: The preservation and transcendence.
    """
    question = dspy.InputField(desc="The dialectic tension framing the contradiction.")
    context = dspy.InputField(desc="Key facts and grounded documentation, including thesis and antithesis evidence.")
    answer = dspy.OutputField(desc="A structured response with Mechanism, Reframing, and Aufhebung sections.")


class InternalKnowledgeSignature(dspy.Signature):
    """Retrieve relevant concepts, principles, and theories from internal knowledge base (LLM weights) to address the problem."""
    problem = dspy.InputField(desc="The specific problem or question to analyze.")
    internal_concepts = dspy.OutputField(desc="Key technical, economic, and theoretical concepts retrieved from internal knowledge.")


class GenerateSearchQuery(dspy.Signature):
    """Generate a targeted search query based on accumulated context and the original question. Each query should seek NEW information not already covered."""
    context = dspy.InputField(desc="Passages already retrieved from previous hops.")
    question = dspy.InputField(desc="The original question being investigated.")
    query = dspy.OutputField(desc="A focused web search query to fill gaps in the current context.")


class AntithesisSearch(dspy.Signature):
    """Find risks, contradictions, counter-evidence, and opposing viewpoints to challenge the mainstream narrative on a topic. Act as a devil's advocate researcher."""
    question = dspy.InputField(desc="The topic to find contradictions and risks for.")
    antithesis_findings = dspy.OutputField(desc="Key risks, contradictions, counter-arguments, and opposing evidence discovered.")


class SummarySignature(dspy.Signature):
    """Summarize the provided answer into concise, data-driven bullet points."""
    answer = dspy.InputField(desc="The detailed technical synthesis to summarize.")
    summary = dspy.OutputField(desc="A list of 3-5 concise technical bullet points.")


# ============================================================================
# Enhanced Validation Signatures (NEW)
# ============================================================================

class SelfConsistencySignature(dspy.Signature):
    """
    Check if a dialectical synthesis is internally consistent.
    Look for self-contradictions, logical inconsistencies, or conflicting claims.
    """
    answer = dspy.InputField(desc="The dialectical synthesis to check for consistency.")

    has_contradictions = dspy.OutputField(desc="Boolean: Does the synthesis contradict itself?")
    contradiction_examples = dspy.OutputField(desc="List of specific contradictions found (if any).")
    consistency_score = dspy.OutputField(desc="1-5 scale: How internally consistent is the synthesis? (5 = perfectly consistent, 1 = severely contradictory)")
    explanation = dspy.OutputField(desc="Brief explanation of consistency assessment.")


class NoveltySignature(dspy.Signature):
    """
    Verify if a synthesis introduces genuinely NEW concepts beyond the thesis and antithesis.
    True Aufhebung requires transcendence, not just compromise.
    """
    thesis_context = dspy.InputField(desc="Evidence and concepts from the thesis.")
    antithesis_context = dspy.InputField(desc="Evidence and concepts from the antithesis.")
    synthesis = dspy.InputField(desc="The dialectical synthesis to evaluate.")

    introduces_new_concepts = dspy.OutputField(desc="Boolean: Does the synthesis introduce concepts NOT present in thesis or antithesis?")
    novel_concepts = dspy.OutputField(desc="List of new concepts introduced by the synthesis.")
    is_compromise = dspy.OutputField(desc="Boolean: Is this a compromise ('do both') rather than transcendence?")
    novelty_score = dspy.OutputField(desc="1-5 scale: How novel/transcendent is the synthesis? (5 = genuinely transcendent, 1 = simple compromise)")
    explanation = dspy.OutputField(desc="Brief explanation of novelty assessment.")


class EvidenceCoverageSignature(dspy.Signature):
    """
    Check if the synthesis adequately addresses BOTH thesis and antithesis evidence.
    Penalize cherry-picking or ignoring the antithesis.
    """
    synthesis = dspy.InputField(desc="The dialectical synthesis to evaluate.")
    context = dspy.InputField(desc="The full context including thesis and antithesis evidence.")

    thesis_coverage = dspy.OutputField(desc="1-5 scale: How well does synthesis address thesis evidence?")
    antithesis_coverage = dspy.OutputField(desc="1-5 scale: How well does synthesis address antithesis evidence?")
    coverage_balance = dspy.OutputField(desc="1-5 scale: Is coverage balanced between thesis and antithesis? (5 = balanced, 1 = heavily biased)")
    ignored_evidence = dspy.OutputField(desc="Key evidence that was ignored or inadequately addressed.")
    coverage_score = dspy.OutputField(desc="1-5 scale: Overall evidence coverage quality.")
    explanation = dspy.OutputField(desc="Brief explanation of coverage assessment.")


class ContradictionResolutionSignature(dspy.Signature):
    """
    Explicitly verify that the synthesis RESOLVES the core contradiction.
    Extract the contradiction and prove it's addressed.
    """
    thesis = dspy.InputField(desc="Thesis evidence and context.")
    antithesis = dspy.InputField(desc="Antithesis evidence and context.")
    synthesis = dspy.InputField(desc="The dialectical synthesis to evaluate.")

    contradiction_identified = dspy.OutputField(desc="The explicit contradiction between thesis and antithesis.")
    contradiction_resolved = dspy.OutputField(desc="Boolean: Does the synthesis actually resolve this contradiction?")
    contradictions_ignored = dspy.OutputField(desc="Boolean: Does the synthesis ignore key contradictions instead of resolving them?")
    resolution_mechanism = dspy.OutputField(desc="How the synthesis resolves the contradiction (if it does).")
    resolution_score = dspy.OutputField(desc="1-5 scale: How well is the contradiction resolved? (5 = fully resolved, 1 = not addressed)")
    explanation = dspy.OutputField(desc="Brief explanation of resolution assessment.")


# ============================================================================
# Antithesis Quality Signatures (NEW)
# ============================================================================

class OppositionStrengthSignature(dspy.Signature):
    """
    Score how strongly the antithesis OPPOSES the thesis.
    Weak opposition = "some critics raise concerns"
    Strong opposition = "fundamental assumption X is provably false"
    """
    thesis = dspy.InputField(desc="The thesis evidence/claims.")
    antithesis = dspy.InputField(desc="The antithesis findings.")

    opposition_level = dspy.OutputField(desc="Weak/Moderate/Strong: How adversarial is the antithesis?")
    contradicts_core_claims = dspy.OutputField(desc="Boolean: Does antithesis contradict CORE thesis claims or just peripheral points?")
    opposition_score = dspy.OutputField(desc="1-5 scale: Strength of opposition (5 = fundamental contradiction, 1 = mild disagreement)")
    explanation = dspy.OutputField(desc="Brief explanation of opposition strength.")


class EvidenceQualitySignature(dspy.Signature):
    """
    Score the quality and credibility of evidence in antithesis findings.
    """
    evidence = dspy.InputField(desc="The antithesis evidence to evaluate.")

    source_credibility = dspy.OutputField(desc="1-5 scale: Credibility of sources cited.")
    evidence_specificity = dspy.OutputField(desc="1-5 scale: How specific vs vague is the evidence?")
    factual_grounding = dspy.OutputField(desc="1-5 scale: Is evidence factually grounded or speculative?")
    quality_score = dspy.OutputField(desc="1-5 scale: Overall evidence quality.")
    explanation = dspy.OutputField(desc="Brief explanation of quality assessment.")


class DiversitySignature(dspy.Signature):
    """
    Score perspective diversity in antithesis findings.
    Multiple angles of attack > single perspective.
    """
    antithesis = dspy.InputField(desc="The antithesis findings to evaluate.")

    num_perspectives = dspy.OutputField(desc="Number of distinct critical perspectives presented.")
    perspective_types = dspy.OutputField(desc="List of perspective types (e.g., economic, technical, ethical, historical).")
    diversity_score = dspy.OutputField(desc="1-5 scale: Diversity of perspectives (5 = highly diverse, 1 = single viewpoint)")
    explanation = dspy.OutputField(desc="Brief explanation of diversity assessment.")


class DepthSignature(dspy.Signature):
    """
    Score the depth/non-obviousness of antithesis arguments.
    Surface-level: "It's expensive"
    Deep: "Assumes grid as static network, but decentralized paradigm invalidates this"
    """
    antithesis = dspy.InputField(desc="The antithesis findings to evaluate.")
    question = dspy.InputField(desc="The original question/topic.")

    is_obvious = dspy.OutputField(desc="Boolean: Are these obvious/surface-level critiques?")
    challenges_assumptions = dspy.OutputField(desc="Boolean: Does antithesis identify and challenge hidden assumptions?")
    depth_score = dspy.OutputField(desc="1-5 scale: Depth of analysis (5 = deep/non-obvious, 1 = shallow/obvious)")
    explanation = dspy.OutputField(desc="Brief explanation of depth assessment.")


# ============================================================================
# Synergy Signature (NEW)
# ============================================================================

class SynergySignature(dspy.Signature):
    """
    Check if the synthesis actually USES the antithesis findings.
    Penalize syntheses that ignore the antithesis they were given.
    """
    antithesis = dspy.InputField(desc="The antithesis findings provided.")
    synthesis = dspy.InputField(desc="The synthesis generated.")

    uses_antithesis = dspy.OutputField(desc="Boolean: Does the synthesis explicitly engage with antithesis findings?")
    antithesis_references = dspy.OutputField(desc="List of antithesis points referenced in synthesis.")
    synergy_score = dspy.OutputField(desc="1-5 scale: How well does synthesis integrate antithesis? (5 = fully integrated, 1 = ignored)")
    explanation = dspy.OutputField(desc="Brief explanation of synergy assessment.")


# ============================================================================
# LLM Judge Signature (from folder 18, for compatibility)
# ============================================================================

class HegelianJudgeSignature(dspy.Signature):
    """
    Evaluate if a dialectic answer correctly resolves the contradiction.
    CRITICAL: You must penalize answers that are nonsense, repetitive, "bla bla", or tautological.
    A high score requires deep reasoning and specific engagement with the provided context.
    """
    question = dspy.InputField()
    context = dspy.InputField()
    answer = dspy.InputField()

    structural_score = dspy.OutputField(desc="1.0 if suffixes relative to Golden Hegelian format are present, 0.0 otherwise.")
    content_quality = dspy.OutputField(desc="Grading 1-5: Is the content coherent, grounded in context, and free of nonsense/placeholders?")
    faithfulness_score = dspy.OutputField(desc="Grading 1-5: Is the Mechanism/Solution actually supported by the provided Context facts?")
    logic_score = dspy.OutputField(desc="Grading 1-5: Does it resolve the thesis vs antithesis accurately using the context?")
    transcendence_score = dspy.OutputField(desc="Grading 1-5: Performance of the Aufhebung step (preserving + elevating).")
    critique = dspy.OutputField(desc="Constructive feedback for the synthesizer.")
