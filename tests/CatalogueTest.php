<?php
namespace Tests;
class CatalogueTest extends TestCase {
    public function test_catalogue_contract(): void {
        $this->get('/books')->assertOk()->assertJsonCount(2, 'books')->assertJsonPath('books.0.id', 'book-1');
    }
    public function test_missing_route(): void { $this->get('/missing')->assertNotFound(); }
}
