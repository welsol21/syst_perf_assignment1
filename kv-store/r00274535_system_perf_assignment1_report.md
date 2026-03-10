# Cache Performance Improvements Report

## Repository

Source code for this assignment is available at:

[https://github.com/welsol21/syst_perf_assignment1](https://github.com/welsol21/syst_perf_assignment1)

---

## What was changed

The original key-value store used a **linked list** inside each hash bucket.  
In the modified version, each bucket was changed to a **fixed-size array of `Entry` objects**.

In simple terms:

- a **linked list** stores items in separate memory locations
- an **array** stores items next to each other
- CPUs usually handle nearby data more efficiently because cache works best with contiguous memory

The modified version also refused new insertions when a bucket array became full, as required by the assignment.

---

## How the measurement was done

The `get()` function was instrumented with Linux performance counters to record:

- `L1-dcache-loads`
- `L1-dcache-load-misses`

For each lookup, the following ratio was calculated:

`miss ratio = misses / accesses`

The results were written to CSV and then plotted as histograms.

The performance test was repeated for all three hash functions:

- `STR`
- `DJB2`
- `MURMUR`

Measurements were collected on a **native Ubuntu machine**, because the required L1 cache counters were not supported in the VirtualBox guest environment.

---

## Comparison Histogram

The figure below shows the final comparison for all three hash functions.  
For each hash function, the **original linked-list implementation** and the **modified array-bucket implementation** are plotted on the same histogram.

![Original linked list vs array buckets by hash function](hist_overlay_3hash.png)

This is the main result of the assignment.

In all three cases, the **array-bucket distribution is shifted to the left**, which means a **lower L1 cache miss ratio** for most `get()` calls.

That is exactly the expected result: replacing linked-list chaining with array buckets improves cache locality.

---

## Numerical Results

### STR

For `STR`, the measured summary statistics were:

**Original linked-list version**
- count: **16000**
- mean: **0.032930**
- std: **0.021415**
- min: **0.002463**
- 25%: **0.016688**
- median: **0.026979**
- 75%: **0.043270**
- max: **0.224599**

**Modified array-bucket version**
- count: **8413**
- mean: **0.015948**
- std: **0.009572**
- min: **0.002791**
- 25%: **0.012759**
- median: **0.015186**
- 75%: **0.017921**
- max: **0.611985**

The improvement in mean miss ratio was calculated from these measured values:

`(0.032930 - 0.015948) / 0.032930 × 100 = 51.6%`

So for `STR`, the modified version reduced the **mean L1 miss ratio by about 51.6%**.

The median also improved from **0.026979** to **0.015186**, which shows that the improvement was visible in a typical lookup, not just in a few outliers.

### DJB2

For `DJB2`, the measured summary statistics were:

**Original linked-list version**
- count: **16000**
- mean: **0.023886**
- std: **0.013106**
- min: **0.000840**
- 25%: **0.015898**
- median: **0.021277**
- 75%: **0.028145**
- max: **0.258853**

**Modified array-bucket version**
- count: **14663**
- mean: **0.015991**
- std: **0.007888**
- min: **0.000853**
- 25%: **0.012788**
- median: **0.015137**
- 75%: **0.017871**
- max: **0.232446**

The improvement in mean miss ratio was calculated in the same way:

`(0.023886 - 0.015991) / 0.023886 × 100 = 33.1%`

So for `DJB2`, the modified version reduced the **mean L1 miss ratio by about 33.1%**.

The median also improved from **0.021277** to **0.015137**.

### MURMUR

For `MURMUR`, the measured summary statistics were:

**Original linked-list version**
- count: **16000**
- mean: **0.020709**
- std: **0.008950**
- min: **0.000847**
- 25%: **0.014925**
- median: **0.019577**
- 75%: **0.025041**
- max: **0.235974**

**Modified array-bucket version**
- count: **14595**
- mean: **0.015921**
- std: **0.006121**
- min: **0.000873**
- 25%: **0.013048**
- median: **0.015332**
- 75%: **0.018167**
- max: **0.218910**

The improvement in mean miss ratio was calculated as:

`(0.020709 - 0.015921) / 0.020709 × 100 = 23.1%`

So for `MURMUR`, the modified version reduced the **mean L1 miss ratio by about 23.1%**.

The median also improved from **0.019577** to **0.015332**.

---

## Simple explanation

With the original linked-list design, the CPU often has to **jump around memory** while following pointers from one node to the next.

With the array-bucket design, entries in the same bucket are stored **next to each other**, so one cache line can often bring in several useful entries at once.

This is why the array-bucket version shows fewer cache misses.

---

## Conclusion

The assignment asked for three things:

1. replace linked-list bucket chaining with fixed-size arrays  
2. instrument `get()` to measure L1 cache accesses and misses  
3. run the performance test and generate histograms for all three hash functions  

All three tasks were completed.

The final comparison shows that the modified array-bucket implementation gives better cache behaviour than the original linked-list version.

The reduction in **mean L1 miss ratio**, based on the measured values above, was:

- **51.6% for STR**
- **33.1% for DJB2**
- **23.1% for MURMUR**

In short:

- the modified version is more cache-friendly
- most lookups incur fewer L1 cache misses
- the histogram gives clear visual evidence that the structural change was beneficial

However, this improvement comes at a cost.  
Because each modified bucket has a fixed capacity, some insertions are refused once a bucket becomes full. This can be seen in the lower sample counts for the modified version compared with the original linked-list version, where buckets could continue growing dynamically.

So the result is a trade-off:

- **better cache efficiency**
- but **lower insertion capacity under collisions**

This trade-off is also reflected in the graphs: the array-bucket distributions are shifted to the left, showing lower miss ratios, but the number of recorded successful lookups is smaller because fewer keys were stored successfully.
