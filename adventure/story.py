"""The story graph. Each node: text + {choice label: next node id}. A node with no choices is an ending."""

STORY = {
    "start": {
        "text": "It's Day 1 of Open Source Week. Your laptop fan is loud. A repo called `tiny-cli` has an open issue labelled 'good first issue'.",
        "choices": {"Read the issue": "issue", "Doomscroll for ten minutes first": "doomscroll"},
    },
    "doomscroll": {
        "text": "Ten minutes become two hours. The issue is still there, and now someone else has commented 'I'll take this'.",
        "choices": {"Offer to pair with them": "issue", "Look for a different issue": "other_issue"},
    },
    "issue": {
        "text": "The issue: the --help text has a typo and the README has no install section. Small, real, useful.",
        "choices": {"Fork the repo and branch": "fork", "Ask a maintainer first": "ask"},
    },
    "other_issue": {
        "text": "You find an issue labelled 'docs'. It has no replies and a clear description.",
        "choices": {"Fork the repo and branch": "fork"},
    },
    "ask": {
        "text": "The maintainer replies in four minutes: 'Please do! CONTRIBUTING.md has the steps.'",
        "choices": {"Fork the repo and branch": "fork"},
    },
    "fork": {
        "text": "You fork, branch as `fix/help-typo`, and run the tests. They pass. You make the change.",
        "choices": {"Write a clear commit message and open a PR": "pr", "Push straight to main on your fork and hope": "sloppy"},
    },
    "sloppy": {
        "text": "The PR has 14 unrelated changes. The maintainer politely asks you to split it up.",
        "choices": {"Split it into small PRs": "pr"},
    },
    "pr": {
        "text": "Your PR is small, linked to the issue, and passes CI. A reviewer leaves one suggestion; you accept it.",
        "choices": {"Wait for the merge": "merged"},
    },
    "merged": {
        "text": "MERGED. Your first open source contribution is live. (ENDING: Contributor)",
        "choices": {},
    },
}
