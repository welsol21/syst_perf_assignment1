# Cache Performance Improvements — Short Report

## Repository

The source code used for this experiment is available in the following GitHub repository:  
[https://github.com/welsol21/syst_perf_assignment1](https://github.com/welsol21/syst_perf_assignment1)

## What was changed

The original key-value store used a **linked list** inside each hash bucket.  
I changed this so that each bucket uses a **fixed-size array** instead.

Why this matters in simple terms:

- a **linked list** stores items in different places in memory
- an **array** stores items **next to each other**
- CPUs like reading nearby data, because cache works best with contiguous memory

So the idea of the assignment was:

- keep the original version
- build a modified array version
- measure cache behaviour during `get()`
- compare the results using a histogram

---

## How the measurement was done

The `get()` function was instrumented with Linux performance counters to record:

- `L1-dcache-loads`
- `L1-dcache-load-misses`

For each lookup, I calculated:

`miss ratio = misses / accesses`

This ratio was written to CSV and then plotted as a histogram.  
For the modified array-bucket version, the filtered dataset contained **8403 measured lookups**.  
For the original linked-list version, the dataset contained **16000 measured lookups**.

The average miss ratio was **0.024246** for the array-bucket version and **0.032930** for the original linked-list version.  
This already shows that the modified version produced fewer L1 cache misses on average.

---

## Main result from the histogram

The figure below compares the L1 cache miss ratio distribution for the original linked-list implementation and the modified array-bucket implementation.

![Comparison histogram](hist_compare_STR-1.png)

The modified implementation is shifted more to the left, which indicates a lower cache miss ratio for most `get()` operations.

### What the graph shows

The **array-bucket version is shifted more to the left**.

This is a positive result.

On this graph:

- values closer to **0** mean **fewer cache misses**
- values farther to the **right** mean **more cache misses**

For the modified version:

- **mean:** 0.024246
- **median:** 0.020000
- **25th percentile:** 0.013884
- **75th percentile:** 0.031250

For the original linked-list version:

- **mean:** 0.032930
- **median:** 0.026979
- **25th percentile:** 0.016688
- **75th percentile:** 0.043270

These numbers show that the modified array-bucket version is better across the whole middle of the distribution, not just at one point.  
A typical lookup in the modified version had a miss ratio of about **2.0%**, while the typical lookup in the original version was closer to **2.7%**.

The difference is also visible in the upper half of the data: the **75th percentile** drops from **0.043270** in the original version to **0.031250** in the modified version.  
This means that even the slower, less cache-friendly lookups improved after replacing linked lists with arrays.

---

## Simple explanation

Think of it like this:

- with a linked list, the CPU must **jump around memory**
- with an array, the CPU can often read several needed items in one go

That is exactly what the results suggest here.  
The modified version has a lower average miss ratio (**0.024246** vs **0.032930**) and a lower median (**0.020000** vs **0.026979**), which means lookups are usually more cache-friendly.

The histogram also shows that the original linked-list version has a broader spread, while the modified version is more concentrated in the low-miss region.

---

## Conclusion

The histogram supports the expected result:

**Replacing linked-list chaining with fixed-size array buckets improves cache behaviour.**

In simple terms:

- the modified version is more cache-friendly
- lookups are more efficient on average
- the histogram gives visual evidence that the change was beneficial

Numerically, the modified version reduced the mean L1 miss ratio from **0.032930** to **0.024246**, which is an improvement of about **26%**. The median also fell from **0.026979** to **0.020000**, showing that the improvement was not limited to a few outliers but was visible in a typical lookup as well. 
This shows that the array-based structure improved cache efficiency in a measurable and consistent way.

This is exactly the kind of improvement the lab was aiming to demonstrate.