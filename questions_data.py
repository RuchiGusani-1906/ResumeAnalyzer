# Question Pool and Course Recommendations for AI Interview Analyser

QUESTIONS_POOL = {
    "Python Developer": {
        "easy": [
            {
                "id": "py_e1",
                "question": "What is the output of print(type([])) in Python?",
                "options": ["<class 'list'>", "<class 'tuple'>", "<class 'dict'>", "<class 'array'>"],
                "answer": "<class 'list'>",
                "explanation": "Square brackets [] are used to initialize a list in Python."
            },
            {
                "id": "py_e2",
                "question": "Which keyword is used to define a function in Python?",
                "options": ["func", "def", "define", "function"],
                "answer": "def",
                "explanation": "The 'def' keyword is used to define a function in Python."
            },
            {
                "id": "py_e3",
                "question": "How do you add an element to the end of a list in Python?",
                "options": ["add()", "push()", "append()", "insert()"],
                "answer": "append()",
                "explanation": "The list.append(x) method adds an item to the end of the list."
            },
            {
                "id": "py_e4",
                "question": "What is the correct way to handle exceptions in Python?",
                "options": ["try-catch", "try-except", "try-handle", "do-except"],
                "answer": "try-except",
                "explanation": "Python uses the try-except block structure for exception handling."
            },
            {
                "id": "py_e5",
                "question": "Which of the following is an immutable data type in Python?",
                "options": ["list", "dict", "set", "tuple"],
                "answer": "tuple",
                "explanation": "Tuples are immutable sequences, meaning their elements cannot be changed after creation."
            }
        ],
        "medium": [
            {
                "id": "py_m1",
                "question": "What is a decorator in Python?",
                "options": [
                    "A function that modifies the behavior of another function without changing its source code",
                    "A graphic design tool for code comments",
                    "A variable containing system properties",
                    "A method used to release memory resources"
                ],
                "answer": "A function that modifies the behavior of another function without changing its source code",
                "explanation": "Decorators wrap another function, allowing you to execute code before and after the wrapped function runs."
            },
            {
                "id": "py_m2",
                "question": "What is the main difference between a generator and a normal function in Python?",
                "options": [
                    "Generators use 'yield' to return values one at a time and save state, while normal functions use 'return'",
                    "Generators run faster because they compile to C directly",
                    "Generators can only run inside multi-threaded programs",
                    "There is no functional difference"
                ],
                "answer": "Generators use 'yield' to return values one at a time and save state, while normal functions use 'return'",
                "explanation": "Generators yield values lazily, pausing execution state between calls, which is highly memory-efficient."
            },
            {
                "id": "py_m3",
                "question": "Which of the following is true about Python's list comprehensions?",
                "options": [
                    "They are always slower than traditional for-loops",
                    "They provide a concise syntax for creating lists from existing iterables",
                    "They do not support conditional if statements",
                    "They consume more memory than a standard list construct"
                ],
                "answer": "They provide a concise syntax for creating lists from existing iterables",
                "explanation": "List comprehensions offer a shorter syntax to create a new list based on elements of an existing list."
            },
            {
                "id": "py_m4",
                "question": "What is the purpose of 'self' in a Python class method?",
                "options": [
                    "It represents the instance of the class itself",
                    "It is a static variable accessible by all classes",
                    "It acts as a pointer to the main system CPU thread",
                    "It is used to import helper packages into the class scope"
                ],
                "answer": "It represents the instance of the class itself",
                "explanation": "By convention, 'self' is the first parameter of class methods, referring to the specific object instance invoking it."
            },
            {
                "id": "py_m5",
                "question": "What does the '__init__' method do in a Python class?",
                "options": [
                    "It deletes an instance of the class",
                    "It initializes class attributes when an instance is created",
                    "It compiles the class into byte code",
                    "It registers the class into global import tables"
                ],
                "answer": "It initializes class attributes when an instance is created",
                "explanation": "The '__init__' method is Python's constructor, called automatically when a new object of that class is instantiated."
            }
        ],
        "hard": [
            {
                "id": "py_h1",
                "question": "What is Python's Global Interpreter Lock (GIL)?",
                "options": [
                    "A mutex that protects access to Python objects, preventing multiple threads from executing Python bytecodes at once",
                    "A security protocol that prevents malicious files from importing packages",
                    "An optimization lock that disables memory usage monitoring",
                    "A tool used to freeze external library version overrides"
                ],
                "answer": "A mutex that protects access to Python objects, preventing multiple threads from executing Python bytecodes at once",
                "explanation": "The GIL is a single interpreter lock that ensures only one OS thread executes Python bytecode at a time, making CPython thread-safe but limiting CPU-bound multi-threading."
            },
            {
                "id": "py_h2",
                "question": "How does memory management work in CPython?",
                "options": [
                    "Via manual malloc and free calls required by developers",
                    "Using reference counting combined with a generational cyclic garbage collector",
                    "Solely by rewriting inactive objects to disk",
                    "It relies completely on the operating system virtual memory stack"
                ],
                "answer": "Using reference counting combined with a generational cyclic garbage collector",
                "explanation": "CPython automatically deletes objects when their reference count drops to 0, and has a garbage collector to detect and break reference cycles."
            },
            {
                "id": "py_h3",
                "question": "In Python metaclasses, which method is responsible for creating a class instance?",
                "options": ["__init__", "__new__", "__call__", "__prepare__"],
                "answer": "__new__",
                "explanation": "The '__new__' method is the actual class creator and is called before '__init__'."
            },
            {
                "id": "py_h4",
                "question": "What does 'asyncio' do in Python?",
                "options": [
                    "It runs tasks in multiple background OS processes automatically",
                    "It provides a framework for single-threaded concurrent code using coroutines and an event loop",
                    "It compiles python scripts dynamically to speed up file writing operations",
                    "It manages memory cleanup algorithms"
                ],
                "answer": "It provides a framework for single-threaded concurrent code using coroutines and an event loop",
                "explanation": "asyncio uses cooperative multitasking with async/await syntax to handle high-performance I/O bound tasks efficiently."
            },
            {
                "id": "py_h5",
                "question": "What is the difference between '__repr__' and '__str__' in Python?",
                "options": [
                    "'__repr__' is for an unambiguous string representation (aimed at developers), while '__str__' is for a readable string (aimed at users)",
                    "'__str__' is mandatory for all classes, while '__repr__' is deprecated",
                    "'__repr__' can only return numbers, while '__str__' returns words",
                    "There is no difference in usage or implementation"
                ],
                "answer": "'__repr__' is for an unambiguous string representation (aimed at developers), while '__str__' is for a readable string (aimed at users)",
                "explanation": "'__repr__' is meant to be useful for debugging and logging, while '__str__' yields a clean, user-friendly description."
            }
        ]
    },
    "Data Scientist": {
        "easy": [
            {
                "id": "ds_e1",
                "question": "Which library is commonly used for data manipulation and analysis in Python?",
                "options": ["Requests", "Pandas", "PyPDF2", "Flask"],
                "answer": "Pandas",
                "explanation": "Pandas provides high-performance, easy-to-use data structures like DataFrames for data analysis."
            },
            {
                "id": "ds_e2",
                "question": "What does supervised learning mean in Machine Learning?",
                "options": [
                    "Training a model with labeled input and output data",
                    "Training a model without any target outputs",
                    "A human supervisor reviews the model predictions line-by-line",
                    "Deploying a model inside a production cluster"
                ],
                "answer": "Training a model with labeled input and output data",
                "explanation": "Supervised learning algorithms learn mapping functions from input variables to output variables using known labels."
            },
            {
                "id": "ds_e3",
                "question": "In pandas, what is a DataFrame?",
                "options": ["A 1D array", "A 2D tabular, column-oriented data structure", "A 3D image slice", "A connection string to a database"],
                "answer": "A 2D tabular, column-oriented data structure",
                "explanation": "A DataFrame is a two-dimensional labeled data structure with columns of potentially different types, similar to an Excel sheet or SQL table."
            },
            {
                "id": "ds_e4",
                "question": "What does 'training split' refer to in data evaluation?",
                "options": [
                    "Splitting data into training and testing subsets to validate model generalization",
                    "Deleting duplicate entries from the database",
                    "Normalizing feature columns to be zero-mean",
                    "Scaling calculations across multiple processor cores"
                ],
                "answer": "Splitting data into training and testing subsets to validate model generalization",
                "explanation": "Dividing data prevents overfitting and helps estimate model accuracy on unseen test data."
            },
            {
                "id": "ds_e5",
                "question": "Which Python library is primarily used for scientific computing and matrix operations?",
                "options": ["Django", "Flask", "NumPy", "BeautifulSoup"],
                "answer": "NumPy",
                "explanation": "NumPy stands for Numerical Python and supports large multi-dimensional arrays and high-level mathematical functions."
            }
        ],
        "medium": [
            {
                "id": "ds_m1",
                "question": "What is the purpose of 'scikit-learn' in Python?",
                "options": [
                    "It is a machine learning library offering classification, regression, clustering, and preprocessing tools",
                    "It is a web scraper library",
                    "It is a system package used to manage dependencies",
                    "It compiles Python modules into executable applications"
                ],
                "answer": "It is a machine learning library offering classification, regression, clustering, and preprocessing tools",
                "explanation": "scikit-learn is built on NumPy, SciPy, and matplotlib, and is the standard Python package for traditional machine learning algorithms."
            },
            {
                "id": "ds_m2",
                "question": "What is 'overfitting' in Machine Learning?",
                "options": [
                    "When a model performs well on training data but poorly on unseen test data",
                    "When the model file size is too large to fit in memory",
                    "When there are too many columns compared to rows in the dataset",
                    "When the training process takes too long"
                ],
                "answer": "When a model performs well on training data but poorly on unseen test data",
                "explanation": "Overfitting happens when a model learns noise and detail in the training data to the extent that it negatively impacts performance on new data."
            },
            {
                "id": "ds_m3",
                "question": "What does 'Mean Squared Error' (MSE) measure?",
                "options": [
                    "The average squared difference between estimated values and actual values",
                    "The number of errors made in categorical classification",
                    "The speed of model prediction execution",
                    "The percentage of missing values in a dataset"
                ],
                "answer": "The average squared difference between estimated values and actual values",
                "explanation": "MSE is a common loss function for regression tasks, calculating the average of the squares of the errors."
            },
            {
                "id": "ds_m4",
                "question": "What is a 'Random Forest'?",
                "options": [
                    "An ensemble learning method that constructs multiple decision trees during training",
                    "A technique to randomly initialize neural network weights",
                    "A data collection method using physical sensors",
                    "An algorithm for sorting string values in database columns"
                ],
                "answer": "An ensemble learning method that constructs multiple decision trees during training",
                "explanation": "Random Forest is an ensemble classifier or regressor that combines predictions from multiple decision trees to improve accuracy and control overfitting."
            },
            {
                "id": "ds_m5",
                "question": "What is the main objective of Principal Component Analysis (PCA)?",
                "options": [
                    "To reduce the dimensionality of a dataset while retaining most variance",
                    "To calculate the average value of class features",
                    "To train deep learning models on GPU stacks",
                    "To verify database connection performance metrics"
                ],
                "answer": "To reduce the dimensionality of a dataset while retaining most variance",
                "explanation": "PCA is an unsupervised linear transformation technique used for dimensionality reduction and feature extraction."
            }
        ],
        "hard": [
            {
                "id": "ds_h1",
                "question": "How does the 'bias-variance tradeoff' impact machine learning models?",
                "options": [
                    "Models with high bias have low training error but high test error, while high variance leads to simple underfitting structures",
                    "High bias can cause underfitting (oversimplification), while high variance can cause overfitting (over-learning noise)",
                    "Increasing model complexity always reduces both bias and variance",
                    "Bias and variance are independent of model performance metrics"
                ],
                "answer": "High bias can cause underfitting (oversimplification), while high variance can cause overfitting (over-learning noise)",
                "explanation": "The bias-variance tradeoff describes the tension between generalization error due to simplistic assumptions (bias) and sensitivity to training data fluctuations (variance)."
            },
            {
                "id": "ds_h2",
                "question": "What is the difference between L1 (Lasso) and L2 (Ridge) regularization?",
                "options": [
                    "L1 adds absolute value of coefficients as a penalty (leads to sparsity), while L2 adds squared value of coefficients (shrinks coefficients evenly)",
                    "L2 leads to sparse feature selection, while L1 only speeds up calculation times",
                    "L1 is only for regression, while L2 is only for classification",
                    "There is no mathematical or functional difference between L1 and L2"
                ],
                "answer": "L1 adds absolute value of coefficients as a penalty (leads to sparsity), while L2 adds squared value of coefficients (shrinks coefficients evenly)",
                "explanation": "Lasso (L1) regularization can drive some model coefficients to exactly zero, performing feature selection, whereas Ridge (L2) shrinks coefficients close to zero but keeps all features."
            },
            {
                "id": "ds_h3",
                "question": "What is the 'vanishing gradient problem' in deep neural networks?",
                "options": [
                    "During backpropagation, gradients shrink exponentially as they propagate backward, preventing early layers from training",
                    "When the learning rate is set too high, causing neural weights to explode to infinity",
                    "When the dataset contains too many missing entries",
                    "When GPU calculations run out of video memory (VRAM)"
                ],
                "answer": "During backpropagation, gradients shrink exponentially as they propagate backward, preventing early layers from training",
                "explanation": "Vanishing gradients occur especially with activation functions like sigmoid or tanh in deep networks, where small derivatives multiply together, making training in early layers extremely slow."
            },
            {
                "id": "ds_h4",
                "question": "How does a Support Vector Machine (SVM) perform classification on non-linearly separable data?",
                "options": [
                    "By deleting outliers from the input set",
                    "Using the 'kernel trick' to map features into a higher-dimensional space where they become linearly separable",
                    "By running multiple decision trees sequentially",
                    "Using gradient descent optimization on neural layers"
                ],
                "answer": "Using the 'kernel trick' to map features into a higher-dimensional space where they become linearly separable",
                "explanation": "The kernel trick computes inner products of features in a high-dimensional space implicitly, allowing linear classifiers to separate non-linear data patterns."
            },
            {
                "id": "ds_h5",
                "question": "What is the primary role of the 'backpropagation' algorithm in neural networks?",
                "options": [
                    "Calculating the gradient of the loss function with respect to the weights to update them via optimization",
                    "Generating random weights during network initialization",
                    "Resizing input image shapes to feed into convolutional layers",
                    "Formatting predictions as JSON dictionaries"
                ],
                "answer": "Calculating the gradient of the loss function with respect to the weights to update them via optimization",
                "explanation": "Backpropagation computes the gradient of the loss function for a single weight-activation tuple using the chain rule, moving backward from the output layer."
            }
        ]
    },
    "Data Analyst": {
        "easy": [
            {
                "id": "da_e1",
                "question": "In Excel or SQL, what is the purpose of the SUM function?",
                "options": ["Subtract values", "Calculate total sum of values", "Find the average", "Count the rows"],
                "answer": "Calculate total sum of values",
                "explanation": "SUM adds together all numbers in a specified range of cells or records."
            },
            {
                "id": "da_e2",
                "question": "What does a SQL 'SELECT' statement do?",
                "options": ["Delete records", "Retrieve data from a database table", "Create a new database user", "Install database drivers"],
                "answer": "Retrieve data from a database table",
                "explanation": "SELECT is the fundamental SQL query command used to query data from database tables."
            },
            {
                "id": "da_e3",
                "question": "Which of these is a popular data visualization tool?",
                "options": ["Flask", "Tableau", "Git", "PyPDF2"],
                "answer": "Tableau",
                "explanation": "Tableau is a widely used business intelligence and data visualization software tool."
            },
            {
                "id": "da_e4",
                "question": "What is a 'Pivot Table' in Excel used for?",
                "options": [
                    "Summarizing, analyzing, and exploring large datasets",
                    "Writing complex Python scripts",
                    "Formatting font styles in columns",
                    "Encrypting spreadsheet files"
                ],
                "answer": "Summarizing, analyzing, and exploring large datasets",
                "explanation": "Pivot tables allow users to group, sort, count, and average spreadsheet data automatically."
            },
            {
                "id": "da_e5",
                "question": "What does the 'mean' represent in a statistics context?",
                "options": ["The middle value", "The most frequent value", "The mathematical average", "The difference between max and min"],
                "answer": "The mathematical average",
                "explanation": "The mean is calculated by summing all data points and dividing by the total count."
            }
        ],
        "medium": [
            {
                "id": "da_m1",
                "question": "What is the difference between INNER JOIN and LEFT JOIN in SQL?",
                "options": [
                    "INNER JOIN returns matching rows in both tables; LEFT JOIN returns all rows from the left table and matching rows from the right table",
                    "LEFT JOIN is faster and should always be preferred",
                    "INNER JOIN combines rows vertically, while LEFT JOIN combines them horizontally",
                    "There is no difference"
                ],
                "answer": "INNER JOIN returns matching rows in both tables; LEFT JOIN returns all rows from the left table and matching rows from the right table",
                "explanation": "LEFT JOIN ensures all records from the primary ('left') table are displayed, showing NULLs where no matching record exists in the secondary ('right') table."
            },
            {
                "id": "da_m2",
                "question": "What does 'Data Cleaning' involve?",
                "options": [
                    "Identifying and correcting or removing corrupt, inaccurate, or duplicate records from a dataset",
                    "Wiping a hard drive clean before installation",
                    "Writing code comments to clean up code appearance",
                    "Renaming database tables to alphabetical order"
                ],
                "answer": "Identifying and correcting or removing corrupt, inaccurate, or duplicate records from a dataset",
                "explanation": "Cleaning resolves issues with missing data, inconsistent formatting, outliers, and duplicates, which could otherwise corrupt analytics."
            },
            {
                "id": "da_m3",
                "question": "What is the difference between 'mean' and 'median'?",
                "options": [
                    "Mean is the sum divided by count; Median is the exact middle value when sorted",
                    "Median is only for decimal numbers, mean is for integers",
                    "Mean is unaffected by extreme outliers, median is highly affected",
                    "They are statistical synonyms"
                ],
                "answer": "Mean is the sum divided by count; Median is the exact middle value when sorted",
                "explanation": "The median represents the 50th percentile of data. It is robust to extreme outliers, unlike the mean."
            },
            {
                "id": "da_m4",
                "question": "What is the purpose of the 'GROUP BY' clause in SQL?",
                "options": [
                    "To group rows that have the same values into summary rows (like finding total sales per region)",
                    "To sort query output in alphabetical order",
                    "To group database tables into schema clusters",
                    "To apply passwords to tables"
                ],
                "answer": "To group rows that have the same values into summary rows (like finding total sales per region)",
                "explanation": "GROUP BY is used with aggregate functions (COUNT, SUM, AVG, MAX, MIN) to summarize results based on one or more columns."
            },
            {
                "id": "da_m5",
                "question": "What does 'Correlation' indicate in data analysis?",
                "options": [
                    "The strength and direction of a linear relationship between two variables",
                    "That one variable directly causes another variable to change",
                    "The speed at which data loads into a visualization dashboard",
                    "The number of null rows in matching columns"
                ],
                "answer": "The strength and direction of a linear relationship between two variables",
                "explanation": "Correlation coefficients measure how closely two variables change together, but correlation does not imply causation."
            }
        ],
        "hard": [
            {
                "id": "da_h1",
                "question": "What is a CTE (Common Table Expression) in SQL?",
                "options": [
                    "A temporary named result set that you can reference within a SELECT, INSERT, UPDATE, or DELETE statement",
                    "A database indexing tool used to cache primary tables",
                    "A constraint that prevents duplicate rows from being inserted",
                    "A protocol for database encryption"
                ],
                "answer": "A temporary named result set that you can reference within a SELECT, INSERT, UPDATE, or DELETE statement",
                "explanation": "CTEs improve readability and query maintenance compared to nested subqueries, and can be recursive."
            },
            {
                "id": "da_h2",
                "question": "What does a statistical 'p-value' indicate in hypothesis testing?",
                "options": [
                    "The probability of obtaining test results at least as extreme as the observed results, assuming the null hypothesis is true",
                    "The exact percentage accuracy of the classification model",
                    "The total number of parameters configured in the model",
                    "The proportion of training data split compared to test data"
                ],
                "answer": "The probability of obtaining test results at least as extreme as the observed results, assuming the null hypothesis is true",
                "explanation": "A small p-value (typically <= 0.05) indicates strong evidence against the null hypothesis, leading to its rejection."
            },
            {
                "id": "da_h3",
                "question": "What is database normalization?",
                "options": [
                    "Organizing relational database fields and tables to minimize redundancy and dependency",
                    "Rescaling integer fields to have values between 0 and 1",
                    "Setting all column headers to lowercase strings",
                    "Running standard database backups periodically"
                ],
                "answer": "Organizing relational database fields and tables to minimize redundancy and dependency",
                "explanation": "Normalization breaks tables down to eliminate data anomalies (insert, update, delete) and ensure relational integrity."
            },
            {
                "id": "da_h4",
                "question": "In statistics, what is the 'central limit theorem'?",
                "options": [
                    "As sample size increases, the sampling distribution of the mean approaches a normal distribution, regardless of the population distribution",
                    "The limit on the maximum accuracy score achievable by a predictive model",
                    "The rule that datasets always have a mean of zero in standard normal form",
                    "The law stating that data values are bounded between three standard deviations"
                ],
                "answer": "As sample size increases, the sampling distribution of the mean approaches a normal distribution, regardless of the population distribution",
                "explanation": "The Central Limit Theorem is critical because it allows analysts to perform normal-theory statistical inferences even on non-normal populations, provided samples are sufficiently large (usually N >= 30)."
            },
            {
                "id": "da_h5",
                "question": "What is the difference between SQL's 'WHERE' and 'HAVING' clauses?",
                "options": [
                    "'WHERE' filters rows before aggregation; 'HAVING' filters group records after the GROUP BY clause is applied",
                    "'HAVING' is for SQL Server, 'WHERE' is for MySQL",
                    "'WHERE' can only contain integers, while 'HAVING' accepts strings",
                    "There is no difference; they are interchangeable"
                ],
                "answer": "'WHERE' filters rows before aggregation; 'HAVING' filters group records after the GROUP BY clause is applied",
                "explanation": "WHERE filters source records directly, whereas HAVING applies conditions to aggregate metrics created during grouping."
            }
        ]
    },
    "Web Developer": {
        "easy": [
            {
                "id": "wd_e1",
                "question": "What does HTML stand for?",
                "options": [
                    "Hyper Text Markup Language",
                    "High Tech Modern Language",
                    "Hyperlink Text Management List",
                    "Home Tool Markup Link"
                ],
                "answer": "Hyper Text Markup Language",
                "explanation": "HTML is the standard markup language used to create web pages."
            },
            {
                "id": "wd_e2",
                "question": "Which CSS property is used to change the background color of an element?",
                "options": ["color", "bg-color", "background-color", "fill"],
                "answer": "background-color",
                "explanation": "The background-color property sets the background color of an HTML element."
            },
            {
                "id": "wd_e3",
                "question": "What is the purpose of JavaScript on a website?",
                "options": [
                    "To provide styling and colors to elements",
                    "To add interactivity and logic to the web page",
                    "To structure text paragraphs",
                    "To set up backend server database connections only"
                ],
                "answer": "To add interactivity and logic to the web page",
                "explanation": "JavaScript is a scripting language that runs in the browser, enabling dynamic responses, animations, and form validation."
            },
            {
                "id": "wd_e4",
                "question": "Which HTML tag is used to create a hyperlink?",
                "options": ["<link>", "<a>", "<href>", "<url>"],
                "answer": "<a>",
                "explanation": "The 'anchor' tag <a> is used to define hyperlinks linking one page to another."
            },
            {
                "id": "wd_e5",
                "question": "Which of these is a JavaScript framework/library?",
                "options": ["Django", "React", "Pandas", "Flask"],
                "answer": "React",
                "explanation": "React is an open-source JavaScript library developed by Meta for building user interfaces."
            }
        ],
        "medium": [
            {
                "id": "wd_m1",
                "question": "What is the CSS Box Model?",
                "options": [
                    "A box that wraps around every HTML element, consisting of margins, borders, padding, and the actual content",
                    "A visual grid layout design tool in VS Code",
                    "A framework for managing absolute margins on layouts",
                    "An encryption model for securing style sheets"
                ],
                "answer": "A box that wraps around every HTML element, consisting of margins, borders, padding, and the actual content",
                "explanation": "The CSS box model defines how padding, borders, and margins are calculated to set the total width and height of elements."
            },
            {
                "id": "wd_m2",
                "question": "What does 'Event Delegation' refer to in JavaScript?",
                "options": [
                    "Attaching a single event listener to a parent element, which fires for children matches using event bubbling",
                    "Delegating backend database triggers to separate worker threads",
                    "A deprecation process for older JS events",
                    "The process of sending HTTP requests to the backend server"
                ],
                "answer": "Attaching a single event listener to a parent element, which fires for children matches using event bubbling",
                "explanation": "Event delegation is highly efficient, avoiding the need to bind event handlers to multiple individual child elements."
            },
            {
                "id": "wd_m3",
                "question": "What is the difference between sessionStorage and localStorage in the browser?",
                "options": [
                    "sessionStorage persists only while the browser tab is open; localStorage data has no expiration date",
                    "localStorage is encrypted, sessionStorage is plain text",
                    "sessionStorage is stored on the server, localStorage is stored on the client",
                    "There is no difference"
                ],
                "answer": "sessionStorage persists only while the browser tab is open; localStorage data has no expiration date",
                "explanation": "Both store key-value pairs in the browser, but localStorage survives browser/tab restarts, while sessionStorage is wiped when the tab closes."
            },
            {
                "id": "wd_m4",
                "question": "What does the 'flex-direction' property do in CSS Flexbox?",
                "options": [
                    "Sets the direction of the main axis (row or column) along which flex items lay out",
                    "Enables responsive page layouts automatically",
                    "Controls the vertical alignment of elements within a div",
                    "Sets the rotation angle of visual cards"
                ],
                "answer": "Sets the direction of the main axis (row or column) along which flex items lay out",
                "explanation": "By default, flex-direction is 'row'. Setting it to 'column' aligns items vertically."
            },
            {
                "id": "wd_m5",
                "question": "What is the purpose of the 'Promise' object in JavaScript?",
                "options": [
                    "It represents the eventual completion (or failure) of an asynchronous operation and its resulting value",
                    "It acts as a security check for cross-site requests",
                    "It is used to store private class fields",
                    "It defines static constants in script headers"
                ],
                "answer": "It represents the eventual completion (or failure) of an asynchronous operation and its resulting value",
                "explanation": "Promises allow you to associate handlers with an asynchronous action's eventual success value or failure reason."
            }
        ],
        "hard": [
            {
                "id": "wd_h1",
                "question": "What is a closure in JavaScript?",
                "options": [
                    "A function that has access to its outer lexical scope even after the outer function has returned",
                    "A system instruction that terminates script execution",
                    "The process of garbage collection removing dead objects",
                    "An HTML tag closure rule (like </div>)"
                ],
                "answer": "A function that has access to its outer lexical scope even after the outer function has returned",
                "explanation": "Closures are created dynamically every time a function is created in JavaScript, enclosing access to its outer scope variables."
            },
            {
                "id": "wd_h2",
                "question": "What is CORS (Cross-Origin Resource Sharing)?",
                "options": [
                    "A browser security feature that restricts web pages from making requests to a different domain than the one that served the page",
                    "A compression method for media elements",
                    "A standard protocol for routing domain requests across servers",
                    "An encryption layer for browser database stores"
                ],
                "answer": "A browser security feature that restricts web pages from making requests to a different domain than the one that served the page",
                "explanation": "CORS uses HTTP headers to tell browsers whether a script running on origin A is allowed to request resources from origin B."
            },
            {
                "id": "wd_h3",
                "question": "How does React's Virtual DOM work to optimize performance?",
                "options": [
                    "It computes UI diffs in-memory and batches updates to the real DOM to minimize expensive layout recalculations",
                    "It compiles React components to machine code inside the browser V8 engine",
                    "It stores web states inside server cookies",
                    "It runs all UI rendering inside a background Web Worker thread"
                ],
                "answer": "It computes UI diffs in-memory and batches updates to the real DOM to minimize expensive layout recalculations",
                "explanation": "React maintains an in-memory representation of the UI. When state changes, it compares it (diffs) with the previous virtual DOM and updates only modified elements in the real DOM."
            },
            {
                "id": "wd_h4",
                "question": "What is the difference between 'debouncing' and 'throttling' in JavaScript?",
                "options": [
                    "Debouncing limits execution to once after a delay of inactivity; Throttling limits execution to at most once per defined time interval",
                    "Throttling is used for CSS styles, debouncing for JS events",
                    "Debouncing is only supported in React, throttling is in Angular",
                    "There is no practical difference"
                ],
                "answer": "Debouncing limits execution to once after a delay of inactivity; Throttling limits execution to at most once per defined time interval",
                "explanation": "Debouncing is ideal for search inputs (waiting for typing to stop). Throttling is ideal for scroll/resize handlers (limiting frequency of execution)."
            },
            {
                "id": "wd_h5",
                "question": "What does the 'defer' attribute do when loading an external script tag?",
                "options": [
                    "Downloads the script asynchronously and executes it only after the HTML document is fully parsed",
                    "Delays script download until the user clicks a button",
                    "Prevents the script from executing if there are lint warnings",
                    "Runs the script in a separate sandboxed background process"
                ],
                "answer": "Downloads the script asynchronously and executes it only after the HTML document is fully parsed",
                "explanation": "Unlike 'async', scripts loaded with 'defer' execute in their DOM insertion order after the HTML page parsing is finished."
            }
        ]
    },
    "App Developer": {
        "easy": [
            {
                "id": "ad_e1",
                "question": "Which IDE is the official tool for Android app development?",
                "options": ["Xcode", "Android Studio", "VS Code", "PyCharm"],
                "answer": "Android Studio",
                "explanation": "Android Studio is the official integrated development environment (IDE) for Android development, built on IntelliJ IDEA."
            },
            {
                "id": "ad_e2",
                "question": "What is the primary programming language recommended by Google for modern Android development?",
                "options": ["Swift", "Kotlin", "Python", "JavaScript"],
                "answer": "Kotlin",
                "explanation": "Google announced Kotlin as the preferred language for Android app development in 2017."
            },
            {
                "id": "ad_e3",
                "question": "Which language is used to build iOS apps natively?",
                "options": ["Swift", "Java", "Kotlin", "Dart"],
                "answer": "Swift",
                "explanation": "Swift is Apple's modern programming language for iOS, macOS, watchOS, and tvOS development."
            },
            {
                "id": "ad_e4",
                "question": "What is Flutter?",
                "options": [
                    "A cross-platform mobile SDK developed by Google",
                    "A database system",
                    "A design software tool",
                    "An operating system for smartwatches"
                ],
                "answer": "A cross-platform mobile SDK developed by Google",
                "explanation": "Flutter uses Dart to build natively compiled applications for mobile, web, and desktop from a single codebase."
            },
            {
                "id": "ad_e5",
                "question": "What does Firebase provide for mobile developers?",
                "options": [
                    "Backend services like database, authentication, and analytics",
                    "Physical phone test labs",
                    "Code compilers for Swift",
                    "UI layouts for desktop apps"
                ],
                "answer": "Backend services like database, authentication, and analytics",
                "explanation": "Firebase is Google's mobile platform that helps developers build, improve, and grow apps without managing servers."
            }
        ],
        "medium": [
            {
                "id": "ad_m1",
                "question": "What is the difference between a StatelessWidget and a StatefulWidget in Flutter?",
                "options": [
                    "StatelessWidget cannot change its state during runtime; StatefulWidget can dynamically rebuild when state variables modify",
                    "StatelessWidget is faster because it does not support colors",
                    "StatefulWidget requires a connection to a database",
                    "StatelessWidget is only for iOS, StatefulWidget is for Android"
                ],
                "answer": "StatelessWidget cannot change its state during runtime; StatefulWidget can dynamically rebuild when state variables modify",
                "explanation": "Stateless widgets are immutable. Stateful widgets maintain state that can change, triggering rebuilds via setState."
            },
            {
                "id": "ad_m2",
                "question": "What is the purpose of an 'Intent' in Android development?",
                "options": [
                    "A messaging object used to request an action from another app component (like starting an Activity)",
                    "A variable setting for compiling Android APKs",
                    "A background thread that garbage collects memory",
                    "A security key used to publish apps to Play Store"
                ],
                "answer": "A messaging object used to request an action from another app component (like starting an Activity)",
                "explanation": "Intents facilitate communication between activities, services, and broadcast receivers within and across apps."
            },
            {
                "id": "ad_m3",
                "question": "What is the role of React Native in app development?",
                "options": [
                    "A framework developed by Meta to build native apps using React and JavaScript",
                    "An IDE used to compile Swift",
                    "A library for drawing 2D vector shapes",
                    "An Android database management engine"
                ],
                "answer": "A framework developed by Meta to build native apps using React and JavaScript",
                "explanation": "React Native compiles JS code into native platform UI components rather than rendering in web views, enabling native performance."
            },
            {
                "id": "ad_m4",
                "question": "What is 'Autolayout' in iOS development?",
                "options": [
                    "A constraint-based layout system that dynamically calculates the size and position of views based on relationships",
                    "An automatic app compiler built into Xcode",
                    "A design library for dark mode theme colors",
                    "A tool used to publish apps to App Store automatically"
                ],
                "answer": "A constraint-based layout system that dynamically calculates the size and position of views based on relationships",
                "explanation": "Auto Layout allows developers to create responsive user interfaces that adapt to screen size, device orientation, and content changes."
            },
            {
                "id": "ad_m5",
                "question": "What is Dart in mobile development?",
                "options": [
                    "The programming language used to write Flutter apps",
                    "A database queries engine",
                    "A testing framework for Android devices",
                    "An iOS app package extension (.dart)"
                ],
                "answer": "The programming language used to write Flutter apps",
                "explanation": "Dart is Google's client-optimized programming language, optimized for fast UI rendering and hot reloading."
            }
        ],
        "hard": [
            {
                "id": "ad_h1",
                "question": "What is the purpose of 'Coroutines' in Kotlin Android development?",
                "options": [
                    "To manage asynchronous tasks and background threads in a clean, sequential style, avoiding callback hell",
                    "To convert Java classes into Kotlin automatically",
                    "To manage layouts on dual-screen folding devices",
                    "To generate code snippets at build time"
                ],
                "answer": "To manage asynchronous tasks and background threads in a clean, sequential style, avoiding callback hell",
                "explanation": "Coroutines provide a cooperative multitasking model, enabling non-blocking, clean asynchronous code that is extremely lightweight."
            },
            {
                "id": "ad_h2",
                "question": "What is ARC (Automatic Reference Counting) in iOS Swift development?",
                "options": [
                    "A compile-time memory management system that tracks and manages app memory usage by deallocating objects with zero references",
                    "A runtime garbage collector that pauses threads to scan heap allocations",
                    "A network protocol used to stream video feeds",
                    "An automated unit testing tool in Xcode"
                ],
                "answer": "A compile-time memory management system that tracks and manages app memory usage by deallocating objects with zero references",
                "explanation": "ARC inserts retain and release calls automatically during Swift compilation, avoiding standard runtime garbage collection overhead."
            },
            {
                "id": "ad_h3",
                "question": "How do you prevent 'retaining cycles' (memory leaks) in Swift?",
                "options": [
                    "By using 'weak' or 'unowned' references inside closures and relations",
                    "By calling malloc and free manually",
                    "By restarting the device periodically",
                    "By disabling multi-threading support in Xcode settings"
                ],
                "answer": "By using 'weak' or 'unowned' references inside closures and relations",
                "explanation": "Declaring references as weak or unowned prevents strong reference cycles, which keep objects alive in memory even after they are no longer needed."
            },
            {
                "id": "ad_h4",
                "question": "What is the difference between standard React Native and a 'native bridge' mechanism?",
                "options": [
                    "The bridge serializes messages between JavaScript threads and Native UI threads asynchronously",
                    "The bridge compile JS directly to C++ source binaries",
                    "The bridge acts as an offline cache storage engine",
                    "React Native has deprecated the bridge mechanism in favor of styling components"
                ],
                "answer": "The bridge serializes messages between JavaScript threads and Native UI threads asynchronously",
                "explanation": "Traditionally, React Native relies on a bridge that uses JSON-based messaging to communicate between JavaScript and native modules."
            },
            {
                "id": "ad_h5",
                "question": "In Android architecture components, what is the role of LiveData / StateFlow?",
                "options": [
                    "To provide lifecycle-aware observable data holders that update UI components when underlying database structures change",
                    "To speed up media file uploads to server locations",
                    "To secure background data communication with encryption algorithms",
                    "To manage screen lock settings during app use"
                ],
                "answer": "To provide lifecycle-aware observable data holders that update UI components when underlying database structures change",
                "explanation": "LiveData and StateFlow allow UI layers to observe data changes safely, automatically complying with Activity/Fragment lifecycle states."
            }
        ]
    },
    "AI/ML Developer": {
        "easy": [
            {
                "id": "ai_e1",
                "question": "What does AI stand for?",
                "options": [
                    "Artificial Intelligence",
                    "Automated Integration",
                    "Applied Informatics",
                    "Algorithmic Improvement"
                ],
                "answer": "Artificial Intelligence",
                "explanation": "AI stands for Artificial Intelligence, which simulates human intelligence in machines."
            },
            {
                "id": "ai_e2",
                "question": "Which language is most popular for AI and Machine Learning development?",
                "options": ["C++", "Java", "Python", "Swift"],
                "answer": "Python",
                "explanation": "Python is the primary language for AI/ML due to its rich ecosystem of libraries (TensorFlow, PyTorch, scikit-learn)."
            },
            {
                "id": "ai_e3",
                "question": "What is the main goal of Machine Learning?",
                "options": [
                    "Creating web pages and stylesheets",
                    "Building algorithms that learn patterns from data and make predictions",
                    "Managing database user permissions",
                    "Compiling code to run faster on standard CPUs"
                ],
                "answer": "Building algorithms that learn patterns from data and make predictions",
                "explanation": "Machine learning focuses on teaching computers to learn from data without being explicitly programmed."
            },
            {
                "id": "ai_e4",
                "question": "What is an 'epoch' in neural network training?",
                "options": [
                    "One complete pass of the entire training dataset through the neural network",
                    "A tool used to plot statistical metrics",
                    "The time it takes to compile a model file",
                    "A database table containing weight metrics"
                ],
                "answer": "One complete pass of the entire training dataset through the neural network",
                "explanation": "An epoch indicates that the network has analyzed every sample in the training set once."
            },
            {
                "id": "ai_e5",
                "question": "What is a 'neuron' in an artificial neural network?",
                "options": [
                    "A mathematical node that processes inputs, applies weights, and passes the output through an activation function",
                    "A hardware processor core on the GPU",
                    "A row inside the training spreadsheet dataset",
                    "An API endpoint serving model predictions"
                ],
                "answer": "A mathematical node that processes inputs, applies weights, and passes the output through an activation function",
                "explanation": "Artificial neurons model biological neurons, calculating weighted sums of inputs and applying non-linear activation functions."
            }
        ],
        "medium": [
            {
                "id": "ai_m1",
                "question": "What is the purpose of an 'Activation Function' in a neural network?",
                "options": [
                    "To introduce non-linearity, allowing the network to learn complex patterns",
                    "To activate GPU acceleration during model compiles",
                    "To format predictions as string outputs",
                    "To reset network weights to zero after each epoch"
                ],
                "answer": "To introduce non-linearity, allowing the network to learn complex patterns",
                "explanation": "Without non-linear activation functions (like ReLU, Sigmoid), neural networks would collapse into simple linear models regardless of depth."
            },
            {
                "id": "ai_m2",
                "question": "What does NLP stand for in AI?",
                "options": [
                    "Natural Language Processing",
                    "Neural Logical Programming",
                    "Network Layer Protocol",
                    "Next-Level Prediction"
                ],
                "answer": "Natural Language Processing",
                "explanation": "NLP is a subfield of AI concerned with the interactions between computers and human language."
            },
            {
                "id": "ai_m3",
                "question": "What is the role of PyTorch and TensorFlow?",
                "options": [
                    "Open-source deep learning frameworks providing automatic differentiation and GPU acceleration",
                    "Web hosting services for deploying AI apps",
                    "Database engines optimized for neural weight storage",
                    "Python packaging tools to install dependencies"
                ],
                "answer": "Open-source deep learning frameworks providing automatic differentiation and GPU acceleration",
                "explanation": "PyTorch (by Meta) and TensorFlow (by Google) are the leading deep learning libraries used globally to build complex neural networks."
            },
            {
                "id": "ai_m4",
                "question": "What is the difference between supervised and unsupervised learning?",
                "options": [
                    "Supervised learning uses labeled training data; Unsupervised learning finds patterns in unlabeled data",
                    "Unsupervised learning does not require computer processors",
                    "Supervised learning is only for classification, unsupervised is only for regression",
                    "There is no functional difference between them"
                ],
                "answer": "Supervised learning uses labeled training data; Unsupervised learning finds patterns in unlabeled data",
                "explanation": "Supervised learning maps inputs to outputs using target labels, whereas unsupervised learning clusters and extracts structures from raw input features."
            },
            {
                "id": "ai_m5",
                "question": "What does a Convolutional Neural Network (CNN) excel at processing?",
                "options": ["Grid-like data patterns, such as image and video recognition", "Relational database tables", "Text documents in PDF format only", "Network security log events"],
                "answer": "Grid-like data patterns, such as image and video recognition",
                "explanation": "CNNs use convolutional layers to extract spatial features (edges, shapes, objects), making them highly suitable for computer vision."
            }
        ],
        "hard": [
            {
                "id": "ai_h1",
                "question": "What is the 'Transformer' architecture in Deep Learning?",
                "options": [
                    "An architecture relying on self-attention mechanisms to process sequential data in parallel, replacing recurrence (RNNs)",
                    "A tool used to transform tabular datasets into standard formats",
                    "A network protocol that compresses image files on GPUs",
                    "An optimization package that increases compiler speeds"
                ],
                "answer": "An architecture relying on self-attention mechanisms to process sequential data in parallel, replacing recurrence (RNNs)",
                "explanation": "Introduced in 'Attention Is All You Need' (2017), Transformers process text sequences in parallel, allowing massive pre-training that underlies modern LLMs (GPT, Gemini)."
            },
            {
                "id": "ai_h2",
                "question": "How does the 'Self-Attention' mechanism work in Transformers?",
                "options": [
                    "It calculates weights for every word in a sequence relative to all other words, capturing contextual relationships",
                    "It automatically deletes words that are not in the dictionary",
                    "It trains separate neural layers to optimize memory bandwidth",
                    "It matches words to pre-saved embeddings without updating weights"
                ],
                "answer": "It calculates weights for every word in a sequence relative to all other words, capturing contextual relationships",
                "explanation": "Self-attention maps input queries, keys, and values to capture dependencies between tokens regardless of their distance in the sequence."
            },
            {
                "id": "ai_h3",
                "question": "What does 'Gradient Descent' do, and how does Stochastic Gradient Descent (SGD) differ?",
                "options": [
                    "Gradient descent finds local minima by updating weights using the entire dataset; SGD updates weights using single random samples or mini-batches",
                    "SGD compiles models dynamically, while gradient descent runs them interpretively",
                    "Gradient descent is for unsupervised algorithms, SGD is for supervised networks",
                    "There is no difference in weight update calculations"
                ],
                "answer": "Gradient descent finds local minima by updating weights using the entire dataset; SGD updates weights using single random samples or mini-batches",
                "explanation": "SGD updates model parameters much more frequently with less memory, introducing noise that can help escape local minima during loss optimization."
            },
            {
                "id": "ai_h4",
                "question": "What is the function of the 'Adam' optimizer?",
                "options": [
                    "An optimization algorithm that computes adaptive learning rates for each parameter, combining momentum and RMSProp characteristics",
                    "A tool used to generate random weights at epoch start",
                    "A python method used to evaluate cross-validation splits",
                    "A deep learning package used to serialize models into files"
                ],
                "answer": "An optimization algorithm that computes adaptive learning rates for each parameter, combining momentum and RMSProp characteristics",
                "explanation": "Adam (Adaptive Moment Estimation) stores exponentially decaying average of past gradients and squared gradients to scale learning steps."
            },
            {
                "id": "ai_h5",
                "question": "What is 'Fine-Tuning' in LLM and Deep Learning development?",
                "options": [
                    "Taking a pre-trained model and training it further on a smaller, task-specific dataset to adapt its capabilities",
                    "Configuring fine-grained integer metrics in database tables",
                    "Debugging syntax errors line-by-line during compiles",
                    "Deleting redundant parameters to fit models into CPU cores"
                ],
                "answer": "Taking a pre-trained model and training it further on a smaller, task-specific dataset to adapt its capabilities",
                "explanation": "Fine-tuning updates a pre-trained model's weights on domain-specific data, leveraging existing features to achieve high accuracy with minimal training data."
            }
        ]
    },
    "Cybersecurity Specialist": {
        "easy": [
            {
                "id": "cs_e1",
                "question": "What is a firewall?",
                "options": [
                    "A security system that monitors and controls incoming and outgoing network traffic based on rules",
                    "A cooling device for server racks",
                    "A computer backup system",
                    "A programming tool to debug syntax"
                ],
                "answer": "A security system that monitors and controls incoming and outgoing network traffic based on rules",
                "explanation": "Firewalls establish a barrier between a trusted internal network and untrusted external networks (like the internet)."
            },
            {
                "id": "cs_e2",
                "question": "What is 'phishing'?",
                "options": [
                    "A social engineering attack where attackers trick users into sharing sensitive details via deceptive emails",
                    "A database queries optimization strategy",
                    "The process of searching networks for open ports",
                    "A network diagnostics script tool"
                ],
                "answer": "A social engineering attack where attackers trick users into sharing sensitive details via deceptive emails",
                "explanation": "Phishing emails impersonate reputable sources to steal user credentials, financial info, or distribute malware."
            },
            {
                "id": "cs_e3",
                "question": "What does HTTPS stand for, and why is it preferred over HTTP?",
                "options": [
                    "Hypertext Transfer Protocol Secure; it encrypts the communication channel to protect data privacy",
                    "High Tech Port System; it loads web pages faster",
                    "Hyperlink Protocol Site; it accepts more video connections",
                    "There is no difference in security terms"
                ],
                "answer": "Hypertext Transfer Protocol Secure; it encrypts the communication channel to protect data privacy",
                "explanation": "HTTPS uses SSL/TLS encryption to ensure data transmitted between the client and server is secure against interception."
            },
            {
                "id": "cs_e4",
                "question": "What is a 'strong password'?",
                "options": [
                    "A long, complex password containing letters, numbers, and symbols, and unique for every account",
                    "A password containing your name and birth date",
                    "The same password you reuse for all profiles",
                    "A password saved in a plain text file on your desktop"
                ],
                "answer": "A long, complex password containing letters, numbers, and symbols, and unique for every account",
                "explanation": "Complexity and uniqueness prevent dictionary attacks, credential stuffing, and brute force intrusions."
            },
            {
                "id": "cs_e5",
                "question": "What is malware?",
                "options": [
                    "Malicious software designed to disrupt, damage, or gain unauthorized access to computer systems",
                    "A package used to manage database queries",
                    "A type of network hardware router",
                    "A code compile diagnostic utility"
                ],
                "answer": "Malicious software designed to disrupt, damage, or gain unauthorized access to computer systems",
                "explanation": "Malware is a broad term encompassing viruses, worms, trojans, ransomware, and spyware."
            }
        ],
        "medium": [
            {
                "id": "cs_m1",
                "question": "What is SQL Injection (SQLi)?",
                "options": [
                    "An attack where malicious SQL statements are inserted into entry fields for execution (e.g. to bypass login)",
                    "A technique to speed up database query responses",
                    "The process of exporting SQL tables into JSON formats",
                    "A software updates script for SQL servers"
                ],
                "answer": "An attack where malicious SQL statements are inserted into entry fields for execution (e.g. to bypass login)",
                "explanation": "SQL Injection occurs when user inputs are directly concatenated into SQL queries rather than using parameterized queries."
            },
            {
                "id": "cs_m2",
                "question": "What does a VPN (Virtual Private Network) do?",
                "options": [
                    "It encrypts your internet traffic and routes it through a secure tunnel to mask your IP address and protect data",
                    "It physically speeds up your local internet connection bandwidth",
                    "It monitors server logs for antivirus updates",
                    "It registers domain names on the public internet"
                ],
                "answer": "It encrypts your internet traffic and routes it through a secure tunnel to mask your IP address and protect data",
                "explanation": "VPNs encrypt data packets at the sender and decrypt them at the target gateway, protecting details from local network snooping."
            },
            {
                "id": "cs_m3",
                "question": "What is Cross-Site Scripting (XSS)?",
                "options": [
                    "An attack where malicious scripts are injected into otherwise benign and trusted websites, executing in the victim's browser",
                    "A security practice that blocks scripts from loading",
                    "The process of styles sheet compression",
                    "A database replication technique"
                ],
                "answer": "An attack where malicious scripts are injected into otherwise benign and trusted websites, executing in the victim's browser",
                "explanation": "XSS occurs when an application includes untrusted data in a web page without proper validation or escaping, allowing attackers to access cookies/tokens."
            },
            {
                "id": "cs_m4",
                "question": "What does DDoS stand for?",
                "options": [
                    "Distributed Denial of Service",
                    "Domain Data Operating System",
                    "Direct Database Optimization System",
                    "Decrypted Document Security"
                ],
                "answer": "Distributed Denial of Service",
                "explanation": "A DDoS attack attempts to make an online service unavailable by overwhelming it with traffic from multiple distributed compromised systems."
            },
            {
                "id": "cs_m5",
                "question": "What is symmetric encryption?",
                "options": [
                    "An encryption method that uses the same key for both encrypting and decrypting data",
                    "An encryption method using distinct public and private keys",
                    "A hashing algorithm that cannot be decrypted",
                    "A security check applied to firewalls"
                ],
                "answer": "An encryption method that uses the same key for both encrypting and decrypting data",
                "explanation": "Symmetric algorithms (like AES) require both parties to securely share and keep a single secret key."
            }
        ],
        "hard": [
            {
                "id": "cs_h1",
                "question": "What is asymmetric cryptography, and how does it differ from symmetric cryptography?",
                "options": [
                    "Asymmetric uses a key pair (public key to encrypt, private key to decrypt), whereas symmetric uses the same key for both",
                    "Asymmetric requires manual decryption keys on every compile",
                    "Asymmetric cryptography is deprecated in favor of MD5 hashing",
                    "There is no difference; they are mathematical synonyms"
                ],
                "answer": "Asymmetric uses a key pair (public key to encrypt, private key to decrypt), whereas symmetric uses the same key for both",
                "explanation": "Asymmetric encryption (like RSA) solves the key-distribution problem because public keys can be distributed openly, while private keys remain secret."
            },
            {
                "id": "cs_h2",
                "question": "What is a 'Zero-Day' exploit?",
                "options": [
                    "An attack that targets a software vulnerability that is unknown to the vendor, meaning there is zero days of patch protection",
                    "An optimization exploit that makes servers run in zero seconds",
                    "A security scan that returns zero errors",
                    "A vulnerability that is exactly zero years old"
                ],
                "answer": "An attack that targets a software vulnerability that is unknown to the vendor, meaning there is zero days of patch protection",
                "explanation": "Zero-day exploits present critical risks because no patch exists, leaving systems vulnerable until a fix is designed and deployed."
            },
            {
                "id": "cs_h3",
                "question": "How does a Buffer Overflow vulnerability occur?",
                "options": [
                    "When an application writes more data to a block of memory (buffer) than it was allocated, overwriting adjacent memory space",
                    "When database storage drives run out of hard drive space",
                    "When too many network users connect to a server simultaneously",
                    "When variables are declared without initial value assignments"
                ],
                "answer": "When an application writes more data to a block of memory (buffer) than it was allocated, overwriting adjacent memory space",
                "explanation": "Buffer overflows can corrupt data, crash programs, or overwrite memory execution pointers (like return addresses) to execute arbitrary shellcode."
            },
            {
                "id": "cs_h4",
                "question": "What is the purpose of Salt in cryptographic password hashing?",
                "options": [
                    "To add random data to password inputs before hashing, preventing rainbow table attacks and matching duplicate hashes",
                    "To compress the hashed output size to conserve memory space",
                    "To verify that the password contains numbers and symbols",
                    "To speed up the password verification check time"
                ],
                "answer": "To add random data to password inputs before hashing, preventing rainbow table attacks and matching duplicate hashes",
                "explanation": "Salting ensures that two identical passwords yield different hashes, rendering pre-computed hash lookup tables (rainbow tables) useless."
            },
            {
                "id": "cs_h5",
                "question": "What does a SIEM (Security Information and Event Management) system do?",
                "options": [
                    "Collects and analyzes security log data from across an enterprise in real-time to detect threats and manage compliance",
                    "Automatically compiles firewall rules into visual dashboards",
                    "Installs antivirus programs onto client laptops",
                    "Encrypts database communication channels automatically"
                ],
                "answer": "Collects and analyzes security log data from across an enterprise in real-time to detect threats and manage compliance",
                "explanation": "SIEM aggregates log data, correlates events, sends alerts for anomalies, and compiles audit reports for compliance frameworks."
            }
        ]
    },
    "DevOps Engineer": {
        "easy": [
            {
                "id": "do_e1",
                "question": "What does CI/CD stand for in modern software practices?",
                "options": [
                    "Continuous Integration and Continuous Deployment",
                    "Computer Integration and Code Delivery",
                    "Certified Installer and Connection Diagnostic",
                    "Compiler Initialization and Core Development"
                ],
                "answer": "Continuous Integration and Continuous Deployment",
                "explanation": "CI/CD stands for Continuous Integration (merging developer code frequently) and Continuous Delivery/Deployment (automating the release pipeline)."
            },
            {
                "id": "do_e2",
                "question": "Which tool is commonly used to package applications into isolated container environments?",
                "options": ["Apache", "Docker", "Git", "Jenkins"],
                "answer": "Docker",
                "explanation": "Docker is the standard platform used to compile and run applications inside lightweight container packages."
            },
            {
                "id": "do_e3",
                "question": "What is the primary function of Git in a DevOps environment?",
                "options": [
                    "Hosting virtual servers",
                    "Tracking version history and facilitating code collaboration",
                    "Automating container orchestration",
                    "Compiling Java files into native applications"
                ],
                "answer": "Tracking version history and facilitating code collaboration",
                "explanation": "Git is a distributed version control system used to track changes in source code during software development."
            },
            {
                "id": "do_e4",
                "question": "Which of the following is a popular automation server used to build CI/CD pipelines?",
                "options": ["Kubernetes", "Jenkins", "Nginx", "Figma"],
                "answer": "Jenkins",
                "explanation": "Jenkins is an open-source automation server that enables developers to build, test, and deploy their software continuously."
            },
            {
                "id": "do_e5",
                "question": "Which Docker command is used to compile an image from a local Dockerfile?",
                "options": ["docker run", "docker build", "docker compile", "docker push"],
                "answer": "docker build",
                "explanation": "The 'docker build' command builds an image from a Dockerfile and a context."
            }
        ],
        "medium": [
            {
                "id": "do_m1",
                "question": "What is Kubernetes primarily used for?",
                "options": [
                    "Writing Python backend scripts",
                    "Orchestrating, scaling, and managing containerized applications",
                    "Hosting centralized Git repositories",
                    "Designing graphics layouts for web pages"
                ],
                "answer": "Orchestrating, scaling, and managing containerized applications",
                "explanation": "Kubernetes is an open-source container orchestration system for automating software deployment, scaling, and management."
            },
            {
                "id": "do_m2",
                "question": "In HashiCorp Terraform, what does the 'terraform apply' command accomplish?",
                "options": [
                    "Creates a preview plan of infrastructure changes",
                    "Executes the actions proposed in a terraform plan to reach desired configuration state",
                    "Deletes all active infrastructure resources",
                    "Installs provider plugins in the workspace"
                ],
                "answer": "Executes the actions proposed in a terraform plan to reach desired configuration state",
                "explanation": "'terraform apply' is used to deploy the resource configurations to the cloud provider, applying additions, updates, or deletions."
            },
            {
                "id": "do_m3",
                "question": "What does Infrastructure as Code (IaC) refer to?",
                "options": [
                    "Writing inline comments explaining network architecture",
                    "Managing and provisioning computing infrastructure through machine-readable definition files",
                    "Compiling server kernel scripts to optimize speed",
                    "Designing visual wireframes representing cloud services"
                ],
                "answer": "Managing and provisioning computing infrastructure through machine-readable definition files",
                "explanation": "IaC allows developers to treat server and database configurations as code, enabling automation, versioning, and repeat deployments."
            },
            {
                "id": "do_m4",
                "question": "Which automation tool uses YAML-formatted 'Playbooks' for configuration management?",
                "options": ["Ansible", "Jenkins", "Git", "Maven"],
                "answer": "Ansible",
                "explanation": "Ansible uses declarative YAML playbooks to configure servers, deploy packages, and orchestrate tasks without agents."
            },
            {
                "id": "do_m5",
                "question": "What is the purpose of the '.dockerignore' file in Docker projects?",
                "options": [
                    "It lists folders that must be deleted from the local disk during build",
                    "It prevents local files/folders from being copied into the Docker image build context",
                    "It tells Docker to ignore errors during container boot",
                    "It encrypts private environment files in the image"
                ],
                "answer": "It prevents local files/folders from being copied into the Docker image build context",
                "explanation": ".dockerignore keeps build contexts small and secures images by preventing local logs, node_modules, or credentials from copying into builds."
            }
        ],
        "hard": [
            {
                "id": "do_h1",
                "question": "What is the role of the 'kube-apiserver' component in a Kubernetes control plane?",
                "options": [
                    "It manages the local worker node container runtime lifecycles",
                    "It serves as the front-end for the control plane, exposing the Kubernetes API and validating configurations",
                    "It acts as a distributed key-value store for storing cluster data state",
                    "It schedules pods to run on specific worker nodes"
                ],
                "answer": "It serves as the front-end for the control plane, exposing the Kubernetes API and validating configurations",
                "explanation": "The API server is the gateway for cluster interactions, handling REST operations and validating pod configs before persisting them to etcd."
            },
            {
                "id": "do_h2",
                "question": "What is the key difference between Git's 'merge' and 'rebase' operations?",
                "options": [
                    "Merge is only for local branches; Rebase is only for remote repositories",
                    "Merge creates a unique merge commit preserving original history logs; Rebase rewrites/moves commits to the tip of target branch for linear history",
                    "Rebase deletes the original branch files, while merge keeps them intact",
                    "There is no difference in commit history structure"
                ],
                "answer": "Merge creates a unique merge commit preserving original history logs; Rebase rewrites/moves commits to the tip of target branch for linear history",
                "explanation": "Merge keeps commits chronologically intact but adds a merge commit. Rebase linearizes history by reapplying commits one by one on top of the target branch, which clean-up history but rewrites commit SHAs."
            },
            {
                "id": "do_h3",
                "question": "How does HashiCorp Terraform map real-world cloud resources to your configuration files?",
                "options": [
                    "By querying cloud provider metadata in real-time on every command without caching",
                    "Using a local or remote state file (terraform.tfstate) to preserve resource mapping metadata",
                    "By tagging all resources with the developer's email address",
                    "Using an encrypted database table stored inside the terraform binary"
                ],
                "answer": "Using a local or remote state file (terraform.tfstate) to preserve resource mapping metadata",
                "explanation": "Terraform maintains resource mapping status in the state file. If state is corrupted, Terraform cannot track existing deployments correctly."
            },
            {
                "id": "do_h4",
                "question": "What is a 'Canary Deployment' strategy?",
                "options": [
                    "Deploying updates to all production servers simultaneously at midnight",
                    "Releasing new software versions to a small subset of servers or users to test stability before full rollout",
                    "Deploying software on hardware endpoints located in physical mines",
                    "A security practice of injecting simulated viruses to test threat alerts"
                ],
                "answer": "Releasing new software versions to a small subset of servers or users to test stability before full rollout",
                "explanation": "Canary deployment exposes updates to a fraction of actual traffic, monitoring logs and rollback requirements before full traffic transfer."
            },
            {
                "id": "do_h5",
                "question": "What does the Git command 'git cherry-pick' accomplish?",
                "options": [
                    "Selects the most stable remote repository branch to clone",
                    "Applies the changes introduced by specific existing commits onto the current branch",
                    "Deletes files that are not staged in the Git index",
                    "Reorganizes local commits in alphabetical order"
                ],
                "answer": "Applies the changes introduced by specific existing commits onto the current branch",
                "explanation": "Cherry-pick takes a commit SHA from any branch and applies it as a new commit onto the checked-out branch, avoiding full branch merges."
            }
        ]
    },
    "Cloud Architect": {
        "easy": [
            {
                "id": "ca_e1",
                "question": "What is Cloud Computing?",
                "options": [
                    "Computing tasks performed on physical local hardware drives only",
                    "The delivery of computing services (servers, storage, databases) over the internet",
                    "A wireless internet protocol used inside offices",
                    "A weather prediction algorithm"
                ],
                "answer": "The delivery of computing services (servers, storage, databases) over the internet",
                "explanation": "Cloud computing offers services on-demand over the internet on a pay-as-you-go pricing basis."
            },
            {
                "id": "ca_e2",
                "question": "Which of these is a major global public cloud service provider?",
                "options": ["Django", "Amazon Web Services (AWS)", "Figma", "WordPress"],
                "answer": "Amazon Web Services (AWS)",
                "explanation": "AWS is the leading public cloud provider, alongside Microsoft Azure and Google Cloud Platform (GCP)."
            },
            {
                "id": "ca_e3",
                "question": "What does SaaS stand for in cloud service models?",
                "options": [
                    "Software as a Service",
                    "Server as an Analyst",
                    "Security as a Standard",
                    "System and Application Service"
                ],
                "answer": "Software as a Service",
                "explanation": "SaaS delivers software applications over the internet, managed fully by the vendor (e.g. Gmail, Salesforce)."
            },
            {
                "id": "ca_e4",
                "question": "What is the primary purpose of a Cloud Content Delivery Network (CDN)?",
                "options": [
                    "To build custom database queries",
                    "To cache and deliver web content closer to users geographic locations, reducing latency",
                    "To back up raw server database tables",
                    "To block cross-origin requests at firewalls"
                ],
                "answer": "To cache and deliver web content closer to users geographic locations, reducing latency",
                "explanation": "CDNs store copies of static website files at edge servers globally, allowing fast retrieval for regional visitors."
            },
            {
                "id": "ca_e5",
                "question": "Which cloud service model provides operating systems, runtimes, and databases, freeing developers from managing hardware infrastructure?",
                "options": ["IaaS", "PaaS", "SaaS", "DaaS"],
                "answer": "PaaS",
                "explanation": "PaaS (Platform as a Service) provides execution platforms (like Heroku, AWS Elastic Beanstalk) so developers focus on writing applications."
            }
        ],
        "medium": [
            {
                "id": "ca_m1",
                "question": "What is the main function of an AWS Virtual Private Cloud (VPC)?",
                "options": [
                    "To backup media files to S3 buckets automatically",
                    "To provision a logically isolated section of the cloud to launch resources in a custom virtual network",
                    "To accelerate GPU compiler speeds",
                    "To manage user access passwords across databases"
                ],
                "answer": "To provision a logically isolated section of the cloud to launch resources in a custom virtual network",
                "explanation": "A VPC grants full control over virtual networking features like subnets, IP ranges, routing tables, and gateways."
            },
            {
                "id": "ca_m2",
                "question": "What does 'Serverless Computing' imply in cloud architecture?",
                "options": [
                    "Running code without any underlying hardware servers",
                    "Developers write logic code, and the cloud provider handles machine resource allocation and scaling dynamically",
                    "Running applications entirely inside client browsers",
                    "Deploying software on physical hardware servers locally"
                ],
                "answer": "Developers write logic code, and the cloud provider handles machine resource allocation and scaling dynamically",
                "explanation": "Serverless (like AWS Lambda) abstract infrastructure. Customers only pay for actual execution run times, not idle server reserves."
            },
            {
                "id": "ca_m3",
                "question": "What is the purpose of AWS IAM (Identity and Access Management)?",
                "options": [
                    "To scale web applications horizontally during high traffic",
                    "To securely control authentication and authorize access to cloud services and resources",
                    "To monitor database connection latency stats",
                    "To host static web page files"
                ],
                "answer": "To securely control authentication and authorize access to cloud services and resources",
                "explanation": "IAM manages user accounts, roles, access keys, policies, and permissions in the cloud subscription."
            },
            {
                "id": "ca_m4",
                "question": "What is the primary role of a Load Balancer in cloud design?",
                "options": [
                    "To compress database tables automatically",
                    "To distribute incoming application traffic across multiple target servers, ensuring high availability and fault tolerance",
                    "To block SQL Injection attacks at the subnet level",
                    "To scale down database storage sizes"
                ],
                "answer": "To distribute incoming application traffic across multiple target servers, ensuring high availability and fault tolerance",
                "explanation": "Load balancers distribute work evenly to prevent single server bottlenecks and handle hardware failures gracefully."
            },
            {
                "id": "ca_m5",
                "question": "What does 'High Availability' (HA) refer to?",
                "options": [
                    "Creating massive backup hard drives on-premise",
                    "Designing systems to operate continuously with minimal downtime, using redundant components across multiple locations",
                    "Encrypting server communications with high security keys",
                    "Running applications on high-frequency CPU cores only"
                ],
                "answer": "Designing systems to operate continuously with minimal downtime, using redundant components across multiple locations",
                "explanation": "High Availability utilizes multiple availability zones (AZs) and redundant paths to guarantee services remain online if one datacenter loses power."
            }
        ],
        "hard": [
            {
                "id": "ca_h1",
                "question": "What is the CAP Theorem statement in distributed data store architectures?",
                "options": [
                    "A system can guarantee at most two out of: Consistency, Availability, and Partition tolerance",
                    "A database must limit connections based on CPU, RAM, and storage limits",
                    "A distributed cluster must run inside a single availability zone",
                    "It is a design rule that limits database sizes to terabytes"
                ],
                "answer": "A system can guarantee at most two out of: Consistency, Availability, and Partition tolerance",
                "explanation": "CAP Theorem states that in the event of network partitions, a distributed system must choose between returning consistent data (C) or remaining available (A)."
            },
            {
                "id": "ca_h2",
                "question": "In cloud security, how do Security Groups differ from Network Access Control Lists (NACLs)?",
                "options": [
                    "Security Groups are stateful and operate at the instance level; NACLs are stateless and operate at the subnet level",
                    "Security Groups are stateless; NACLs are stateful structures",
                    "Security Groups filter subnet routes, NACLs filter individual instance ports",
                    "There is no difference; they are security synonyms"
                ],
                "answer": "Security Groups are stateful and operate at the instance level; NACLs are stateless and operate at the subnet level",
                "explanation": "Security Group rules automatically allow return traffic (stateful). NACLs require separate inbound and outbound rule setups (stateless)."
            },
            {
                "id": "ca_h3",
                "question": "What does the 'Shared Responsibility Model' mean in public cloud security?",
                "options": [
                    "The cloud provider and customer divide responsibility: the provider secures infrastructure, the customer secures data and access configurations",
                    "The provider assumes 100% of all security liability and data protection risks",
                    "Multiple customers share access keys to database servers",
                    "DevOps teams share passwords with network administrators"
                ],
                "answer": "The cloud provider and customer divide responsibility: the provider secures infrastructure, the customer secures data and access configurations",
                "explanation": "Under this model, AWS/Azure secures physical facilities, hosts, and virtualizations. The customer manages OS patches, IAM, configurations, and data encryption."
            },
            {
                "id": "ca_h4",
                "question": "What is the core difference between horizontal scaling and vertical scaling?",
                "options": [
                    "Horizontal scaling adds more instances/machines; Vertical scaling adds more CPU/RAM capacity to an existing machine",
                    "Horizontal scaling is only for databases; Vertical scaling is for web servers",
                    "Vertical scaling requires zero downtime, horizontal always requires a restart",
                    "There is no difference; both are terms for network bandwidth increases"
                ],
                "answer": "Horizontal scaling adds more instances/machines; Vertical scaling adds more CPU/RAM capacity to an existing machine",
                "explanation": "Vertical scaling (scaling up) has hardware limits and usually causes downtime. Horizontal scaling (scaling out) handles massive loads by distributing requests to clone nodes."
            },
            {
                "id": "ca_h5",
                "question": "Why is the Infrastructure as Code (IaC) dry-run phase (e.g. 'terraform plan') essential in enterprise environments?",
                "options": [
                    "It calculates the monthly cloud hosting costs before deploying",
                    "It previews changes to confirm what resources will be created, modified, or destroyed before making edits",
                    "It compiles configurations to run on local hardware",
                    "It automatically creates databases in the backup cloud"
                ],
                "answer": "It previews changes to confirm what resources will be created, modified, or destroyed before making edits",
                "explanation": "Terraform plan reviews execution plans against state files, preventing unintended updates that could destroy active databases or services."
            }
        ]
    },
    "UI/UX Designer": {
        "easy": [
            {
                "id": "ui_e1",
                "question": "What does UI stand for in digital product design?",
                "options": ["User Interface", "User Integration", "Universal Index", "User Interaction"],
                "answer": "User Interface",
                "explanation": "UI refers to the visual layout and interactive components of an application (buttons, forms, typography, colors)."
            },
            {
                "id": "ui_e2",
                "question": "What does UX stand for?",
                "options": ["User Experience", "User Expansion", "Universal Exchange", "User Xenon"],
                "answer": "User Experience",
                "explanation": "UX refers to the overall experience and feeling a user has when interacting with a digital product or system."
            },
            {
                "id": "ui_e3",
                "question": "Which software is currently the standard vector design and prototyping tool for UI/UX teams?",
                "options": ["Figma", "Xcode", "Android Studio", "PyCharm"],
                "answer": "Figma",
                "explanation": "Figma is a collaborative, web-based vector design and prototyping application widely used in the industry."
            },
            {
                "id": "ui_e4",
                "question": "What is a 'Wireframe' in UI design?",
                "options": [
                    "A low-fidelity structural layout representing the page element architecture before visual details are applied",
                    "A high-fidelity prototype loaded with actual animations and colors",
                    "The code structure representing database tables",
                    "A physical layout template printed on paper only"
                ],
                "answer": "A low-fidelity structural layout representing the page element architecture before visual details are applied",
                "explanation": "Wireframes represent the structural skeleton, focusing on spacing, hierarchy, and content placement without styling."
            },
            {
                "id": "ui_e5",
                "question": "Why is 'Color Contrast' check important in UI layout design?",
                "options": [
                    "To ensure page loads run faster on mobile devices",
                    "To guarantee accessibility, ensuring text remains readable for users with visual impairments",
                    "To fit file sizes into database requirements",
                    "To lock color variations from changes"
                ],
                "answer": "To guarantee accessibility, ensuring text remains readable for users with visual impairments",
                "explanation": "Contrast checks verify ratio compliance (WCAG standards) so text stands out clearly against the background."
            }
        ],
        "medium": [
            {
                "id": "ui_m1",
                "question": "What does 'Information Architecture' (IA) refer to?",
                "options": [
                    "The process of server capacity planning",
                    "The structural organization, classification, and labeling of content to help users navigate products easily",
                    "Designing database schemas using SQL tables",
                    "The speed of network communication protocols"
                ],
                "answer": "The structural organization, classification, and labeling of content to help users navigate products easily",
                "explanation": "IA ensures layouts have intuitive sitemaps, categories, search structures, and navigation paths matching user expectations."
            },
            {
                "id": "ui_m2",
                "question": "What is a 'User Journey Map'?",
                "options": [
                    "A sitemap showing server route connections",
                    "A visual timeline mapping the steps a user goes through to accomplish a goal when using a product",
                    "A design file containing color code assets",
                    "A chart tracking user log history"
                ],
                "answer": "A visual timeline mapping the steps a user goes through to accomplish a goal when using a product",
                "explanation": "User journey maps details milestones, touchpoints, obstacles, feelings, and pain points candidates experience throughout a process."
            },
            {
                "id": "ui_m3",
                "question": "What does 'Fitts' Law' state in UX layout design?",
                "options": [
                    "The time to acquire a target is a function of the distance to and size of the target",
                    "Users will spend most of their time on other websites",
                    "An average user can only hold 7 items in working memory",
                    "Designs should always use a grid spacing of 8 pixels"
                ],
                "answer": "The time to acquire a target is a function of the distance to and size of the target",
                "explanation": "Fitts' Law dictates that interactive targets (like submit buttons) should be large and placed in accessible regions of the screen to minimize effort."
            },
            {
                "id": "ui_m4",
                "question": "What is a UI 'Design System'?",
                "options": [
                    "A database tracking user activity parameters",
                    "A collection of reusable components, code snippets, visual styles, and standards that align design and engineering teams",
                    "A vector design file owned by a single designer",
                    "A method for backing up wireframes on cloud servers"
                ],
                "answer": "A collection of reusable components, code snippets, visual styles, and standards that align design and engineering teams",
                "explanation": "Design systems (like Google Material Design) ensure consistency across massive multi-page platforms by establishing standard colors, components, and typography rules."
            },
            {
                "id": "ui_m5",
                "question": "What is the goal of performing 'A/B Testing' in UX research?",
                "options": [
                    "Comparing two layouts or screen variants (A and B) with live users to gather statistical metrics on which version performs better",
                    "Testing page compilations across different CPU chips",
                    "Reviewing color palette variations in draft files",
                    "Debugging syntax logs in frontend scripts"
                ],
                "answer": "Comparing two layouts or screen variants (A and B) with live users to gather statistical metrics on which version performs better",
                "explanation": "A/B testing splits user traffic between variants to analyze actual conversions, clicks, or interactions objectively."
            }
        ],
        "hard": [
            {
                "id": "ui_h1",
                "question": "What is the 'Zeigarnik Effect' in UX behavioral psychology?",
                "options": [
                    "People remember uncompleted or interrupted tasks better than completed ones",
                    "Users read web content in an F-shaped pattern",
                    "The time it takes to make a decision increases with the number of options",
                    "A user will ignore elements that look like advertising banners"
                ],
                "answer": "People remember uncompleted or interrupted tasks better than completed ones",
                "explanation": "The Zeigarnik Effect explains why progress tracking indicators (e.g. '80% complete') encourage users to finish profile creations or checkouts."
            },
            {
                "id": "ui_h2",
                "question": "For WCAG 2.1 AA level accessibility compliance, what is the minimum contrast ratio required for normal text (under 18pt)?",
                "options": ["3.0:1", "4.5:1", "7.0:1", "10.0:1"],
                "answer": "4.5:1",
                "explanation": "WCAG 2.1 AA states that normal text requires a minimum contrast ratio of 4.5:1, whereas large text (over 18pt) requires a 3.0:1 ratio."
            },
            {
                "id": "ui_h3",
                "question": "What does 'Mental Model' alignment refer to in UX design?",
                "options": [
                    "Designing interfaces to match the user's pre-existing expectations of how the system should work based on past digital experiences",
                    "Testing the designer's cognitive focus levels",
                    "Creating complex visual styles with three-dimensional realism",
                    "Formatting class structures in coding databases"
                ],
                "answer": "Designing interfaces to match the user's pre-existing expectations of how the system should work based on past digital experiences",
                "explanation": "Users base expectations of layout patterns (like shopping carts in the top right) on other products. Breaking these models increases cognitive load and causes friction."
            },
            {
                "id": "ui_h4",
                "question": "What is a 'Heuristic Evaluation' usability method?",
                "options": [
                    "A usability inspection where experts evaluate a user interface against established usability design principles (heuristics)",
                    "A machine learning analysis tracking user clicks",
                    "A automated script compiling accessibility checks",
                    "A user interview session reviewing wireframe drafts"
                ],
                "answer": "A usability inspection where experts evaluate a interface against recognized usability principles",
                "explanation": "Experts use principles (like Jakob Nielsen's 10 usability heuristics, such as 'Visibility of system status') to locate interface flaws."
            },
            {
                "id": "ui_h5",
                "question": "In modern UI layout editors (like Figma), what is the function of Auto Layout?",
                "options": [
                    "To generate CSS stylesheets automatically from drawings",
                    "To dynamically resize, shift, and wrap responsive containers as contents or screen boundaries modify",
                    "To backup design projects on servers",
                    "To select harmonious color variations automatically"
                ],
                "answer": "To dynamically resize, shift, and wrap responsive containers as contents or screen boundaries modify",
                "explanation": "Auto layout mimics flexbox layout models, enabling designers to build responsive buttons, lists, and pages directly in canvas drafts."
            }
        ]
    }
}

COURSES = {
    "Python Developer": {
        "title": "Python for Beginners (freeCodeCamp)",
        "url": "https://www.youtube.com/watch?v=rfscVS0vtbw",
        "description": "A comprehensive 6-hour video course covering variables, collections, modules, exception handling, and object-oriented programming in Python."
    },
    "Data Scientist": {
        "title": "Kaggle Learn - Machine Learning Course",
        "url": "https://www.kaggle.com/learn",
        "description": "Free, hands-on micro-courses covering Python, Pandas, Data Visualization, and Intro to Machine Learning with practical coding environments."
    },
    "Data Analyst": {
        "title": "Data Analysis with Python (freeCodeCamp)",
        "url": "https://www.youtube.com/watch?v=GPVsHOlRDGP",
        "description": "Learn SQL, Excel-like processing in Pandas, Numpy array operations, and statistics foundations in a complete video tutorial."
    },
    "Web Developer": {
        "title": "The Odin Project - Full Stack Ruby/Javascript",
        "url": "https://www.theodinproject.com/",
        "description": "A high-quality, completely free curriculum focused on building actual web products using HTML, CSS, JavaScript, Node.js, and Git."
    },
    "App Developer": {
        "title": "Android Basics in Kotlin (Google Developers)",
        "url": "https://developer.android.com/courses/android-basics-kotlin/course",
        "description": "Google's official, self-paced curriculum mapping out how to build basic native Android apps using Kotlin and Android Studio."
    },
    "AI/ML Developer": {
        "title": "Fast.ai - Practical Deep Learning for Coders",
        "url": "https://course.fast.ai/",
        "description": "A top-tier, completely free deep learning curriculum that teaches you to build and train state-of-the-art neural networks right from the start."
    },
    "Cybersecurity Specialist": {
        "title": "Introduction to IT & Cybersecurity (freeCodeCamp)",
        "url": "https://www.youtube.com/watch?v=U_P2FND17Jw",
        "description": "Learn networking foundations, encryption protocols, penetration testing tools, and SIEM security logging in a 4-hour comprehensive overview."
    },
    "DevOps Engineer": {
        "title": "DevOps Engineering Course for Beginners (freeCodeCamp)",
        "url": "https://www.youtube.com/watch?v=sis1S8hbYV0",
        "description": "A comprehensive 2-hour crash course explaining CI/CD concepts, Docker containers, Kubernetes orchestrations, and deployment automations."
    },
    "Cloud Architect": {
        "title": "AWS Cloud Practitioner Certification Course (freeCodeCamp)",
        "url": "https://www.youtube.com/watch?v=SOTamWGuDKc",
        "description": "A full 13-hour video tutorial teaching AWS cloud basics, IAM access management, VPC networking, EC2 servers, and core architecture solutions."
    },
    "UI/UX Designer": {
        "title": "Figma UI/UX Design Essentials Course (freeCodeCamp)",
        "url": "https://www.youtube.com/watch?v=c9Wg6Ry_zY0",
        "description": "Learn professional user interface design, wireframing, interactive prototyping, and design systems creation in a 4-hour comprehensive workshop."
    }
}

