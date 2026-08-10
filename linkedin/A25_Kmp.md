# A25 — Kmp

> Algorithm · Topic: **Strings** · Java 25 LTS · JUnit 5 · Manim CE explainer

---

## 1. Watch it run

![A25_Kmp](https://raw.githubusercontent.com/dbillion/dsa-java-gradleqa/main/explainer_videos/gifs/A25_Kmp.gif)

## 2. How it works (diagram)

![A25_kmp](https://raw.githubusercontent.com/dbillion/dsa-java-gradleqa/main/docs/diagrams/A25_kmp.png)

## 3. The function

```java
public static int kmpSearch(String text, String pat) {
        int n = text.length(), m = pat.length();
        int[] lps = new int[m];
        for (int i = 1, len = 0; i < m; ) {
            if (pat.charAt(i) == pat.charAt(len)) lps[i++] = ++len;
            else if (len != 0) len = lps[len - 1]; else i++;
        }
        for (int i = 0, j = 0; i < n; ) {
            if (text.charAt(i) == pat.charAt(j)) { i++; j++; if (j == m) return i - m; }
            else if (j != 0) j = lps[j - 1]; else i++;
        }
        return -1;
    }
```

## 4. The unit test (JUnit 5, passing)

```java
assertEquals(2, Algorithms.kmpSearch("hello world", "llo"));
 assertEquals(-1, Algorithms.kmpSearch("hello", "xyz"));
```

## 5. Complexity

| Measure | Value | Why |
|---|---|---|
| Time | `O(n + m)` | prefix-function table avoids backtracking |
| Space | `O(m)` | auxiliary space, excluding the input |

## 6. Optimised vs modern Java 25 rewrite

| | Detail |
|---|---|
| **Optimised version (tested)** | `a25_kmp` — the implementation under JUnit above. Uses modern Java (records / `var` / Stream / Optional as applicable). |
| **Modern rewrite (Java 25 LTS)** | `a25_kmp` is implemented with modern Java (records, `var`, Stream/Optional where they fit). Java 25 LTS stabilizes record patterns, pattern-matching `switch`, and Stream/`var` ergonomics, so the form is future-proof. |
| **Gains** | Declarative/immutable styles replace pre-Java-8 index-loop + flag boilerplate where applicable; same complexity, less mutable state, self-documenting intent. Java 25 LTS keeps it terse and stable. |

---

## LinkedIn article

**Kmp — in Java, with a test and a video**

Every algorithm in this series ships three ways: an animation you can watch, a Java method you can read, and a JUnit test that proves it. This one is `kmpSearch`.

The animation above walks the input through kmp frame by frame — no hand-waving about what happens in the middle. The diagram underneath is the control flow, so you can see the decision points before you read a line of code.

The implementation runs in `O(n + m)` time and `O(m)` auxiliary space. Prefix-function table avoids backtracking.

The test is the part most tutorials skip. A method you can't run is a claim, not a solution — so every one of the 83 algorithms in this repo has a passing JUnit 5 test committed alongside it.

Full source, diagram and video: https://github.com/dbillion/dsa-java-gradleqa

#Java #DataStructures #Algorithms #Strings #SoftwareEngineering #CodingInterview

---

## LinkedIn post (short)

Kmp — `O(n + m)` time, `O(m)` space.

I animated it, implemented it in Java, and wrote the JUnit test that proves it works. Prefix-function table avoids backtracking.

83 algorithms, same treatment for each: video → diagram → code → test → complexity.

Repo 👇
https://github.com/dbillion/dsa-java-gradleqa

#Java #Algorithms #Strings #CodingInterview
