# Data analysis — NetsLab-5GORAN-IDD (Network_Dataset.csv)

Rows: **1,723,817**, columns: **26**. Extra columns vs expected schema: none.

## 1. Class distribution

| attack_category   |   count |   share_pct |
|:------------------|--------:|------------:|
| dos               |  632507 |       36.69 |
| ddos              |  420282 |       24.38 |
| web               |  288304 |       16.72 |
| probe             |  183293 |       10.63 |
| benign            |  170865 |        9.91 |
| bruteforce        |   28566 |        1.66 |

Imbalance ratio (largest/smallest class): **22.1:1**. Selected classes: ['benign', 'dos', 'ddos', 'probe', 'web', 'bruteforce'].

Attack types inside each category:

| attack_category   | attack_type       |   count |   share_of_class_pct |
|:------------------|:------------------|--------:|---------------------:|
| benign            | benign            |  170865 |               100    |
| bruteforce        | ftp               |   13664 |                47.83 |
| bruteforce        | ssh               |   14902 |                52.17 |
| ddos              | icmp              |   11217 |                 2.67 |
| ddos              | slowloris         |   18649 |                 4.44 |
| ddos              | syn               |  174087 |                41.42 |
| ddos              | tcp_ack           |  154084 |                36.66 |
| ddos              | udp               |   62245 |                14.81 |
| dos               | icmp              |   13522 |                 2.14 |
| dos               | slowloris         |   76238 |                12.05 |
| dos               | syn               |  332364 |                52.55 |
| dos               | tcp_ack           |   45220 |                 7.15 |
| dos               | udp               |  165163 |                26.11 |
| probe             | os_fingerprinting |   62957 |                34.35 |
| probe             | portscan_tcp      |  100000 |                54.56 |
| probe             | portscan_udp      |   20336 |                11.09 |
| web               | dir_bruteforce    |   28566 |                 9.91 |
| web               | http_flood        |  254314 |                88.21 |
| web               | sql_injection     |    1763 |                 0.61 |
| web               | xss               |    3661 |                 1.27 |

## 2. Available features

| column             | role                                        | dtype   |   pct_dash_or_null |   n_unique | examples                                                                       |
|:-------------------|:--------------------------------------------|:--------|-------------------:|-----------:|:-------------------------------------------------------------------------------|
| uid                | identifier / shortcut (excluded from model) | str     |               0    |    1604266 | CgvPTm2yEMy1O7Jl9k, CAOgXB1yv9VtvISnDc, CXyf8S2WNJVYWlDI15, CXjeD72LNi8Cn2EXZ5 |
| src_ip             | identifier / shortcut (excluded from model) | str     |               0    |        318 | 192.168.0.1, 172.16.0.3, 172.31.0.134, 172.16.0.4                              |
| src_port           | identifier / shortcut (excluded from model) | int64   |               0    |      64359 | 18728, 29039, 7552, 59569                                                      |
| dst_ip             | identifier / shortcut (excluded from model) | str     |               0    |       1391 | 192.168.0.10, 52.207.202.187, 43.245.49.105, 3.74.210.117                      |
| dst_port           | model feature                               | int64   |               0    |      48247 | 80, 443, 123, 3478                                                             |
| proto              | model feature                               | str     |               0    |          4 | tcp, udp, icmp, unknown_transport                                              |
| service            | model feature                               | str     |              67.42 |         15 | -, http, ssl, dns                                                              |
| duration           | model feature                               | float64 |               0    |     445496 | 4.1e-05, 0.000746, 8.6e-05, 594.651675                                         |
| src_bytes          | model feature                               | float64 |               0    |      20454 | 0.0, 73426.0, 80.0, 211.0                                                      |
| dst_bytes          | model feature                               | float64 |               0    |      18844 | 0.0, 14841.0, 254744237.0, 64.0                                                |
| conn_state         | model feature                               | str     |               0    |         13 | RSTRH, S1, OTH, REJ                                                            |
| missed_bytes       | model feature                               | int64   |               0    |         10 | 0, 1120862916, 285152379, 647988462                                            |
| history            | model feature                               | str     |               0.25 |       3796 | Ar, Sh, DTadtATtTt, Sr                                                         |
| src_pkts           | model feature                               | int64   |               0    |       3606 | 1, 2, 682, 18                                                                  |
| src_ip_bytes       | model feature                               | int64   |               0    |      17053 | 40, 80, 232722, 720                                                            |
| dst_pkts           | model feature                               | int64   |               0    |       3717 | 1, 2, 578, 4                                                                   |
| dst_ip_bytes       | model feature                               | int64   |               0    |      17264 | 40, 80, 88, 55360                                                              |
| ip_proto           | model feature                               | int64   |               0    |          8 | 6, 17, 1, 132                                                                  |
| http_trans_depth   | model feature                               | int64   |               0    |        181 | 0, 1, 2, 3                                                                     |
| attack_category    | label                                       | str     |               0    |          6 | ddos, bruteforce, probe, web                                                   |
| attack_type        | label                                       | str     |               0    |         15 | tcp_ack, syn, icmp, slowloris                                                  |
| files_total_bytes  | model feature                               | float64 |               0    |        384 | 0.0, 296.0, 301.0, 8.0                                                         |
| is_GET_mthd        | model feature                               | int64   |               0    |          2 | 0, 1                                                                           |
| http_status_error  | model feature                               | int64   |               0    |          2 | 0, 1                                                                           |
| is_file_transfered | model feature                               | int64   |               0    |          2 | 0, 1                                                                           |
| traffic_type       | label                                       | int64   |               0    |          2 | 1, 0                                                                           |

## 3. Numeric features by class — median [IQR]

| feature            | benign                        | bruteforce           | ddos                    | dos                     | probe                      | web                 |
|:-------------------|:------------------------------|:---------------------|:------------------------|:------------------------|:---------------------------|:--------------------|
| dst_bytes          | 1.418e+06 [528–1.42e+06]      | 127 [76–1.99e+03]    | 0 [0–0]                 | 0 [0–0]                 | 0 [0–0]                    | 686 [686–686]       |
| dst_ip_bytes       | 1.454e+06 [1.65e+03–2.91e+06] | 896 [131–3.45e+03]   | 80 [40–88]              | 80 [0–120]              | 80 [40–80]                 | 1908 [954–1.91e+03] |
| dst_pkts           | 851 [10–1.7e+03]              | 14 [1–25]            | 2 [1–2]                 | 2 [0–2]                 | 2 [1–2]                    | 10 [5–10]           |
| dst_port           | 80 [80–80]                    | 80 [21–3.48e+03]     | 80 [80–80]              | 80 [80–123]             | 9059 [1.24e+03–3.09e+04]   | 80 [80–80]          |
| duration           | 16.52 [3.19–16.5]             | 2.875 [0.00234–11.2] | 0.000193 [7.2e-05–1.23] | 0.000404 [9.9e-05–16.6] | 9.5e-05 [4.6e-05–0.000185] | 0.1599 [0.15–0.217] |
| files_total_bytes  | 7219 [0–7.23e+03]             | 0 [0–0]              | 0 [0–0]                 | 0 [0–0]                 | 0 [0–0]                    | 459 [459–459]       |
| http_status_error  | 0 [0–0]                       | 0 [0–0]              | 0 [0–0]                 | 0 [0–0]                 | 0 [0–0]                    | 1 [1–1]             |
| http_trans_depth   | 25 [0–101]                    | 0 [0–0]              | 0 [0–0]                 | 0 [0–0]                 | 0 [0–0]                    | 1 [1–1]             |
| is_GET_mthd        | 1 [0–1]                       | 0 [0–0]              | 0 [0–0]                 | 0 [0–0]                 | 0 [0–0]                    | 1 [1–1]             |
| is_file_transfered | 1 [0–1]                       | 0 [0–0]              | 0 [0–0]                 | 0 [0–0]                 | 0 [0–0]                    | 1 [1–1]             |
| src_bytes          | 4.5e+04 [290–4.5e+04]         | 85 [26–375]          | 0 [0–0]                 | 0 [0–0]                 | 0 [0–0]                    | 138 [138–142]       |
| src_ip_bytes       | 6.148e+04 [1.32e+03–1.23e+05] | 792 [136–2.05e+03]   | 80 [80–280]             | 160 [80–810]            | 88 [56–88]                 | 916 [462–924]       |
| src_pkts           | 410 [12–820]                  | 12 [2–22]            | 2 [2–6]                 | 4 [2–16]                | 2 [1–2]                    | 12 [6–12]           |

## 4. Categorical features by class — top 3 values

| feature    | benign                                                  | bruteforce                          | ddos                      | dos                       | probe                     | web                                             |
|:-----------|:--------------------------------------------------------|:------------------------------------|:--------------------------|:--------------------------|:--------------------------|:------------------------------------------------|
| conn_state | SF 89%; S0 5%; S1 3%                                    | SF 83%; S0 8%; REJ 4%               | RSTRH 36%; S1 23%; S0 12% | REJ 51%; S0 25%; RSTR 10% | REJ 72%; S0 24%; SF 2%    | SF 100%; S0 0%; OTH 0%                          |
| history    | ShADadtTFf 19%; ShADTadttTtTFf 19%; ShADTadttTtTtFf 19% | Dd 27%; ShAdtDTaFf 14%; ShAdDaFf 7% | Ar 31%; Sh 22%; D 11%     | Sr 51%; D 22%; ShADTar 6% | Sr 68%; S 12%; D 11%      | ShADTadtfF 58%; ShADadfF 31%; ShADTadtTtTtfF 3% |
| proto      | tcp 80%; udp 19%; icmp 0%                               | tcp 67%; udp 32%; icmp 1%           | tcp 86%; udp 14%; icmp 0% | tcp 76%; udp 24%; icmp 0% | tcp 87%; udp 13%; icmp 0% | tcp 99%; udp 1%; icmp 0%                        |
| service    | http 64%; dns 18%; - 11%                                | - 29%; ftp 25%; dns 20%             | - 94%; http 3%; ssl 1%    | - 88%; http 10%; dns 2%   | - 98%; dns 1%; ssl 0%     | http 99%; - 1%; dns 0%                          |

## 5. Zeek '-' (unset) rate by class

| attack_category   |   duration |   src_bytes |   dst_bytes |
|:------------------|-----------:|------------:|------------:|
| benign            |          0 |           0 |           0 |
| bruteforce        |          0 |           0 |           0 |
| ddos              |          0 |           0 |           0 |
| dos               |          0 |           0 |           0 |
| probe             |          0 |           0 |           0 |
| web               |          0 |           0 |           0 |

Unset duration/bytes are concentrated in flood classes (single-packet flows), so missingness is informative and is kept as NaN + indicator rather than imputed.

## 6. Exact duplicates and label conflicts (on the 48 model features)

| y          |      n |   unique_vectors |   conflict_rows |   duplicate_rate_pct |   label_conflict_pct |
|:-----------|-------:|-----------------:|----------------:|---------------------:|---------------------:|
| benign     | 170865 |            76829 |           12781 |                55.04 |                 7.48 |
| bruteforce |  28566 |            22844 |            6537 |                20.03 |                22.88 |
| ddos       | 420282 |           160045 |          165296 |                61.92 |                39.33 |
| dos        | 632507 |           221961 |          170034 |                64.91 |                26.88 |
| probe      | 183293 |           156622 |            2631 |                14.55 |                 1.44 |
| web        | 288304 |           157697 |            1630 |                45.3  |                 0.57 |

Overall: **54.7%** of rows duplicate another row's feature vector; **20.82%** of rows share a vector with a different label.

Most frequent conflicting label sets (identical vectors, different labels):

| y                                              |   groups |
|:-----------------------------------------------|---------:|
| ddos / dos                                     |     7797 |
| benign / dos                                   |      390 |
| benign / bruteforce                            |      347 |
| benign / ddos                                  |      249 |
| bruteforce / dos                               |      227 |
| benign / bruteforce / ddos / dos / probe / web |      181 |
| benign / bruteforce / ddos / dos / probe       |      177 |
| bruteforce / ddos                              |      168 |

Implication: a random row split would place copies of the same vector in train and test (leakage), and label-conflicting vectors bound the accuracy any per-flow model can reach.

## 7. Address diversity per class

| attack_category   |   distinct_src_ip |   distinct_dst_ip |   distinct_dst_port |   distinct_src_port |   top_src_ip_share |
|:------------------|------------------:|------------------:|--------------------:|--------------------:|-------------------:|
| benign            |               116 |               917 |                  65 |               17769 |              0.286 |
| bruteforce        |                76 |               255 |                  34 |                9416 |              0.238 |
| ddos              |                95 |               337 |                 104 |               63186 |              0.332 |
| dos               |               188 |               348 |                  71 |               62168 |              0.365 |
| probe             |                55 |               428 |               48214 |               11085 |              0.349 |
| web               |                59 |               183 |                  33 |               15998 |              0.331 |

Few attacker addresses per class means IPs act as near-labels inside this testbed (shortcut) and would not transfer; they are excluded from model features but shown to the analyst tool.

## 8. Feature relevance — mutual information with the class (stratified sample of 60,000)

|                    |   MI (nats) |
|:-------------------|------------:|
| byte_ratio_dst_src |      1.3846 |
| src_bytes_per_pkt  |      1.3149 |
| src_ip_bytes       |      1.2787 |
| dst_bytes_per_pkt  |      1.0756 |
| dst_ip_bytes       |      1.0671 |
| [id] src_port      |      1.0194 |
| src_bytes          |      1.0126 |
| duration           |      0.996  |
| pkts_per_sec       |      0.9955 |
| dst_bytes          |      0.9678 |
| pkt_ratio_dst_src  |      0.798  |
| dst_port           |      0.7736 |
| src_pkts           |      0.7451 |
| dst_pkts           |      0.7387 |
| conn_state         |      0.675  |
| files_total_bytes  |      0.6404 |
| service            |      0.6238 |
| hist_len           |      0.5602 |
| [id] dst_ip        |      0.5582 |
| http_trans_depth   |      0.5473 |
| hist_resp_data     |      0.4934 |
| is_file_transfered |      0.4392 |
| http_status_error  |      0.4159 |
| hist_orig_fin      |      0.4141 |
| hist_resp_fin      |      0.404  |
| is_GET_mthd        |      0.3973 |
| [id] src_ip        |      0.3796 |
| hist_resp_ack      |      0.3656 |
| hist_orig_data     |      0.3433 |
| hist_orig_ack      |      0.2879 |

Identifiers marked `[id]` are scored only to expose shortcut risk; they are never model inputs.
