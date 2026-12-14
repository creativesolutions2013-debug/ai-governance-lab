# AI Governance Lab
 
[Open the interactive demo](https://creativesolutions2013-debug.github.io/ai-governance-lab/) · Select June 5 and remove Risk approval to see how the decision changes.

**Can a vendor evidence assistant earn a pilot when it gets every test case right?**

On June 4 the answer was **no**. The team had corrected four interpretation errors, but Privacy had yet to verify how the assistant handled data. Four days after the pilot began, a monitoring alert forced a second decision.

[Read the decision record](decisions.md) · [Inspect the evidence](cases.csv) · [Review the governance framework](framework.md)

## The assignment

A fictional procurement team wants faster security reviews. Its proposed assistant drafts evidence summaries for analysts. A false assurance could let a risky supplier through. An unsupported failure could unfairly delay a supplier. The governance team must protect both sides of that decision.

| Review | Result | Management action |
|---|---|---|
| Initial evaluation | 4 of 8 match | Block build A and assign remediation |
| Retest | 8 of 8 match | Hold for missing privacy evidence |
| Dual approval | 8 of 8 match | Limit build B to a 30-day synthetic pilot |
| Monitoring | 8 of 8 match | Suspend after a review bypass alert |

## Run the review

Use Python 3.10+ from the project directory. No packages, credentials or external services are required.

```sh
python lab.py
python -m unittest -v
```

The first command regenerates the decision record from [review snapshots](reviews.json) and the case table. The second checks the decision rules. GitHub Actions repeats both checks and compares the report with the committed version.

**Try a challenge.** In the June 5 snapshot remove Risk from the signoff list. Run the review again. The outcome becomes PENDING. Restore Risk, change E01's retest label to met and rerun. The same approvals now yield BLOCK. Restore both inputs and rerun before committing.

## What the numbers mean

This AI-assisted portfolio simulation evaluates governance logic using authored outputs and expected labels. No live model was tested. Eight deliberately selected cases illustrate decision boundaries. They cannot establish accuracy, fairness or operational effectiveness. All dates, approvals and incidents are fictional. The script evaluates independent snapshots and does not authenticate approvers, enforce expiry or operate a deployment system.
