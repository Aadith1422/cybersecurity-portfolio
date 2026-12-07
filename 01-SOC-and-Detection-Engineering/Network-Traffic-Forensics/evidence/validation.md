# Evidence validation and limitations

| Evidence | Source | Scope |
|---|---|---|
| Host/domain context | Figure 1, page 2 | Reported Kerberos exchanges; internal identifiers omitted |
| HTTP requests | Figure 2, page 2 | Original cropped packet list shows suspicious POSTs and routine update GETs |
| HTTP object export | Figure 3, page 3 | Caption says object export, but image foreground is terminal file/hash verification; not used as independent export evidence |
| Archive inventory | Figure 4, page 4 | Report records 10 entries and 117 extra bytes; no actual archive supplied |
| DLL reputation | Figure 5, page 5 | Historical 0/72, signed/legit tags; no fresh lookup or independent signature verification |

Report states HTTP Content-Length 379629 bytes, reassembled TCP stream 380087 bytes and a roughly 379 kB object. These are distinct quantities, not exact archive size. The report uses sequential file names; the screenshot shows the first displayed POST is for 6.jpg, followed by other numbered names. The report's claim that the screenshot entry corresponds to the numbered transfers cannot be established without the capture. The report gives two SHA-256 values; both are transcribed as historical evidence, not freshly computed. No raw PCAP, recovered archive or DLL was supplied. No current reputation or successful endpoint execution has been verified.
