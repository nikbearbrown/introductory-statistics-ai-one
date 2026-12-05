# One test at a time is not the same as one testing plan

Imagine 12 independent fair coin tosses. Before looking, choose one of these plans:

- **Final only:** Test whether the coin is fair after toss 12.
- **Early or final:** Test after toss 6. If that does not reject, test again after toss 12. Reject if either performed look rejects.

At each look, use a two-sided exact binomial test. Compare the observed distance of the number of heads from half the sample size to all distances at least that large under the fair-coin null. Use a nominal cutoff of 0.05: reject if that tail probability is at most 0.05. For this null, heads and tails are symmetric. The [NIST binomial formula](https://www.itl.nist.gov/div898/handbook/eda/section3/eda366i.htm) gives the count probability for a fixed number of trials.

## Make an independent prediction

1. For sample sizes 5, 6 and 12, list the head counts that reject. Use combinations or a binary sequence list. Check one boundary and its neighbor.
2. For each plan, count the number of rejection sequences among 4,096 equally likely imaginary 12-toss paths. If the early plan stops, its unobserved suffix here is a counting device, not additional observed data. No physical coin tossing is required.
3. Compute how many complete paths meet both potential criteria. Explain why adding the two rates, or calculating as though the looks were independent, is wrong.
4. Respond to the fictional AI claim: “Each look has a nominal 5% cutoff, so the testing plan has a 5% probability of a false rejection.” Show why a nominal cutoff, an exact fixed-test size and the size of a stopping rule differ.
5. Transfer: move the early look to toss 5 and keep the final rule unchanged. Does adding a look always increase size under this precise rule?

Try this on paper first. Then check the [worked solution](repeated-looks-key.md) or run `python3 lab/repeated_looks.py` from the repository root. If you ask a model for a second calculation, retain the reasoning it gave and independently check the critical counts or the overlap. No real experiment, data, or model service is used.

### Why a researcher cares

Checking a preliminary result and stopping at the first apparently significant outcome is a different design from waiting for the planned endpoint. An interim look can be legitimate if the rule, including whether and when to stop, is evaluated as a whole. This demonstration applies to one stipulated rule and one true null, not to all sequential methods.
