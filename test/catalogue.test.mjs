import { test } from 'node:test';
import assert from 'node:assert/strict';
import { listBooks } from '../src/catalogue.mjs';
test('catalogue has stable IDs and callers cannot mutate shared data', () => {
  const result = listBooks(); assert.equal(result.length, 2); assert.equal(result[0].id, 'book-1');
  result[0].title = 'Changed'; assert.equal(listBooks()[0].title, 'Engineering Together');
});
