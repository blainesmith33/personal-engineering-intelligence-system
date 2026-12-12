Use this as the lock:

1. **Where grounding lives**
All three, with this precedence:

- schema-constrained generation layer
- strict system prompt / role contract
- retrieval context layer from PEIS artifacts/docs

Reason: schema and allowed action surface must dominate prompt wording, and prompt must dominate retrieved prose.

2. **Authoritative inputs for plan generation**
Canonical inputs at generation time:

- capability inventory manifest
- action type / plan schema
- current policy snapshot
- prompt pack / role contract version
- small curated set of valid PlanRecord examples
- recent successful execution artifacts only when relevant

Do **not** treat raw execution history broadly as authoritative. Only curated examples and explicitly referenced prior successful plans.

3. **Capability inventory dynamism**
Refresh on startup and bind that snapshot for the session.

Not per deploy only. Not before every single prompt unless startup state changed.

4. **What the local model is allowed to do**
Generate a structured draft to be validated and repaired.

Not full trusted plan generation.
Not pure template selection only.

So qwen is the **drafting layer**, not the authority layer.

5. **ChatGPT role boundary**
Second-pass planner and validator, but not constant babysitter.

Exact role:
- review qwen draft
- repair invalid structure or capability misuse
- tighten into PEIS-valid plan envelope
- intervene directly on ambiguity, failure, or halt conditions

So ChatGPT is the **adjudicating planner**, not the first drafter every time.

6. **Desired failure behavior**
Ordered behavior:

- deterministic validator/rewriter attempts repair
- if still invalid, escalate to ChatGPT
- if still invalid, hard-fail

Do not silently fall back to freeform behavior.
Do not let qwen output execute unvalidated.

7. **Open WebUI surfaces**
Assume only:
- plain chat
- model-specific/system prompts

Treat anything else as optional future enhancement until explicitly verified in that environment.

8. **What persists across sessions**
Must be durable:

- capability inventory snapshot
- prompt pack / role contract
- PEIS grounding corpus
- prior validated plans
- failure cases and correction examples

This creates a real learning substrate without letting failures directly become authority.

9. **Unit of determinism for the environment**
Bind each planning session to a fixed snapshot of:

- capability inventory
- policy snapshot
- grounding corpus version
- model version
- prompt pack version

Same request under same validated inputs should yield the same validated plan envelope to the extent the model path allows; if the raw draft varies, the validated envelope is the deterministic target.

10. **Domain invention policy**
Prevent by architecture, not just discourage.

Invalid action domains should be impossible or near-impossible through constrained action selection and schema validation, then rejected if they still appear.

## Net design

The environment should be:

- qwen = grounded draft generator
- deterministic validator/rewriter = structural gate
- ChatGPT = second-pass adjudicating planner
- PEIS = execution and artifact authority

And the core flow should be:

- load session snapshot
- inject role contract + capability inventory + policy snapshot
- qwen drafts structured plan
- validator repairs/rejects
- ChatGPT refines only if needed
- validated PlanRecord emitted
- PEIS executes
- result artifact persisted
- successful plans and failure corrections added to grounding set

That is the clean design without redesigning PEIS.