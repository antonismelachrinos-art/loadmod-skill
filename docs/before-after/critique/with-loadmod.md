# Critique: Home dashboard (mid-fidelity)

**Verdict:** Not ready for the stakeholder review as it stands. The screen shows website analytics (sessions, bounce rate, pages per session), not store sales, and nothing says which day or which store the numbers are for. A manager opening it before the shutters go up cannot answer "how did we do yesterday?". Fix the content and the date first; the card-and-chart structure can stay.
**Reviewed as:** A store manager on a tablet, before opening, checking yesterday's sales for their own store (one store per manager, assumed). Mid-fidelity, one static state, landscape.

## Fix first

### 1. KPI cards: they show web traffic, not sales — Blocker
Sessions, Users, Bounce rate, Avg. time, Pages/session and New users mean nothing to a store manager. They will likely close the app or ring someone to get yesterday's figure. Stakeholders will also read these labels literally, even if they are template placeholders.
**Fix:** Replace the six cards with three or four sales measures. Proposed (assumed, confirm with ops): **Net sales**, **Transactions**, **Average basket**, **Items per basket**.

### 2. No date, store or data time on the screen — Major
"48,210" could be yesterday, this week or month to date, and for any store. A manager may brief staff on the wrong number. The only freshness clue, "Data sync completed, Today, 06:00", is buried in the activity list.
**Fix:** Replace "Welcome back, Alex! 👋" with a header that answers the question: **"Yesterday · Wed 4 Dec · [Store name]"**, and under it in small text **"Updated today at 06:00"**. Add a date control to the right of the header for other days.

### 3. Numbers with no comparison — Major
A bare figure does not tell the manager whether yesterday was good or bad, which is the actual judgement they make before opening.
**Fix:** Under each number, a change line such as **"▲ 6% vs Wed last week"**. Use the arrow, sign and words, not colour alone. If stores have daily targets, show "92% of target" instead (see decisions).

### 4. Overview chart: five measures, different units, one unlabelled scale — Major
Counts, a percentage and a duration share one plot with no axes and no time labels, so the lines look like they all rise together, which is meaningless. Users likely read it as "everything is up". Red and green lines next to each other are hard to tell apart for colour-blind users, and the legend is colour only.
**Fix:** One measure: **sales by hour, yesterday vs same day last week**, two lines (solid and dashed), labelled time and value axes, names written at the line ends. Other measures go in Reports.

## Then

### 5. Recent activity: a system log in a third of the screen — Minor
"Report generated" and "User invited" have nothing to do with a manager's morning check, and the panel takes space the chart or a sales breakdown needs.
**Fix:** Remove it from Home. Alternative, if there is real data behind it: "Top 5 categories yesterday" in the same slot.

### 6. Fixed sidebar and six cards in one row: tight on a tablet — Minor in landscape, likely Major in portrait
The sidebar takes about 15% of the width for links a manager rarely needs at this moment. In portrait the six cards would likely shrink until the numbers wrap or truncate.
**Fix:** Collapse navigation to a top bar or a menu button. Show the KPIs as a 2×2 grid in portrait, one row of four in landscape.

### 7. Card labels and the download icon: hard to read and to identify — Minor, estimated from the image, not measured
The light grey labels ("Sessions", "Bounce rate") look below 4.5:1 contrast, which matters on a tablet in a bright shop. The download icon has no label, and the blank avatar circle gives no sign it is the account menu.
**Fix:** Darken labels to at least 4.5:1. Label the button "Export" or remove it from Home; put initials in the avatar.

**Proposed order of the screen, top to bottom:** date, store and update time → four KPI cards with comparison → sales by hour chart → (optional) top categories.

## What works
- Large numerals on plain cards will read at arm's length; keep that treatment for the sales numbers.
- The selected state in the navigation is clear.

## Could not judge from this
- Portrait layout and real touch target sizes on the target tablet.
- States: data not yet synced, sync failed, a day the store was closed, or a partial day.
- Whether figures are tappable for detail, and what happens if they are.

## Decisions for you
- **Which three or four numbers matter.** Settle with the ops lead or two or three store managers: ask what they check or are asked about each morning.
- **Comparison baseline: same weekday last week or daily target.** Depends on whether stores get daily targets; if they do, target is the better default.
- **One store or several per manager.** If area managers use this too, the header needs a store switcher; I assumed one store and passed on a switcher to keep the top of the screen simple.

A short note on the users, the measures stores are judged on and whether targets exist would remove the guesses marked (assumed).
