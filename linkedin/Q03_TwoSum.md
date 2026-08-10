# Q3 — Implement the "two sum" problem.

> Interview Question · Topic: **TwoPointers** · Java 25 LTS · JUnit 5 · Manim CE explainer

---

## 1. Watch it run

![Q03_TwoSum](https://raw.githubusercontent.com/dbillion/dsa-java-gradleqa/main/explainer_videos/gifs/Q03_TwoSum.gif)

## 2. How it works (diagram)

![Q3_twoSum](https://raw.githubusercontent.com/dbillion/dsa-java-gradleqa/main/docs/diagrams/Q3_twoSum.png)

## 3. The function

```java
public static int[] twoSum(int[] nums, int target) {
        var seen = new HashMap<Integer, Integer>();
        for (int i = 0; i < nums.length; i++) {
            int complement = target - nums[i];
            if (seen.containsKey(complement)) return new int[]{seen.get(complement), i};
            seen.put(nums[i], i);
        }
        throw new NoSuchElementException("no two sum solution");
    }
```

## 4. The unit test (JUnit 5, passing)

```java
assertArrayEquals(new int[]{0,1}, Algorithms.twoSum(new int[]{2,7,11,15}, 9));
```

## 5. Complexity

| Measure | Value | Why |
|---|---|---|
| Time | `O(n)` | one hash map pass storing complements |
| Space | `O(n)` | auxiliary space, excluding the input |

## 6. Optimised vs modern Java 25 rewrite

| | Detail |
|---|---|
| **Optimised version (tested)** | `q03_two_sum` — the implementation under JUnit above. Uses modern Java (records / `var` / Stream / Optional as applicable). |
| **Modern rewrite (Java 25 LTS)** | `q03_two_sum` is implemented with modern Java (records, `var`, Stream/Optional where they fit). Java 25 LTS stabilizes record patterns, pattern-matching `switch`, and Stream/`var` ergonomics, so the form is future-proof. |
| **Gains** | Declarative/immutable styles replace pre-Java-8 index-loop + flag boilerplate where applicable; same complexity, less mutable state, self-documenting intent. Java 25 LTS keeps it terse and stable. |

---

## LinkedIn article

**Implement the "two sum" problem. — in Java, with a test and a video**

Every algorithm in this series ships three ways: an animation you can watch, a Java method you can read, and a JUnit test that proves it. This one is `twoSum`.

The animation above walks the input through implement the "two sum" problem. frame by frame — no hand-waving about what happens in the middle. The diagram underneath is the control flow, so you can see the decision points before you read a line of code.

The implementation runs in `O(n)` time and `O(n)` auxiliary space. One hash map pass storing complements.

The test is the part most tutorials skip. A method you can't run is a claim, not a solution — so every one of the 83 algorithms in this repo has a passing JUnit 5 test committed alongside it.

Full source, diagram and video: https://github.com/dbillion/dsa-java-gradleqa

#Java #DataStructures #Algorithms #TwoPointers #SoftwareEngineering #CodingInterview

---

## LinkedIn post (short)

Implement the "two sum" problem. — `O(n)` time, `O(n)` space.

I animated it, implemented it in Java, and wrote the JUnit test that proves it works. One hash map pass storing complements.

83 algorithms, same treatment for each: video → diagram → code → test → complexity.

Repo 👇
https://github.com/dbillion/dsa-java-gradleqa

#Java #Algorithms #TwoPointers #CodingInterview
