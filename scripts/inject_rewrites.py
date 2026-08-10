#!/usr/bin/env python3
"""Insert a 'Modern rewrite' java code block into README.md directly BELOW the
existing function code block. The ORIGINAL function block is never modified.

Only the 15 algorithms with a verified rewrite in Rewrites.java get a block.
Everything else is left alone (see WHY_NOT for the honest reason).
"""
import re, sys, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
README = os.path.join(ROOT, "README.md")
SRC = os.path.join(ROOT, "src", "main", "java", "dsa", "Rewrites.java")

# gif base -> (rewrite method name in Rewrites.java, one-line verdict)
REWRITES = {
    "Q01_MaxSumSubarray": ("maxSumSubarray", "Immutable `record Run` carries the fold state instead of five mutable locals. Same `O(n)`; clearer invariants, slightly more allocation."),
    "Q03_TwoSum": ("twoSum", "`IntStream` + `findFirst` gives a declarative early exit. Same `O(n)`. The side-effecting `filter` is the trade-off — the original loop is arguably honest about that."),
    "Q05_MissingNumber": ("missingNumber", "A pure XOR reduction — this one is a genuine win: no mutable accumulator, same `O(n)`/`O(1)`."),
    "Q06_MergeTwoSorted": ("mergeTwoSorted", "**Regression, shown for contrast.** `concat().sorted()` is `O((n+m) log(n+m))` and throws away the fact that both inputs are already sorted. Keep the original two-pointer merge."),
    "Q08_FirstUniqueChar": ("firstUniqueChar", "`LinkedHashMap` groupingBy + `IntStream.findFirst` returns `OptionalInt` directly, no sentinel index."),
    "Q09_RemoveDuplicates": ("removeDuplicates", "**No rewrite.** The contract is in-place mutation with a returned length; streams cannot express that without allocating. The loop is correct."),
    "Q12_LongestCommonPrefix": ("longestCommonPrefix", "`reduce` over the array expresses \"fold the prefix down\" literally. Same `O(n*m)`."),
    "S06_ValidParentheses": ("isValidParentheses", "Arrow `switch` over bracket kinds replaces the `matches` helper and the if/else-if chain — exhaustive and local."),
    "Q32_ClimbStairs": ("climbStairs", "`Stream.iterate` on a rolling `record Pair`. Honest note: slower than two `int`s, but it shows the DP recurrence as data."),
    "Q33_CoinChange": ("coinChange", "Inner coin loop becomes `Arrays.stream(coins).filter(...).min()` — the DP intent reads directly. Same `O(n*amount)`."),
    "S05_Fibonacci": ("fib", "Rolling `record P` via `Stream.iterate` drops the `O(n)` memo array to `O(1)` space — a real improvement."),
    "S08_SieveOfEratosthenes": ("sieve", "Sieve marking stays a loop (it must mutate); only the collection step becomes a stream with `.toList()`."),
    "S11_Kruskal": ("kruskal", "`Comparator.comparingInt` + `.toList()` avoids mutating the caller's `edges` array — the original's `Arrays.sort` sorts it in place."),
    "S17_ConnectedComponents": ("connectedComponents", "Root counting becomes `IntStream.filter().count()`. Same `O(V+E)`."),
    "A04_HeapSort": ("heapSort", "`new PriorityQueue<>(collection)` heapifies in `O(n)`, then `Stream.generate(heap::poll)` drains it. Cleaner and one construction cheaper."),
}


def load_rewrite_sources():
    """Pull each rewrite method's source out of Rewrites.java by brace matching."""
    src = open(SRC).read()
    out = {}
    for gif, (method, _) in REWRITES.items():
        k = re.search(rf"(public static[\w\s<>\[\],?&.]*?\b{method}\s*\()", src)
        if not k:
            print(f"  !! no source for {method}", file=sys.stderr)
            continue
        # include the preceding javadoc comment
        cstart = src.rfind("/**", 0, k.start())
        start = cstart if cstart > 0 and src.count("*/", cstart, k.start()) == 1 else src.rfind("\n", 0, k.start()) + 1
        b = src.find("{", k.start())
        depth, i = 0, b
        while i < len(src):
            if src[i] == "{":
                depth += 1
            elif src[i] == "}":
                depth -= 1
                if depth == 0:
                    break
            i += 1
        body = src[start:i + 1]
        out[gif] = "\n".join(l[4:] if l.startswith("    ") else l for l in body.split("\n")).strip()
    return out


def main():
    sources = load_rewrite_sources()
    text = open(README).read()
    original = text
    done, skipped = [], []

    for gif, (method, verdict) in REWRITES.items():
        if gif not in sources:
            skipped.append(gif)
            continue
        # locate this algorithm's README block by its gif reference
        gi = text.find(f"gifs/{gif}.gif")
        if gi < 0:
            skipped.append(gif)
            continue
        hs = text.rfind("\n### ", 0, gi)
        # the function block lives between **Function** and **Unit test**
        fm = text.find("**Function (Algorithms.java):**", hs)
        um = text.find("**Unit test (JUnit 5):**", hs)
        if fm < 0 or um < 0 or fm > gi:
            skipped.append(gif)
            continue
        seg = text[fm:um]
        if "**Modern rewrite (Java 25 LTS) — verified:**" in seg:
            skipped.append(gif + " (already present)")
            continue
        # insertion point: end of the LAST ``` fence inside the function section
        fences = [mm.end() for mm in re.finditer(r"```", seg)]
        if not fences:
            # no code block (test-only entries) -> insert right before Unit test
            ins = um
        else:
            ins = fm + fences[-1]
        block = (
            "\n\n**Modern rewrite (Java 25 LTS) — verified:**\n\n"
            f"> {verdict}\n\n"
            "```java\n" + sources[gif] + "\n```\n"
        )
        text = text[:ins] + block + text[ins:]
        done.append(gif)

    if text != original:
        open(README + ".bak_rewrites", "w").write(original)
        open(README, "w").write(text)
    print(f"inserted: {len(done)}")
    for d in done:
        print("  +", d)
    if skipped:
        print("skipped:", skipped)


if __name__ == "__main__":
    main()
