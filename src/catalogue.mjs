export const books = Object.freeze([
  { id: 'book-1', title: 'Engineering Together', available: true },
  { id: 'book-2', title: 'Reliable Services', available: false },
]);
export function listBooks() { return books.map(book => ({ ...book })); }
