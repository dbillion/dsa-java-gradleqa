# Q8 — First unique char

> Interview Question · Topic: **Strings** · Java 25 LTS · JUnit 5 · Manim CE explainer

---

## 1. Watch it run

![Q08_FirstUniqueChar](https://raw.githubusercontent.com/dbillion/dsa-java-gradleqa/main/explainer_videos/gifs/Q08_FirstUniqueChar.gif)

## 2. How it works (diagram)

![Q8_firstUniqueChar](https://raw.githubusercontent.com/dbillion/dsa-java-gradleqa/main/docs/diagrams/Q8_firstUniqueChar.png)

## 3. The function

```java
public static OptionalInt firstUniqueChar(String s) {
        var counts = s.chars().boxed()
                .collect(Collectors.groupingBy(c -> c, Collectors.counting()));
        for (int i = 0; i < s.length(); i++) {
            if (counts.get((int) s.charAt(i)) == 1L) return OptionalInt.of(i);
        }
        return OptionalInt.empty();
    }
```

## 4. The unit test (JUnit 5, passing)

```java
assertEquals(0, Algorithms.firstUniqueChar("leetcode").getAsInt());
 assertTrue(Algorithms.firstUniqueChar("aabb").isEmpty());
```

## 5. Complexity

| Measure | Value | Why |
|---|---|---|
| Time | `O(n)` | frequency table bounded by the alphabet size |
| Space | `O(1)` | auxiliary space, excluding the input |

## 6. Optimised vs modern Java 25 rewrite

| | Detail |
|---|---|
| **Optimised version (tested)** | `q8_first_unique_char` — the implementation under JUnit above. Uses modern Java (records / `var` / Stream / Optional as applicable). |
| **Modern rewrite (Java 25 LTS)** | `q8_first_unique_char` is implemented with modern Java (records, `var`, Stream/Optional where they fit). Java 25 LTS stabilizes record patterns, pattern-matching `switch`, and Stream/`var` ergonomics, so the form is future-proof. |
| **Gains** | Declarative/immutable styles replace pre-Java-8 index-loop + flag boilerplate where applicable; same complexity, less mutable state, self-documenting intent. Java 25 LTS keeps it terse and stable. |

---

## LinkedIn article

**First unique char — in Java, with a test and a video**

Every algorithm in this series ships three ways: an animation you can watch, a Java method you can read, and a JUnit test that proves it. This one is `firstUniqueChar`.

The animation above walks the input through first unique char frame by frame — no hand-waving about what happens in the middle. The diagram underneath is the control flow, so you can see the decision points before you read a line of code.

The implementation runs in `O(n)` time and `O(1)` auxiliary space. Frequency table bounded by the alphabet size.

The test is the part most tutorials skip. A method you can't run is a claim, not a solution — so every one of the 83 algorithms in this repo has a passing JUnit 5 test committed alongside it.

Full source, diagram and video: https://github.com/dbillion/dsa-java-gradleqa

#Java #DataStructures #Algorithms #Strings #SoftwareEngineering #CodingInterview

---

## LinkedIn post (short)

First unique char — `O(n)` time, `O(1)` space.

I animated it, implemented it in Java, and wrote the JUnit test that proves it works. Frequency table bounded by the alphabet size.

83 algorithms, same treatment for each: video → diagram → code → test → complexity.

Repo 👇
https://github.com/dbillion/dsa-java-gradleqa

#Java #Algorithms #Strings #CodingInterview
