; Загружаем вектор 1 (делимое) в память 100..107
load 1, 17
write 1, 100
load 1, 25
write 1, 101
load 1, 42
write 1, 102
load 1, 10
write 1, 103
load 1, 99
write 1, 104
load 1, 55
write 1, 105
load 1, 81
write 1, 106
load 1, 30
write 1, 107

; Загружаем вектор 2 (делитель) в память 200..207
load 1, 5
write 1, 200
load 1, 4
write 1, 201
load 1, 10
write 1, 202
load 1, 3
write 1, 203
load 1, 7
write 1, 204
load 1, 9
write 1, 205
load 1, 8
write 1, 206
load 1, 11
write 1, 207

; Выполняем операцию взятия остатка и пишем в 300..307
load 1, 5
mod 1, 300, 100
load 1, 4
mod 1, 301, 101
load 1, 10
mod 1, 302, 102
load 1, 3
mod 1, 303, 103
load 1, 7
mod 1, 304, 104
load 1, 9
mod 1, 305, 105
load 1, 8
mod 1, 306, 106
load 1, 11
mod 1, 307, 107
