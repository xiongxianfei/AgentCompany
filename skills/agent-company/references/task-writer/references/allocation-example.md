# When correct totals hide wrong decisions

**Request.** Allocate nine seats in arrival order to groups of five, three and two. Keep two seats free. Seat whole groups only. Show each decision and how many more seats a waiting group would need.

**Check the result.** A reviewer who counts two accepted groups could approve the wrong list. Reconstruct each decision from the original queue. The first group leaves four seats. The second needs five including the reserve, so it waits for one more seat. It takes none. The third fits and leaves two.

| Group size | Seats before | Decision | Shortfall | Seats after |
| --- | ---: | --- | ---: | ---: |
| 5 | 9 | Seat | 0 | 4 |
| 3 | 4 | Wait | 1 | 4 |
| 2 | 4 | Seat | 0 | 2 |

**Change one condition.** Reserve one seat instead. The second group now fits and leaves one. The third waits for two more seats. Both runs admit two groups. Swapping their decisions would pass a count check.

**For a longer file**, a script or query can read the authorized source and write the rows directly when permitted. Use the balance just before each decision. Subtract the applicable reserve and compare the rest with the request. Update only the affected balances after acceptance. If a different job ranks requests, apply eligibility and exceptions first and use the agreed tie-breaker. Never introduce ranking into an arrival-order queue.

Reopen the delivery and independently trace the decision that changed the next one. Check source rows against output rows for omissions and trace output rows back for unsupported entries. If a cited input differs from the one authorized at the time, label and compare both calculations. A claim that the file was checked cannot replace this comparison.
