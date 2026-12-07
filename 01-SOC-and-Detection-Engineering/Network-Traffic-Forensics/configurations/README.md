# Tooling and defensive analysis

Original tools: Wireshark, `file`, `sha256sum`, `unzip -l` and VirusTotal. No SIEM configuration or original scripts were provided. For authorized captures, `http.request` is the original report's display filter. Inspect source/destination, method, URI, content length and direction; distinguish requests from responses. Use archive inventories instead of exposing file contents. Avoid executing recovered binaries. Store restricted evidence outside the public repository.
