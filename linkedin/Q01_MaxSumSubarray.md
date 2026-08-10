# Q1 — Find the maximum sum subarray (and return the subarray itself, not just the sum).

> Interview Question · Topic: **Arrays Subarrays** · Java 25 LTS · JUnit 5 · Manim CE explainer

---

## 1. Watch it run

![Q01_MaxSumSubarray](https://raw.githubusercontent.com/dbillion/dsa-java-gradleqa/main/explainer_videos/gifs/Q01_MaxSumSubarray.gif)

## 2. How it works (diagram)

![Q1_maxSumSubarray](https://raw.githubusercontent.com/dbillion/dsa-java-gradleqa/main/docs/diagrams/Q1_maxSumSubarray.png)

## 3. The function

```java
public static SubarrayResult maxSumSubarray(int[] nums) {
        int bestSum = nums[0], currentSum = nums[0];
        int bestStart = 0, bestEnd = 0, currentStart = 0;
        for (int i = 1; i < nums.length; i++) {
            if (currentSum < 0) { currentSum = nums[i]; currentStart = i; }
            else currentSum += nums[i];
            if (currentSum > bestSum) { bestSum = currentSum; bestStart = currentStart; bestEnd = i; }
        }
        return new SubarrayResult(bestSum, Arrays.copyOfRange(nums, bestStart, bestEnd + 1));
    }
```

## 4. The unit test (JUnit 5, passing)

```java
var r = Algorithms.maxSumSubarray(new int[]{-2,1,-3,4,-1,2,1,-5,4});
 assertEquals(6, r.sum());
 assertArrayEquals(new int[]{4,-1,2,1}, r.subarray());
```

## 5. Complexity

| Measure | Value | Why |
|---|---|---|
| Time | `O(n)` | Kadane single pass; O(k) only for the returned slice copy |
| Space | `O(1)` | auxiliary space, excluding the input |

## 6. Optimised vs modern Java 25 rewrite

| | Detail |
|---|---|
| **Optimised version (tested)** | `maxSumSubarray` — single-pass iterative Kadane, `O(n)` time / `O(1)` space. Returns an immutable `record SubarrayResult(sum, subarray)`. Already uses `var` + records. |
| **Modern rewrite (Java 25 LTS)** | Kadane is inherently stateful, so a Stream reduction is *not* cleaner here — the iterative form stays. Java 25 LTS gain is mostly the stable `record` + `var` ergonomics already present, plus scoped `when` values if you later branch on reset. |
| **Gains** | Same `O(n)`; the tested version is already "modern Java" (records, no raw loops-with-mutable-fields). Rewriting to Streams would add mutable-accumulator boilerplate — a regression, not an upgrade. |

---

## LinkedIn article

**Find the maximum sum subarray (and return the subarray itself, not just the sum). — in Java, with a test and a video**

Every algorithm in this series ships three ways: an animation you can watch, a Java method you can read, and a JUnit test that proves it. This one is `maxSumSubarray`.

The animation above walks the input through find the maximum sum subarray (and return the subarray itself, not just the sum). frame by frame — no hand-waving about what happens in the middle. The diagram underneath is the control flow, so you can see the decision points before you read a line of code.

The implementation runs in `O(n)` time and `O(1)` auxiliary space. Kadane single pass; O(k) only for the returned slice copy.

The test is the part most tutorials skip. A method you can't run is a claim, not a solution — so every one of the 83 algorithms in this repo has a passing JUnit 5 test committed alongside it.

Full source, diagram and video: https://github.com/dbillion/dsa-java-gradleqa

#Java #DataStructures #Algorithms #ArraysSubarrays #SoftwareEngineering #CodingInterview

---

## LinkedIn post (short)

Find the maximum sum subarray (and return the subarray itself, not just the sum). — `O(n)` time, `O(1)` space.

I animated it, implemented it in Java, and wrote the JUnit test that proves it works. Kadane single pass; O(k) only for the returned slice copy.

83 algorithms, same treatment for each: video → diagram → code → test → complexity.

Repo 👇
https://github.com/dbillion/dsa-java-gradleqa

#Java #Algorithms #ArraysSubarrays #CodingInterview
