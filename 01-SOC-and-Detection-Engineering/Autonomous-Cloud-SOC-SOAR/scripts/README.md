# Automation notes

Source: original report sections 7.5–7.6, 10.6 and 11.2.

The lab uses Python in Shuffle for AI output extraction and Boto3-based IAM policy detachment on the configured critical true-positive path. The original report demonstrates successful execution but does not provide a complete reusable script export. No executable implementation is invented here.

Before adding actual scripts, remove credentials and live endpoints, review IAM scopes, validate alert input, constrain actions to approved targets and test fail-safe behavior. Broader containment and approval controls are roadmap items, not already implemented features.
