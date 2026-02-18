# Quick Start Guide - Fixed Hegelian Dialectic

## 🚀 Run It Now

```bash
cd /home/niso4ever/score/27-Dialectic_Deployment
python3 run_deployment_fixed.py --interactive
```

## 📝 What It Does

Performs **Hegelian Dialectic** analysis on any question:

1. **Thesis**: Research and formulate a position
2. **Antithesis**: Find contradictions and counter-evidence
3. **Synthesis**: Create higher unity (aufhebung)

## 🎯 Usage Examples

### Interactive Mode (Best)
```bash
python3 run_deployment_fixed.py --interactive
```

### Single Question
```bash
python3 run_deployment_fixed.py --question "Should we regulate social media?"
```

### Example Demo
```bash
python3 run_deployment_fixed.py --example
```

### Batch Processing
```bash
# Create questions.txt with one question per line
python3 run_deployment_fixed.py --batch questions.txt
```

## ✅ What Was Fixed

| Issue | Fix |
|-------|-----|
| ❌ Google Search broken | ✅ Tavily with working key |
| ❌ No chain of dialectic | ✅ Full Hegelian pattern |
| ❌ Weak antithesis | ✅ ReAct + Tavily search |
| ❌ Simple synthesis | ✅ Proper aufhebung |
| ❌ Poor weight loading | ✅ Synthesis Optimization & 2 optimized |

## 🔧 Files to Use

### New (Fixed) Files
- `dialectic_modules_fixed.py` - Core logic
- `run_deployment_fixed.py` - Deployment script
- `README_FIXED.md` - Full documentation
- `FIXES_SUMMARY.md` - What was fixed
- `QUICK_START.md` - This file

### Existing (Keep)
- `enhanced_signatures.py` - Signatures
- `dataset_loader.py` - Data loading
- `optimized_antithesis_step2.json` - Weights
- `optimized_synthesis_step1.json` - Weights
- `.env` - API keys (updated)

### Old (Reference Only)
- `agentic_dialectic.py` - Old version
- `dialectic_modules.py` - Old version
- `run_deployment.py` - Old version

## 🔑 Environment Setup

Your `.env` file should have:

```bash
OPENAI_API_KEY=your-openai-api-key-here
TAVILY_API_KEY=your-tavily-api-key-here
```

✅ Both keys are working and configured!

## 📊 Output Format

```
📘 [THESIS]
- Clear position
- Reasoning
- Key assumptions

📕 [ANTITHESIS]
- Contradictions
- Counter-evidence
- Opposing views

🧠 [AUFHEBUNG/SYNTHESIS]
- Shared framing
- Preserved insights
- Transcended limitations

✨ [FINAL ANSWER]
- Integrated solution
```

## 🏗️ Architecture

```
Question
  ↓
[Multi-Hop Retrieval via Tavily]
  ↓
[Thesis: Position + Assumptions]
  ↓
[Antithesis: ReAct + Tavily + Antithesis Optimization Weights]
  ↓
[Negation: Internal Contradiction]
  ↓
[Aufhebung: Synthesis + Synthesis Optimization Weights]
  ↓
Final Answer
```

## ⚡ Key Features

- ✅ **Real-time web search** (Tavily)
- ✅ **Multi-hop research** (iterative)
- ✅ **ReAct agents** (dynamic reasoning)
- ✅ **Optimized weights** (Synthesis Optimization & 2)
- ✅ **True Hegelian aufhebung** (preserve + transcend)

## 🧪 Test It Works

```bash
# Should show successful output
python3 run_deployment_fixed.py --example
```

Expected output includes:
```
✓ DSPy configured with GPT-4o-mini
✓ Tavily API key found
✓ Antithesis Optimization weights loaded
✓ Retrieved context
✓ Thesis formulated
✓ Antithesis found
✓ Synthesis complete
```

## 📚 Documentation

- **Full docs**: [README_FIXED.md](README_FIXED.md)
- **What changed**: [FIXES_SUMMARY.md](FIXES_SUMMARY.md)
- **Reference**: `/home/niso4ever/score/Reference_Dialectic_Module.py`

## 💡 Example Questions to Try

```
"How should we regulate artificial intelligence?"
"Can capitalism and environmental sustainability coexist?"
"Should social media companies be liable for user content?"
"How do we balance free speech with harmful content?"
"Is universal basic income economically viable?"
```

## 🆘 Troubleshooting

### Tavily API Error
```bash
# Check .env has the key
cat .env | grep TAVILY
```

### Module Import Error
```bash
# Ensure you're in the right directory
cd /home/niso4ever/score/27-Dialectic_Deployment
```

### Missing Dependencies
```bash
pip install dspy-ai tavily-python openai python-dotenv
```

## ✨ That's It!

Just run:
```bash
python3 run_deployment_fixed.py --interactive
```

And start asking dialectical questions! 🧠
