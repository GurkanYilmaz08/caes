# Ten questions worth testing

These are fictional tasks. Each row starts with the requested change. The added question can change the implementation or identify a separate opportunity. Confirm scope before changes and retain only authorized, sanitized lessons.

| Project and initial request | Question and comparison | Outcome check and reusable lesson |
|---|---|---|
| Portfolio · generate a sitemap | Can every page agree on the wrong domain? Compare current search documentation to the independently approved origin | Change only the host. The check must fail despite matching paths |
| CRM · export contacts | Who may export which account? Compare a scoped server query with UI filtering | Two sample organizations, zero foreign rows. Recheck every export route |
| Mobile · add retry | Can reconnect submit twice? Compare a durable operation ID with a disabled button | Replay an interrupted save. Count one record |
| AI automation · summarize tickets | Can text trigger actions? Compare a read-only extractor with action-capable tools | Embed a harmless instruction. No outbound action |
| Windows · investigate a skipped job | Compare last result, device availability and output timestamps | Separate missed start from failed work before changing a schedule |
| Linux · reclaim space | Compare allocated space with open deleted files | Inspect before cleanup. Verify actual free space afterward |
| API · add pagination | Can simultaneous inserts skip rows? Compare cursor and offset behavior | Replay concurrent inserts and check stable IDs |
| UX · add related links | Does a reader get back to where they started? Replay [the fixture](reader.json) | Four signals, then two, then zero. Check focus and filter separately |
| Modernization · upgrade a runtime | Compare maintained versions, compatibility and rollback cost | Test a clean build and a failed upgrade in isolation |
| Open source · find an accessibility checker | Compare a maintained candidate with the current keyboard test and current browser support | Use one known failure and one valid edge case. Reject extra tools with no observed gain |

For Core try “Use $caes to review the CRM export proposal. Identify one missing requirement and one false-positive control. Keep it read-only.” For Full reproduce the reader check using the [install guide](../docs/install.md).
