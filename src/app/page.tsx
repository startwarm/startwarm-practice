import { listBooks } from '../catalogue.mjs';
export default function Page() {
  return <main><p className="label">StartWarm · Synthetic training project</p><h1>Community library</h1>
    <p>Find your next engineering read. This catalogue uses fictional titles for practice.</p>
    <section aria-labelledby="books-heading"><h2 id="books-heading">Books</h2><ul>{listBooks().map(book =>
      <li key={book.id}><span>{book.title}</span><span>{book.available ? 'Available' : 'On loan'}</span></li>
    )}</ul></section></main>;
}
