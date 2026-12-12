You’re right. This is **not efficient** as a steady-state workflow.

What we’re doing right now is **bootstrapping behavior**, not the final operating mode.

At the moment, your local model has:
- no durable project memory in this chat
- no enforced capability inventory
- no system prompt automatically injecting PEIS constraints
- no retrieval layer feeding it the current repo/capability state

So yes: if we had to do this for every inquiry, it would be worthless.

What this exercise proved was narrower but important:

- the local model can be constrained into PEIS-shaped output
- PEIS can execute that output safely
- the loop works end to end

That is the proof. It is **not** the final UX.

What you actually need is for the local model to start each session already knowing:
- what PEIS is
- what capabilities currently exist
- what outputs are allowed
- what not to invent
- what project it is in

That means we need to move from **manual correction** to **persistent grounding**.

In practical terms, the efficient version is:

- Open WebUI system prompt or model instruction contains the PEIS role
- capability inventory is injected automatically
- project identity is injected automatically
- ideally, recent execution artifacts are retrievable automatically
- then you ask normal questions, and it starts from the right frame

So your complaint is correct:
what we just did is too manual for normal use.

But that does **not** mean the system is pointless. It means we have reached the point where the next bottleneck is **prompt/context injection**, not execution.

## Step

In Open WebUI, open the model settings or system prompt area for your local model and tell me whether you have a place to set a **persistent system prompt** for that chat/model.