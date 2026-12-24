import { Component } from '@angular/core';
import { listBooks } from './catalogue.mjs';
@Component({ selector: 'app-root', standalone: true, template: `
  <main><p class="label">StartWarm · Synthetic training project</p><h1>Community library</h1>
    <p>Find your next engineering read. This catalogue uses fictional titles for practice.</p>
    <section aria-labelledby="books-heading"><h2 id="books-heading">Books</h2><ul>
      @for (book of books; track book.id) {
        <li><span>{{ book.title }}</span><span>{{ book.available ? 'Available' : 'On loan' }}</span></li>
      }
    </ul></section></main>` })
export class App { books = listBooks(); }
