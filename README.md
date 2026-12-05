# ASDA — Advanced Software Design & Architecture (coursework)

Student: **Usmonxon Abbosov** · Group **23-312 SW** · PDP University · Pearson BTEC Level 6, Unit 3 · Pair partner: Shoxruh Bekmurodov

## Worksheets (submitted on the course site)

| Lesson | Topic | Files |
|---|---|---|
| L01 | Course introduction: subject, roadmap, expectations | [worksheets/L01.md](worksheets/L01.md) |
| P01 | Workshop & project baseline — fictional concert ticket app | [worksheets/P01.md](worksheets/P01.md) |
| P02 | OS introduction, kernels and process lifecycle | [worksheets/P02.md](worksheets/P02.md), [p02-lab/](p02-lab/) |

## Hotel booking project (P03 → P12c)

`hotel-booking/` holds the project at the end of the latest practice (P12c). Every practice is **one commit**, so `git log -- hotel-booking` shows how the app grew; each report has my own run results.

| Practice | What it adds | Report | Key result from my run |
|---|---|---|---|
| P03 | One-file app + domain/UML | [P03](reports/P03.md) | race books R7 twice (check-then-save) |
| P04 | Refactor behind interfaces, 8 tests | [P04](reports/P04.md) | behaviour unchanged, 8 tests OK |
| P05 | Bounded contexts (paper) | [P05](reports/P05.md) | Rooms / Reservations / Payments / Notifications |
| P06 | Modular monolith + import-linter | [P06](reports/P06.md) | 3 contracts kept, 0 broken |
| P07 | FastAPI + PostgreSQL + OpenAPI | [P07](reports/P07.md) | no-cache search p95 3.2 ms |
| P08 | Redis cache-aside | [P08](reports/P08.md) | 2 DB queries / 1,000 searches, p95 0.9 ms; 500 when Redis is down |
| P09 | DB exclusion constraint | [P09](reports/P09.md) | HTTP race: 201 + 409, 1 booking |
| P10 | Bounded email queue | [P10](reports/P10.md) | 30-booking burst, slowest 14 ms |
| P11 | Idempotency-Key | [P11](reports/P11.md) | retry returns the same R101, no duplicate |
| P12 | Read replica + read-your-writes | [P12](reports/P12.md) | replica ~100 ms behind after 200k rows; own reads from primary |
| P12b | Two-phase commit | [P12b](reports/P12b.md) | 2PC +1.2 ms median |
| P12c | Outbox, saga, version vectors | [P12c](reports/P12c.md) | one email per note; stuck saga visible; EditClash kept both |

Run the final project (see `hotel-booking/README.md`): `docker compose up -d --wait`, `pip install -r requirements.txt`, `python -m unittest` (45 tests), `lint-imports`.

**Note on sources.** The project code in each step is the course's runnable Python reference for that practice. The reports, measurements and P05 design are my own work. I ran the measurements on a Linux machine with PostgreSQL 16 and Redis 7 run natively instead of the Docker images.
