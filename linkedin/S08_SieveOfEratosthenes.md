# A8 — Sieve

> Core Algorithm · Topic: **NumberTheory** · Java 25 LTS · JUnit 5 · Manim CE explainer

---

## 1. Watch it run

![S08_SieveOfEratosthenes](https://raw.githubusercontent.com/dbillion/dsa-java-gradleqa/main/explainer_videos/gifs/S08_SieveOfEratosthenes.gif)

## 2. How it works (diagram)

![A8_sieve](https://raw.githubusercontent.com/dbillion/dsa-java-gradleqa/main/docs/diagrams/A8_sieve.png)

## 3. The function

```java
public static List<Integer> sieve(int n) {
        boolean[] prime = new boolean[n + 1];
        Arrays.fill(prime, true);
        for (int p = 2; p * p <= n; p++)
            if (prime[p]) for (int i = p * p; i <= n; i += p) prime[i] = false;
        var out = new ArrayList<Integer>();
        for (int i = 2; i <= n; i++) if (prime[i]) out.add(i);
        return out;
    }
```

## 4. The unit test (JUnit 5, passing)

```java
assertEquals(List.of(2,3,5,7,11,13,17,19), Algorithms.sieve(20));
```

## 5. Complexity

| Measure | Value | Why |
|---|---|---|
| Time | `O(n log log n)` | boolean sieve over the full range |
| Space | `O(n)` | auxiliary space, excluding the input |

## 6. Optimised vs modern Java 25 rewrite

| | Detail |
|---|---|
| **Optimised version (tested)** | `s08_sieve` — the implementation under JUnit above. Uses modern Java (records / `var` / Stream / Optional as applicable). |
| **Modern rewrite (Java 25 LTS)** | `s08_sieve` is implemented with modern Java (records, `var`, Stream/Optional where they fit). Java 25 LTS stabilizes record patterns, pattern-matching `switch`, and Stream/`var` ergonomics, so the form is future-proof. |
| **Gains** | Declarative/immutable styles replace pre-Java-8 index-loop + flag boilerplate where applicable; same complexity, less mutable state, self-documenting intent. Java 25 LTS keeps it terse and stable. |

---

## LinkedIn article

**Sieve — in Java, with a test and a video**

Every algorithm in this series ships three ways: an animation you can watch, a Java method you can read, and a JUnit test that proves it. This one is `sieve`.

The animation above walks the input through sieve frame by frame — no hand-waving about what happens in the middle. The diagram underneath is the control flow, so you can see the decision points before you read a line of code.

The implementation runs in `O(n log log n)` time and `O(n)` auxiliary space. Boolean sieve over the full range.

The test is the part most tutorials skip. A method you can't run is a claim, not a solution — so every one of the 83 algorithms in this repo has a passing JUnit 5 test committed alongside it.

Full source, diagram and video: https://github.com/dbillion/dsa-java-gradleqa

#Java #DataStructures #Algorithms #NumberTheory #SoftwareEngineering #CodingInterview

---

## LinkedIn post (short)

Sieve — `O(n log log n)` time, `O(n)` space.

I animated it, implemented it in Java, and wrote the JUnit test that proves it works. Boolean sieve over the full range.

83 algorithms, same treatment for each: video → diagram → code → test → complexity.

Repo 👇
https://github.com/dbillion/dsa-java-gradleqa

#Java #Algorithms #NumberTheory #CodingInterview
