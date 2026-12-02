// Google Custom Search JSON API request, answered by SpecStream. Go 1.21+, standard library only.
//
//	SPECSTREAM_API_KEY=... go run ./go "your query"
package main

import (
	"encoding/json"
	"fmt"
	"net/http"
	"net/url"
	"os"
	"strings"
	"time"
)

// Before: "https://www.googleapis.com/customsearch/v1"
const endpoint = "https://api.specstream.ai/customsearch/v1"

type item struct {
	Title       string `json:"title"`
	Link        string `json:"link"`
	Snippet     string `json:"snippet"`
	DisplayLink string `json:"displayLink"`
}

type reply struct {
	SearchInformation struct {
		TotalResults string `json:"totalResults"`
	} `json:"searchInformation"`
	Items []item `json:"items"`
	Error *struct {
		Message string `json:"message"`
	} `json:"error"`
}

func customSearch(q string, num, start int) (*reply, error) {
	params := url.Values{}
	params.Set("key", os.Getenv("SPECSTREAM_API_KEY"))
	params.Set("q", q)
	params.Set("num", fmt.Sprint(num))
	params.Set("start", fmt.Sprint(start))
	client := &http.Client{Timeout: 30 * time.Second}
	response, err := client.Get(endpoint + "?" + params.Encode())
	if err != nil {
		return nil, err
	}
	defer response.Body.Close()
	var r reply
	if err := json.NewDecoder(response.Body).Decode(&r); err != nil {
		return nil, err
	}
	if r.Error != nil {
		return nil, fmt.Errorf("%s", r.Error.Message)
	}
	return &r, nil
}

func main() {
	q := strings.Join(os.Args[1:], " ")
	if q == "" {
		q = "open source vector databases"
	}
	r, err := customSearch(q, 10, 1)
	if err != nil {
		fmt.Fprintln(os.Stderr, err)
		os.Exit(1)
	}
	fmt.Printf("About %s results\n\n", r.SearchInformation.TotalResults)
	for i, it := range r.Items {
		fmt.Printf("%d. %s\n   %s\n   %s\n\n", i+1, it.Title, it.Link, it.Snippet)
	}
}
