import { listBooks } from '../../../catalogue.mjs';
export function GET() { return Response.json({ books: listBooks() }); }
