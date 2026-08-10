# Q14 — Run length encode

> Interview Question · Topic: **Strings** · Java 25 LTS · JUnit 5 · Manim CE explainer

---

## 1. Watch it run

![Q14_RunLengthEncode](https://raw.githubusercontent.com/dbillion/dsa-java-gradleqa/main/explainer_videos/gifs/Q14_RunLengthEncode.gif)

## 2. How it works (diagram)

![Q14_runLengthEncode](https://raw.githubusercontent.com/dbillion/dsa-java-gradleqa/main/docs/diagrams/Q14_runLengthEncode.png)

## 3. The function

```java
public static RLE runLengthEncode(String s) {
        if (s.isEmpty()) return new RLE("");
        var sb = new StringBuilder();
        int count = 1;
        for (int i = 1; i <= s.length(); i++) {
            if (i < s.length() && s.charAt(i) == s.charAt(i - 1)) count++;
            else { sb.append(s.charAt(i - 1)).append(count); count = 1; }
        }
        return new RLE(sb.toString());
    }
```

## 4. The unit test (JUnit 5, passing)

```java
assertEquals("a3b2c1", Algorithms.runLengthEncode("aaabbc").encoded());
```

## 5. Complexity

| Measure | Value | Why |
|---|---|---|
| Time | `O(n)` | single pass building the encoded output |
| Space | `O(n)` | auxiliary space, excluding the input |

## 6. Optimised vs modern Java 25 rewrite

| | Detail |
|---|---|
| **Optimised version (tested)** | `q14_run_length_encode` — the implementation under JUnit above. Uses modern Java (records / `var` / Stream / Optional as applicable). |
| **Modern rewrite (Java 25 LTS)** | `q14_run_length_encode` is implemented with modern Java (records, `var`, Stream/Optional where they fit). Java 25 LTS stabilizes record patterns, pattern-matching `switch`, and Stream/`var` ergonomics, so the form is future-proof. |
| **Gains** | Declarative/immutable styles replace pre-Java-8 index-loop + flag boilerplate where applicable; same complexity, less mutable state, self-documenting intent. Java 25 LTS keeps it terse and stable. |

---

## LinkedIn article

**Run length encode — in Java, with a test and a video**

Every algorithm in this series ships three ways: an animation you can watch, a Java method you can read, and a JUnit test that proves it. This one is `runLengthEncode`.

The animation above walks the input through run length encode frame by frame — no hand-waving about what happens in the middle. The diagram underneath is the control flow, so you can see the decision points before you read a line of code.

The implementation runs in `O(n)` time and `O(n)` auxiliary space. Single pass building the encoded output.

The test is the part most tutorials skip. A method you can't run is a claim, not a solution — so every one of the 83 algorithms in this repo has a passing JUnit 5 test committed alongside it.

Full source, diagram and video: https://github.com/dbillion/dsa-java-gradleqa

#Java #DataStructures #Algorithms #Strings #SoftwareEngineering #CodingInterview

---

## LinkedIn post (short)

Run length encode — `O(n)` time, `O(n)` space.

I animated it, implemented it in Java, and wrote the JUnit test that proves it works. Single pass building the encoded output.

83 algorithms, same treatment for each: video → diagram → code → test → complexity.

Repo 👇
https://github.com/dbillion/dsa-java-gradleqa

#Java #Algorithms #Strings #CodingInterview
