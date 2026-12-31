# up.sh FILE UPLOADID EXPIRES SIGNATURE(url-encoded)
U="https://storage.googleapis.com/vidiq-user-videos/b452dc47-3ffc-4a82-87d0-4f0848e70ac5/$2.mp4?GoogleAccessId=ai-proxy-20261001%40studious-pen-429.vid.io.iam.gserviceaccount.com&Expires=$3&Signature=$4"
N=$(stat -c %s $1)
X=$(curl -sS -o /dev/null -D - -X POST -H 'x-goog-resumable: start' -H 'x-upload-content-type: video/mp4' -H "x-upload-content-length: $N" -H 'Content-Length: 0' "$U" | tr -d '\r' | grep -i '^location:' | sed 's/^[^:]*: *//')
[ -n "$X" ] || { echo refused $1; exit 1; }
curl -sS -o /dev/null -w "$1 %{http_code}\n" -X PUT -T $1 "$X"
