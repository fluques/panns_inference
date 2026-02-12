import os
import numpy as np
import csv
from pathlib import Path
from .utils import Utils

sample_rate = 32000

labels_csv_path = str(Path(__file__).resolve().parent / 'panns_data/')
csv_filename = 'class_labels_indices.csv'



# Download labels if not exist
if(not os.path.exists(os.path.join(labels_csv_path,csv_filename))):
    utils = Utils()
    utils.download_file("http://storage.googleapis.com/us_audioset/youtube_corpus/v1/csv/class_labels_indices.csv",labels_csv_path,csv_filename)

# Load label
with open(os.path.join(labels_csv_path,csv_filename), 'r') as f:
    reader = csv.reader(f, delimiter=',')
    lines = list(reader)

labels = []
ids = []    # Each label has a unique id such as "/m/068hy"
for i1 in range(1, len(lines)):
    id = lines[i1][1]
    label = lines[i1][2]
    ids.append(id)
    labels.append(label)

classes_num = len(labels)

lb_to_ix = {label : i for i, label in enumerate(labels)}
ix_to_lb = {i : label for i, label in enumerate(labels)}

id_to_ix = {id : i for i, id in enumerate(ids)}
ix_to_id = {i : id for i, id in enumerate(ids)}