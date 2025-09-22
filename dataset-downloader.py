# Download DEEPCAD-Text2Json-Original from Hugging Face
from huggingface_hub import snapshot_download
import os

def download_deepcad_text2json_original(save_dir="DEEPCAD-Text2Json-Original"):
	"""
	Download the TruongSinhAI/DEEPCAD-Text2Json-Original dataset from Hugging Face Hub.
	Args:
		save_dir (str): Directory to save the dataset.
	"""
	os.makedirs(save_dir, exist_ok=True)
	snapshot_download(
		repo_id="TruongSinhAI/DEEPCAD-Text2Json-Original",
		repo_type="dataset",
		local_dir=save_dir,
		local_dir_use_symlinks=False
	)
	print(f"Downloaded DEEPCAD-Text2Json-Original to {save_dir}")
 

if __name__ == "__main__":
    download_deepcad_text2json_original()
