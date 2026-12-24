package main

import (
    "encoding/json"
    "log"
    "net/http"
    "os"
)

type Book struct { ID string `json:"id"`; Title string `json:"title"`; Available bool `json:"available"` }

func newHandler() http.Handler {
    mux := http.NewServeMux()
    mux.HandleFunc("GET /health", func(w http.ResponseWriter, r *http.Request) { writeJSON(w, map[string]string{"status":"ok"}) })
    mux.HandleFunc("GET /books", func(w http.ResponseWriter, r *http.Request) {
        writeJSON(w, map[string][]Book{"books": {{"book-1", "Engineering Together", true}, {"book-2", "Reliable Services", false}}})
    })
    return mux
}
func writeJSON(w http.ResponseWriter, value any) { w.Header().Set("Content-Type", "application/json"); _ = json.NewEncoder(w).Encode(value) }
func main() {
    port := os.Getenv("PORT"); if port == "" { port = "3001" }
    log.Fatal(http.ListenAndServe("127.0.0.1:"+port, newHandler()))
}
