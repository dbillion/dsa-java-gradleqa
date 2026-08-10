# Q11 — Check if a string is a palindrome.

> Interview Question · Topic: **Strings** · Java 25 LTS · JUnit 5 · Manim CE explainer

---

## 1. Watch it run

![Q11_IsPalindrome](https://raw.githubusercontent.com/dbillion/dsa-java-gradleqa/main/explainer_videos/gifs/Q11_IsPalindrome.gif)

## 2. How it works (diagram)

![Q11_isPalindrome](https://raw.githubusercontent.com/dbillion/dsa-java-gradleqa/main/docs/diagrams/Q11_isPalindrome.png)

## 3. The function

```java
public static boolean isPalindrome(String s) {
        String cleaned = s.replaceAll("[^a-zA-Z0-9]", "").toLowerCase();
        return IntStream.range(0, cleaned.length() / 2)
                .allMatch(i -> cleaned.charAt(i) == cleaned.charAt(cleaned.length() - 1 - i));
    }
```

## 4. The unit test (JUnit 5, passing)

```java
assertTrue(Algorithms.isPalindrome("A man, a plan, a canal: Panama"));
 assertFalse(Algorithms.isPalindrome("race a car"));
```

## 5. Complexity

| Measure | Value | Why |
|---|---|---|
| Time | `O(n)` | single scan after normalisation (O(n) if the clean copy counts) |
| Space | `O(1)` | auxiliary space, excluding the input |

## 6. Optimised vs modern Java 25 rewrite

| | Detail |
|---|---|
| **Optimised version (tested)** | `isPalindrome` — cleans with `replaceAll` + `IntStream.range(...).allMatch(...)`, `O(n)` time / `O(1)` space. Already a modern Stream expression. |
| **Modern rewrite (Java 25 LTS)** | The `allMatch` form is already idiomatic. A Java 25 `switch` isn't needed here, but the same `IntStream` + `allMatch` pattern composes with `pattern-matching switch` cleanly if you add character-class branching (e.g. per-rune normalization choices) without breaking the declarative scan. |
| **Gains** | Declarative `allMatch` replaces the old index-loop + flag boilerplate. Java 25 LTS stabilizes the Stream/lambda + `var` ergonomics already used, so the function stays terse and side-effect-free. |

---

## LinkedIn article

**Check if a string is a palindrome. — in Java, with a test and a video**

Every algorithm in this series ships three ways: an animation you can watch, a Java method you can read, and a JUnit test that proves it. This one is `isPalindrome`.

The animation above walks the input through check if a string is a palindrome. frame by frame — no hand-waving about what happens in the middle. The diagram underneath is the control flow, so you can see the decision points before you read a line of code.

The implementation runs in `O(n)` time and `O(1)` auxiliary space. Single scan after normalisation (O(n) if the clean copy counts).

The test is the part most tutorials skip. A method you can't run is a claim, not a solution — so every one of the 83 algorithms in this repo has a passing JUnit 5 test committed alongside it.

Full source, diagram and video: https://github.com/dbillion/dsa-java-gradleqa

#Java #DataStructures #Algorithms #Strings #SoftwareEngineering #CodingInterview

---

## LinkedIn post (short)

Check if a string is a palindrome. — `O(n)` time, `O(1)` space.

I animated it, implemented it in Java, and wrote the JUnit test that proves it works. Single scan after normalisation (O(n) if the clean copy counts).

83 algorithms, same treatment for each: video → diagram → code → test → complexity.

Repo 👇
https://github.com/dbillion/dsa-java-gradleqa

#Java #Algorithms #Strings #CodingInterview
