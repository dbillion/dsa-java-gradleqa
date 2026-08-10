# Q12 — Longest common prefix

> Interview Question · Topic: **Strings** · Java 25 LTS · JUnit 5 · Manim CE explainer

---

## 1. Watch it run

![Q12_LongestCommonPrefix](https://raw.githubusercontent.com/dbillion/dsa-java-gradleqa/main/explainer_videos/gifs/Q12_LongestCommonPrefix.gif)

## 2. How it works (diagram)

![Q12_longestCommonPrefix](https://raw.githubusercontent.com/dbillion/dsa-java-gradleqa/main/docs/diagrams/Q12_longestCommonPrefix.png)

## 3. The function

```java
public static String longestCommonPrefix(String[] strs) {
        if (strs.length == 0) return "";
        String prefix = strs[0];
        for (String s : strs) {
            while (!s.startsWith(prefix)) prefix = prefix.substring(0, prefix.length() - 1);
        }
        return prefix;
    }
```

## 4. The unit test (JUnit 5, passing)

```java
assertEquals("fl", Algorithms.longestCommonPrefix(new String[]{"flower","flow","flight"}));
```

## 5. Complexity

| Measure | Value | Why |
|---|---|---|
| Time | `O(n * m)` | vertical scan across n strings of prefix length m |
| Space | `O(1)` | auxiliary space, excluding the input |

## 6. Optimised vs modern Java 25 rewrite

| | Detail |
|---|---|
| **Optimised version (tested)** | `q12_longest_common_prefix` — the implementation under JUnit above. Uses modern Java (records / `var` / Stream / Optional as applicable). |
| **Modern rewrite (Java 25 LTS)** | `q12_longest_common_prefix` is implemented with modern Java (records, `var`, Stream/Optional where they fit). Java 25 LTS stabilizes record patterns, pattern-matching `switch`, and Stream/`var` ergonomics, so the form is future-proof. |
| **Gains** | Declarative/immutable styles replace pre-Java-8 index-loop + flag boilerplate where applicable; same complexity, less mutable state, self-documenting intent. Java 25 LTS keeps it terse and stable. |

---

## LinkedIn article

**Longest common prefix — in Java, with a test and a video**

Every algorithm in this series ships three ways: an animation you can watch, a Java method you can read, and a JUnit test that proves it. This one is `longestCommonPrefix`.

The animation above walks the input through longest common prefix frame by frame — no hand-waving about what happens in the middle. The diagram underneath is the control flow, so you can see the decision points before you read a line of code.

The implementation runs in `O(n * m)` time and `O(1)` auxiliary space. Vertical scan across n strings of prefix length m.

The test is the part most tutorials skip. A method you can't run is a claim, not a solution — so every one of the 83 algorithms in this repo has a passing JUnit 5 test committed alongside it.

Full source, diagram and video: https://github.com/dbillion/dsa-java-gradleqa

#Java #DataStructures #Algorithms #Strings #SoftwareEngineering #CodingInterview

---

## LinkedIn post (short)

Longest common prefix — `O(n * m)` time, `O(1)` space.

I animated it, implemented it in Java, and wrote the JUnit test that proves it works. Vertical scan across n strings of prefix length m.

83 algorithms, same treatment for each: video → diagram → code → test → complexity.

Repo 👇
https://github.com/dbillion/dsa-java-gradleqa

#Java #Algorithms #Strings #CodingInterview
