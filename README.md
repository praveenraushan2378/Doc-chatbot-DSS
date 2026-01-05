# doctor-support-ai/doctor-support-ai/README.md

# Doctor's Support AI Agent System

This project implements a Doctor's Support AI Agent System using Python and the CrewAI framework. The system is designed to assist healthcare professionals by extracting symptoms, mapping them to potential diseases, and recommending necessary lab tests.

## Project Structure

```
doctor-support-ai
├── src
│   ├── __init__.py
│   ├── agents
│   │   ├── __init__.py
│   │   ├── disease_mapping_agent.py
│   │   ├── lab_test_agent.py
│   │   └── symptom_extraction_agent.py
│   ├── config
│   │   ├── __init__.py
│   │   └── settings.py
│   ├── database
│   │   ├── __init__.py
│   │   └── mongodb_client.py
│   ├── models
│   │   ├── __init__.py
│   │   ├── patient.py
│   │   └── response.py
│   ├── utils
│   │   ├── __init__.py
│   │   └── logger.py
│   └── main.py
├── tests
│   ├── __init__.py
│   ├── test_agents.py
│   └── test_database.py
├── requirements.txt
├── .env
└── README.md
```

## Features

1. **Patient Initialization**: Accepts patient name and date of birth, retrieves history from MongoDB for existing patients, and collects symptoms for new patients.
2. **Agent Architecture**:
   - **Symptom Extraction Agent**: Extracts and lists symptoms from the doctor's input.
   - **Disease Mapping Agent**: Maps extracted symptoms to potential diseases.
   - **Lab Test Recommendation Agent**: Recommends required lab tests based on identified diseases.
3. **Output Requirements**: Provides well-structured JSON output at each stage, including patient information, extracted symptoms, potential diseases, and recommended lab tests.

## Requirements

- Python 3.8+
- CrewAI
- OpenAI libraries

## Setup Instructions

1. Clone the repository:
   ```
   git clone <repository-url>
   cd doctor-support-ai
   ```

2. Install the required packages:
   ```
   pip install -r requirements.txt
   ```

3. Set up your environment variables in the `.env` file:
   ```
   OPENAI_API_KEY=your_openai_api_key
   MONGODB_URL=your_mongodb_url
   ```

4. Run the application:
   ```
   python src/run_streamlit.py
   ```

## Usage Example

```python
from crewai import Agent, Task, Crew
from langchain_openai import ChatOpenAI
import requests

# Initialize the DoctorSupportAgent
agent = DoctorSupportAgent(openai_api_key="your-key", mongo_db_url="mongodb-url")

# Run the agent with patient details
result = agent.run(
    patient_name="John Doe",
    patient_dob="1980-05-15",
    doctor_input="Patient complains of fever, headache, and nausea for 3 days"
)

print(result)
```


## Git wokrflow for developement

## Git Workflow

1. **Sync with upstream**
   ```bash
   git pull 
   ```

2. **Create feature branch**
   ```bash
   git checkout main # if you want the parent branch to be main.
   git checkout -b <feature_branch_name>
   ```

3. **Development**
   - Make your changes
   - Commit frequently with meaningful messages
   - Push your feature branch

4. **Pull Request**
   - Create PR in GitHub
   - Request review
   - Merge to main after approval



## License

This project is licensed under the MIT License. See the LICENSE file for details.


