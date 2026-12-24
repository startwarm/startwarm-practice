import { createServer } from 'node:http';
import { listBooks } from './catalogue.js';
export function createApp() {
  return createServer((request, response) => {
    response.setHeader('Content-Type', 'application/json; charset=utf-8');
    if (request.method === 'GET' && request.url === '/health') {
      response.end(JSON.stringify({ status: 'ok' })); return;
    }
    if (request.method === 'GET' && request.url === '/books') {
      response.end(JSON.stringify({ books: listBooks() })); return;
    }
    response.statusCode = 404;
    response.end(JSON.stringify({ error: 'Not found' }));
  });
}
