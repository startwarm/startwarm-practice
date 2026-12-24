package main
import ("encoding/json"; "net/http/httptest"; "testing")
func TestCatalogue(t *testing.T) {
    handler := newHandler(); recorder := httptest.NewRecorder()
    handler.ServeHTTP(recorder, httptest.NewRequest("GET", "/books", nil))
    if recorder.Code != 200 { t.Fatal(recorder.Code) }
    var body struct { Books []Book `json:"books"` }
    if err := json.Unmarshal(recorder.Body.Bytes(), &body); err != nil { t.Fatal(err) }
    if len(body.Books) != 2 || body.Books[0].ID != "book-1" { t.Fatal(body) }
    recorder = httptest.NewRecorder(); handler.ServeHTTP(recorder, httptest.NewRequest("POST", "/books", nil))
    if recorder.Code != 405 { t.Fatal(recorder.Code) }
}
