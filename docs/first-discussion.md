# How can we build a better autonomous engineering ecosystem?

Every link works. A reader still loses their place. Should an engineering agent open a bug, suggest an experiment, or say nothing?

Imagine two guides, A and B. Both have an “All guides” link at the top. At the bottom, A recommends B and B recommends A. A reader who came from B opens A, finishes it and uses the only return control. They land on the index.

**What evidence would change your answer?** Would you decide differently if the control said “Back to results”? What if readers normally open guides in new tabs?

We built a small [reproducible case](../examples/reader.json). Every guide has a route to the index. CAES raises four questions for review and marks zero confirmed gaps. Making the index visible at the end of A removes two signals. Returning to the actual entry point removes the other two. The graph still can't tell us whether a reader wanted to go back, or whether a filter survived.

That last uncertainty matters. An agent that spots a missing requirement can save a team weeks. An agent that turns every unfamiliar design choice into a requirement can waste just as much time.

CAES began with a question. Why should the user have to identify every missing capability, outdated method and useful tool before an engineering agent starts looking?

Our current design combines a small skill with optional local checks, a queue of possible tools and methods, and a human decision before adoption. One executor is the default. We want you to challenge those choices.

- **Product discovery and UX.** Can you give us two nearly identical journeys where the right recommendations are opposite?
- **Learning across projects.** Which lesson would you transfer to a second project, and what evidence should make it expire?
- **Orchestration.** When does a second reviewer catch enough to justify the extra time and tokens? What should we count?
- **Capability acquisition.** Which open-source tool or method would you use to replace a part of CAES? What comparison could convince you to keep the original?
- **Limits.** Where should an agent stop, even when it has permission to continue?

**Start with one counterexample.** A few sentences are enough. Tell us what the user wanted, what CAES might get wrong and the smallest observation that would settle it. A sketch, anonymized trace or failing test is welcome. No pull request required.

We’ll use reproducible disagreements to propose tests with a positive case and a false-positive control. If a simpler method wins, the old one should be removable.

Please use synthetic or public examples. Keep confidential data and vulnerabilities out of this thread. See our [private reporting guidance](../SECURITY.md).

What would you remove from CAES first, and what would you put in its place?
