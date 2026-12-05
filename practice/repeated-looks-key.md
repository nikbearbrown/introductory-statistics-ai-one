# Worked key: Repeated looks at a fair coin

For a fixed sample size n, each exact head count k has probability C(n,k)/2^n under the fair-coin null. For the two-sided rule in this exercise, add the probabilities of counts at least as far from n/2 as the observed count.

| Tosses | Rejecting head counts | Boundary and nearest nonrejecting count |
| --- | --- | --- |
| 5 | None | 0 or 5 gives 2/32 = 0.0625 |
| 6 | 0, 6 | 0 gives 2/64 = 0.03125; 1 gives 14/64 |
| 12 | 0–2, 10–12 | 2 gives 158/4096; 3 gives 598/4096 |

For 12 tosses, the lower rejecting tail contains 1 + 12 + 66 = 79 paths. Symmetry doubles it to 158. For an early rejection at 6, two prefixes qualify. Each has 64 possible suffixes, so 128 complete paths qualify early.

If the first six tosses are tails, the final look also rejects only if the suffix contains zero, one or two heads. It cannot reach ten heads. There are 1 + 6 + 15 = 22 such suffixes. If the first six are heads, symmetry gives another 22. Thus both potential criteria hold for 44 full paths, early-only for 84, final-only for 114, and neither for 3,854.

| Plan | Rejecting paths | Actual null rejection probability |
| --- | ---: | ---: |
| Final only | 158 | 158/4096 ≈ 3.857% |
| Early or final | 128 + 158 − 44 = 242 | 242/4096 ≈ 5.908% |
| Look at toss 5 then 12 | 158 | 158/4096 ≈ 3.857% |

For the two-look plan, the actual number that would reject at the second look is 114, not 158: 44 of the latter paths would already have stopped. The first six tosses contribute to the final count, so the potential decisions are dependent. The 0.05 cutoff is not each fixed test's actual size, and neither fixed-test probability is the chance that the coin is fair. The early look at 5 cannot reject under this rule; adding a look does not necessarily change the rejection region.

**Suggested scoring:** One point each for the boundaries; correct final and early counts; inclusion–exclusion with dependence; and a clear explanation of the transfer case. Avoid giving credit for reporting the test cutoff as the plan's error rate.
