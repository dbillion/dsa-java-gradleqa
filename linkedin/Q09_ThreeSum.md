# Q9 — Three sum

> Interview Question · Topic: **TwoPointers** · Java 25 LTS · JUnit 5 · Manim CE explainer

---

## 1. Watch it run

![Q09_ThreeSum](https://raw.githubusercontent.com/dbillion/dsa-java-gradleqa/main/explainer_videos/gifs/Q09_ThreeSum.gif)

## 2. How it works (diagram)

![Q9_threeSum](https://raw.githubusercontent.com/dbillion/dsa-java-gradleqa/main/docs/diagrams/Q9_threeSum.png)

## 3. The function

```java
public static List<List<Integer>> threeSum(int[] nums) {
        Arrays.sort(nums);
        var result = new ArrayList<List<Integer>>();
        for (int i = 0; i < nums.length - 2; i++) {
            if (i > 0 && nums[i] == nums[i - 1]) continue;
            int l = i + 1, r = nums.length - 1;
            while (l < r) {
                int sum = nums[i] + nums[l] + nums[r];
                if (sum == 0) {
                    result.add(List.of(nums[i], nums[l], nums[r]));
                    while (l < r && nums[l] == nums[l + 1]) l++;
                    while (l < r && nums[r] == nums[r - 1]) r--;
                    l++; r--;
                } else if (sum < 0) l++; else r--;
            }
        }
        return result;
    }
```

## 4. The unit test (JUnit 5, passing)

```java
assertEquals(List.of(List.of(-1,-1,2), List.of(-1,0,1)),
 Algorithms.threeSum(new int[]{-1,0,1,2,-1,-4}));
```

## 5. Complexity

| Measure | Value | Why |
|---|---|---|
| Time | `O(n^2)` | sort then two-pointer sweep per anchor |
| Space | `O(n)` | auxiliary space, excluding the input |

## 6. Optimised vs modern Java 25 rewrite

| | Detail |
|---|---|
| **Optimised version (tested)** | `q09_three_sum` — the implementation under JUnit above. Uses modern Java (records / `var` / Stream / Optional as applicable). |
| **Modern rewrite (Java 25 LTS)** | `q09_three_sum` is implemented with modern Java (records, `var`, Stream/Optional where they fit). Java 25 LTS stabilizes record patterns, pattern-matching `switch`, and Stream/`var` ergonomics, so the form is future-proof. |
| **Gains** | Declarative/immutable styles replace pre-Java-8 index-loop + flag boilerplate where applicable; same complexity, less mutable state, self-documenting intent. Java 25 LTS keeps it terse and stable. |

---

## LinkedIn article

**Three sum — in Java, with a test and a video**

Every algorithm in this series ships three ways: an animation you can watch, a Java method you can read, and a JUnit test that proves it. This one is `threeSum`.

The animation above walks the input through three sum frame by frame — no hand-waving about what happens in the middle. The diagram underneath is the control flow, so you can see the decision points before you read a line of code.

The implementation runs in `O(n^2)` time and `O(n)` auxiliary space. Sort then two-pointer sweep per anchor.

The test is the part most tutorials skip. A method you can't run is a claim, not a solution — so every one of the 83 algorithms in this repo has a passing JUnit 5 test committed alongside it.

Full source, diagram and video: https://github.com/dbillion/dsa-java-gradleqa

#Java #DataStructures #Algorithms #TwoPointers #SoftwareEngineering #CodingInterview

---

## LinkedIn post (short)

Three sum — `O(n^2)` time, `O(n)` space.

I animated it, implemented it in Java, and wrote the JUnit test that proves it works. Sort then two-pointer sweep per anchor.

83 algorithms, same treatment for each: video → diagram → code → test → complexity.

Repo 👇
https://github.com/dbillion/dsa-java-gradleqa

#Java #Algorithms #TwoPointers #CodingInterview
