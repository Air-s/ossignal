# biomejs/biome 发布 @biomejs/biome@2.6.10

来源: https://github.com/biomejs/biome/releases/tag/%40biomejs/biome%402.6.10

---

## 2.6.10

### Patch Changes

- [#13387](https://github.com/biomejs/biome/pull/13387) [`00e98fc`](https://github.com/biomejs/biome/commit/00e98fc05e23bd1a55291da23574fa48675529ed) Thanks [@dyc3](https://github.com/dyc3)! - Added the nursery rule [`noAmd`](https://biomejs.dev/linter/rules/no-amd/), which reports AMD `define()` and `require()` calls that load modules from a list, so they can be replaced with `import` statements.
  
  ```js
  define(["a", "b"], function (a, b) {});
  ```

- [#13357](https://github.com/biomejs/biome/pull/13357) [`9407920`](https://github.com/biomejs/biome/commit/9407920ee3b72ae403eb1e01de77cb82a044c837) Thanks [@dyc3](https://github.com/dyc3)! - Added the nursery rule [`noArrayReduce`](https://biomejs.dev/linter/rules/no-array-reduce/), which disallows the `reduce()` and `reduceRight()` array methods in favor of loops and methods such as `map()` and `filter()`. Calls whose function only returns a single arithmetic, comparison, or bitwise operation, such as `(total, item) => total + item`, are allowed.
  
  ```js
  const counts = words.reduce((counts, word) => {
      counts[word] = (counts[word] ?? 0) + 1;
      return counts;
  }, {});
  ```

- [#13358](https://github.com/biomejs/biome/pull/13358) [`d82324e`](https://github.com/biomejs/biome/commit/d82324eda969e01100eeba9d1cc04394d3575a98) Thanks [@dyc3](https://github.com/dyc3)! - Added the nursery rule [`noBreakInNestedLoop`](https://biomejs.dev/linter/rules/no-break-in-nested-loop/), which reports `break` statements without a label inside nested loops and inside `switch` statements in loops. Enable the `checkContinue` option to also report `continue` statements without a label.
  
  ```js
  for (const item of items) {
    for (const child of item.children) {
      break; // reported
    }
  }
  ```

- [#13488](https://github.com/biomejs/biome/pull/13488) [`674687a`](https://github.com/biomejs/biome/commit/674687a4dcdc463fc914b46f1912561218f24090) Thanks [@dyc3](https://github.com/dyc3)! - Added the nursery rule [`noCollectionBracketAccess`](https://biomejs.dev/linter/rules/no-collection-bracket-access/). It reports square brackets used on a `Map`, `Set`, `WeakMap`, or `WeakSet`, which read or change a property of the object instead of one of its entries.
  
  ```js
  const map = new Map();
  map["foo"] = "bar";
  ```

- [#13477](https://github.com/biomejs/biome/pull/13477) [`de81ca9`](https://github.com/biomejs/biome/commit/de81ca905aecb36468fbdbba4ff437c51c73a983) Thanks [@dyc3](https://github.com/dyc3)! - Added the nursery rule [`noConvexCollectInQuery`](https://biomejs.dev/linter/rules/no-convex-collect-in-query/), which reports Convex database queries that load every matching document with `.collect()`. Use `.take()` or `.paginate()` instead.
  
  ```js
  const messages = await ctx.db.query("messages").collect();
  ```

- [#13323](https://github.com/biomejs/biome/pull/13323) [`fae973f`](https://github.com/biomejs/biome/commit/fae973f9c455b3da1c654df89b664728c
