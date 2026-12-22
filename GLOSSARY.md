# Glossary

Words used in this course. The words every course shares (stage, item, lesson, exercise) are in the [engine glossary](https://github.com/marks-mentorships/learn_engine/blob/main/GLOSSARY.md).

## Metrics

**Metric**:
A number that a team follows over time, such as paid revenue. It has a definition, a unit and an owner.

**Metric definition**:
Everything needed to compute a metric the same way twice: expression, table, filter, time column, unit, description and owner.

**Metric drift**:
Two teams use one name for a metric but compute it in different ways, so their numbers differ.

**Paid revenue**:
In this course, the sum of `amount` for bookings with status `paid`, by booking date. Pending and cancelled bookings are left out.

**Owner**:
The person to ask about a metric or a dashboard. Each one has exactly one name.

**Semantic layer**:
A tool that stores metric definitions and writes the SQL for them. Also called a modeling layer.

**Additive metric**:
A metric whose parts add up to the total, such as revenue by city or by day.

**Ratio metric**:
One total divided by another, such as average booking value. Divide the totals. Do not average the ratios.

**Distinct count**:
The number of different things, such as guests. Distinct counts of several months do not add up to the count for the quarter.

**Conversion**:
The share of visits that become a paid booking: paid bookings divided by visits.

**Average booking value**:
Paid revenue divided by paid bookings for the same period.

**Metric tree**:
A metric split into parts that multiply back to it. Here, revenue is visits times conversion times average booking value.

**Output metric**:
A metric that shows the result, such as revenue. It moves late.

**Input metric**:
A metric that a team can change soon, such as visits or conversion.

**Guardrail**:
A metric that must not get worse while a team improves another one, such as the cancellation rate.

**Percentage point**:
The difference between two percentages. A rate that goes from 8% to 6% falls by 2 percentage points, which is 25 percent.

## Tables and queries

**Grain**:
What one row of a table stands for. One row of `fct_bookings` is one booking.

**Fact table**:
A table of events or measurements, such as bookings. Its name starts with `fct_` here.

**Dimension table**:
A table that describes things that facts refer to, such as listings. Its name starts with `dim_` here.

**Fan-out**:
A join that repeats rows because one row matches several rows on the other side. Sums after such a join are too high.

**View**:
A saved query with a name. It stores the SQL, not the rows, so it always reads the current data.

**Query parameter**:
A value sent separately from the SQL text and marked with `?` in the query. It keeps user input from changing the query.

**Reconcile**:
Compare two numbers for the same thing, and list the rows that explain the difference.

## Charts

**Altair**:
The Python library this course uses for charts. You name the data, a mark and the encodings.

**Mark**:
The shape that shows the data in a chart, such as a line or a bar.

**Encoding**:
The link between a column and something you can see, such as the x position or the color.

**Vega-Lite specification**:
The JSON description of a chart that Altair writes and the browser draws. The checks of this course read it.

## Apps

**DuckDB**:
A database that runs inside your Python program and keeps its data in one file. It needs no server.

**Streamlit**:
A Python library that turns a script into a web page.

**Rerun**:
Streamlit runs the script again from top to bottom, for example after a reader changes a widget.

**Widget**:
A control on the page that returns a value to the script, such as a select box or a date input.

**Cache**:
A store of earlier results. With the same arguments, a cached function returns its stored result and does not run the query again.

**TTL**:
Time to live: how long a cached result stays valid.

**KPI**:
Key performance indicator: one of the few metrics a team watches most.

**KPI row**:
The three to five most important numbers, side by side at the top of the page.

**Delta**:
The change that `st.metric` shows under the value, compared with an earlier period.

**AppTest**:
The part of Streamlit that runs an app without a browser, so that a test can click and read values.

## Trust

**Freshness**:
How recent the data is. This course shows it as the last booking date in the data.

**Silent failure**:
A page that loads without an error and shows a wrong number.

**BI tool**:
Business intelligence tool: software that lets people read, filter and share data without writing an app.

**Must-have**:
A requirement that removes a tool from the choice when it fails, whatever its total score.

**ELT**:
Extract, load, transform: load the raw data into the warehouse first and transform it there. ETL transforms the data before loading it.
