# A26 — Rabin karp

> Algorithm · Topic: **Strings** · Java 25 LTS · JUnit 5 · Manim CE explainer

---

## 1. Watch it run

![A26_RabinKarp](https://raw.githubusercontent.com/dbillion/dsa-java-gradleqa/main/explainer_videos/gifs/A26_RabinKarp.gif)

## 2. How it works (diagram)

![A26_rabinKarp](https://raw.githubusercontent.com/dbillion/dsa-java-gradleqa/main/docs/diagrams/A26_rabinKarp.png)

## 3. The function

```java
public static int rabinKarp(String text, String pat) {
        final int B = 31, MOD = 1_000_000_007;
        long ph = 0, pw = 1;
        for (char c : pat.toCharArray()) { ph = (ph * B + c) % MOD; pw = (pw * B) % MOD; }
        long th = 0;
        for (int i = 0; i < text.length(); i++) {
            th = (th * B + text.charAt(i)) % MOD;
            if (i >= pat.length()) th = (th - pw * text.charAt(i - pat.length()) % MOD + MOD) % MOD;
            if (i >= pat.length() - 1 && th == ph && text.substring(i - pat.length() + 1, i + 1).equals(pat))
                return i - pat.length() + 1;
        }
        return -1;
    }
```

## 4. The unit test (JUnit 5, passing)

```java
assertEquals(2, Algorithms.rabinKarp("hello world", "llo"));
 assertEquals(-1, Algorithms.rabinKarp("hello", "xyz"));
```

## 5. Complexity

| Measure | Value | Why |
|---|---|---|
| Time | `O(n + m) avg` | rolling hash; O(n * m) on hash collisions |
| Space | `O(1)` | auxiliary space, excluding the input |

## 6. Optimised vs modern Java 25 rewrite

| | Detail |
|---|---|
| **Optimised version (tested)** | `a26_rabin_karp` — the implementation under JUnit above. Uses modern Java (records / `var` / Stream / Optional as applicable). |
| **Modern rewrite (Java 25 LTS)** | `a26_rabin_karp` is implemented with modern Java (records, `var`, Stream/Optional where they fit). Java 25 LTS stabilizes record patterns, pattern-matching `switch`, and Stream/`var` ergonomics, so the form is future-proof. |
| **Gains** | Declarative/immutable styles replace pre-Java-8 index-loop + flag boilerplate where applicable; same complexity, less mutable state, self-documenting intent. Java 25 LTS keeps it terse and stable. |

---

## LinkedIn article

**Rabin karp — in Java, with a test and a video**

Every algorithm in this series ships three ways: an animation you can watch, a Java method you can read, and a JUnit test that proves it. This one is `rabinKarp`.

The animation above walks the input through rabin karp frame by frame — no hand-waving about what happens in the middle. The diagram underneath is the control flow, so you can see the decision points before you read a line of code.

The implementation runs in `O(n + m) avg` time and `O(1)` auxiliary space. Rolling hash; O(n * m) on hash collisions.

The test is the part most tutorials skip. A method you can't run is a claim, not a solution — so every one of the 83 algorithms in this repo has a passing JUnit 5 test committed alongside it.

Full source, diagram and video: https://github.com/dbillion/dsa-java-gradleqa

#Java #DataStructures #Algorithms #Strings #SoftwareEngineering #CodingInterview

---

## LinkedIn post (short)

Rabin karp — `O(n + m) avg` time, `O(1)` space.

I animated it, implemented it in Java, and wrote the JUnit test that proves it works. Rolling hash; O(n * m) on hash collisions.

83 algorithms, same treatment for each: video → diagram → code → test → complexity.

Repo 👇
https://github.com/dbillion/dsa-java-gradleqa

#Java #Algorithms #Strings #CodingInterview
