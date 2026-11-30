
from pgmpy.models import DiscreteBayesianNetwork
from pgmpy.factors.discrete import TabularCPD
from pgmpy.inference import VariableElimination

# Create Bayesian Network structure
model = DiscreteBayesianNetwork([
    ("Study", "Result"),
    ("Attendance", "Result")
])

# Define probability tables
cpd_study = TabularCPD(
    variable="Study",
    variable_card=2,
    values=[[0.6], [0.4]],
    state_names={"Study": ["Regular", "Irregular"]}
)

cpd_attendance = TabularCPD(
    variable="Attendance",
    variable_card=2,
    values=[[0.7], [0.3]],
    state_names={"Attendance": ["Good", "Poor"]}
)

cpd_result = TabularCPD(
    variable="Result",
    variable_card=2,
    values=[
        [0.95, 0.80, 0.70, 0.20],
        [0.05, 0.20, 0.30, 0.80]
    ],
    evidence=["Study", "Attendance"],
    evidence_card=[2, 2],
    state_names={
        "Result": ["Pass", "Fail"],
        "Study": ["Regular", "Irregular"],
        "Attendance": ["Good", "Poor"]
    }
)

# Add probability tables to the network
model.add_cpds(cpd_study, cpd_attendance, cpd_result)

# Check model consistency
print("Model Valid:", model.check_model())

# Perform probabilistic inference
inference = VariableElimination(model)

# Predict result using given evidence
result = inference.query(
    variables=["Result"],
    evidence={
        "Study": "Regular",
        "Attendance": "Good"
    }
)

print("\nStudent Result Prediction:")
print("Pass Probability:", round(result.values[0] * 100, 2), "%")
print("Fail Probability:", round(result.values[1] * 100, 2), "%")

if result.values[0] > result.values[1]:
    print("Prediction: Student is likely to PASS")
else:
    print("Prediction: Student is likely to FAIL")
