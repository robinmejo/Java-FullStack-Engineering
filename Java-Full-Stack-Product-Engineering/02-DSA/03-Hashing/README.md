# Hashing

## When to Use

Hash maps and sets support fast average membership and key lookup. They are useful for frequency counts, duplicate detection, complement lookup, grouping, and visited-state tracking.

## Frequency Map

```java
Map<String, Integer> counts = new HashMap<>();
for (String word : words) {
    counts.merge(word, 1, Integer::sum);
}
```

Expected time is O(n) under a reasonable hash distribution; worst-case and memory costs still depend on implementation and input.

## Two Sum Invariant

At index `i`, keep prior values mapped to their indices. Before inserting the current number, check whether its complement has appeared. This prevents using the same element twice.

## Equality Contract

Hash-based collections use both `hashCode` and `equals`. Equal objects must have identical hash codes. Do not mutate key fields used by equality while the key is stored.

## Exercises

1. Find the first repeated item.
2. Group anagrams by a canonical key.
3. Find the longest consecutive integer sequence.
4. Explain collision handling and why hashing is not encryption.
