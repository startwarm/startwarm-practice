import { test } from 'node:test';
import assert from 'node:assert/strict';
import { createApp } from '../src/app.js';
test('catalogue and missing routes have stable contracts', async () => {
  const server = createApp(); await new Promise(resolve => server.listen(0, '127.0.0.1', resolve));
  try {
    const url = `http://127.0.0.1:${server.address().port}`;
    const response = await fetch(`${url}/books`);
    assert.equal(response.status, 200);
    const data = await response.json(); assert.equal(data.books.length, 2);
    assert.equal(data.books[0].id, 'book-1');
    assert.equal((await fetch(`${url}/missing`)).status, 404);
    assert.equal((await fetch(`${url}/books`, { method: 'POST' })).status, 404);
  } finally { await new Promise(resolve => server.close(resolve)); }
});
