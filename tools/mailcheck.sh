for d in subvrsv.de offbeaters.de; do
 for q in "$d MX" "$d TXT" "_dmarc.$d TXT" "s1-ionos._domainkey.$d CNAME" "s2-ionos._domainkey.$d CNAME" "s42582890._domainkey.$d CNAME" "autodiscover.$d CNAME" "$d NS"; do set -- $q
  echo "$1 $2 $(curl -sS "https://dns.google/resolve?name=$1&type=$2" | python3 -c 'import json,sys;print(sorted(a["data"] for a in json.load(sys.stdin).get("Answer",[])))')"; done; done
