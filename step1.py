from adaption import Adaption
client = Adaption()
ds = client.datasets.upload_file("quantum_qa_raw.csv")
print("dataset id:", ds.dataset_id)
