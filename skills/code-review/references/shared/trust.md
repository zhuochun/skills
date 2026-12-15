# Changed trust boundaries

Follow the controlling actor and input through direct and fallback paths to
the protected effect. Include service identities and delegated calls.

- Identify the parser or interpreter and output context. Use established safe
  APIs, validate before expensive work, and parameterize or encode for the
  destination. Check paths that skip normal validation.
- Verify actor, action, resource, tenant and context at the boundary that
  owns the effect. Trace what happens when a control fails or is unavailable.
- Check responses, logs, fixtures and errors for protected data. Keep secrets
  out of source, prompts and diagnostics. Use approved maintained cryptography.
- For dependencies, build scripts and privileged defaults, identify what
  executes with whose authority and how configuration changes exposure.

Link applicable SEC-* requirements to observable negative cases. Keep the
smallest concrete path and consequence. Report unresolved policy separately
to security design in `software-system-design`. These checks confer no permission to exercise
live systems or change policy.
