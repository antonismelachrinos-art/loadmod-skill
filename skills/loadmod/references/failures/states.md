# Known failures: /loadmod states

Mistakes from blind tests against the same assistant without this skill, and what to do instead. Add your own as you find them.

- In the re-run, one run described bank verification as fact in a state row. How payment providers behave is an assumption unless stated.
- In the stability test, one run marked card rules (open) in the table but then stated "Visa or Mastercard" and "16 digits" in the error copy. The copy carries the same slots as the table.
- Produced 46 states where about 15 needed designing.
- Put all states in one long table. Split by where they occur when there are more than about 12.
- Cut to fit the word limit by replacing the error messages with descriptions ("Message next to the field naming what to check"). The words users read stay; descriptions go first.
