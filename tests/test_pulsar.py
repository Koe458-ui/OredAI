from pathlib import Path

import torch

from ored.config import load_config
from ored.models.registry import build_model

CONFIG = Path(__file__).resolve().parent.parent / "configs" / "pulsar.yaml"
EXPECTED_PARAMETERS = 49_894_912


def test_pulsar_config_builds_the_expected_architecture():
    cfg = load_config(CONFIG)
    assert cfg.run_name == "pulsar"
    assert cfg.model.version == "pulsar"
    with torch.device("meta"):
        model = build_model(cfg, vocab_size=cfg.data.vocab_size)

    assert (
        model.num_parameters() == cfg.model.expected_parameters == EXPECTED_PARAMETERS
    )
    assert model.embeddings_tied
    assert model.attention == "sdpa"
    assert not model.gradient_checkpointing
    assert cfg.data.batch_size == 4
    assert cfg.training.grad_accum_steps == 8
    assert model.describe() == {
        "type": "Transformer",
        "vocab_size": 16384,
        "block_size": 1024,
        "d_model": 512,
        "n_layer": 13,
        "n_head": 8,
        "d_ff": 2048,
        "parameters": EXPECTED_PARAMETERS,
    }
    
