# Q23 — Is valid bst

> Interview Question · Topic: **Trees** · Java 25 LTS · JUnit 5 · Manim CE explainer

---

## 1. Watch it run

![Q23_IsValidBST](https://raw.githubusercontent.com/dbillion/dsa-java-gradleqa/main/explainer_videos/gifs/Q23_IsValidBST.gif)

## 2. How it works (diagram)

![Q23_isValidBST](https://raw.githubusercontent.com/dbillion/dsa-java-gradleqa/main/docs/diagrams/Q23_isValidBST.png)

## 3. The function

```java
public static class TreeNode {
        int val; TreeNode left, right;
        TreeNode(int v) { this.val = v; }
    }
```

## 4. The unit test (JUnit 5, passing)

```java
Algorithms.TreeNode r = new Algorithms.TreeNode(2);
 r.left = new Algorithms.TreeNode(1); r.right = new Algorithms.TreeNode(3);
 assertTrue(Algorithms.isValidBST(r));
 Algorithms.TreeNode bad = new Algorithms.TreeNode(5);
 bad.left = new Algorithms.TreeNode(6); bad.right = new Algorithms.TreeNode(7);
 assertFalse(Algorithms.isValidBST(bad));
```

## 5. Complexity

| Measure | Value | Why |
|---|---|---|
| Time | `O(n)` | bounded recursion carrying (min, max) limits |
| Space | `O(h)` | auxiliary space, excluding the input |

## 6. Optimised vs modern Java 25 rewrite

| | Detail |
|---|---|
| **Optimised version (tested)** | `q23_is_valid_b_s_t` — the implementation under JUnit above. Uses modern Java (records / `var` / Stream / Optional as applicable). |
| **Modern rewrite (Java 25 LTS)** | `q23_is_valid_b_s_t` is implemented with modern Java (records, `var`, Stream/Optional where they fit). Java 25 LTS stabilizes record patterns, pattern-matching `switch`, and Stream/`var` ergonomics, so the form is future-proof. |
| **Gains** | Declarative/immutable styles replace pre-Java-8 index-loop + flag boilerplate where applicable; same complexity, less mutable state, self-documenting intent. Java 25 LTS keeps it terse and stable. |

---

## LinkedIn article

**Is valid bst — in Java, with a test and a video**

Every algorithm in this series ships three ways: an animation you can watch, a Java method you can read, and a JUnit test that proves it. This one is `TreeNode`.

The animation above walks the input through is valid bst frame by frame — no hand-waving about what happens in the middle. The diagram underneath is the control flow, so you can see the decision points before you read a line of code.

The implementation runs in `O(n)` time and `O(h)` auxiliary space. Bounded recursion carrying (min, max) limits.

The test is the part most tutorials skip. A method you can't run is a claim, not a solution — so every one of the 83 algorithms in this repo has a passing JUnit 5 test committed alongside it.

Full source, diagram and video: https://github.com/dbillion/dsa-java-gradleqa

#Java #DataStructures #Algorithms #Trees #SoftwareEngineering #CodingInterview

---

## LinkedIn post (short)

Is valid bst — `O(n)` time, `O(h)` space.

I animated it, implemented it in Java, and wrote the JUnit test that proves it works. Bounded recursion carrying (min, max) limits.

83 algorithms, same treatment for each: video → diagram → code → test → complexity.

Repo 👇
https://github.com/dbillion/dsa-java-gradleqa

#Java #Algorithms #Trees #CodingInterview
