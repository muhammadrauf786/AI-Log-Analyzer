# Security Policy

Supported version: v0.1.0, the initial public release.

Known limits: masking covers IPv4 addresses and emails only. Passwords, tokens, bearer headers, phone numbers, IPv6 addresses, card numbers and home paths in matched lines are uploaded unmasked, verified, with no warning or payload preview. Log text is unfenced prompt input, so anyone who can write to the log can steer the diagnosis. Only analyze logs you have checked for secrets, and treat the report as untrusted until a human verifies it.

Report vulnerabilities through the repository issue tracker without sensitive details, or contact the maintainer through his public profile.
