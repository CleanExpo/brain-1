    ---
    type: idea-decision-brief
    status: approval-required
    date: 2026-06-16
    idea: the-system-should-expand-a-raw-operator-idea-into-adjacent-opportunity-maps-research-lane
    crm_task_count: 3
    ---

    # Decision Brief - The system should expand a raw operator idea into adjacent opportunity maps, research lane

    ## Recommendation

    Approve a research spike first. Do not jump directly from the raw idea to production implementation.

    ## Implementation Candidates

    - Add idea expansion as a script/API callable from operator chat, command-center, and cron-triggered reviews.
- Write expansion packets to the 2nd brain with stable paths and CRM bridge JSONL.
- Route research tasks to Hermes by lane before any sandbox or production work begins.
- Add read-back validation that proves idea note, research note, decision brief, and CRM proposal all exist.

    ## Risks

    - Expansion can overreach if it treats every idea as permission to build adjacent systems.
- Research quality can drift if generated queries are too generic.
- CRM queues can become noisy unless low-confidence ideas are watchlisted instead of actioned.
- External tools must remain sandbox-only until reviewed for license, security, maintenance, and fit.

    ## CRM Approval Queue

    - Research expansion: The system should expand a raw operator idea into adjacent opportunity (high, research-ops)
- Approve sandbox plan: The system should expand a raw operator idea into adjacent opportuni (high, engineering)
- Consider skill candidate: The system should expand a raw operator idea into adjacent opportuni (medium, engineering)

    ## Safety Boundary

    This packet expands the idea and queues approval tasks. It is not approval to install dependencies, create vendor accounts, write production data, or ship code without the relevant project gates.
