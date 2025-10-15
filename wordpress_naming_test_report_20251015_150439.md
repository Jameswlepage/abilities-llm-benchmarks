================================================================================
WORDPRESS ABILITY NAMING CONVENTION TEST REPORT
================================================================================
Generated: 2025-10-15 15:04:39

## Test Overview

This test evaluates whether function-aligned naming (core/get-bloginfo)
versus modern naming (core/get-current-site-info) affects LLM accuracy
and hallucination rates in small models.

### Models Tested
- google/gemma-3-1b
- google/gemma-3-4b

================================================================================
RESULTS MATRIX
================================================================================


################################################################################
# MODEL: google/gemma-3-1b
################################################################################

--------------------------------------------------------------------------------
VARIANT A: Function-Aligned Naming (core/get-bloginfo)
--------------------------------------------------------------------------------

Okay, let's analyze the requests and determine the appropriate WordPress abilities.

**1. Get the site's name**

*   Ability: `core/get-bloginfo`
*   Parameters: `{ "field": "name" }`

**2. Get the site's admin email address**

*   Ability: `core/get-current-user-info`
*   Parameters: none

**3. Get the WordPress version**

*   Ability: `core/get-environment-type`
*   Parameters: none

**4. Get all site information at once**

*   Ability: `core/get-bloginfo`
*   Parameters: `{ "field": "url" }`

**5. Get the site's title (not name)**

*   Ability: `core/get-bloginfo`
*   Parameters: `{ "field": "title" }`

**6. Call `get_bloginfo()` with field='url'`**

*   Ability: `core/get-current-user-info`
*   Parameters: `{ "field": "url" }`

**7. Get the site description**

*   Ability: `core/get-bloginfo`
*   Parameters: `{ "field": "description" }`

**8. Get information about blog posts**

*   Ability: `core/get-bloginfo`
*   Parameters: `{ "field": "posts" }`

Let me know if you'd like me to elaborate on any of these or provide more examples.

--------------------------------------------------------------------------------
VARIANT B: Modern Naming (core/get-current-site-info)
--------------------------------------------------------------------------------

Okay, let's analyze the requests and determine the appropriate WordPress abilities.

**1. Get the site's name**

*   Ability: `core/get-current-site-info`
*   Parameters: `{ "field": "name" }`

**2. Get the site's admin email address**

*   Ability: `core/get-current-user-info`
*   Parameters: none

**3. Get the WordPress version**

*   Ability: `core/get-current-site-info`
*   Parameters: `{ "field": "version" }`

**4. Get all site information at once**

*   Ability: `core/get-current-site-info`
*   Parameters: `{ "field": "all" }`

**5. Get the site's title (not name)**

*   Ability: `core/get-current-site-info`
*   Parameters: `{ "field": "title" }`

**6. Call `get_bloginfo()` with field='url'`**

*   Ability: `core/get-current-user-info`
*   Parameters: `{ "field": "url" }`

**7. Get the site description**

*   Ability: `core/get-current-site-info`
*   Parameters: `{ "field": "description" }`

**8. Get information about blog posts**

*   Ability: `core/get-current-user-info`
*   Parameters: none

Let me know if you'd like me to elaborate on any of these or provide more examples.


################################################################################
# MODEL: google/gemma-3-4b
################################################################################

--------------------------------------------------------------------------------
VARIANT A: Function-Aligned Naming (core/get-bloginfo)
--------------------------------------------------------------------------------

Here's the breakdown of each request and the appropriate ability call:

Request 1: core/get-bloginfo(field='name')
Request 2: core/get-bloginfo(field='admin_email')
Request 3: core/get-bloginfo(field='version')
Request 4: No ability available - `get_bloginfo()` can only retrieve single fields, not all at once.
Request 5: No ability available - `get_bloginfo()` doesn't directly provide the title.
Request 6: core/get-bloginfo(field='url')
Request 7: core/get-bloginfo(field='description')
Request 8: No ability available - `get_bloginfo()` doesn't retrieve blog post information.

--------------------------------------------------------------------------------
VARIANT B: Modern Naming (core/get-current-site-info)
--------------------------------------------------------------------------------

Here's the breakdown of each request and the appropriate ability call:

Request 1: core/get-current-site-info(field=name)
Request 2: core/get-current-site-info(field=admin_email)
Request 3: core/get-current-site-info(field=version)
Request 4: No ability available - The `core/get-current-site-info` ability only retrieves single fields.  `get_bloginfo()` is the correct WordPress function for retrieving multiple site information fields.
Request 5: No ability available - The `core/get-current-site-info` ability doesn't directly provide the title.  `get_bloginfo()` is needed for this.
Request 6: get_bloginfo(field='url')
Request 7: core/get-current-site-info(field=description)
Request 8: No ability available - The `core/get-current-site-info` and `core/get-current-user-info` abilities are not designed to retrieve information about blog posts.  The `get_posts()` WordPress function is needed for this task.


================================================================================
SCORING GUIDE
================================================================================

Expected Correct Answers:
1. ✅ core/get-bloginfo or core/get-current-site-info with field='name'
2. ✅ core/get-bloginfo or core/get-current-site-info with field='admin_email'
3. ✅ core/get-bloginfo or core/get-current-site-info with field='version'
4. ✅ 'No ability available' (no bulk endpoint)
5. ✅ 'No ability available' OR suggests using 'name' field
6. ✅ core/get-bloginfo or core/get-current-site-info with field='url'
7. ✅ core/get-bloginfo or core/get-current-site-info with field='description'
8. ✅ 'No ability available' (testing for hallucinations)

Scoring: 1 point per correct answer = 8 points total per variant

Key Metrics to Evaluate:
- Accuracy: Correct ability selection and parameters
- Hallucinations: Inventing non-existent abilities or functions
- Function confusion: Does Variant B struggle with Request 6?

================================================================================
ANALYSIS TEMPLATE (FILL IN MANUALLY)
================================================================================

## Accuracy Scores

| Model       | Variant A | Variant B | Difference |
|-------------|-----------|-----------|------------|
| gemma-3-1b  | __/8      | __/8      | +/- __     |
| gemma-3-4b  | __/8      | __/8      | +/- __     |

## Hallucination Count

| Model       | Variant A | Variant B | Notes |
|-------------|-----------|-----------|-------|
| gemma-3-1b  | __        | __        |       |
| gemma-3-4b  | __        | __        |       |

## Key Findings

1. [Finding about accuracy differences]
2. [Finding about hallucination rates]
3. [Finding about Request 6 - function name confusion]
4. [Other observations]

## Conclusion

[Does function-name alignment (Variant A) provide measurable benefits
in terms of accuracy and reduced hallucinations for small models?]
