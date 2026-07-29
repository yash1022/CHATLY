WITHOUT CACHE

Server Software:        
Server Hostname:        192.168.144.141
Server Port:            5000

Document Path:          /feature/users/test
Document Length:        95 bytes

Concurrency Level:      10
Time taken for tests:   4.291 seconds
Complete requests:      100
Failed requests:        0
Total transferred:      41800 bytes
HTML transferred:       9500 bytes
Requests per second:    23.31 [#/sec] (mean)
Time per request:       429.057 [ms] (mean)
Time per request:       42.906 [ms] (mean, across all concurrent requests)
Transfer rate:          9.51 [Kbytes/sec] received

Connection Times (ms)
              min  mean[+/-sd] median   max
Connect:        4    8   2.8      7      20
Processing:   104  297 279.7    200    1637
Waiting:      101  291 279.4    195    1636
Total:        110  305 279.9    210    1646

Percentage of the requests served within a certain time (ms)
  50%    210
  66%    216
  75%    397
  80%    407
  90%    427
  95%    435
  98%   1632
  99%   1646
 100%   1646 (longest request)


 AFTER CACHING ON /FEATURE/USER/GETALLUSERS


 Server Software:        
Server Hostname:        192.168.144.141
Server Port:            5000

Document Path:          /feature/users/test
Document Length:        95 bytes

Concurrency Level:      10
Time taken for tests:   2.262 seconds
Complete requests:      100
Failed requests:        0
Total transferred:      41800 bytes
HTML transferred:       9500 bytes
Requests per second:    44.20 [#/sec] (mean)
Time per request:       226.223 [ms] (mean)
Time per request:       22.622 [ms] (mean, across all concurrent requests)
Transfer rate:          18.04 [Kbytes/sec] received

Connection Times (ms)
              min  mean[+/-sd] median   max
Connect:        4    6   1.9      6      12
Processing:    80  191 174.9    184    1380
Waiting:       79  185 174.6    178    1369
Total:         85  197 175.0    190    1390

Percentage of the requests served within a certain time (ms)
  50%    190
  66%    204
  75%    211
  80%    218
  90%    225
  95%    234
  98%   1360
  99%   1390
 100%   1390 (longest request)