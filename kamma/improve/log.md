# Audit log of our own scripts

One line for each reviewed script, newest last:

`YYYY-MM-DD | <path> | <result> | <note> | <version>`

Results: `passed`, `changed`, `skipped`, `kept`, `archived`, `dropped`. The version is the first 10
characters of the git blob, and `-` for `kept`, `archived` and `dropped`.

2027-01-01 | kamma/audit/scripts/key_vs_ex.py | changed | The check of the keys against the exercises reads every sentence (today it skips 31, in classes 6 and 15) and drops 44 false reports out of 80. | 1370c98887
