import assert from "node:assert/strict";
import { test } from "node:test";
import { PagingError, parsePaging } from "./paging.ts";

const parse = (query: string) => parsePaging(new URLSearchParams(query));

test("uses the defaults", () => {
  assert.deepEqual(parse(""), { offset: 0, limit: 20 });
});

test("computes the offset", () => {
  assert.deepEqual(parse("page=3&pageSize=10"), { offset: 20, limit: 10 });
});

test("accepts the upper bounds", () => {
  assert.deepEqual(parse("page=10000&pageSize=100"), { offset: 999_900, limit: 100 });
});

test("rejects values outside the bounds or not integers", () => {
  for (const query of ["page=0", "page=10001", "pageSize=0", "pageSize=101", "pageSize=-1", "page=1.5", "page=abc", "page="]) {
    assert.throws(() => parse(query), PagingError, query);
  }
});
