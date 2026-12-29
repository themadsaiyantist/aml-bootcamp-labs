# Machine Learning Bootcamp: lab code

The runnable lab solutions of the free [Machine Learning Bootcamp](https://themadsaiyantist.com), from what a terminal is to a monitored model in production. Every lesson, lab and solution is free to read on the site. Each folder here is one lab: its task, its solution, the data it reads, and the link back to the lesson that teaches it.

## Run a lab

```bash
python3.12 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cd m3/s1/l4/lab1
python distance_metrics.py
```

Every file ran on Python 3.12.8 with the pins in `requirements.txt` before it was published. A lab whose solution runs in a shell, or needs a server beside it, is on the site alone.

## License

The code is yours under MIT No Attribution, `LICENSE`: copy it into anything, with no notice to keep. The bootcamp's data files are under CC BY 4.0, as in [learn-machine-learning](https://github.com/themadsaiyantist/learn-machine-learning). The words of each task belong to the lessons on [the site](https://themadsaiyantist.com).

## Every lab

**Lesson 0.1.1, [How Code Runs - From Instructions to Running Processes](https://themadsaiyantist.com/curriculum/m0/s1/l1)**

- [Lab 1: Source Code vs. Instructions](m0/s1/l1/lab1/)
- [Lab 2: Who Am I, and Who Did I Start?](m0/s1/l1/lab2/)

**Lesson 0.1.2, [Memory vs Storage - Where Your Data Lives and What a Crash Destroys](https://themadsaiyantist.com/curriculum/m0/s1/l2)**

- [Lab 1: Forgets vs Remembers](m0/s1/l2/lab1/)
- [Lab 2: Saving Process State](m0/s1/l2/lab2/)

**Lesson 1.1.2, [The Core Data Types - Numbers, Text, Booleans, and Nothing](https://themadsaiyantist.com/curriculum/m1/s1/l2)**

- [Lab 1: Name That Number](m1/s1/l2/lab1/)

**Lesson 1.1.3, [Variables - Naming, Assignment, and Rebinding](https://themadsaiyantist.com/curriculum/m1/s1/l3)**

- [Lab 1: Names You May Write, and Names You May Not](m1/s1/l3/lab1/)

**Lesson 1.1.4, [Operators and Type Conversion - Making Values Interact](https://themadsaiyantist.com/curriculum/m1/s1/l4)**

- [Lab 1: Seven Operators and the Booleans They Answer](m1/s1/l4/lab1/)

**Lesson 1.3.1, [Defining and Calling Functions](https://themadsaiyantist.com/curriculum/m1/s3/l1)**

- [Lab 1: Define and Call](m1/s3/l1/lab1/)
- [Lab 2: Return Versus Print, Then Reuse](m1/s3/l1/lab2/)

**Lesson 1.3.2, [Arguments in Depth - Positional, Keyword, and Default](https://themadsaiyantist.com/curriculum/m1/s3/l2)**

- [Lab 1: Position, Then Name](m1/s3/l2/lab1/)
- [Lab 2: Defaults That Bend, and Mixed Calls](m1/s3/l2/lab2/)

**Lesson 1.3.3, [Scope, Side Effects, and Pure Functions](https://themadsaiyantist.com/curriculum/m1/s3/l3)**

- [Lab 1: Private Locals and the Change That Did Not Stick](m1/s3/l3/lab1/)
- [Lab 2: Pure Core, Documented Shell](m1/s3/l3/lab2/)

**Lesson 1.3.4, [Decomposition and Composition - Building With Functions](https://themadsaiyantist.com/curriculum/m1/s3/l4)**

- [Lab 1: Break It Apart and Name It Honestly](m1/s3/l4/lab1/)
- [Lab 2: Compose It Two Ways, Then Build a Pipeline](m1/s3/l4/lab2/)

**Lesson 1.4.1, [Lists - Ordered, Mutable Collections](https://themadsaiyantist.com/curriculum/m1/s4/l1)**

- [Lab 1: Build, Index, and Carve a Feature Vector](m1/s4/l1/lab1/)
- [Lab 2: Mutate a Prediction Log, and Keep the Original](m1/s4/l1/lab2/)

**Lesson 1.4.2, [Tuples, Immutability, and Unpacking](https://themadsaiyantist.com/curriculum/m1/s4/l2)**

- [Lab 1: Build Fixed Records, Then Try to Break One](m1/s4/l2/lab1/)
- [Lab 2: Unpack, Swap, and Return Several Values](m1/s4/l2/lab2/)

**Lesson 1.4.3, [Dictionaries and Sets - Lookup, Uniqueness, and Membership](https://themadsaiyantist.com/curriculum/m1/s4/l3)**

- [Lab 1: A Config, Two Ways to Look Up, and a Tally](m1/s4/l3/lab1/)
- [Lab 2: Dedup, Then Shared, Missing and Combined](m1/s4/l3/lab2/)

**Lesson 1.4.4, [Nesting, Comprehensions, and Choosing a Structure](https://themadsaiyantist.com/curriculum/m1/s4/l4)**

- [Lab 1: Navigate Nested Data, Then Compress the Loop](m1/s4/l4/lab1/)

**Lesson 1.5.1, [Working With Strings](https://themadsaiyantist.com/curriculum/m1/s5/l1)**

- [Lab 1: Normalize Labels, Then Split a Row Apart](m1/s5/l1/lab1/)
- [Lab 2: Report With f-strings, and the Method Call That Did Nothing](m1/s5/l1/lab2/)

**Lesson 1.5.2, [Reading and Writing Files Safely](https://themadsaiyantist.com/curriculum/m1/s5/l2)**

- [Lab 1: Write It, Append to It, Then Wipe It](m1/s5/l2/lab1/)
- [Lab 2: Read a File Line by Line, Then Write a Cleaned Copy](m1/s5/l2/lab2/)

**Lesson 1.5.3, [Parsing Structured Text - CSV and JSON](https://themadsaiyantist.com/curriculum/m1/s5/l3)**

- [Lab 1: Parse One Line, Then a Whole Headerless File](m1/s5/l3/lab1/)
- [Lab 2: Build a Typed Table, Then Round-Trip It Through JSON](m1/s5/l3/lab2/)

**Lesson 1.6.2, [Handling Exceptions - try, except, finally, raise](https://themadsaiyantist.com/curriculum/m1/s6/l2)**

- [Lab 1: Survive One Failure, Then Tell Two Apart](m1/s6/l2/lab1/)
- [Lab 2: Cleanup That Always Runs, and an Error You Raise Yourself](m1/s6/l2/lab2/)

**Lesson 1.6.3, [Defensive Code and Systematic Debugging](https://themadsaiyantist.com/curriculum/m1/s6/l3)**

- [Lab 1: Guard the Door, Assert the Invariant, Fail Early](m1/s6/l3/lab1/)
- [Lab 2: Isolate a Bug, Then Look at the Actual Values](m1/s6/l3/lab2/)

**Lesson 1.7.2, [The Standard Library, the Main Guard, and Entry Points](https://themadsaiyantist.com/curriculum/m1/s7/l2)**

- [Lab 1: Four Modules, No Loops of Your Own](m1/s7/l2/lab1/)

**Lesson 1.8.1, [Classes, Objects, and Methods](https://themadsaiyantist.com/curriculum/m1/s8/l1)**

- [Lab 1: Two Points, and Proving They Are Two](m1/s8/l1/lab1/)
- [Lab 2: A Counter, an Accumulator, and the Call Underneath](m1/s8/l1/lab2/)

**Lesson 1.8.2, [Instance vs Class Data, Representation, and Encapsulation](https://themadsaiyantist.com/curriculum/m1/s8/l2)**

- [Lab 1: A Shared Default, a Per-Instance Override, and the Leak Between Them](m1/s8/l2/lab1/)
- [Lab 2: An Object That Describes Itself, and One That Protects Itself](m1/s8/l2/lab2/)

**Lesson 1.8.3, [Inheritance, Overriding, and Composition](https://themadsaiyantist.com/curriculum/m1/s8/l3)**

- [Lab 1: A Specialized Shape, Then One Call Over Three Types](m1/s8/l3/lab1/)

**Lesson 2.1.1, [SQLite - Your First Query, Filtering and Ordering](https://themadsaiyantist.com/curriculum/m2/s1/l1)**

- [Lab 1: A Valuations Table](m2/s1/l1/lab1/)
- [Lab 2: Filtering and Ordering the Listings](m2/s1/l1/lab2/)

**Lesson 2.1.2, [Joins](https://themadsaiyantist.com/curriculum/m2/s1/l2)**

- [Lab 1: Parks and Noise for Every Listing](m2/s1/l2/lab1/)
- [Lab 2: Schools, Counted Before They Are Trusted](m2/s1/l2/lab2/)

**Lesson 2.1.3, [Aggregation - GROUP BY and CTEs](https://themadsaiyantist.com/curriculum/m2/s1/l3)**

- [Lab 1: A Condition Report](m2/s1/l3/lab1/)
- [Lab 2: Neighborhood Leaders](m2/s1/l3/lab2/)

**Lesson 2.2.1, [Installing NumPy, the ndarray and Generating Arrays](https://themadsaiyantist.com/curriculum/m2/s2/l1)**

- [Lab 1: Profile a Listing Export, and Find the Column That Is Not Numbers](m2/s2/l1/lab1/)
- [Lab 2: A Seeded Synthetic Batch, Laid Out as a Table](m2/s2/l1/lab2/)

**Lesson 2.2.2, [Indexing, Slicing, Boolean Masking and the Copy-on-Write Model](https://themadsaiyantist.com/curriculum/m2/s2/l2)**

- [Lab 1: Slice a Listing Table, and Catch a Slice Writing Back](m2/s2/l2/lab1/)
- [Lab 2: Filter, Count and Repair With Masks](m2/s2/l2/lab2/)

**Lesson 2.2.3, [Vectorized Operations](https://themadsaiyantist.com/curriculum/m2/s2/l3)**

- [Lab 1: Derive New Columns From Raw Ones](m2/s2/l3/lab1/)
- [Lab 2: Transform a Column Safely, Then Update Prices in Place](m2/s2/l3/lab2/)

**Lesson 2.2.4, [Broadcasting](https://themadsaiyantist.com/curriculum/m2/s2/l4)**

- [Lab 1: Correct Each Source, Then Measure Each Listing](m2/s2/l4/lab1/)
- [Lab 2: Repair a Residual Table, Then Scale a Feature Table](m2/s2/l4/lab2/)

**Lesson 2.2.5, [Aggregation and the `axis` Argument](https://themadsaiyantist.com/curriculum/m2/s2/l5)**

- [Lab 1: Summarize the Prices, Then Each Source and Each Listing](m2/s2/l5/lab1/)
- [Lab 2: Standardize, Center, Then Count the Gaps](m2/s2/l5/lab2/)

**Lesson 2.3.1, [Vectors and the Dot Product](https://themadsaiyantist.com/curriculum/m2/s3/l1)**

- [Lab 1: Three Records in One Order, and One Number From Two Vectors](m2/s3/l1/lab1/)
- [Lab 2: Price Three Listings, Then Compare Profiles by Angle](m2/s3/l1/lab2/)

**Lesson 2.3.2, [Matrices and Matrix Multiplication](https://themadsaiyantist.com/curriculum/m2/s3/l2)**

- [Lab 1: Build the Table, Then Price Every Row](m2/s3/l2/lab1/)

**Lesson 2.3.3, [Distance and Norms](https://themadsaiyantist.com/curriculum/m2/s3/l3)**

- [Lab 1: Two Listings and the Gap Between Them](m2/s3/l3/lab1/)
- [Lab 2: The Nearest Listing, Before and After Scaling](m2/s3/l3/lab2/)

**Lesson 2.3.4, [Projection, Orthogonality and Least Squares](https://themadsaiyantist.com/curriculum/m2/s3/l4)**

- [Lab 1: Price per Room Through the Origin](m2/s3/l4/lab1/)
- [Lab 2: Price on Area and Rooms](m2/s3/l4/lab2/)

**Lesson 2.3.5, [Rank, Linear Independence and Collinear Columns](https://themadsaiyantist.com/curriculum/m2/s3/l5)**

- [Lab 1: Audit the Rooms Table](m2/s3/l5/lab1/)
- [Lab 2: Fit the Rooms Table Three Ways](m2/s3/l5/lab2/)

**Lesson 2.4.1, [Installing pandas, the Series and the DataFrame](https://themadsaiyantist.com/curriculum/m2/s4/l1)**

- [Lab 2: Build a Table, Then Look at a Real One](m2/s4/l1/lab2/)

**Lesson 2.4.2, [Selection, Assignment and Copy-on-Write](https://themadsaiyantist.com/curriculum/m2/s4/l2)**

- [Lab 1: Features, Labels and Positions](m2/s4/l2/lab1/)
- [Lab 2: Filter, Count, Then Write a Band](m2/s4/l2/lab2/)

**Lesson 2.4.3, [Reading and Writing Data - Including From a Query](https://themadsaiyantist.com/curriculum/m2/s4/l3)**

- [Lab 1: An Agent's Export, Read Right](m2/s4/l3/lab1/)
- [Lab 2: From a Query, Into a Table That Refuses](m2/s4/l3/lab2/)

**Lesson 2.5.1, [Missing Data](https://themadsaiyantist.com/curriculum/m2/s5/l1)**

- [Lab 1: Count the Gaps Two Ways](m2/s5/l1/lab1/)
- [Lab 2: Drop the Rows Without a Target, Fill the Rest](m2/s5/l1/lab2/)

**Lesson 2.5.2, [Data Types and Conversion](https://themadsaiyantist.com/curriculum/m2/s5/l2)**

- [Lab 1: Read the Types, Then Cast Them](m2/s5/l2/lab1/)
- [Lab 2: Parse a Scraped Column, Then Shrink a Table](m2/s5/l2/lab2/)

**Lesson 2.5.3, [Categorical, String and Datetime Data](https://themadsaiyantist.com/curriculum/m2/s5/l3)**

- [Lab 1: Clean a Partner's Labels Into Categories](m2/s5/l3/lab1/)
- [Lab 2: Days on Market From Day-First Dates](m2/s5/l3/lab2/)

**Lesson 2.5.4, [Duplicates, Tidy Structure, Outliers and Range Validation](https://themadsaiyantist.com/curriculum/m2/s5/l4)**

- [Lab 1: A Key That Removes Too Much, and a Rule Report](m2/s5/l4/lab1/)
- [Lab 2: Outliers, Then a Table Ready to Hand Over](m2/s5/l4/lab2/)

**Lesson 2.6.1, [Apply and Element-wise Transformation](https://themadsaiyantist.com/curriculum/m2/s6/l1)**

- [Lab 1: Four Features, One Guard](m2/s6/l1/lab1/)
- [Lab 2: Rows, Columns and Bands](m2/s6/l1/lab2/)

**Lesson 2.6.2, [GroupBy, Aggregation, the MultiIndex and Reshaping](https://themadsaiyantist.com/curriculum/m2/s6/l2)**

- [Lab 1: Counting by Condition](m2/s6/l2/lab1/)
- [Lab 2: A Feature, a Two-Level Index and a Grid](m2/s6/l2/lab2/)

**Lesson 2.6.3, [Combining Datasets - Concat and Merge](https://themadsaiyantist.com/curriculum/m2/s6/l3)**

- [Lab 1: Three Exports and a Neighborhood Column](m2/s6/l3/lab1/)
- [Lab 2: Four Joins, One Audit, One Guard](m2/s6/l3/lab2/)

**Lesson 2.7.1, [Center, Spread, Shape and Correlation](https://themadsaiyantist.com/curriculum/m2/s7/l1)**

- [Lab 1: Profile the Floor Area](m2/s7/l1/lab1/)
- [Lab 2: Year Built Against Price](m2/s7/l1/lab2/)

**Lesson 2.7.2, [Matplotlib and Seaborn - Statistical and Multivariate Views](https://themadsaiyantist.com/curriculum/m2/s7/l2)**

- [Lab 1: Draw and Count the Floor Area](m2/s7/l2/lab1/)
- [Lab 2: Year Built, Price and the Spearman Matrix](m2/s7/l2/lab2/)

**Lesson 3.1.1, [Installing scikit-learn, and What a Model Actually Is](https://themadsaiyantist.com/curriculum/m3/s1/l1)**

- [Lab 2: Price on Area and Construction Year](m3/s1/l1/lab2/)

**Lesson 3.1.2, [The Split, and What a Held-Out Set Is For](https://themadsaiyantist.com/curriculum/m3/s1/l2)**

- [Lab 1: A Memorizer on One Column](m3/s1/l2/lab1/)
- [Lab 2: Shares by Neighborhood, Spread by Seed](m3/s1/l2/lab2/)

**Lesson 3.1.3, [Loss Functions - What You Are Actually Minimizing](https://themadsaiyantist.com/curriculum/m3/s1/l3)**

- [Lab 1: A House by the Square Meter, and by One Price](m3/s1/l3/lab1/)
- [Lab 2: Eastgate Under Two Losses](m3/s1/l3/lab2/)

**Lesson 3.1.4, [Regression Metrics and Reading a Residual](https://themadsaiyantist.com/curriculum/m3/s1/l4)**

- [Lab 1: Distance to the Center, in Currency](m3/s1/l4/lab1/)
- [Lab 2: What Distance Explains, and What It Leaves](m3/s1/l4/lab2/)

**Lesson 3.2.1, [Scaling and the Transformer API](https://themadsaiyantist.com/curriculum/m3/s2/l1)**

- [Lab 1: Year and Distance on the Training Rows' Scale](m3/s2/l1/lab1/)
- [Lab 2: Three Scalers in Front of Two Models](m3/s2/l1/lab2/)

**Lesson 3.2.2, [Encoding Categorical Features](https://themadsaiyantist.com/curriculum/m3/s2/l2)**

- [Lab 1: Property Type, One Column per Type](m3/s2/l2/lab1/)
- [Lab 2: Energy Ratings in Order, as Columns, and Unknown](m3/s2/l2/lab2/)

**Lesson 3.2.3, [Pipelines, ColumnTransformer and Leakage-Safe Imputation](https://themadsaiyantist.com/curriculum/m3/s2/l3)**

- [Lab 1: The Year's Gaps and the Rating's Gaps](m3/s2/l3/lab1/)
- [Lab 2: A Smaller Pipeline, Refitted](m3/s2/l3/lab2/)

**Lesson 3.3.2, [Selection, and Why More Features Is Not Better](https://themadsaiyantist.com/curriculum/m3/s3/l2)**

- [Lab 1: A Vendor's Columns and a Second Site's Area](m3/s3/l2/lab1/)
- [Lab 2: How Many of the Vendor's Columns to Keep](m3/s3/l2/lab2/)

**Lesson 3.4.1, [Logistic Regression and the Probability It Returns](https://themadsaiyantist.com/curriculum/m3/s4/l1)**

- [Lab 1: Price and Distance, as a Line and as a Chance](m3/s4/l1/lab1/)
- [Lab 2: Condition Under Three Costs](m3/s4/l1/lab2/)

**Lesson 3.4.2, [The Confusion Matrix, and Choosing a Metric That Matches the Question](https://themadsaiyantist.com/curriculum/m3/s4/l2)**

- [Lab 1: Accuracy by Neighborhood](m3/s4/l2/lab1/)
- [Lab 2: The Price, Kept or Dropped](m3/s4/l2/lab2/)

**Lesson 3.4.3, [Thresholds, ROC, Class Weights and Imbalanced Classes](https://themadsaiyantist.com/curriculum/m3/s4/l3)**

- [Lab 1: Price and Distance Alone](m3/s4/l3/lab1/)
- [Lab 2: The Featured Slot, Chosen on Validation Rows](m3/s4/l3/lab2/)

**Lesson 3.5.1, [Decision Trees, and Why They Overfit, carrying the kNN exposure](https://themadsaiyantist.com/curriculum/m3/s5/l1)**

- [Lab 1: Comparables, and One Question About the Year](m3/s5/l1/lab1/)
- [Lab 2: The Numbers Alone, and a Listing Far From the Center](m3/s5/l1/lab2/)

**Lesson 3.5.2, [Random Forests, and Why Averaging Works](https://themadsaiyantist.com/curriculum/m3/s5/l2)**

- [Lab 1: Odd and Even Rows, and Two Ways for Trees to Differ](m3/s5/l2/lab1/)

**Lesson 3.5.3, [Gradient Boosting, and Why It Is Not Averaging](https://themadsaiyantist.com/curriculum/m3/s5/l3)**

- [Lab 2: XGBoost for `sold_in_30_days`, Stopped on Validation Rows](m3/s5/l3/lab2/)

**Lesson 3.6.1, [Bias, Variance, Capacity and Learning Curves](https://themadsaiyantist.com/curriculum/m3/s6/l1)**

- [Lab 1: Thirty Refits at Five Values of k](m3/s6/l1/lab1/)
- [Lab 2: Three Values of k, Read From Their Curves](m3/s6/l1/lab2/)

**Lesson 3.6.2, [Cross-Validation](https://themadsaiyantist.com/curriculum/m3/s6/l2)**

- [Lab 1: Two Trees on Five Folds, and Folds Sorted by Area](m3/s6/l2/lab1/)
- [Lab 2: The Label's Two Models on One Set of Folds](m3/s6/l2/lab2/)

**Lesson 3.6.3, [Hyperparameter Search](https://themadsaiyantist.com/curriculum/m3/s6/l3)**

- [Lab 1: Comparables, Chosen on Folds](m3/s6/l3/lab1/)
- [Lab 2: A Random Search for the Tree, and a Threshold for F1](m3/s6/l3/lab2/)

**Lesson 3.7.1, [Sampling, Confidence Intervals and Hypothesis Testing](https://themadsaiyantist.com/curriculum/m3/s7/l1)**

- [Lab 2: Forest Against Boosting, and Batches of Every Size](m3/s7/l1/lab2/)

**Lesson 3.7.2, [Offline Gains and Online Reality](https://themadsaiyantist.com/curriculum/m3/s7/l2)**

- [Lab 1: Too Low, Too High](m3/s7/l2/lab1/)
- [Lab 2: The Forest Online, and a Launch in Two Neighborhoods](m3/s7/l2/lab2/)

**Lesson 3.8.1, [k-means Clustering](https://themadsaiyantist.com/curriculum/m3/s8/l1)**

- [Lab 1: The Loop on Size and Price](m3/s8/l1/lab1/)
- [Lab 2: Four Clusters in Listing Units](m3/s8/l1/lab2/)

**Lesson 3.8.2, [Eigenvectors, and What PCA Is Doing](https://themadsaiyantist.com/curriculum/m3/s8/l2)**

- [Lab 1: Eigenvectors by Hand, Then Three Columns That Barely Move Together](m3/s8/l2/lab1/)
- [Lab 2: Four Columns That Move Together](m3/s8/l2/lab2/)

**Lesson 3.8.3, [Interpreting Unsupervised Structure and Dimensionality Reduction](https://themadsaiyantist.com/curriculum/m3/s8/l3)**

- [Lab 1: Groups Without the Price](m3/s8/l3/lab1/)
- [Lab 2: Which Components Price a Listing](m3/s8/l3/lab2/)

**Lesson 4.1.1, [Installing PyTorch and the Tensor](https://themadsaiyantist.com/curriculum/m4/s1/l1)**

- [Lab 2: Rooms, Counted and Shuffled](m4/s1/l1/lab2/)

**Lesson 4.1.2, [Tensor Operations and the Device Pattern](https://themadsaiyantist.com/curriculum/m4/s1/l2)**

- [Lab 1: Standardize Area and Rooms by Hand](m4/s1/l2/lab1/)
- [Lab 2: Price Every Listing on the Device](m4/s1/l2/lab2/)

**Lesson 4.1.3, [Derivatives and the Chain Rule - Computed by Hand](https://themadsaiyantist.com/curriculum/m4/s1/l3)**

- [Lab 1: The Slope of the Houses' Loss](m4/s1/l3/lab1/)
- [Lab 2: Eastgate's Gradient, and One Step](m4/s1/l3/lab2/)

**Lesson 4.1.4, [Autograd - Checked Against Your Own Derivative](https://themadsaiyantist.com/curriculum/m4/s1/l4)**

- [Lab 1: The Rooms Model's Graph, Checked by Hand](m4/s1/l4/lab1/)
- [Lab 2: One Step for Two Parameters](m4/s1/l4/lab2/)

**Lesson 4.2.1, [One Neuron - Fit by Hand](https://themadsaiyantist.com/curriculum/m4/s2/l1)**

- [Lab 1: Rooms, Standardized and Fitted by Hand](m4/s2/l1/lab1/)
- [Lab 2: Four Rates, a Missing Line, and a Three-Room Listing](m4/s2/l1/lab2/)

**Lesson 4.2.2, [nn.Module and optim - the Honest Refactor](https://themadsaiyantist.com/curriculum/m4/s2/l2)**

- [Lab 1: A Layer on the Room Count](m4/s2/l2/lab1/)
- [Lab 2: A Neuron Class on the Distance](m4/s2/l2/lab2/)

**Lesson 4.2.3, [Train and Validation Discipline, and the Loss Curve](https://themadsaiyantist.com/curriculum/m4/s2/l3)**

- [Lab 1: Checks for a Rooms Model](m4/s2/l3/lab1/)
- [Lab 2: The Distance Model's Curve, Read Against the Baseline](m4/s2/l3/lab2/)

**Lesson 4.3.1, [From Neuron to Network - the MLP](https://themadsaiyantist.com/curriculum/m4/s3/l1)**

- [Lab 1: The Table Read Back, and a Collapse at Width 8](m4/s3/l1/lab1/)
- [Lab 2: Width 16 Against Width 64](m4/s3/l1/lab2/)

**Lesson 4.3.2, [Classification - Logits and Cross-Entropy](https://themadsaiyantist.com/curriculum/m4/s3/l2)**

- [Lab 1: One Neuron Is Logistic Regression](m4/s3/l2/lab1/)
- [Lab 2: The Neuron Trained, in Both Forms](m4/s3/l2/lab2/)

**Lesson 4.3.3, [Dataset and DataLoader - Mini-Batches](https://themadsaiyantist.com/curriculum/m4/s3/l3)**

- [Lab 1: Batches of 32, Counted and Read Back](m4/s3/l3/lab1/)
- [Lab 2: The Loop at 32, Read Right](m4/s3/l3/lab2/)

**Lesson 4.3.4, [SGD, Adam and the Learning-Rate Sweep](https://themadsaiyantist.com/curriculum/m4/s3/l4)**

- [Lab 1: The Sweep Done Wrong, Then With Momentum](m4/s3/l4/lab1/)
- [Lab 2: Sweeping the Classifier's Rate](m4/s3/l4/lab2/)

**Lesson 4.4.1, [Overfitting on Purpose - Capacity and Weight Decay](https://themadsaiyantist.com/curriculum/m4/s4/l1)**

- [Lab 1: The Ladder on 100 Listings](m4/s4/l1/lab1/)
- [Lab 2: Weight Decay on the 128-Unit Network](m4/s4/l1/lab2/)

**Lesson 4.4.2, [Dropout and Early Stopping](https://themadsaiyantist.com/curriculum/m4/s4/l2)**

- [Lab 1: Dropout at 0.3 and 0.7](m4/s4/l2/lab1/)
- [Lab 2: Patience for a Narrower Network](m4/s4/l2/lab2/)

**Lesson 4.4.3, [Saving and Loading Models](https://themadsaiyantist.com/curriculum/m4/s4/l3)**

- [Lab 1: The 32-Unit Network in a File](m4/s4/l3/lab1/)
- [Lab 2: Checkpoints on the Memorized Slice](m4/s4/l3/lab2/)

**Lesson 4.5.1, [torchvision and Image Tensors](https://themadsaiyantist.com/curriculum/m4/s5/l1)**

- [Lab 1: The Test Images, Read as Tensors](m4/s5/l1/lab1/)
- [Lab 2: The Validation Images, Drawn, Normalized and Counted](m4/s5/l1/lab2/)

**Lesson 4.5.2, [MLP on Images - Flatten and Train](https://themadsaiyantist.com/curriculum/m4/s5/l2)**

- [Lab 1: A Wider Network at Its Seeded Start](m4/s5/l2/lab1/)
- [Lab 2: Thirty-Two Hidden Units, Read on the Validation Images](m4/s5/l2/lab2/)

**Lesson 4.5.3, [Where MLPs Fail - the Case for Convolution](https://themadsaiyantist.com/curriculum/m4/s5/l3)**

- [Lab 1: The Linear Model, Read by Column and Moved](m4/s5/l3/lab1/)
- [Lab 2: A Sneaker Moved Down, and Sixteen Filters](m4/s5/l3/lab2/)

**Lesson 5.1.1, [The Convolution](https://themadsaiyantist.com/curriculum/m5/s1/l1)**

- [Lab 1: Five Layers on a Color Shape, and a Strided Sum](m5/s1/l1/lab1/)
- [Lab 2: A Field of Eleven, and Two Filters at Once](m5/s1/l1/lab2/)

**Lesson 5.1.2, [Pooling, BatchNorm and the Conv Block](https://themadsaiyantist.com/curriculum/m5/s1/l2)**

- [Lab 1: A Grid Pooled Two Ways, and Three Running Means](m5/s1/l2/lab1/)
- [Lab 2: Three Blocks, and a Block That Never Trained](m5/s1/l2/lab2/)

**Lesson 5.1.3, [Building the CNN - Beat Your MLP](https://themadsaiyantist.com/curriculum/m5/s1/l3)**

- [Lab 1: A Narrower Network, and a Third Block](m5/s1/l3/lab1/)
- [Lab 2: Down, by Class, and Two Columns Over](m5/s1/l3/lab2/)

**Lesson 5.1.4, [Data Augmentation](https://themadsaiyantist.com/curriculum/m5/s1/l4)**

- [Lab 1: A Wider Crop, and Every Class Mirrored](m5/s1/l4/lab1/)
- [Lab 2: Four Pixels of Padding, Trained and Tested](m5/s1/l4/lab2/)

**Lesson 5.2.1, [Pretrained Models and the Weights API](https://themadsaiyantist.com/curriculum/m5/s2/l1)**

- [Lab 1: Where the Parameters Sit, and a Third Shortcut](m5/s2/l1/lab1/)
- [Lab 2: Three Sizes and One Lake](m5/s2/l1/lab2/)

**Lesson 5.2.2, [Freeze and Fine-Tune on EuroSAT](https://themadsaiyantist.com/curriculum/m5/s2/l2)**

- [Lab 1: Unfreezing One Stage](m5/s2/l2/lab1/)
- [Lab 2: Three Image Sizes, Frozen](m5/s2/l2/lab2/)

**Lesson 5.2.3, [Unfreezing, Careful Learning Rates and Error Analysis](https://themadsaiyantist.com/curriculum/m5/s2/l3)**

- [Lab 1: Four Groups, the Stem Frozen](m5/s2/l3/lab1/)

**Lesson 5.3.1, [Text as Tensors - Tokens and Embeddings](https://themadsaiyantist.com/curriculum/m5/s3/l1)**

- [Lab 1: Splitting on Spaces](m5/s3/l1/lab1/)
- [Lab 2: A Pad That Learns](m5/s3/l1/lab2/)

**Lesson 5.3.2, [Self-Attention - Built From Matmuls](https://themadsaiyantist.com/curriculum/m5/s3/l2)**

- [Lab 1: Attention by Loops](m5/s3/l2/lab1/)
- [Lab 2: Proving the Masks on a Batch](m5/s3/l2/lab2/)

**Lesson 5.3.3, [The Transformer Block](https://themadsaiyantist.com/curriculum/m5/s3/l3)**

- [Lab 1: A Head Split Without the Transpose](m5/s3/l3/lab1/)
- [Lab 2: Six Blocks Without the Shortcut](m5/s3/l3/lab2/)

**Lesson 5.4.1, [Hugging Face - Loading a Pretrained Encoder](https://themadsaiyantist.com/curriculum/m5/s4/l1)**

- [Lab 1: Pieces for Every Word](m5/s4/l1/lab1/)

**Lesson 5.4.2, [Fine-Tuning the Encoder With Your Own Loop](https://themadsaiyantist.com/curriculum/m5/s4/l2)**

- [Lab 1: A Schedule Stepped per Epoch](m5/s4/l2/lab1/)

**Lesson 5.4.3, [The Architecture Map and the Boundary](https://themadsaiyantist.com/curriculum/m5/s4/l3)**

- [Lab 1: A Fault Anywhere in the Window](m5/s4/l3/lab1/)
- [Lab 2: Booster or Network on the Listings](m5/s4/l3/lab2/)
