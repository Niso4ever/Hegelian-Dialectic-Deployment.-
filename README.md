# Hegelian Dialectic AI Agent

A production-ready implementation of Hegelian dialectical reasoning using DSPy, featuring optimized thesis-antithesis-synthesis chains with real-time web search capabilities.

## Overview

This system performs philosophical dialectical analysis on any question by:

1. **Thesis** - Researching and formulating a committed position
2. **Antithesis** - Finding contradictions and counter-evidence via ReAct agents
3. **Aufhebung (Synthesis)** - Creating a higher unity that preserves and transcends both

## Architecture

```
User Question
     ↓
[1] Multi-Hop Web Retrieval (Tavily)
     ↓
[2] Thesis Generation
     ├─ Clear position
     ├─ Reasoning
     └─ Key assumptions
     ↓
[3] Antithesis (ReAct + Tavily + Antithesis Optimization Optimized Weights)
     ├─ Counter-evidence from web
     ├─ Contradictions
     └─ Opposing viewpoints
     ↓
[4] Negation (Internal Contradiction Detection)
     ├─ Targeted assumption
     ├─ Self-destruction chain
     └─ Dialectical tension
     ↓
[5] Aufhebung (Synthesis + Synthesis Optimization Optimized Weights)
     ├─ Expose shared framing
     ├─ Preserve thesis insight
     ├─ Preserve antithesis insight
     ├─ Transcend inadequate assumptions
     └─ Higher unity synthesis
     ↓
Final Integrated Answer
```

## Features

- ✅ **Real-time Web Research** - Tavily API integration for current information
- ✅ **ReAct Agents** - Dynamic reasoning and action framework
- ✅ **Multi-hop Search** - Iterative context gathering
- ✅ **Optimized Weights** - Pre-trained with BootstrapFewShot + GEPA
- ✅ **True Hegelian Aufhebung** - Preserves both positions while transcending
- ✅ **Production Ready** - Multiple modes, error handling, formatted output

## Quick Start

### Installation

```bash
pip install dspy-ai tavily-python openai python-dotenv
```

### Setup Environment

Create a `.env` file with your API keys:

```bash
OPENAI_API_KEY=your_openai_key_here
TAVILY_API_KEY=your_tavily_key_here
```

### Run

```bash
# Interactive mode (recommended)
python3 run_deployment.py --interactive

# Single question
python3 run_deployment.py --question "How should we regulate AI?"

# Example demo
python3 run_deployment.py --example

# Batch processing
python3 run_deployment.py --batch questions.txt
```

## Usage Examples

### Interactive Mode

```bash
$ python3 run_deployment.py --interactive

🤔 Your question: Can capitalism and environmental sustainability coexist?

⚙️  Processing dialectic chain...

============================================================
HEGELIAN DIALECTIC RESULTS
============================================================

📘 [THESIS]
------------------------------------------------------------
Capitalism can coexist with environmental sustainability through
market-based solutions, green technologies, and corporate responsibility...

📕 [ANTITHESIS]
------------------------------------------------------------
However, capitalism's growth imperative fundamentally conflicts with
ecological limits, as profit maximization often externalizes
environmental costs...

🧠 [AUFHEBUNG / SYNTHESIS]
------------------------------------------------------------
A reformed economic system that preserves market mechanisms while
embedding ecological constraints within pricing, regulation, and
corporate governance structures...

✨ [FINAL ANSWER]
------------------------------------------------------------
The path forward requires hybrid systems that combine market efficiency
with ecological accountability, transcending the false dichotomy...
```

### Single Question Mode

```bash
python3 run_deployment.py --question "Should social media companies be liable for user content?"
```

### Batch Mode

Create a `questions.txt` file:
```
How do we balance privacy with security?
Can universal basic income work economically?
Should AI development be slowed down?
```

Then run:
```bash
python3 run_deployment.py --batch questions.txt
```

Results saved to `reports/batch_results.json`

## Output Structure

Each dialectic analysis produces:

- **Thesis**: Initial position with reasoning and assumptions
- **Antithesis**: Contradictions and counter-evidence
- **Contradiction**: Specific dialectical tension identified
- **Synthesis**: Higher unity that resolves the contradiction
- **Final Answer**: Integrated solution

Additional metadata:
- Shared framing exposed
- Preserved insights from both sides
- Transcended assumptions
- Research context and sources

## File Structure

```
27-Dialectic_Deployment/
├── README.md                          # This file
├── QUICK_START.md                     # Quick reference
├── FIXES_SUMMARY.md                   # Technical improvements made
├── run_deployment.py                  # Main deployment script
├── dialectic_modules.py               # Core dialectic implementation
├── enhanced_signatures.py             # DSPy signatures
├── dataset_loader.py                  # Dataset utilities
├── optimized_synthesis_phase1.json    # Synthesis Optimization trained weights
├── optimized_antithesis_phase2.json   # Antithesis Optimization trained weights
├── dataset/                           # Training datasets
├── reports/                           # Output reports
└── .env                               # API keys (not in repo)
```

## Technical Details

### Models Used

- **LLM**: GPT-4o-mini (via OpenAI)
- **Search**: Tavily Advanced Search
- **Framework**: DSPy with ChainOfThought and ReAct

### Optimization

The system uses two-step optimization:

**Antithesis Optimization - Antithesis Optimization** (Primary improvement: **+78%** 🚀)
- **Method**: MIPROv2 with ReAct agents
- **Baseline**: 0.35-0.45 (zero-shot, weak contradictions)
- **Optimized**: 0.70-0.80 (strong opposition with evidence)
- **Improvement**: **+78%** over baseline
- **Metric**: Opposition strength (40%), Evidence quality (30%), Diversity (20%), Depth (10%)
- **Output**: `optimized_antithesis_phase2.json`

**Synthesis Optimization - Synthesis Optimization** (Enhancement: **+15-20%**)
- **Method**: Two-cycle optimization
  - Cycle 1: BootstrapFewShot → Mine high-quality demonstration examples
  - Cycle 2: GEPA → Evolve instructions with bootstrapped demos
- **Baseline**: 0.65-0.70 (good synthesis, some compromises)
- **Optimized**: 0.75-0.82 (true aufhebung, no contradictions)
- **Improvement**: **+15-20%** over baseline
- **Metric**: Core quality (40%), Self-consistency (25%), Novelty (20%), Evidence coverage (15%)
- **Output**: `optimized_synthesis_phase1.json`

**Dataset Configuration** (Inverted split for MIPROv2):
- Train: 28 examples (20%) → Bootstrap diverse candidates
- Val: 110 examples (80%) → Robust candidate selection
- Dev: 84 examples → Final evaluation (unseen during optimization)

**For complete optimization details, metrics, and methodology, see [OPTIMIZATION_METHODOLOGY.md](OPTIMIZATION_METHODOLOGY.md).**

### Components

1. **MultiHopRetriever** - Iterative web search for context building
2. **ThesisSignature** - Position formulation with assumptions
3. **AntithesisModule** - ReAct agent with Tavily search
4. **NegationSignature** - Internal contradiction detection
5. **SublationSignature** - Hegelian synthesis (aufhebung)
6. **DialecticalPipeline** - Full orchestration

## API Requirements

### OpenAI
- Model: gpt-4o-mini
- Used for: LLM reasoning, thesis/antithesis/synthesis generation

### Tavily
- Tier: Advanced search
- Used for: Real-time web research, multi-hop retrieval
- Rate limits: Depends on plan tier

## Advanced Configuration

### Customize Hops

```python
from dialectic_modules import DialecticalPipeline

# Create pipeline with more research depth
pipeline = DialecticalPipeline(load_optimized=True)
pipeline.retriever.max_hops = 3  # Default is 2
```

### Temperature Control

```python
import dspy

lm = dspy.LM(
    model="openai/gpt-4o-mini",
    temperature=0.7,  # Adjust for creativity vs consistency
    cache=True
)
dspy.configure(lm=lm)
```

### Custom Signatures

See `enhanced_signatures.py` for signature definitions. You can extend or modify them for domain-specific needs.

## Performance

**Typical Query Times:**
- Simple questions: 15-30 seconds
- Complex multi-faceted questions: 30-60 seconds
- Batch processing: ~1 minute per question

**Quality Metrics:**
- Thesis clarity: High (optimized)
- Antithesis strength: Enhanced via Antithesis Optimization weights
- Synthesis aufhebung: Proper preservation + transcendence

## Troubleshooting

### Tavily API Errors

```bash
# Verify API key is set
cat .env | grep TAVILY_API_KEY

# Test key manually
python3 -c "from tavily import TavilyClient; import os; from dotenv import load_dotenv; load_dotenv(); client = TavilyClient(api_key=os.getenv('TAVILY_API_KEY')); print(client.search('test'))"
```

### Import Errors

```bash
# Ensure in correct directory
cd /path/to/27-Dialectic_Deployment

# Check Python path
python3 -c "import sys; print(sys.path)"
```

### Missing Dependencies

```bash
pip install --upgrade dspy-ai tavily-python openai python-dotenv
```

## Example Questions to Try

**Philosophy & Ethics:**
- "Can free will exist in a deterministic universe?"
- "Is utilitarianism compatible with human rights?"
- "Should we prioritize individual liberty or collective welfare?"

**Economics & Policy:**
- "Can we have both economic growth and environmental sustainability?"
- "Is universal basic income economically viable?"
- "Should tech companies be broken up?"

**Technology & Society:**
- "How do we balance AI advancement with job security?"
- "Should social media companies moderate content?"
- "Is digital privacy possible in the modern world?"

**Politics & Governance:**
- "Can democracy survive in the age of misinformation?"
- "How do we balance national security with civil liberties?"
- "Should voting be mandatory?"

## Development

### Running Tests

```bash
# Test basic functionality
python3 run_deployment.py --example

# Test Tavily integration
python3 -c "from dialectic_modules import tavily_search_tool; print(tavily_search_tool('artificial intelligence'))"

# Test module creation
python3 dialectic_modules.py
```

### Extending the System

To add new capabilities:

1. Define new signatures in `enhanced_signatures.py`
2. Create modules in `dialectic_modules.py`
3. Integrate into `DialecticalPipeline`
4. Optimize with training data if needed

## References

- **DSPy Framework**: https://github.com/stanfordnlp/dspy
- **Tavily API**: https://tavily.com/
- **Hegelian Dialectics**: Stanford Encyclopedia of Philosophy
- **Reference Implementation**: `Reference_Dialectic_Module.py` (root folder)

## Credits

Architecture inspired by:
- Georg Wilhelm Friedrich Hegel's dialectical method
- DSPy framework patterns (ReAct, ChainOfThought, optimization)
- Stanford DSPy research group

Developed as part of dialectical reasoning research project.

## License

MIT License - See LICENSE file for details

## Citation

If you use this work, please cite:

```bibtex
@software{hegelian_dialectic_agent,
  title = {Hegelian Dialectic AI Agent},
  author = {Your Name},
  year = {2025},
  url = {https://github.com/yourusername/dialectic-agent}
}
```

## Contact

For questions, issues, or contributions:
- Open an issue on GitHub
- See `QUICK_START.md` for quick reference
- See `FIXES_SUMMARY.md` for technical details

---

**Status**: ✅ Production Ready | 🧪 Actively Maintained | 📚 Documented
