#!/usr/bin/env sh
# One Google Custom Search request against SpecStream. Same parameters, same JSON.
#   SPECSTREAM_API_KEY=... sh curl.sh "your query"
curl -sG "https://api.specstream.ai/customsearch/v1" \
  --data-urlencode "key=$SPECSTREAM_API_KEY" \
  --data-urlencode "q=${1:-open source vector databases}" \
  -d num=10 -d start=1
