# Netflix Data Analysis Project Interview Handbook

> **Scope note:** This handbook is based only on the files found in the workspace: `main.py`, `netflix_database.csv`, `netflix_clean_database.xlsx`, `tempCodeRunnerFile.py`, and the generated PNG charts. No `README.md`, `requirements.txt`, or Jupyter notebook was present in the folder at the time of analysis. Any item marked **(Inferred from code)** comes directly from the script behavior rather than an explicit design note.

---

## 1. Project Overview

### Project purpose
- Analyze a Netflix titles dataset using Python to understand content mix, ratings, runtime patterns, release trends, and country distribution.
- Generate static visualizations and an analysis-ready cleaned dataset from the raw CSV.

### Business problem
- Netflix-style catalog data can be hard to interpret without preprocessing and visualization.
- The project answers questions such as:
  - What proportion of the catalog is Movies vs TV Shows?
  - Which ratings dominate the catalog?
  - How do release years and runtime patterns vary?
  - Which countries contribute the most content?

### Objectives
- Clean the raw dataset by removing incomplete rows in key fields.
- Explore content composition using Pandas aggregations.
- Build charts in Matplotlib to communicate trends visually.
- Save cleaned output to Excel **(commented out in code; not executed)**.

### Dataset overview
- **File:** `netflix_database.csv`
- **Raw rows:** 7,945
- **Raw columns:** 12
- **Clean rows after dropna on 11 fields:** 4,702
- **Clean columns:** 12
- **Data type:** Tabular CSV with Netflix title metadata.

### Target users
- Data analysts reviewing content catalogs.
- Data science interviewers assessing EDA skills.
- Students building portfolio projects.
- Business stakeholders who need catalog insights.

### Technologies used
- **Python**
- **Pandas**
- **Matplotlib**
- **CSV / Excel I/O**

### Features
- Missing-value filtering on critical business columns.
- Content type analysis.
- Rating distribution analysis.
- Movie duration conversion and histogram.
- Release-year trend analysis.
- Country distribution analysis.
- Comparison plots using subplots.

### Workflow
1. Load CSV into a Pandas DataFrame.
2. Remove rows with null values in critical columns.
3. Create aggregated views using `value_counts()` and `groupby()`.
4. Convert movie duration text to numeric minutes.
5. Plot charts with Matplotlib.
6. Save charts as PNG files.
7. Display a subset of charts using `plt.show()`.

### Architecture
- **Input layer:** `netflix_database.csv`
- **Processing layer:** Pandas cleaning and aggregation in `main.py`
- **Visualization layer:** Matplotlib chart generation
- **Output layer:** PNG chart files and optional Excel export (commented)

### Real-world applications
- Catalog content analysis.
- Media analytics.
- Recommendation-system feature exploration.
- Executive reporting for content strategy.

### Interview Tips
- Emphasize that this is a **data analysis and visualization pipeline**, not a machine-learning system.
- Mention the dataset size reduction from 7,945 to 4,702 rows as a concrete cleaning outcome.

### Common Mistakes
- Claiming the project uses advanced ML when it does not.
- Saying the project has a notebook or README when none was present.

### Possible Follow-up Questions
- Why did you drop rows instead of imputing missing values?
- Why is `duration` converted only for Movies?

### Summary
- The project is a straightforward Netflix content EDA workflow built in Python using Pandas and Matplotlib.

### Revision Notes
- The script saves six PNG visualizations and can optionally export a cleaned Excel file, though that export is currently commented out.

---

## 2. Tech Stack

> **Note:** Only packages directly visible in `main.py` were confirmed. No `requirements.txt` was present, so any broader package list could not be verified.

| Technology | Purpose | Why Used | Advantages | Limitations | Alternatives | Interview Explanation |
|---|---|---|---|---|---|---|
| Python | Main programming language | Data wrangling and plotting | Readable, flexible, widely used | Slower than compiled languages for very large data | R, SQL, Scala | “Python is used for end-to-end EDA and visualization.” |
| Pandas | DataFrame operations | Load, clean, filter, aggregate CSV data | Fast for tabular analysis, expressive API | Memory-heavy for very large datasets | Polars, Dask, SQL | “Pandas simplifies cleaning and aggregation of structured data.” |
| Matplotlib | Static charts | Build bar, pie, histogram, scatter, line, and subplot visuals | Mature, customizable, widely recognized | Less interactive than Plotly | Seaborn, Plotly | “Matplotlib is used to create publication-ready static charts.” |
| CSV file format | Raw dataset storage | Source data input | Portable and simple | No schema enforcement | Parquet, SQL table | “CSV is a common lightweight format for tabular data.” |
| Excel output (`.xlsx`) | Optional cleaned export | Save cleaned data for manual review | Easy for business users | Not ideal for large-scale pipelines | CSV, Parquet | “Excel export is useful for stakeholder sharing.” |

### Library-by-library explanation

#### Python
- **Purpose:** Orchestrates reading, cleaning, analysis, and chart generation.
- **Why used:** It is the fastest way to write a small analytics pipeline.
- **Advantages:** Easy to read, easy to extend, and interview-friendly.
- **Limitations:** Not the best choice for massive data without scaling tools.
- **Interview explanation:** Use Python when you want readable EDA code and broad library support.

#### Pandas
- **Purpose:** Loads `netflix_database.csv` and performs missing-value filtering, grouping, sorting, counting, and type conversion.
- **Why used:** The project is entirely tabular analysis.
- **Advantages:** Simple syntax such as `dropna()`, `value_counts()`, `groupby()`, and vectorized string methods.
- **Limitations:** Can be memory-intensive if the dataset becomes huge.
- **Alternatives:** Polars for performance, SQL for relational querying.
- **Interview explanation:** Pandas is ideal for cleaning and summarizing structured datasets.

#### Matplotlib
- **Purpose:** Creates and saves all charts.
- **Why used:** Gives direct control over chart layout, titles, labels, and file export.
- **Advantages:** Stable, flexible, and easy to customize.
- **Limitations:** More verbose than newer plotting libraries.
- **Alternatives:** Seaborn for styling, Plotly for interactivity.
- **Interview explanation:** Matplotlib is used to transform aggregated data into visual insights.

### Interview Tips
- Be ready to explain **why Matplotlib instead of Plotly**: the project uses static saved charts.
- Mention that the code imports only `matplotlib.pyplot` and `pandas`, so the stack is intentionally lightweight.

### Common Mistakes
- Claiming NumPy is used in the code when it is not imported or referenced.
- Claiming advanced database tools or APIs are used when they are not present.

### Possible Follow-up Questions
- Why is Pandas suitable for this dataset size?
- What would you use if the dataset were 100x larger?

### Summary
- The confirmed tech stack is simple and effective: Python + Pandas + Matplotlib.

### Revision Notes
- No dependency manifest was present, so only confirmed libraries are documented here.

---

## 3. Folder Structure

### Observed structure
- `main.py`
- `netflix_database.csv`
- `netflix_clean_database.xlsx`
- `tempCodeRunnerFile.py`
- Generated PNG files

### Purpose of each file
| File | Why it exists | Connection to project |
|---|---|---|
| `main.py` | Main analysis script | Loads CSV, cleans data, produces charts |
| `netflix_database.csv` | Raw dataset | Source input for analysis |
| `netflix_clean_database.xlsx` | Cleaned output snapshot | Likely intended for saving cleaned data; export line is commented out **(Inferred from code)** |
| `tempCodeRunnerFile.py` | Temporary editor-generated file | Contains duplicated/commented code; not part of the core workflow |
| `*.png` files | Visualization outputs | Saved by `plt.savefig()` |

### Mermaid folder diagram
```mermaid
flowchart TD
    A[Project Folder: Project_Netflix_Data_Analysis] --> B[main.py]
    A --> C[netflix_database.csv]
    A --> D[netflix_clean_database.xlsx]
    A --> E[tempCodeRunnerFile.py]
    A --> F[PNG Charts]

    B --> G[Load CSV with pandas]
    B --> H[Clean data with dropna]
    B --> I[Analyze counts and groupings]
    B --> J[Create charts with matplotlib]
    J --> F
    C --> G
```

### How files connect
- `main.py` reads `netflix_database.csv`.
- The script transforms the dataset and generates chart files.
- The workbook `netflix_clean_database.xlsx` is not created by the currently active code because the export line is commented out.

### Interview Tips
- Mention that this is a **single-script analytics project**, not a multi-module application.

### Common Mistakes
- Saying there is a notebook or README when none exists in the folder.
- Overstating the role of `tempCodeRunnerFile.py`; it is not part of the business logic.

### Possible Follow-up Questions
- Why keep a temporary runner file in the project folder?
- How would you reorganize the project for maintainability?

### Summary
- The project is minimalistic: one analysis script, one dataset, and chart outputs.

### Revision Notes
- The current folder structure is simple enough to explain in under 30 seconds during interviews.

---

## 4. Dataset & Database

### Dataset description
- **Dataset name:** Netflix titles metadata CSV
- **Rows:** 7,945 raw, 4,702 after filtering required fields
- **Columns:** 12
- **Duplicates:** 0 raw duplicates, 0 clean duplicates

### Columns and business meaning
| Column | Data type | Meaning |
|---|---|---|
| `show_id` | object | Unique title identifier |
| `type` | object | Movie or TV Show |
| `title` | object | Title name |
| `director` | object | Director name |
| `cast` | object | Main cast list |
| `country` | object | Country of production |
| `date_added` | object | Date added to Netflix |
| `release_year` | int64 | Title release year |
| `rating` | object | Content rating |
| `duration` | object | Runtime or season count |
| `listed_in` | object | Genre/category |
| `description` | object | Title summary |

### Missing values
| Column | Missing count |
|---|---:|
| `director` | 2,484 |
| `cast` | 734 |
| `country` | 800 |
| `date_added` | 9 |
| `rating` | 4 |
| `duration` | 3 |
| Others | 0 |

### Data relationships
- Each row represents one Netflix title.
- `type` determines how `duration` should be interpreted:
  - **Movie:** minutes
  - **TV Show:** seasons
- `listed_in` can be viewed as a genre tag.
- `country`, `rating`, and `release_year` support aggregation and trend analysis.

### Example records
- The project does not print row samples directly, but the structure implies titles such as movies and TV shows with director, cast, and metadata fields. **(Inferred from code)**

### Data quality observations
- The script removes rows missing critical business fields.
- There are no duplicates according to `df.duplicated().sum()`.
- The dataset has high categorical diversity:
  - **534 unique countries**
  - **14 unique ratings**
  - **318 unique genres**
  - **3,563 unique directors**
  - **4,582 unique cast values**

### Interview Tips
- Mention that the cleaning strategy prioritizes **analysis integrity over completeness**.
- Be ready to explain why dropping rows with missing core columns was acceptable here.

### Common Mistakes
- Confusing `duration` for a numeric field in all cases; it is mixed-format.
- Ignoring that `date_added` is stored as text, not as a parsed datetime.

### Possible Follow-up Questions
- Why not impute missing directors or country values?
- Would you parse `date_added` into a datetime type in a production pipeline?

### Summary
- The dataset is a structured Netflix content catalog with mostly categorical metadata and one numeric release-year field.

### Revision Notes
- The strongest data-quality fact for interviews is the drop from **7,945** to **4,702** rows after cleaning.

---

## 5. Code Walkthrough

### File: `main.py`

#### Imports
```python
import matplotlib.pyplot as plt
import pandas as pd
```
- **Purpose:** Load plotting and tabular data libraries.
- **Output:** Makes `plt` and `pd` available.
- **Complexity:** Constant time to import conceptually, though library loading cost happens at runtime.

#### Load dataset
```python
df = pd.read_csv("netflix_database.csv")
```
- **Input:** CSV file path.
- **Output:** Pandas DataFrame.
- **Logic:** Reads all 12 columns into memory.
- **Edge case:** File path must be correct; the project initially had a broken nested path, which was fixed.

#### Drop missing critical rows
```python
df = df.dropna(subset=["show_id","type","title","director","cast","country","date_added","release_year","rating","duration","listed_in"])
```
- **Purpose:** Keep only records suitable for complete EDA.
- **Output:** Filtered DataFrame.
- **Logic:** Removes rows with nulls in required fields.
- **Time complexity:** $O(n)$
- **Space complexity:** $O(n)$ for the filtered frame.
- **Edge cases:** Titles with null director/cast/country are excluded.

#### Optional cleanup/export code
```python
#df.drop("description",axis=1,inplace=True)
#df.drop(columns=["description"],inplace=True)
# df.to_excel("netflix_clean_database.xlsx",index=False)
```
- **Purpose:** Shows intended export workflow.
- **Status:** Commented out, so not executed.
- **Inferred behavior:** A cleaned Excel export was likely intended.

#### Movie vs TV show counts
```python
type_counts = df["type"].value_counts()
```
- **Purpose:** Count title types.
- **Output:** Series indexed by type.
- **Complexity:** $O(n)$

#### Bar chart for content type
```python
plt.bar(type_counts.index, type_counts.values, color=["red","skyblue"])
```
- **Purpose:** Compare Movies and TV Shows.
- **Output:** Saved PNG chart.
- **Complexity:** $O(k)$ for plotting $k$ categories.

#### Rating distribution pie chart
```python
rating_counts = df["rating"].value_counts()
plt.pie(rating_counts.values, labels=rating_counts.index, autopct="%1.1f%%", startangle=90)
```
- **Purpose:** Visualize rating share.
- **Output:** Pie chart saved as PNG.
- **Complexity:** $O(k)$

#### Movie duration conversion
```python
movie_df = df[df["type"]=="Movie"].copy()
movie_df["duration_in_int"] = movie_df["duration"].str.replace(" min"," ").astype(int)
```
- **Purpose:** Convert runtime from text to numeric minutes.
- **Output:** New numeric column.
- **Logic:** Keeps only Movies because TV Shows use seasons.
- **Complexity:** $O(n)$
- **Edge case:** Non-standard duration strings would break `astype(int)`.

#### Histogram of movie durations
```python
plt.hist(movie_df["duration_in_int"], bins=20, color="skyblue", edgecolor="black")
```
- **Purpose:** Show runtime distribution.
- **Output:** PNG histogram.
- **Insight:** Average movie duration is about **102.55 minutes**.

#### Release-year scatter plot
```python
release_year = df["release_year"].value_counts().sort_index()
plt.scatter(release_year.index, release_year.values, color="red")
```
- **Purpose:** Display how content count changes by release year.
- **Output:** Scatter plot PNG.
- **Time complexity:** $O(n \log n)$ due to sorting.

#### Top-10 country bar chart
```python
country_counts = df["country"].value_counts().head(10)
plt.barh(country_counts.index, country_counts.values)
```
- **Purpose:** Show the leading producing countries.
- **Output:** Horizontal bar chart PNG.
- **Insight:** United States and India lead content contribution.

#### Release-year line subplots
```python
content_by_year = df.groupby(['release_year', 'type']).size().unstack().fillna(0)
```
- **Purpose:** Prepare movie and TV show counts per year.
- **Output:** Wide table with years as rows and content types as columns.
- **Complexity:** $O(n)$

```python
fig, ax = plt.subplots(1, 2, figsize=(12, 6))
```
- **Purpose:** Create side-by-side plots.
- **Output:** Two axes.

- **Logic:** Separate yearly trends for Movies and TV Shows.
- **Insight:** Helps compare growth patterns between content types.

### Execution flow
1. Read CSV.
2. Clean with `dropna()`.
3. Compute counts and distributions.
4. Convert movie duration to integers.
5. Generate six visualizations.
6. Save each chart.
7. Show selected charts.

### Interview Tips
- Explain why `.copy()` is used before mutating `movie_df`.
- Explain why `groupby(...).size()` is used instead of `count()` for yearly type counts.

### Common Mistakes
- Forgetting that `duration` is not numeric initially.
- Using `astype(int)` before cleaning text like `" min"`.

### Possible Follow-up Questions
- Why use `head(10)` for countries?
- Why do you call `fillna(0)` after `unstack()`?

### Summary
- `main.py` is the complete project engine: load, clean, analyze, visualize, and save.

### Revision Notes
- The script is compact, readable, and fully procedural.

---

## 6. Data Processing

### Cleaning steps actually used
1. **Load CSV** with `pd.read_csv()`.
2. **Drop missing critical rows** using `dropna(subset=...)`.
3. **Copy movie subset** for safe mutation.
4. **Convert duration text to integer minutes** for movies.
5. **Sort release years** with `sort_index()`.
6. **Group by year and type** for comparison charts.

### Why each step was needed
| Step | Reason |
|---|---|
| `dropna(subset=...)` | Ensures key metadata is present for reliable analysis |
| `movie_df = ... .copy()` | Prevents chained-assignment issues |
| `str.replace(" min", " ")` | Converts text runtime to numeric format |
| `astype(int)` | Enables histogram analysis |
| `value_counts()` | Finds distribution of categories |
| `groupby(...).size()` | Counts titles by year and type |
| `unstack().fillna(0)` | Reshapes data for subplot comparison |

### Missing values handling
- The code uses **row removal**, not imputation.
- This is appropriate when the missingness affects key descriptive fields.

### Duplicate removal
- The code does **not explicitly remove duplicates**, but the dataset contains **0 duplicates** in both raw and cleaned states.

### Type conversion
- `duration` is converted to numeric only for Movie rows.
- `release_year` already arrives as `int64`.

### Filtering
- Movie-specific filtering is used to interpret duration correctly.
- Top-10 country filtering is used for readability.

### Feature engineering
- `duration_in_int` is the main engineered feature.
- It transforms text duration into a numeric variable for plotting.

### Interview Tips
- Point out that cleaning is purpose-driven: only fields required for analysis are kept.

### Common Mistakes
- Assuming TV Show durations are in minutes.
- Forgetting that the cleaning strategy changes the sample size.

### Possible Follow-up Questions
- Why not parse `date_added` into a datetime column?
- What would you do if missing values were concentrated in one country?

### Summary
- The preprocessing is simple but effective and directly supports the visualizations.

### Revision Notes
- The project’s main engineered feature is movie runtime in minutes.

---

## 7. NumPy, Pandas & Matplotlib

### NumPy
- **Not used in code.**
- If asked in an interview:
  - You can say NumPy was **not necessary** for this project because the workflow is fully handled by Pandas and Matplotlib.

### Pandas concepts actually used

| API | Syntax | Purpose | Return | Complexity | Real-world usage |
|---|---|---|---|---|---|
| `read_csv()` | `pd.read_csv(path)` | Load CSV into DataFrame | DataFrame | $O(n)$ | Read tabular datasets |
| `dropna()` | `df.dropna(subset=[...])` | Remove incomplete rows | DataFrame | $O(n)$ | Data cleaning |
| `value_counts()` | `series.value_counts()` | Count category frequency | Series | $O(n)$ | Category distributions |
| `groupby()` | `df.groupby([...])` | Aggregate by keys | GroupBy object | $O(n)$ | Trend analysis |
| `size()` | `group.size()` | Count rows per group | Series | $O(n)$ | Group-level frequencies |
| `unstack()` | `series.unstack()` | Pivot groups to columns | DataFrame | $O(k)$ | Plot-ready reshaping |
| `fillna()` | `df.fillna(0)` | Replace missing values | DataFrame | $O(n)$ | Handling sparse grouped outputs |
| `sort_index()` | `series.sort_index()` | Sort by index/year | Series | $O(n \log n)$ | Trend plots |
| `.str.replace()` | `series.str.replace(...)` | Text cleanup | Series | $O(n)$ | String normalization |
| `astype(int)` | `series.astype(int)` | Convert to integers | Series | $O(n)$ | Numeric analysis |
| `.copy()` | `df.copy()` | Avoid view mutation issues | DataFrame | $O(n)$ | Safe slicing |

### Matplotlib concepts actually used

| API | Syntax | Purpose | Return | Complexity | Real-world usage |
|---|---|---|---|---|---|
| `figure()` | `plt.figure(figsize=(...))` | Create canvas | Figure | Constant | Chart sizing |
| `bar()` | `plt.bar(x, y)` | Vertical bar chart | Bars | $O(k)$ | Category comparison |
| `barh()` | `plt.barh(y, x)` | Horizontal bar chart | Bars | $O(k)$ | Ranked labels |
| `pie()` | `plt.pie(...)` | Share visualization | Wedges | $O(k)$ | Percentage breakdown |
| `hist()` | `plt.hist(...)` | Distribution plot | Histogram | $O(n)$ | Numeric spread |
| `scatter()` | `plt.scatter(...)` | Relationship/trend plot | Scatter points | $O(n)$ | Yearly trend visuals |
| `plot()` | `ax.plot(...)` | Line chart | Line | $O(n)$ | Time-series trend |
| `subplots()` | `plt.subplots(...)` | Multiple plots | Figure/Axes | Constant | Side-by-side comparisons |
| `title/xlabel/ylabel` | `set_title()` etc. | Label charts | None | Constant | Clarity |
| `tight_layout()` | `plt.tight_layout()` | Improve spacing | None | Constant | Presentation |
| `savefig()` | `plt.savefig(path)` | Export chart | None | Depends on image size | Save outputs |
| `show()` | `plt.show()` | Render chart | None | Constant | View results |

### Interview explanation
- Pandas is the data-wrangling engine.
- Matplotlib turns summary statistics into shareable visuals.
- NumPy is unnecessary here because no vector-heavy numeric algorithm is required.

### Interview Tips
- Explain **why no Seaborn**: the project is intentionally minimal and fully possible with Matplotlib.

### Common Mistakes
- Claiming NumPy was used when it was not.
- Not being able to explain the return types of `groupby().size()` or `value_counts()`.

### Possible Follow-up Questions
- Why use `unstack()` after `groupby()`?
- What does `tight_layout()` fix?

### Summary
- The core APIs are Pandas counting/reshaping methods and Matplotlib chart primitives.

### Revision Notes
- If asked about performance, mention that the code is vectorized where possible.

---

## 8. EDA & Visualizations

### 1) Movies vs TV Shows bar chart
- **Business question:** Is the catalog movie-heavy or show-heavy?
- **Logic:** Count rows by `type`.
- **Insight:** Movies dominate the cleaned dataset: **4,560 vs 142**.
- **Why this chart:** Bar charts are best for category comparison.
- **Alternatives:** Pie chart or stacked bar.
- **Business conclusion:** Netflix’s catalog in this dataset is heavily skewed toward movies.

### 2) Ratings pie chart
- **Business question:** Which ratings dominate the catalog?
- **Logic:** Count titles by `rating`.
- **Insight:** **TV-MA** is the most frequent rating, followed by **TV-14**.
- **Why this chart:** Pie charts highlight proportional share.
- **Alternatives:** Horizontal bar chart would be easier to compare exact counts.
- **Business conclusion:** The catalog is adult-leaning and family ratings are less common.

### 3) Movie duration histogram
- **Business question:** What runtime range is most common for movies?
- **Logic:** Extract minutes from `duration`, then histogram the numeric runtime.
- **Insight:** Average movie runtime is about **102.55 minutes**, with range **8 to 253**.
- **Why this chart:** Histograms show distribution shape.
- **Alternatives:** Boxplot.
- **Business conclusion:** Most movies cluster around standard feature-film lengths.

### 4) Release-year scatter plot
- **Business question:** How has content volume changed over time?
- **Logic:** Count titles by `release_year` and plot counts.
- **Insight:** The dataset spans **1945 to 2021** and shows modern-era clustering.
- **Why this chart:** Scatter is adequate for point-based yearly counts.
- **Alternatives:** Line chart or bar chart.
- **Business conclusion:** The content library is far more concentrated in recent decades.

### 5) Top-10 countries horizontal bar chart
- **Business question:** Which countries contribute the most titles?
- **Logic:** Count country frequency and select top 10.
- **Insight:** **United States** and **India** dominate the dataset.
- **Why this chart:** Horizontal bars improve label readability.
- **Alternatives:** Treemap or vertical bars.
- **Business conclusion:** Content production is concentrated in a small set of countries.

### 6) Movies vs TV Shows over years subplot
- **Business question:** How do Movies and TV Shows trend separately over time?
- **Logic:** Group by year and type, then plot both series in separate panels.
- **Insight:** Allows comparison of release patterns by format.
- **Why this chart:** Side-by-side subplots make category-specific trends easier to read.
- **Alternatives:** Single line chart with two series.
- **Business conclusion:** The catalog evolution can be compared by format rather than as a combined count.

### Interview Tips
- Be able to defend **chart choice** for each insight.
- Mention that charts are saved to disk for reporting and portfolio use.

### Common Mistakes
- Calling the scatter plot a time-series chart without explaining the aggregation.
- Describing pie charts as ideal for precise comparisons—they are not.

### Possible Follow-up Questions
- Which chart would you redesign for better readability?
- Why did you use the top 10 countries instead of all countries?

### Summary
- The EDA focuses on content mix, ratings, runtime, year trends, and country distribution.

### Revision Notes
- The strongest insight is the dominance of Movies and the TV-MA rating.

---

## 9. Complete Project Flow

```mermaid
flowchart TD
    A[Run main.py] --> B[Read netflix_database.csv]
    B --> C[Drop rows with missing critical fields]
    C --> D[Compute counts and grouped summaries]
    D --> E[Convert movie duration to numeric minutes]
    E --> F[Build charts with Matplotlib]
    F --> G[Save PNG outputs]
    F --> H[Display selected charts]
    G --> I[Portfolio / report ready]
```

### Execution flow in words
- The script starts with data ingestion.
- Cleaning happens immediately so all downstream analysis uses the filtered DataFrame.
- Aggregations are computed using Pandas.
- Runtime conversion is done only for movies.
- Six charts are produced and saved.

### Interview Tips
- Describe the pipeline as **extract → clean → analyze → visualize → export**.

### Common Mistakes
- Forgetting that the cleaning step changes the sample used in every chart.

### Possible Follow-up Questions
- Where would you add validation checks?
- How would you automate this pipeline?

### Summary
- The flow is linear, transparent, and easy to explain.

### Revision Notes
- This project is ideal for demonstrating basic analytics engineering discipline.

---

## 10. Python Concepts Used

### Concepts actually used
- **Variables:** `df`, `type_counts`, `rating_counts`, `movie_df`, `release_year`, `country_counts`, `content_by_year`
- **Lists:** Used for `subset=[...]`, `color=[...]`, and axis creation.
- **Dictionaries:** Not explicitly used in code.
- **Conditions:** Boolean filtering like `df[df["type"] == "Movie"]`.
- **Loops:** Not used explicitly.
- **Functions:** No user-defined functions; only library functions.
- **File handling:** CSV read and PNG save operations.
- **Modules:** `pandas`, `matplotlib.pyplot`
- **OOP:** Not explicitly used by the author, though Matplotlib internally uses object-oriented figure/axes structures.
- **Advanced concepts:** Method chaining, vectorized string operations, and grouping/reshaping.

### Interview Tips
- Tell the interviewer that the project is procedural, not class-based.

### Common Mistakes
- Claiming OOP design where none exists.
- Claiming loops are used because they are not.

### Possible Follow-up Questions
- Why is vectorized Pandas code preferred over Python loops here?
- What is the benefit of `.copy()`?

### Summary
- The Python usage is clean, simple, and focused on data manipulation.

### Revision Notes
- The project is a good example of beginner-to-intermediate Python analytics.

---

## 11. Performance & Scalability

### Time complexity highlights
- `read_csv`: roughly $O(n)$
- `dropna`: roughly $O(n)$
- `value_counts`: roughly $O(n)$
- `groupby().size()`: roughly $O(n)$
- `sort_index`: roughly $O(n \log n)$
- Chart rendering: depends on number of plotted categories/points

### Space complexity highlights
- The DataFrame stores the full dataset in memory.
- Creating `movie_df` and grouped outputs adds intermediate memory usage.

### Performance optimizations already present
- Use of Pandas vectorized operations rather than Python loops.
- Filtering to top 10 countries reduces plot clutter.
- `.copy()` avoids ambiguous chained assignment behavior.

### Memory optimization ideas
- Drop unused columns like `description` if not needed.
- Convert categorical-like columns to `category` dtype for large datasets.
- Parse `date_added` only if needed.
- Save output as Parquet instead of Excel for scalable workflows.

### Scaling for very large datasets
- Use **chunked CSV reading**.
- Move analysis to **SQL** or **DuckDB**.
- Use **Polars** or **Dask** for larger-than-memory processing.
- Write intermediate outputs to columnar formats.
- Split analysis into reusable functions.

### Suggested improvements
- Add logging.
- Parameterize file paths.
- Parse `date_added` into datetime.
- Save charts to a dedicated `outputs/` folder.
- Add unit tests for cleaning logic.

### Interview Tips
- Say that this project is optimized for clarity, not big-data scale.

### Common Mistakes
- Overclaiming that the project is production-grade for large-scale pipelines.

### Possible Follow-up Questions
- How would you refactor this for a 10-million-row dataset?
- Where would you use caching or batching?

### Summary
- The current implementation is efficient for a small-to-medium CSV analytics workflow.

### Revision Notes
- The biggest scalability limitation is in-memory Pandas processing.

---

## 12. Common Bugs & Debugging

### Bugs encountered or implied by the code
- **Wrong CSV path**: `main.py` originally pointed to `Project_Netflix_Data_Analysis/netflix_database.csv`, which failed when run from the project root.
- **Chained assignment risk**: avoided with `.copy()` for movie filtering.
- **Duration parsing issue**: numeric conversion only works after removing the `" min"` suffix.

### Debugging techniques used
- Read the script and traced file paths.
- Verified current working directory.
- Confirmed actual file names in the folder.
- Ran the dataset metrics directly from the terminal.
- Validated that the corrected path matched the project root.

### Practical debugging advice
- Always check relative paths when file reading fails.
- Test assumptions on a small subset before writing charts.
- Inspect missing-value counts before choosing a cleaning strategy.

### Interview Tips
- Mention the real bug fix: correcting the CSV path.

### Common Mistakes
- Assuming chart errors always come from Matplotlib; sometimes the problem is upstream data loading.

### Possible Follow-up Questions
- How would you make the script robust across machines?
- What would you log if this were part of a scheduled job?

### Summary
- The main debugging lesson is path correctness and safe data transformation.

### Revision Notes
- The project demonstrates practical troubleshooting with minimal tooling.

---

## 13. Deployment (if implemented)

### Current status
- **No deployment was implemented** in the workspace.

### How it could be deployed professionally
- Turn `main.py` into a reusable module.
- Expose the workflow through a **Streamlit** dashboard or **Flask/FastAPI** endpoint.
- Save outputs to a persistent storage location.
- Containerize with **Docker**.
- Add a scheduler if the CSV is updated regularly.

### Professional deployment idea
- Input: uploaded CSV
- Processing: cleaning + aggregation pipeline
- Output: charts + summary metrics + downloadable cleaned file

### Interview Tips
- Make clear that the current project is an offline analytics script, not a deployed app.

### Common Mistakes
- Claiming deployment without evidence.

### Possible Follow-up Questions
- What would the API endpoints look like?
- How would you let users upload their own dataset?

### Summary
- Deployment is not implemented, but the project is easy to productionize.

### Revision Notes
- A dashboard would be the most natural next step.

---

## 14. Resume & Project Explanation

### 30-second explanation
- I built a Python-based Netflix data analysis project that cleans a 7,945-row CSV into 4,702 usable records and uses Pandas and Matplotlib to explore content type, ratings, runtime, release trends, and country distribution.

### 2-minute explanation
- This project loads a Netflix titles dataset into Pandas, removes rows missing critical business fields, and analyzes catalog patterns through frequency counts and grouped summaries. I engineered a numeric movie-duration field, then created six Matplotlib visualizations, including type comparison, ratings distribution, duration histogram, yearly release trends, country ranking, and side-by-side movie vs TV show plots. The final output is a cleaner dataset and a set of charts that summarize content mix and business-relevant insights.

### 5-minute explanation
- The project is a compact EDA pipeline built in Python using Pandas and Matplotlib. It starts by loading a Netflix metadata CSV with 7,945 rows and 12 columns. I filtered out rows with missing critical fields such as director, cast, country, rating, and duration, leaving 4,702 analysis-ready records. From there, I computed content-type counts, rating distributions, and country rankings, and I converted movie runtime text into numeric minutes to study duration patterns. I also grouped the data by release year and content type to compare how Movies and TV Shows evolved over time. The results were visualized in six saved PNG charts, which makes the project useful for interview discussions, portfolio presentation, and business insight generation.

### Interview Tips
- Always anchor your explanation to the numbers: **7,945 raw rows**, **4,702 cleaned rows**, **6 charts**.

### Common Mistakes
- Describing features not in the code, such as dashboards or machine learning.

### Possible Follow-up Questions
- Why did you choose those specific charts?
- What would you improve next?

### Summary
- This project is best described as a focused EDA and visualization pipeline.

### Revision Notes
- Keep your pitch short, factual, and metric-driven.

---

## 15. Interview Questions

> Below are project-specific questions with concise ideal answers. Use them as flashcards.

| # | Question | Ideal Answer | Why interviewer asks it | Common mistakes | Possible follow-up questions |
|---:|---|---|---|---|---|
| 1 | What does the project do? | It cleans and analyzes a Netflix catalog CSV using Pandas and Matplotlib, then generates charts for content type, ratings, runtime, country, and release trends. | Tests project understanding | Overstating scope | Why those charts? |
| 2 | What was the raw dataset size? | 7,945 rows and 12 columns. | Checks metric recall | Guessing without evidence | How many rows remained after cleaning? |
| 3 | How many rows remained after cleaning? | 4,702 rows after dropping missing critical fields. | Checks cleaning impact | Saying all nulls were removed from every column | Why did you drop rows? |
| 4 | Why did you remove missing rows instead of imputing? | The missing fields were critical metadata for analysis, so dropping kept the EDA reliable. | Evaluates reasoning | Claiming imputation would always be better | Which columns were most incomplete? |
| 5 | Which columns were used in `dropna()`? | show_id, type, title, director, cast, country, date_added, release_year, rating, duration, listed_in. | Checks code accuracy | Forgetting one or two columns | Why not include description? |
| 6 | Did the dataset contain duplicates? | No, raw and cleaned duplicates were both zero. | Checks data quality analysis | Assuming duplicates exist | How would you remove them if present? |
| 7 | Why is `duration` converted only for Movies? | TV Shows use seasons, so minute conversion applies only to Movie rows. | Checks domain reasoning | Converting all durations blindly | How would you handle TV Shows separately? |
| 8 | What engineered feature did you create? | `duration_in_int`, the numeric movie runtime in minutes. | Checks feature engineering | Saying there were many engineered features | Why was it needed? |
| 9 | Which rating was most common? | TV-MA was the most common rating. | Checks insight recall | Saying PG or TV-14 without evidence | What does that imply? |
| 10 | Which countries were top contributors? | The United States and India were the top contributors. | Checks trend recall | Listing too many countries | Why use top 10 only? |
| 11 | What chart showed runtime distribution? | A histogram of movie durations. | Checks chart-to-question mapping | Using a pie chart answer | Why histogram instead of boxplot? |
| 12 | Why use a pie chart for ratings? | It shows the share of each rating category clearly. | Tests visualization reasoning | Using pie as if it were always superior | What would be a better alternative? |
| 13 | Why use a horizontal bar chart for countries? | Country names can be long, so horizontal bars improve readability. | Tests chart choice | Ignoring label readability | Why not use a map? |
| 14 | What does `value_counts()` do? | It counts the frequency of each unique value in a Series. | Tests Pandas basics | Confusing with `groupby()` | What does it return? |
| 15 | What does `groupby().size()` do? | It counts rows in each group. | Tests aggregation knowledge | Using `count()` explanation incorrectly | Why not use `count()`? |
| 16 | Why use `unstack()`? | It reshapes grouped data so Movies and TV Shows become separate columns for plotting. | Tests reshaping understanding | Not knowing the pivot effect | What does `fillna(0)` do after that? |
| 17 | Why use `.copy()` on `movie_df`? | To avoid chained-assignment warnings and safely add a new column. | Tests Pandas best practices | Ignoring view vs copy issues | What is chained assignment? |
| 18 | What is the average movie duration? | About 102.55 minutes. | Checks quantitative recall | Guessing based on intuition | What’s the min and max? |
| 19 | What is the release-year range? | 1945 to 2021. | Checks data exploration | Mistaking addition date for release year | What does that suggest about the catalog? |
| 20 | Why is `plt.tight_layout()` used? | It prevents overlapping labels and improves chart spacing. | Tests Matplotlib basics | Saying it changes data | When would it not be enough? |
| 21 | What does `plt.savefig()` do? | It exports the chart to a PNG file. | Checks output understanding | Saying it displays the chart | Why is that useful? |
| 22 | Why did you save charts as PNG? | PNG is a portable image format suitable for reports and portfolios. | Evaluates practical reasoning | Saying PNG is the only option | What about SVG or PDF? |
| 23 | Is NumPy used in the project? | No, the code only imports Pandas and Matplotlib. | Checks honesty and accuracy | Claiming NumPy because it sounds advanced | Would you add NumPy here? |
| 24 | Is OOP used? | Not explicitly; the script is procedural. | Checks code structure understanding | Inventing classes/functions | How would you refactor it? |
| 25 | What is the project’s architecture? | Input CSV → Pandas cleaning/analysis → Matplotlib charts → saved PNG outputs. | Tests system thinking | Overcomplicating it | How would you add a dashboard? |
| 26 | What is the main business problem? | Understanding Netflix content distribution and trends across type, rating, runtime, release year, and geography. | Checks business framing | Being too generic | Who benefits from these insights? |
| 27 | Why is this project useful in the real world? | It helps content, product, and analytics teams understand catalog composition and audience-relevant patterns. | Business relevance | Staying too technical | What decisions could it inform? |
| 28 | What would you improve next? | Parse dates, modularize code, add tests, save outputs to folders, and maybe create an interactive dashboard. | Checks maturity | Saying “nothing” | What would you prioritize first? |
| 29 | What is the main limitation of the project? | It is a simple in-memory Pandas workflow, so it may not scale for very large datasets. | Tests critical thinking | Pretending there are no limitations | How would you scale it? |
| 30 | What is the effect of `dropna(subset=...)`? | It removes rows missing required analysis fields. | Checks method understanding | Confusing subset with full-column removal | Why are those fields critical? |
| 31 | Why does the project use `head(10)` for countries? | To keep the chart readable and focused on the most significant categories. | Tests presentation reasoning | Saying top 10 is mandatory | What happens if you show all countries? |
| 32 | Why sort release year index? | So the year trend is displayed in chronological order. | Checks time-series thinking | Ignoring order | What would happen without sorting? |
| 33 | What does the scatter plot show? | The number of titles per release year. | Checks visualization interpretation | Confusing scatter with correlation | Why not use a line chart? |
| 34 | What does the subplots chart compare? | Movies and TV Shows released per year side by side. | Checks chart purpose | Saying it compares countries | Why use two panels? |
| 35 | What would you do if `duration` had inconsistent text? | Normalize the strings first, then safely parse minutes or handle malformed rows. | Checks robustness | Ignoring invalid formats | How would you validate it? |
| 36 | Why is `date_added` still an object type? | The code never parsed it into datetime; it was not needed for the current charts. | Checks awareness of unused fields | Claiming it is datetime already | Would parsing it help? |
| 37 | What insights did you derive from the chart set? | Movies dominate, TV-MA is the leading rating, runtime centers near 102 minutes, and US/India contribute most content. | Checks insight synthesis | Listing charts without conclusions | Which insight is strongest? |
| 38 | Could the project be made production-ready? | Yes, by modularizing, adding validation, tests, logging, and optional dashboard/API deployment. | Tests engineering maturity | Saying it is already production-ready | What would the folder structure look like? |
| 39 | Why use Pandas instead of pure Python? | Pandas is faster and more expressive for tabular aggregation and cleaning. | Evaluates tool choice | Saying Python loops are easier | What vectorized operations did you use? |
| 40 | Why use Matplotlib instead of Plotly? | The project only needs static saved charts, so Matplotlib is sufficient and simple. | Evaluates visualization choice | Claiming Plotly is always better | When would Plotly be preferable? |

### Interview Tips
- Focus on **metrics**, **logic**, and **business meaning**.
- If you don’t remember an exact count, say **“inferred from code”** only where appropriate.

### Common Mistakes
- Memorizing only chart names without understanding what question each chart answers.
- Forgetting that `main.py` is procedural and compact.

### Possible Follow-up Questions
- Which question would you answer with a different chart today?
- How would you redesign the project for interactivity?

### Summary
- The interview set should test both Pandas basics and business interpretation.

### Revision Notes
- Use the raw numbers: **7,945 → 4,702**, **4,560 Movies**, **142 TV Shows**, **TV-MA**, **United States**, **India**.

---

## 16. Quick Revision Cheat Sheet

### Architecture
- **Input:** `netflix_database.csv`
- **Process:** Pandas cleaning and aggregation
- **Output:** PNG charts and optional Excel export

### Workflow
1. Load CSV
2. Drop missing critical rows
3. Aggregate categories
4. Convert movie duration
5. Plot charts
6. Save outputs

### Dataset
- **Rows:** 7,945 raw / 4,702 cleaned
- **Columns:** 12
- **Duplicates:** 0
- **Date range:** 1945–2021 release years

### Cleaning
- Used `dropna(subset=...)`
- No duplicate removal required
- Parsed movie duration text into integers

### EDA
- Type counts
- Rating counts
- Runtime distribution
- Release-year trend
- Top countries
- Movies vs TV Shows comparison

### Visualizations
- Bar chart: type comparison
- Pie chart: ratings share
- Histogram: movie durations
- Scatter plot: release-year counts
- Horizontal bar chart: country ranking
- Subplots: Movies vs TV Shows over time

### Important libraries
- **Pandas:** `read_csv`, `dropna`, `value_counts`, `groupby`, `size`, `unstack`, `fillna`, `sort_index`, `astype`
- **Matplotlib:** `figure`, `bar`, `pie`, `hist`, `scatter`, `plot`, `subplots`, `savefig`, `show`

### Important functions / methods
- `pd.read_csv()`
- `DataFrame.dropna()`
- `Series.value_counts()`
- `DataFrame.groupby()`
- `GroupBy.size()`
- `Series.str.replace()`
- `Series.astype()`
- `plt.savefig()`

### Key business insights
- Movies dominate the catalog.
- TV-MA is the most common rating.
- United States and India are the largest content sources.
- Average movie runtime is about 102.55 minutes.
- Release years span 1945 to 2021.

### Frequently asked interview questions
- Why did you drop missing rows?
- Why is `duration` converted only for Movies?
- What insight did the rating chart reveal?
- How would you scale this project?
- What would you improve next?

### Summary
- This is a clean, interview-friendly EDA project with a simple but solid analytics pipeline.

### Revision Notes
- Keep your explanation grounded in the actual code, not imagined features.

---

## Final Summary
- This handbook documents the project exactly as present in the workspace.
- It is based on the confirmed Python script, dataset metrics, and generated chart files.
- Missing artifacts such as `README.md`, `requirements.txt`, and notebooks were not present and therefore not described as existing project components.

> **Best one-line interview pitch:**
> *Built a Python-based Netflix EDA project that cleaned 7,945 raw records into 4,702 analysis-ready rows and generated six Matplotlib visualizations to reveal catalog mix, ratings, runtime, release trends, and country distribution.*
