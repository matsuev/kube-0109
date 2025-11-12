package main

import (
"fmt"
"log"
"net/http"
"os"
)

func main() {
http.HandleFunc("/", func(w http.ResponseWriter, r *http.Request) {
hostname, _ := os.Hostname()
fmt.Fprintf(w, "Запуск Go микросервиса! Контейнер: %s\n", hostname)
})

http.HandleFunc("/health", func(w http.ResponseWriter, r *http.Request) {
w.Header().Set("Content-Type", "application/json")
fmt.Fprintf(w, `{"status": "active"}`)
})

log.Println("Go server starting on port 8080...")
log.Fatal(http.ListenAndServe(":8080", nil))
}
