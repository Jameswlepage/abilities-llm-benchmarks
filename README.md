# Abilities LLM Benchmarks

Testing and benchmarking LLM performance on ability-based systems with different naming conventions.

## Overview

This repository contains benchmarks that evaluate how different naming conventions for "abilities" (tool/function definitions) affect LLM accuracy and hallucination rates. The goal is to determine optimal naming strategies for ability-based systems across different model sizes.

## Current Tests

### WordPress Ability Naming Convention Test

Tests whether function-aligned naming (`core/get-bloginfo`) versus modern semantic naming (`core/get-current-site-info`) affects LLM performance.

**Key Findings:**
- Function-aligned naming achieves 100% accuracy in 4B parameter models
- Modern naming causes function name confusion in capable models
- Models below 2B parameters perform poorly regardless of naming convention
- Recommended minimum model size: 4B parameters for ability-based systems

See [FINAL_REPORT_wordpress_naming_analysis.md](FINAL_REPORT_wordpress_naming_analysis.md) for complete analysis.

## Repository Contents

- `wordpress_ability_naming_test.py` - Test script for WordPress ability naming
- `FINAL_REPORT_wordpress_naming_analysis.md` - Complete analysis with scores and recommendations
- `wordpress_naming_test_report_*.md` - Raw test results
- `wordpress_naming_test_raw_*.json` - Raw JSON output

## Running Tests

### WordPress Naming Test

```bash
python wordpress_ability_naming_test.py
```

**Requirements:**
- Python 3.7+
- OpenRouter API key (set as `OPENROUTER_API_KEY` environment variable)

**Models tested:**
- google/gemma-3-1b
- google/gemma-3-4b

**Test scenarios:**
- Variant A: Function-aligned naming (e.g., `core/get-bloginfo`)
- Variant B: Modern semantic naming (e.g., `core/get-current-site-info`)

## Key Results Summary

| Model       | Variant A (Function) | Variant B (Modern) | Winner |
|-------------|---------------------|-------------------|---------|
| gemma-3-1b  | 2/8 (25%)          | 3/8 (38%)         | B       |
| gemma-3-4b  | 8/8 (100%)         | 7/8 (88%)         | A       |

**Conclusion:** Function-aligned naming is recommended for WordPress abilities because it eliminates confusion when users reference underlying WordPress function names.

## Recommendations

### For WordPress Abilities
Use **function-aligned naming** (`core/get-bloginfo`) because:
- WordPress ecosystem is built around function names
- Documentation and training data reference function names
- Eliminates semantic translation gap
- Achieves perfect accuracy in capable models

### For General Ability Systems
- Use function-aligned naming when targeting domain-specific systems with established terminology
- Use modern semantic naming for new systems without legacy function names
- Consider hybrid approach with aliases supporting both patterns
- Target minimum 4B parameter models for production use

## Future Work

- Test additional model families (Llama, Qwen, Phi)
- Test medium-sized models (2B-3B range)
- Test compound multi-step workflows
- Test with real WordPress installations
- Measure RAG retrieval performance with different naming conventions
- A/B testing with real users

## License

MIT

## Contributing

Contributions welcome! Please open an issue or PR to add new benchmarks or improve existing tests.

## Citation

If you use these benchmarks in your research, please cite:

```
Abilities LLM Benchmarks - WordPress Naming Convention Test
https://github.com/Jameswlepage/abilities-llm-benchmarks
```
