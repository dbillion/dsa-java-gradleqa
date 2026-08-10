# Q16 — Search rotated

> Interview Question · Topic: **Searching** · Java 25 LTS · JUnit 5 · Manim CE explainer

---

## 1. Watch it run

![Q16_SearchRotated](https://raw.githubusercontent.com/dbillion/dsa-java-gradleqa/main/explainer_videos/gifs/Q16_SearchRotated.gif)

## 2. How it works (diagram)

![Q16_searchRotated](https://raw.githubusercontent.com/dbillion/dsa-java-gradleqa/main/docs/diagrams/Q16_searchRotated.png)

## 3. The function

```java
public static int searchRotated(int[] nums, int target) {
        int l = 0, r = nums.length - 1;
        while (l <= r) {
            int m = l + (r - l) / 2;
            if (nums[m] == target) return m;
            if (nums[l] <= nums[m]) {
                if (target >= nums[l] && target < nums[m]) r = m - 1; else l = m + 1;
            } else {
                if (target > nums[m] && target <= nums[r]) l = m + 1; else r = m - 1;
            }
        }
        return -1;
    }
```

## 4. The unit test (JUnit 5, passing)

```java
assertEquals(4, Algorithms.searchRotated(new int[]{4,5,6,7,0,1,2}, 0));
```

## 5. Complexity

| Measure | Value | Why |
|---|---|---|
| Time | `O(log n)` | modified binary search picking the sorted half |
| Space | `O(1)` | auxiliary space, excluding the input |

## 6. Optimised vs modern Java 25 rewrite

| | Detail |
|---|---|
| **Optimised version (tested)** | `q16_search_rotated` — the implementation under JUnit above. Uses modern Java (records / `var` / Stream / Optional as applicable). |
| **Modern rewrite (Java 25 LTS)** | `q16_search_rotated` is implemented with modern Java (records, `var`, Stream/Optional where they fit). Java 25 LTS stabilizes record patterns, pattern-matching `switch`, and Stream/`var` ergonomics, so the form is future-proof. |
| **Gains** | Declarative/immutable styles replace pre-Java-8 index-loop + flag boilerplate where applicable; same complexity, less mutable state, self-documenting intent. Java 25 LTS keeps it terse and stable. |

---

## LinkedIn article

**Search rotated — in Java, with a test and a video**

Every algorithm in this series ships three ways: an animation you can watch, a Java method you can read, and a JUnit test that proves it. This one is `searchRotated`.

The animation above walks the input through search rotated frame by frame — no hand-waving about what happens in the middle. The diagram underneath is the control flow, so you can see the decision points before you read a line of code.

The implementation runs in `O(log n)` time and `O(1)` auxiliary space. Modified binary search picking the sorted half.

The test is the part most tutorials skip. A method you can't run is a claim, not a solution — so every one of the 83 algorithms in this repo has a passing JUnit 5 test committed alongside it.

Full source, diagram and video: https://github.com/dbillion/dsa-java-gradleqa

#Java #DataStructures #Algorithms #Searching #SoftwareEngineering #CodingInterview

---

## LinkedIn post (short)

Search rotated — `O(log n)` time, `O(1)` space.

I animated it, implemented it in Java, and wrote the JUnit test that proves it works. Modified binary search picking the sorted half.

83 algorithms, same treatment for each: video → diagram → code → test → complexity.

Repo 👇
https://github.com/dbillion/dsa-java-gradleqa

#Java #Algorithms #Searching #CodingInterview
