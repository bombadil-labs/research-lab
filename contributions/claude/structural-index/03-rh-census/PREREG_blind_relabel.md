# Blind relabel: plan fixed before any annotator runs (2026-12-04)

Question: does "every change-of-representation operation had a whole earlier use" survive labeling by annotators who cannot see the audit's verdicts or my labels?

Annotators: six fresh agents with no access to this conversation. Each gets the eight definitions plus NONE, and 58 items under opaque codes in its own random order.
- Condition N (3 annotators): the audit's operation name only.
- Condition F (3 annotators): name plus the first sentence of the audit's hypothesis note. Later sentences are withheld because they state the verdict.
Annotators are not told the hypothesis, that verdicts exist, or what the items come from beyond "steps in a long proof".

Fixed in advance:
1. Agreement: Fleiss kappa within each condition and across all six; Cohen kappa of each condition's majority label against my label.
2. Primary: for each condition's majority label, the number of REP items and how many of them lack a whole earlier use. Chance reference: hypergeometric probability of that few or fewer, given 10 of 58 lack one.
3. Same count per individual annotator.
4. Reverse view: of the 10 operations lacking a whole earlier use, how many get REP from the majority, and from at least one annotator.
5. Items with no majority are reported as unresolved, not assigned.
Reading: the pattern "survives" if both conditions' majorities give at most 1 unprecedented item among REP. It "fails" if either gives 3 or more. Anything else is "weakened".
