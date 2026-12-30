<h1 align="center">Ored AI</h1>
<p align="center">Artificial intelligence • local download</p>

[![License](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python&logoColor=white)](https://www.python.org/)
[![PyTorch](https://img.shields.io/badge/PyTorch-EE4C2C?style=flat&logo=pytorch&logoColor=white)](https://pytorch.org/)
[![JavaScript](https://img.shields.io/badge/JavaScript-ES6%2B-yellow?logo=javascript&logoColor=black)](https://developer.mozilla.org/en-US/docs/Web/JavaScript)
[![HTML5](https://img.shields.io/badge/HTML5-E34F26?logo=html5&logoColor=white)](https://developer.mozilla.org/en-US/docs/Web/HTML)
[![CSS3](https://img.shields.io/badge/CSS3-1572B6?logo=css3&logoColor=white)](https://developer.mozilla.org/en-US/docs/Web/CSS)
![Cloudflare](https://img.shields.io/badge/Cloudflare-F38020?style=for-the-badge&logo=cloudflare&logoColor=white)
![AWS](https://img.shields.io/badge/AWS-232F3E?style=for-the-badge&logo=amazonwebservices&logoColor=white)
[![GitHub Last Commit](https://img.shields.io/github/last-commit/Koe458-ui/OredAI?style=flat)](https://github.com/Koe458-ui/OredAI)

<h1 align="center">Ored AI - Runs on your machine</h1>
<p align="center">
  <b>oredlab</b> is an independent AI model built from the ground up, designed to be accessible, downloadable, and free to run locally.
</p>

<div align="center">

<h2>🌐 Live Site</h2>

<table>
  <tr>
    <td><b>URL</b></td>
    <td><a href="https://oredlab.com">oredlab.com</a></td>
  </tr>
  <tr>
    <td><b>Hosting</b></td>
    <td>Cloudflare Workers</td>
  </tr>
  <tr>
    <td><b>Repo</b></td>
    <td><a href="https://github.com/Koe458-ui/OredAI">Koe458-ui/OredAI</a></td>
  </tr>
</table>

</div>

<h2 align="center">✨ Features</h2>

<p align="center">
  Everything Ored is built around: simple, private and yours.
</p>

<div align="center">

<table>
  <tr>
    <th align="center">Feature</th>
    <th align="center">Details</th>
  </tr>
  <tr>
    <td align="center">🧱 <b>Built from scratch</b></td>
    <td align="center">Our own model, not a wrapper around someone else's</td>
  </tr>
  <tr>
    <td align="center">⬇️ <b>Free local download</b></td>
    <td align="center">Download Ored and keep it on your own PC</td>
  </tr>
  <tr>
    <td align="center">💻 <b>Local inference</b></td>
    <td align="center">Runs on your machine, no cloud AI services</td>
  </tr>
  <tr>
    <td align="center">🧠 <b>Training and checkpoints</b></td>
    <td align="center">Currently in training, checkpoints shared when stable</td>
  </tr>
  <tr>
    <td align="center">🔓 <b>Open development</b></td>
    <td align="center">Public repo and an open roadmap</td>
  </tr>
  <tr>
    <td align="center">🔒 <b>Privacy and independence</b></td>
    <td align="center">Your prompts stay on your machine, no accounts or API keys</td>
  </tr>
</table>

</div>

<p align="center">
  <sub>Want to help? See <a href="CONTRIBUTING.md">CONTRIBUTING.md</a> • <a href="SECURITY.md">SECURITY.md</a></sub>
</p>

<h2 align="center">🚀 Setup Guides</h2>

<p align="center">
  Pick your OS to install and run Ored AI locally.
</p>

<div align="center">

<table>
  <tr>
    <th align="center">Platform</th>
    <th align="center">Guide</th>
  </tr>
  <tr>
    <td align="center"><b>Windows</b></td>
    <td align="center"><a href="guide/Window_setup.md">guide/Window_setup.md</a></td>
  </tr>
  <tr>
    <td align="center"><b>macOS</b></td>
    <td align="center"><a href="guide/Mac_setup.md">guide/Mac_setup.md</a></td>
  </tr>
  <tr>
    <td align="center"><b>Linux</b></td>
    <td align="center"><a href="guide/Linux_setup.md">guide/Linux_setup.md</a></td>
  </tr>
</table>

</div>

<h2 align="center">📁 Repository Structure</h2>

```text
OredAI/
├── .githooks/
│   └── pre-commit
├── .github/
│   ├── ISSUE_TEMPLATE/
│   │   ├── bug_report.md
│   │   └── feature_request.md
│   ├── scripts/
│   │   └── check_secrets.py
│   ├── workflows/
│   │   ├── benchmark.yml
│   │   ├── ci-alert.yml
│   │   ├── ci.yml
│   │   ├── cross-platform.yml
│   │   ├── daily-report.yml
│   │   ├── issue-manager.yml
│   │   ├── pr-description.yml
│   │   ├── pr_detail.yml
│   │   ├── release.yml
│   │   ├── secret-scan.yml
│   │   ├── security.yml
│   │   ├── smoke.yml
│   │   └── stale.yml
│   └── dependabot.yml
├── checkpoints/
│   └── .gitkeep
├── configs/
│   ├── ored250m.yaml
│   └── ored50m.yaml
├── data/
│   ├── processed/
│   │   └── .gitkeep
│   └── raw/
│       └── .gitkeep
├── guide/
│   ├── Linux_setup.md
│   ├── Mac_setup.md
│   └── Window_setup.md
├── scripts/
│   ├── _bootstrap.py
│   ├── checkpoints.py
│   ├── corpus.py
│   ├── distributed.py
│   ├── evaluate.py
│   ├── export_learning_dataset.py
│   ├── generate.py
│   ├── generate_corpus.py
│   ├── generate_facts.py
│   ├── infer.py
│   ├── pretrain.py
│   ├── recall.py
│   ├── serve.py
│   ├── train.py
│   ├── training_data.py
│   └── vocab.py
├── src/
│   └── ored/
│       ├── data/
│       │   ├── __init__.py
│       │   ├── corpus.py
│       │   ├── corpus_cli.py
│       │   ├── dataset_registry.py
│       │   ├── facts.py
│       │   ├── facts_import.py
│       │   ├── readers.py
│       │   ├── snapshot.py
│       │   ├── text_dataset.py
│       │   ├── token_shards.py
│       │   ├── tokenizer.py
│       │   ├── tokenizer_artifact.py
│       │   └── training_data.py
│       ├── distributed/
│       │   ├── __init__.py
│       │   ├── __main__.py
│       │   ├── checkpoint.py
│       │   ├── cli.py
│       │   ├── control.py
│       │   ├── env.py
│       │   ├── metrics.py
│       │   └── trainer.py
│       ├── evaluation/
│       │   ├── __init__.py
│       │   ├── evaluator.py
│       │   ├── lm_evaluator.py
│       │   ├── recall.py
│       │   └── text_metrics.py
│       ├── inference/
│       │   ├── __init__.py
│       │   ├── generate_cli.py
│       │   ├── generator.py
│       │   ├── predictor.py
│       │   └── vocab_cli.py
│       ├── learning/
│       │   ├── __init__.py
│       │   ├── candidates.py
│       │   ├── checkpoint_cli.py
│       │   ├── checkpoints.py
│       │   ├── dataset.py
│       │   ├── export_cli.py
│       │   ├── r2.py
│       │   ├── records.py
│       │   ├── registry.py
│       │   ├── review.py
│       │   ├── sessions.py
│       │   ├── store.py
│       │   ├── supabase_store.py
│       │   └── training_data_cli.py
│       ├── models/
│       │   ├── __init__.py
│       │   ├── base.py
│       │   ├── registry.py
│       │   └── transformer.py
│       ├── serving/
│       │   ├── __init__.py
│       │   └── server.py
│       ├── storage/
│       │   ├── __init__.py
│       │   ├── layout.py
│       │   ├── objects.py
│       │   ├── raw.py
│       │   └── settings.py
│       ├── training/
│       │   ├── __init__.py
│       │   ├── best_checkpoint.py
│       │   ├── checkpoints.py
│       │   ├── dataset_run.py
│       │   ├── gpu.py
│       │   ├── metrics.py
│       │   ├── pretrain.py
│       │   ├── schedules.py
│       │   ├── tasks.py
│       │   └── trainer.py
│       ├── utils/
│       │   ├── __init__.py
│       │   ├── checkpoint.py
│       │   ├── http.py
│       │   ├── logging_utils.py
│       │   ├── seed.py
│       │   └── weight_stats.py
│       ├── __init__.py
│       └── config.py
├── tests/
│   ├── configs/
│   │   └── language_model.yaml
│   ├── conftest.py
│   ├── dist_helpers.py
│   ├── test_audit_regressions.py
│   ├── test_checkpoint_lifecycle.py
│   ├── test_checkpoint_parts.py
│   ├── test_checkpoint_store.py
│   ├── test_config.py
│   ├── test_corpus_reproducible.py
│   ├── test_distributed.py
│   ├── test_facts.py
│   ├── test_facts_import.py
│   ├── test_generation.py
│   ├── test_inference.py
│   ├── test_learning.py
│   ├── test_model_regressions.py
│   ├── test_multi_node.py
│   ├── test_no_secrets.py
│   ├── test_ored250m.py
│   ├── test_ored50m.py
│   ├── test_pretrain_regressions.py
│   ├── test_r2_store.py
│   ├── test_recall.py
│   ├── test_reverse_answer.py
│   ├── test_schedules.py
│   ├── test_security.py
│   ├── test_security_followup.py
│   ├── test_tasks.py
│   ├── test_text_dataset.py
│   ├── test_tokenizer.py
│   ├── test_training.py
│   ├── test_training_data.py
│   ├── test_transformer.py
│   └── test_vocab.py
├── .assetsignore
├── .gitignore
├── CODE_OF_CONDUCT.md
├── CONTRIBUTING.md
├── LICENSE
├── pyproject.toml
├── README.md
├── requirements-dev.txt
├── requirements.txt
└── SECURITY.md
```

<h2 align="center">🗺️ Roadmap</h2>

<p align="center">
  Where Ored is today and where it's going.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/progress-43%25-60a5fa?style=for-the-badge" alt="Progress 43%" />
</p>

<p align="center">
  <img src="https://img.shields.io/badge/done-3-34d399?style=flat-square" alt="Done" />
  <img src="https://img.shields.io/badge/in%20progress-0-60a5fa?style=flat-square" alt="In progress" />
  <img src="https://img.shields.io/badge/planned-4-8b98a5?style=flat-square" alt="Planned" />
</p>

<div align="center">

<table>
  <tr>
    <th align="center">Status</th>
    <th align="center">Milestone</th>
    <th align="center">Details</th>
  </tr>
  <tr>
    <td align="center"><img src="https://img.shields.io/badge/-DONE-34d399?style=flat-square" alt="Done" /></td>
    <td align="center"><b>Website and domain</b></td>
    <td align="center"><a href="https://oredlab.com">oredlab.com</a> fully available</td>
  </tr>
  <tr>
    <td align="center"><img src="https://img.shields.io/badge/-DONE-34d399?style=flat-square" alt="Done" /></td>
    <td align="center"><b>Open repository</b></td>
    <td align="center">MIT, contributing, security policy</td>
  </tr>
  <tr>
    <td align="center"><img src="https://img.shields.io/badge/-DONE-34d399?style=flat-square" alt="Done" /></td>
    <td align="center"><b>First training run</b></td>
    <td align="center">Training from scratch</td>
  </tr>
  <tr>
    <td align="center"><img src="https://img.shields.io/badge/-PLANNED-8b98a5?style=flat-square" alt="Planned" /></td>
    <td align="center"><b>First public checkpoint</b></td>
    <td align="center">Downloadable weights on Releases</td>
  </tr>
  <tr>
    <td align="center"><img src="https://img.shields.io/badge/-PLANNED-8b98a5?style=flat-square" alt="Planned" /></td>
    <td align="center"><b>Local inference</b></td>
    <td align="center">Run offline, no cloud, no API key</td>
  </tr>
  <tr>
    <td align="center"><img src="https://img.shields.io/badge/-PLANNED-8b98a5?style=flat-square" alt="Planned" /></td>
    <td align="center"><b>Setup guides and evaluation</b></td>
    <td align="center">Windows, macOS, Linux and results</td>
  </tr>
  <tr>
    <td align="center"><img src="https://img.shields.io/badge/-PLANNED-8b98a5?style=flat-square" alt="Planned" /></td>
    <td align="center"><b>Packaged desktop app</b></td>
    <td align="center">One-click installer</td>
  </tr>
</table>

</div>

<p align="center">
  <sub>Updated as development moves. Follow along on <a href="https://oredlab.com">oredlab.com</a></sub>
</p>

<div align="center">

<h2>🗺️ Ored Model Roadmap</h2>

<table>
  <tr>
    <th>Model Parameters</th>
    <th>Status</th>
    <th>Notes</th>
  </tr>
  <tr>
    <td align="center">500K</td>
    <td align="center">✅ Done</td>
    <td align="center">-</td>
  </tr>
  <tr>
    <td align="center">1M</td>
    <td align="center">✅ Done</td>
    <td align="center">First prototype</td>
  </tr>
  <tr>
    <td align="center">1.5M</td>
    <td align="center">✅ Done</td>
    <td align="center">-</td>
  </tr>
  <tr>
    <td align="center">2M</td>
    <td align="center">✅ Done</td>
    <td align="center">-</td>
  </tr>
  <tr>
    <td align="center">5M</td>
    <td align="center">✅ Done</td>
    <td align="center">-</td>
  </tr>
  <tr>
    <td align="center">10M</td>
    <td align="center">🔄 Working</td>
    <td align="center">Improved quality</td>
  </tr>
  <tr>
    <td align="center">20M</td>
    <td align="center">⏳ Pending</td>
    <td align="center">Planned</td>
  </tr>
  <tr>
    <td align="center">50M</td>
    <td align="center">⏳ Pending</td>
    <td align="center">Planned</td>
  </tr>
</table>

</div>

<h1 align="center">License</h1>
<p align="center">
  Copyright © 2026 OREDLAB<br />
  Licensed under the MIT License.<br />
  You may use, modify, and distribute this project in accordance with the terms of the MIT License.<br />
  See the <a href="LICENSE">LICENSE</a> file for the complete license terms.
</p>

<h1 align="center">Team</h1>
<p align="center">
  The oredlab Team — <a href="https://oredlab.com">oredlab.com</a><br /><br />
  Albaze (Harsh)<br />
  Koe (Anish)
</p>

<div align="center">

<h2>🙏 Acknowledgments</h2>

<p>A huge thank you to the resources that helped make Ored AI possible:</p>

<table>
  <tr>
    <th>Tool</th>
    <th>Contribution</th>
  </tr>
  <tr>
    <td align="center"><b>Hugging Face</b> (Open source)</td>
    <td>Helps in data collection</td>
  </tr>
  <tr>
    <td align="center"><b>Edu web</b> (Hugging Face)</td>
    <td>Training data collection</td>
  </tr>
  <tr>
    <td align="center"><b>Web </b></td>
    <td>Other information</td>
  </tr>
</table>

</div>
