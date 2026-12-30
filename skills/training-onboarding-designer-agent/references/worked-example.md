# Worked example: the plan that looked fine

Invented company and people. A founder wrote a two-week plan for a helper, 3 hours a day. The files are
`examples/draft-plan.csv` and `examples/draft-access.csv` in the repo. It reads like most first plans: a welcome, some
reading, a day of watching, then easy mails.

`python3 -I scripts/first_month.py draft-plan.csv --access draft-access.csv --hours-day 3 --my-hours 3` prints:

```text
11 tasks over 10 working days, 25h30 for them, 7h10 for you
WEEK 1      11h30 for them, 6h20 for you. No result to show
WEEK 2      14h00 for them, 0h50 for you. Results: Answer easy mails
VAGUE       day 1 Welcome call and tour of the product: nobody can check "They understand the product". Name a thing they hand you
VAGUE       day 1 Read the documents: nobody can check "Familiar with how we work". Name a thing they hand you
TOO FULL    day 1: 3h30 planned, 3h00 paid
YOUR TIME   week 1: 6h20 from you, you have 3h00
BLOCKED     day 2 Shadow the founder on support: Help desk is ready on day 3
VAGUE       day 2 Shadow the founder on support: nobody can check "Learns the tone". Name a thing they hand you
NO END      day 5 Check in: how do both of you see that it is finished?
EMPTY       day 5: 0h30 of 3h00 planned. They will wait for you or invent work
LATE WIN    the first result somebody can use is on day 6. Put a small one in week 1
NO ACCESS   day 9 Update the customer list: needs Customer list and nobody is getting it ready
ALONE       days 7 to 9: three days without a minute from you
NOT NEEDED  Payment account: no task uses it. Do not give it
LAST DAY    take back: Shared folder, Help desk, Help page, Payment account
12 thing(s) to fix before day 1
```

## What it meant

- **Day 2 could not happen.** Watching support needs the help desk and the login was planned for day 3.
- **Week 1 took 6h20 from a founder with 3 hours.** The rest comes out of nights, or the helper sits and waits.
- **"They understand the product"** is not something you can look at. After four days nobody knows if it goes well.
- **The payment account** was on the list because "they may need it". No task does.

## The second version

It became the filled month in `first-month-plan.csv`. Watching turned into answering five old mails and comparing them
with what was really sent: the same lesson, 30 minutes of the founder and something to look at. Run on that file:

```text
40 tasks over 20 working days, 53h15 for them, 6h30 for you
WEEK 1      13h15 for them, 2h50 for you. Results: Draft answers for today's mails; Fix the help page entry and put it online
WEEK 2      13h15 for them, 1h40 for you. Results: Answer mails of the three easy kinds alone
WEEK 3      13h15 for them, 1h00 for you. Results: List the three questions the product should answer itself
WEEK 4      13h30 for them, 1h00 for you. Results: Compare the first and the last count
LAST DAY    take back: Mail, Help desk, Shared folder, Help page
0 thing(s) to fix before day 1
```

Zero means that the sums and the logins fit. It does not mean that the person fits. That is what day 10 is for.
