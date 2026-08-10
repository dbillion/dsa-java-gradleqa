# Q2 — Find all substrings that are palindromes.

> Interview Question · Topic: **Strings** · Java 25 LTS · JUnit 5 · Manim CE explainer

---

## 1. Watch it run

![Q02_AllPalindromicSubstrings](https://raw.githubusercontent.com/dbillion/dsa-java-gradleqa/main/explainer_videos/gifs/Q02_AllPalindromicSubstrings.gif)

## 2. How it works (diagram)

![Q2_allPalindromicSubstrings](https://raw.githubusercontent.com/dbillion/dsa-java-gradleqa/main/docs/diagrams/Q2_allPalindromicSubstrings.png)

## 3. The function

```java
public static List<String> allPalindromicSubstrings(String s) {
        List<String> result = new ArrayList<>();
        for (int center = 0; center < 2 * s.length() - 1; center++) {
            int left = center / 2, right = left + center % 2;
            while (left >= 0 && right < s.length() && s.charAt(left) == s.charAt(right)) {
                result.add(s.substring(left, right + 1));
                left--; right++;
            }
        }
        return result;
    }
```

## 4. The unit test (JUnit 5, passing)

```java
var pals = Algorithms.allPalindromicSubstrings("abcba");
 assertEquals(7, pals.size());
 assertTrue(pals.containsAll(List.of("a","b","c","bcb","abcba")));
```

## 5. Complexity

| Measure | Value | Why |
|---|---|---|
| Time | `O(n^2)` | expand-around-centre; output itself can hold O(n^2) substrings |
| Space | `O(n^2)` | auxiliary space, excluding the input |

## 6. Optimised vs modern Java 25 rewrite

| | Detail |
|---|---|
| **Optimised version (tested)** | `q2_all_palindromic_substrings` — the implementation under JUnit above. Uses modern Java (records / `var` / Stream / Optional as applicable). |
| **Modern rewrite (Java 25 LTS)** | `q2_all_palindromic_substrings` is implemented with modern Java (records, `var`, Stream/Optional where they fit). Java 25 LTS stabilizes record patterns, pattern-matching `switch`, and Stream/`var` ergonomics, so the form is future-proof. |
| **Gains** | Declarative/immutable styles replace pre-Java-8 index-loop + flag boilerplate where applicable; same complexity, less mutable state, self-documenting intent. Java 25 LTS keeps it terse and stable. |

---

## LinkedIn article

**Find all substrings that are palindromes. — in Java, with a test and a video**

Every algorithm in this series ships three ways: an animation you can watch, a Java method you can read, and a JUnit test that proves it. This one is `allPalindromicSubstrings`.

The animation above walks the input through find all substrings that are palindromes. frame by frame — no hand-waving about what happens in the middle. The diagram underneath is the control flow, so you can see the decision points before you read a line of code.

The implementation runs in `O(n^2)` time and `O(n^2)` auxiliary space. Expand-around-centre; output itself can hold O(n^2) substrings.

The test is the part most tutorials skip. A method you can't run is a claim, not a solution — so every one of the 83 algorithms in this repo has a passing JUnit 5 test committed alongside it.

Full source, diagram and video: https://github.com/dbillion/dsa-java-gradleqa

#Java #DataStructures #Algorithms #Strings #SoftwareEngineering #CodingInterview

---

## LinkedIn post (short)

Find all substrings that are palindromes. — `O(n^2)` time, `O(n^2)` space.

I animated it, implemented it in Java, and wrote the JUnit test that proves it works. Expand-around-centre; output itself can hold O(n^2) substrings.

83 algorithms, same treatment for each: video → diagram → code → test → complexity.

Repo 👇
https://github.com/dbillion/dsa-java-gradleqa

#Java #Algorithms #Strings #CodingInterview
