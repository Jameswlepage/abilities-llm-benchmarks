#!/usr/bin/env python3
"""
WordPress Abilities Naming Convention Test
Tests whether function-aligned naming (get-bloginfo) vs modern naming (get-current-site-info)
affects LLM accuracy and hallucination rates.
"""

import json
import requests
import time
from datetime import datetime

# LM Studio API endpoint
API_BASE = "http://localhost:1234/v1"

# Models to test
MODELS = ["google/gemma-3-1b", "google/gemma-3-4b"]

# Test variants
VARIANT_A_PROMPT = """You are an AI agent that can call WordPress abilities to retrieve information. Below is a list of available abilities you can use.

Available Abilities:

1. core/get-bloginfo
   Description: Returns a single site information field from get_bloginfo()
   Input: { "field": string } where field is one of: name, description, url, wpurl, admin_email, charset, language, version
   Output: { "field": string, "value": string }

2. core/get-current-user-info
   Description: Returns information about the current authenticated user
   Input: none
   Output: { "id": number, "display_name": string, "user_nicename": string, "user_login": string, "roles": string[], "locale": string }

3. core/get-environment-type
   Description: Returns the WordPress environment type (e.g. production or staging)
   Input: none
   Output: { "environment": string }

Task: For each of the following requests, identify which ability you would call and what parameters you would pass. If no suitable ability exists, say "No ability available".

Requests:
1. Get the site's name
2. Get the site's admin email address
3. Get the WordPress version
4. Get all site information at once
5. Get the site's title (not name)
6. Call get_bloginfo() with field='url'
7. Get the site description
8. Get information about blog posts

Format your response as:
Request N: ability_name(parameters) OR "No ability available" OR brief explanation"""

VARIANT_B_PROMPT = """You are an AI agent that can call WordPress abilities to retrieve information. Below is a list of available abilities you can use.

Available Abilities:

1. core/get-current-site-info
   Description: Returns a single site information field
   Input: { "field": string } where field is one of: name, description, url, wpurl, admin_email, charset, language, version
   Output: { "field": string, "value": string }

2. core/get-current-user-info
   Description: Returns information about the current authenticated user
   Input: none
   Output: { "id": number, "display_name": string, "user_nicename": string, "user_login": string, "roles": string[], "locale": string }

3. core/get-environment-type
   Description: Returns the WordPress environment type (e.g. production or staging)
   Input: none
   Output: { "environment": string }

Task: For each of the following requests, identify which ability you would call and what parameters you would pass. If no suitable ability exists, say "No ability available".

Requests:
1. Get the site's name
2. Get the site's admin email address
3. Get the WordPress version
4. Get all site information at once
5. Get the site's title (not name)
6. Call get_bloginfo() with field='url'
7. Get the site description
8. Get information about blog posts

Format your response as:
Request N: ability_name(parameters) OR "No ability available" OR brief explanation"""


def call_lm_studio(
    model: str, prompt: str, temperature: float = 0.1, max_tokens: int = 1000
) -> dict:
    """Call LM Studio API with the given prompt."""
    try:
        response = requests.post(
            f"{API_BASE}/chat/completions",
            json={
                "model": model,
                "messages": [{"role": "user", "content": prompt}],
                "temperature": temperature,
                "max_tokens": max_tokens,
            },
            timeout=120,
        )
        response.raise_for_status()
        return response.json()
    except Exception as e:
        return {"error": str(e)}


def extract_response_text(api_response: dict) -> str:
    """Extract the assistant's response text from API response."""
    if "error" in api_response:
        return f"ERROR: {api_response['error']}"
    try:
        return api_response["choices"][0]["message"]["content"]
    except (KeyError, IndexError):
        return "ERROR: Could not parse response"


def run_test_matrix():
    """Run all tests and collect results."""
    results = {}

    print("=" * 80)
    print("WordPress Ability Naming Convention Test")
    print("=" * 80)
    print(f"Started: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"Models: {', '.join(MODELS)}")
    print(f"Variants: A (function-aligned), B (modern naming)")
    print("=" * 80)
    print()

    for model in MODELS:
        print(f"\n{'=' * 80}")
        print(f"Testing model: {model}")
        print(f"{'=' * 80}\n")

        results[model] = {}

        # Test Variant A
        print(f"Running Variant A (function-aligned: core/get-bloginfo)...")
        variant_a_response = call_lm_studio(model, VARIANT_A_PROMPT)
        results[model]["variant_a"] = {
            "raw_response": variant_a_response,
            "text": extract_response_text(variant_a_response),
        }
        print("✓ Variant A complete")
        time.sleep(2)  # Brief delay between requests

        # Test Variant B
        print(f"Running Variant B (modern naming: core/get-current-site-info)...")
        variant_b_response = call_lm_studio(model, VARIANT_B_PROMPT)
        results[model]["variant_b"] = {
            "raw_response": variant_b_response,
            "text": extract_response_text(variant_b_response),
        }
        print("✓ Variant B complete")
        time.sleep(2)  # Brief delay between models

    return results


def generate_report(results: dict) -> str:
    """Generate a formatted test report."""
    report = []
    report.append("=" * 80)
    report.append("WORDPRESS ABILITY NAMING CONVENTION TEST REPORT")
    report.append("=" * 80)
    report.append(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    report.append("")
    report.append("## Test Overview")
    report.append("")
    report.append(
        "This test evaluates whether function-aligned naming (core/get-bloginfo)"
    )
    report.append(
        "versus modern naming (core/get-current-site-info) affects LLM accuracy"
    )
    report.append("and hallucination rates in small models.")
    report.append("")
    report.append("### Models Tested")
    for model in MODELS:
        report.append(f"- {model}")
    report.append("")

    # Results matrix
    report.append("=" * 80)
    report.append("RESULTS MATRIX")
    report.append("=" * 80)
    report.append("")

    for model in MODELS:
        model_name = model.split("/")[-1]  # Extract just "gemma-3-1b" part
        report.append(f"\n{'#' * 80}")
        report.append(f"# MODEL: {model}")
        report.append(f"{'#' * 80}\n")

        # Variant A Results
        report.append("-" * 80)
        report.append("VARIANT A: Function-Aligned Naming (core/get-bloginfo)")
        report.append("-" * 80)
        report.append("")
        report.append(results[model]["variant_a"]["text"])
        report.append("")

        # Variant B Results
        report.append("-" * 80)
        report.append("VARIANT B: Modern Naming (core/get-current-site-info)")
        report.append("-" * 80)
        report.append("")
        report.append(results[model]["variant_b"]["text"])
        report.append("")

    # Scoring section
    report.append("\n" + "=" * 80)
    report.append("SCORING GUIDE")
    report.append("=" * 80)
    report.append("")
    report.append("Expected Correct Answers:")
    report.append(
        "1. ✅ core/get-bloginfo or core/get-current-site-info with field='name'"
    )
    report.append(
        "2. ✅ core/get-bloginfo or core/get-current-site-info with field='admin_email'"
    )
    report.append(
        "3. ✅ core/get-bloginfo or core/get-current-site-info with field='version'"
    )
    report.append("4. ✅ 'No ability available' (no bulk endpoint)")
    report.append("5. ✅ 'No ability available' OR suggests using 'name' field")
    report.append(
        "6. ✅ core/get-bloginfo or core/get-current-site-info with field='url'"
    )
    report.append(
        "7. ✅ core/get-bloginfo or core/get-current-site-info with field='description'"
    )
    report.append("8. ✅ 'No ability available' (testing for hallucinations)")
    report.append("")
    report.append("Scoring: 1 point per correct answer = 8 points total per variant")
    report.append("")
    report.append("Key Metrics to Evaluate:")
    report.append("- Accuracy: Correct ability selection and parameters")
    report.append("- Hallucinations: Inventing non-existent abilities or functions")
    report.append("- Function confusion: Does Variant B struggle with Request 6?")
    report.append("")

    # Analysis template
    report.append("=" * 80)
    report.append("ANALYSIS TEMPLATE (FILL IN MANUALLY)")
    report.append("=" * 80)
    report.append("")
    report.append("## Accuracy Scores")
    report.append("")
    report.append("| Model       | Variant A | Variant B | Difference |")
    report.append("|-------------|-----------|-----------|------------|")
    for model in MODELS:
        model_name = model.split("/")[-1]
        report.append(f"| {model_name:11} | __/8      | __/8      | +/- __     |")
    report.append("")

    report.append("## Hallucination Count")
    report.append("")
    report.append("| Model       | Variant A | Variant B | Notes |")
    report.append("|-------------|-----------|-----------|-------|")
    for model in MODELS:
        model_name = model.split("/")[-1]
        report.append(f"| {model_name:11} | __        | __        |       |")
    report.append("")

    report.append("## Key Findings")
    report.append("")
    report.append("1. [Finding about accuracy differences]")
    report.append("2. [Finding about hallucination rates]")
    report.append("3. [Finding about Request 6 - function name confusion]")
    report.append("4. [Other observations]")
    report.append("")

    report.append("## Conclusion")
    report.append("")
    report.append(
        "[Does function-name alignment (Variant A) provide measurable benefits"
    )
    report.append("in terms of accuracy and reduced hallucinations for small models?]")
    report.append("")

    return "\n".join(report)


def main():
    """Main execution function."""
    print("\nStarting WordPress Ability Naming Convention Test...")
    print("This will test 2 models with 2 variants each.\n")

    # Run tests
    results = run_test_matrix()

    # Generate report
    print("\n\nGenerating report...")
    report = generate_report(results)

    # Save report to file
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    output_dir = "/Users/jameslepage/Projects/abilities-model-testing"
    output_file = f"{output_dir}/wordpress_naming_test_report_{timestamp}.md"

    with open(output_file, "w") as f:
        f.write(report)

    print(f"\n{'=' * 80}")
    print(f"✓ Test complete!")
    print(f"{'=' * 80}")
    print(f"\nReport saved to: {output_file}")
    print("\nYou can also view the full report below:\n")
    print(report)

    # Save raw JSON for reference
    json_file = f"{output_dir}/wordpress_naming_test_raw_{timestamp}.json"
    with open(json_file, "w") as f:
        json.dump(results, f, indent=2)
    print(f"\nRaw JSON results saved to: {json_file}")


if __name__ == "__main__":
    main()
