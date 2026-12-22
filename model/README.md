# Generated model files

Run python train_model.py from the repository root after restoring the original dataset or generating the optional demo catalog. The original training script writes tfidf.pkl, tfidf_matrix.pkl and kmeans.pkl here and updates the cluster column in dataset/movie_data.csv.

The app uses the TF-IDF matrix and dataset together. Always use a dataset and model generated from the same rows and order. Train in the same Python environment used for inference. Avoid loading pickle files obtained from untrusted sources.
