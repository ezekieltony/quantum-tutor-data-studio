import sys
from adaption import Adaption

client = Adaption()
dataset_id = sys.argv[1]

column_mapping = {"prompt": "prompt", "completion": "completion"}
blueprint = ("Explain in simple, friendly Hinglish for first-year engineering "
             "students. Keep Qiskit code and technical terms in English.")

def call(estimate):
    try:
        return client.datasets.adapt(
            dataset_id,
            column_mapping=column_mapping,
            brand_controls={"blueprint": blueprint},
            estimate=estimate,
        ) if estimate else client.datasets.adapt(
            dataset_id,
            column_mapping=column_mapping,
            brand_controls={"blueprint": blueprint},
        )
    except TypeError as e:
        print("brand_controls not accepted, running without it:", e)
        if estimate:
            return client.datasets.adapt(dataset_id, column_mapping=column_mapping, estimate=True)
        return client.datasets.adapt(dataset_id, column_mapping=column_mapping)

est = call(True)
print("Estimated credits:", est.estimated_credits_consumed)
if input("Run it? (y/n): ").strip().lower() != "y":
    sys.exit()

run = call(False)
print("Run started:", run.run_id)
status = client.datasets.wait_for_completion(dataset_id, timeout=3600)
print("Status:", status.status)
client.datasets.download(dataset_id, file_format="csv").write_to_file("adapted.csv")
print("Saved adapted.csv")
