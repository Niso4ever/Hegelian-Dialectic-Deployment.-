"""
Dataset Loader for Dialectic Optimization
Loads Train_set.json and Val_set.json from dataset folder
"""

import json
import os
import dspy


def load_dataset(dataset_dir=None):
    """
    Load training and validation datasets for dialectic optimization.

    Dataset structure for Folder 21 (222 total examples):
    - Train_Val_Set.json: 177 examples → Split 25/75 into train (44) / val (133)
    - Dev_set.json: 45 examples → Used for baseline and final evaluation only

    Split rationale (20/60/20 best practice):
    - Train: 44 examples (20% of total) → Bootstrapping candidates in MIPRO
    - Val: 133 examples (60% of total) → Robust selection/scoring in MIPRO
    - Dev: 45 examples (20% of total) → Unbiased final evaluation

    Args:
        dataset_dir: Path to dataset directory. If None, uses ./dataset

    Returns:
        trainset, valset, devset
    """
    if dataset_dir is None:
        dataset_dir = os.path.join(os.path.dirname(__file__), "dataset")

    train_val_path = os.path.join(dataset_dir, "Train_Val_Set.json")
    dev_path = os.path.join(dataset_dir, "Dev_set.json")

    # Load Train_Val_Set (177 examples)
    with open(train_val_path, 'r') as f:
        train_val_data = json.load(f)

    # Load Dev_set (45 examples)
    with open(dev_path, 'r') as f:
        dev_data = json.load(f)

    print(f"[Dataset] Loaded {len(train_val_data)} examples from Train_Val_Set.json")
    print(f"[Dataset] Loaded {len(dev_data)} examples from Dev_set.json")

    # Split Train_Val_Set: 25% train (44), 75% val (133)
    train_size = int(len(train_val_data) * 0.25)  # 25% ≈ 44 examples
    train_data = train_val_data[:train_size]
    val_data = train_val_data[train_size:]

    # Convert to DSPy Examples
    trainset = [dspy.Example(**ex).with_inputs('question', 'context') for ex in train_data]
    valset = [dspy.Example(**ex).with_inputs('question', 'context') for ex in val_data]
    devset = [dspy.Example(**ex).with_inputs('question', 'context') for ex in dev_data]

    print(f"[Dataset] Split breakdown (20/60/20 best practice):")
    print(f"  → Train: {len(trainset)} examples (20% of total, for bootstrapping candidates)")
    print(f"  → Val:   {len(valset)} examples (60% of total, for robust selection)")
    print(f"  → Dev:   {len(devset)} examples (20% of total, for final evaluation)")

    return trainset, valset, devset


def load_antithesis_dataset(dataset_dir=None):
    """
    Load dataset specifically for antithesis optimization.
    Creates examples with thesis_evidence and expected antithesis.

    NOTE: This requires creating a dedicated antithesis training set.
    For now, we'll use the same dataset but extract thesis/antithesis from context.
    """
    trainset, valset, devset = load_dataset(dataset_dir)

    # Transform examples to include thesis_evidence field
    def add_thesis_field(ex):
        # Extract thesis evidence from context (everything before "ANTITHESIS" tag)
        context = ex.context
        if "ANTITHESIS" in context or "RISKS & CONTRADICTIONS" in context:
            thesis_part = context.split("ANTITHESIS")[0] if "ANTITHESIS" in context else context.split("RISKS & CONTRADICTIONS")[0]
        else:
            # If no clear split, use first 60% as thesis
            split_idx = int(len(context) * 0.6)
            thesis_part = context[:split_idx]

        # Create new example with thesis_evidence field
        new_ex = dspy.Example(
            question=ex.question,
            context=ex.context,
            thesis_evidence=thesis_part,
            answer=ex.answer if hasattr(ex, 'answer') else ""
        ).with_inputs('question', 'thesis_evidence')

        return new_ex

    antithesis_trainset = [add_thesis_field(ex) for ex in trainset]
    antithesis_valset = [add_thesis_field(ex) for ex in valset]
    antithesis_devset = [add_thesis_field(ex) for ex in devset]

    print(f"[Antithesis Dataset] Prepared with thesis_evidence field")

    return antithesis_trainset, antithesis_valset, antithesis_devset


def create_sample_examples(n=5):
    """
    Create a few sample examples for testing.
    Useful for quick validation before full optimization.
    """
    examples = [
        {
            "question": "Why does the UK pay wind farms £1B/year to turn off turbines while burning gas in England?",
            "context": "*** INTERNAL KNOWLEDGE ***\nThe UK electricity grid operates on a national balancing mechanism...\n\n*** MULTIHOP WEB DATA ***\nScotland generates excess wind power...\n\n*** ANTITHESIS (RISKS & CONTRADICTIONS) ***\nCritics argue that curtailment payments are wasteful...",
            "answer": "Mechanism: Build HVDC transmission links...\n\nReframing: Both assume grid is passive infrastructure...\n\nAufhebung: Reconceptualize grid as dynamic market..."
        },
        {
            "question": "How can we resolve the tension between renewable energy expansion and grid stability?",
            "context": "*** INTERNAL KNOWLEDGE ***\nRenewable energy sources are intermittent...\n\n*** MULTIHOP WEB DATA ***\nBattery storage costs are declining...\n\n*** ANTITHESIS (RISKS & CONTRADICTIONS) ***\nSome argue baseload power is essential...",
            "answer": "Mechanism: Distributed energy resources with smart grid integration...\n\nReframing: Both assume centralized generation paradigm...\n\nAufhebung: Transcend via decentralized autonomous energy networks..."
        }
    ]

    return [dspy.Example(**ex).with_inputs('question', 'context') for ex in examples]


if __name__ == "__main__":
    # Test dataset loading
    print("Testing dataset loader...")
    trainset, valset, devset = load_dataset()
    print(f"\nFirst training example:")
    print(f"Question: {trainset[0].question[:100]}...")
    print(f"Context length: {len(trainset[0].context)} chars")

    print("\n\nTesting antithesis dataset...")
    ant_train, ant_val, ant_dev = load_antithesis_dataset()
    print(f"\nFirst antithesis example:")
    print(f"Question: {ant_train[0].question[:100]}...")
    print(f"Thesis evidence length: {len(ant_train[0].thesis_evidence)} chars")
