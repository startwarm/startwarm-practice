<?php
use Illuminate\Support\Facades\Route;
Route::get('/books', function () {
    return response()->json(['books' => [
        ['id' => 'book-1', 'title' => 'Engineering Together', 'available' => true],
        ['id' => 'book-2', 'title' => 'Reliable Services', 'available' => false],
    ]]);
});
