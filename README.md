# SupportPilot – AI-Powered Customer Support Ticket Classification and Resolution Agent

## 📌 Project Overview

SupportPilot is an AI-powered customer support ticket management and resolution system designed to simplify ticket classification, prioritization, and troubleshooting.

When a customer submits a support ticket, the system automatically predicts its category using Machine Learning, identifies its severity using rule-based logic, and assigns a priority based on severity and business impact.

In addition, the system uses Retrieval-Augmented Generation (RAG) to retrieve relevant troubleshooting information from a knowledge base and generate resolutions using a Large Language Model (LLM).

The application also provides a Flask dashboard where support teams can view, search, filter, and manage submitted tickets.

## 🎯 Objectives

- Automate customer support ticket classification.
- Identify ticket severity and priority.
- Store and manage support tickets.
- Retrieve relevant troubleshooting documentation.
- Generate AI-assisted ticket resolutions using knowledge-base information.
- Reduce manual troubleshooting effort.
- Provide a dashboard for monitoring ticket status.

## ✨ Key Features

### Milestone 1 – Ticket Classification and Management

- **AI-Based Classification:** Automatically classifies tickets into Network, VPN, Password, Software, Hardware, and System categories.
- **Severity Detection:** Identifies Critical, High, Medium, and Low severity using predefined keyword-based rules.
- **Priority Assignment:** Assigns P1, P2, P3, or P4 based on severity and business impact.
- **Confidence Score:** Displays the machine learning model's estimated probability for its predicted category.
- **Ticket Management:** Stores submitted tickets in an SQLite database.
- **Dashboard Analytics:** Displays ticket statistics and category and priority distributions.
- **Search and Filters:** Helps support teams find tickets.
- **Status Updates:** Allows tickets to be marked as Open, In Progress, or Resolved.

### Milestone 2 – Knowledge Retrieval and AI Resolution Generation

- **Ticket Analysis:** Extracts ticket details, keywords, category, and priority for retrieval.
- **Knowledge Base:** Maintains troubleshooting documentation for supported IT issues.
- **TF-IDF Retrieval:** Converts ticket queries and knowledge-base documents into numerical representations.
- **Cosine Similarity:** Measures similarity between ticket queries and knowledge-base documents.
- **Top-K Retrieval:** Retrieves the most relevant knowledge-base articles.
- **Context Augmentation:** Combines retrieved article IDs, titles, relevance scores, and content into context for the LLM.
- **Groq LLM Integration:** Uses Groq API with the `openai/gpt-oss-20b` model to generate troubleshooting resolutions.
- **KB-Grounded Responses:** Instructs the LLM to use retrieved knowledge-base information rather than inventing troubleshooting steps.
- **Fallback Handling:** Provides a safe escalation response when no relevant knowledge is found or the LLM service is unavailable.
- **Resolution Page:** Displays ticket details, retrieved knowledge-base articles, and generated troubleshooting steps.

## 🛠️ Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| Web Framework | Flask |
| Machine Learning | Scikit-learn |
| Text Processing | TF-IDF Vectorization |
| Classification Algorithm | Logistic Regression |
| Retrieval Method | TF-IDF and Cosine Similarity |
| LLM Integration | Groq API |
| LLM Model | openai/gpt-oss-20b |
| Data Processing | Pandas |
| Model Serialization | Joblib |
| Database | SQLite |
| Frontend | HTML, CSS, Bootstrap, JavaScript |
| Data Visualization | Chart.js |
| Environment Variables | python-dotenv |

## ⚙️ System Workflow

### Milestone 1 – Ticket Classification Workflow

1. User submits a support ticket.
2. The ticket title and description are combined.
3. The trained machine learning model predicts the ticket category.
4. Rule-based logic identifies ticket severity.
5. Priority is calculated using severity and business impact.
6. The system calculates the model confidence score.
7. Ticket details and predictions are stored in SQLite.
8. The dashboard displays the ticket and updated statistics.

### Milestone 2 – RAG-Based Resolution Workflow

1. The system retrieves ticket details from the database.
2. The ticket analyzer prepares the ticket query and extracts relevant keywords.
3. The knowledge retriever searches the knowledge base.
4. TF-IDF and cosine similarity calculate document relevance.
5. The most relevant knowledge-base articles are retrieved.
6. The context builder combines the retrieved documents into a context.
7. The resolution generator sends the ticket details and retrieved context to the Groq LLM.
8. The LLM generates a troubleshooting resolution using the supplied knowledge-base information.
9. The resolution is displayed on the Flask resolution page.

**Fallback Scenarios:**

- If no relevant knowledge-base articles are found, the system recommends escalation instead of generating unsupported troubleshooting steps.
- If the Groq API is unavailable or generation fails, the system displays a fallback message recommending manual investigation.

## 🧠 Machine Learning Approach

The project uses a text classification pipeline consisting of:

- **TF-IDF Vectorization:** Converts ticket text into numerical features.
- **Logistic Regression:** Predicts the ticket category based on extracted text features.
- **Rule-Based Severity Detection:** Uses predefined keywords to identify severity.
- **Priority Calculation:** Combines severity and business impact to assign priority.

Note: The initial training labels were generated using keyword-based rules. Therefore, the model's evaluation results measure agreement with those automatically generated labels and should not be interpreted as independently verified real-world accuracy.

## 📚 Knowledge Retrieval and Resolution Generation

The Milestone 2 RAG pipeline consists of the following modules:

| Module | Responsibility |
|---|---|
| `ticket_analyzer.py` | Analyzes ticket information and prepares the search query. |
| `knowledge_base/knowledge.py` | Stores knowledge-base articles. |
| `knowledge_retriever.py` | Retrieves relevant documents using TF-IDF and cosine similarity. |
| `context_builder.py` | Combines retrieved documents into context. |
| `resolution_generator.py` | Generates troubleshooting resolutions using the Groq LLM and handles failures. |
| `rag_pipeline.py` | Coordinates the complete RAG workflow. |

The LLM receives the ticket details and retrieved knowledge-base context. Its instructions restrict troubleshooting recommendations to the supplied knowledge-base information.

## 📂 Project Structure

```text
SupportPilot/
│
├── app.py
├── database.py
├── severity_priority.py
│
├── ticket_analyzer.py
├── knowledge_retriever.py
├── context_builder.py
├── resolution_generator.py
├── rag_pipeline.py
│
├── knowledge_base/
│   └── knowledge.py
│
├── data/
│   └── (Dataset and training files)
│
├── models/
│   └── ticket_classifier.pkl
│
├── templates/
│   ├── index.html
│   └── resolution.html
│
├── static/
│
├── tests/
│   ├── test_environment.py
│   └── verify_database.py
│
├── requirements.txt
├── .env
├── .gitignore
└── README.md
```

Additional preprocessing, model-training, and investigation scripts may also be included in the repository.

## 🚀 Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/kajal-singh1/Support_Pilot.git
cd Support_Pilot
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

### 3. Activate the Environment

**Windows PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

Ensure that the project dependencies include Flask, scikit-learn, pandas, joblib, python-dotenv, and groq.

### 5. Configure Environment Variables

Create a `.env` file in the project root directory.

Add your Groq API key:

```env
GROQ_API_KEY=your_groq_api_key_here
```

Obtain an API key from:

https://console.groq.com/

Do not share your API key or upload the `.env` file to GitHub.

Ensure `.env` is included in `.gitignore`.

### 6. Prepare the Dataset and Model

Obtain the dataset separately and place the required CSV file in the `data/` directory.

Run the preprocessing and model-training scripts if you need to regenerate the training data and model.

The application requires the trained model file:

```text
models/ticket_classifier.pkl
```

### 7. Run the Application

```bash
python app.py
```

Open your browser and visit:

```text
http://127.0.0.1:5000/
```

## 🗄️ Database

SupportPilot uses SQLite to store ticket information, including:

- Employee details
- Ticket title and description
- Predicted category
- Severity
- Business impact
- Priority
- Confidence score
- Ticket status
- Creation timestamp

The database is created locally when the application runs.

## 🧪 Testing

The RAG pipeline was tested using different ticket scenarios:

| Test Scenario | Expected Result |
|---|---|
| VPN Connection Failing | Retrieve relevant VPN articles and generate a resolution. |
| Production Server Down | Retrieve the production server troubleshooting guide and generate a resolution. |
| Employee Payroll Calculation Error | No relevant articles found; recommend escalation. |
| Groq API Failure | Display fallback response without crashing the application. |

The Flask dashboard integration was also tested for relevant and unsupported ticket scenarios.

## 🔮 Future Enhancements

- Improve classification using manually validated training data.
- Expand the knowledge base with additional troubleshooting articles.
- Improve retrieval accuracy using semantic embeddings.
- Add email notifications for critical tickets.
- Introduce user authentication and role-based access.
- Add resolution feedback and human approval.
- Deploy the application to a cloud platform.

## 👩‍💻 Author

Developed as part of the Infosys internship project.

**Project Name:** SupportPilot – AI-Powered Customer Support Ticket Classification and Resolution Agent
