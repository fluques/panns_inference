import hashlib
import os
import urllib.request

import setuptools
from setuptools.command.develop import develop
from setuptools.command.install import install

with open("README.md", "r") as fh:
    long_description = fh.read()


DATA_FILES = [
    (
        "class_labels_indices.csv",
        "http://storage.googleapis.com/us_audioset/youtube_corpus/v1/csv/class_labels_indices.csv",
        "CDD1049833C4B86127C2773AC0D14A2754B6A6D0D1798002ED5C66E699708429",
    ),
    (
        "Cnn14_DecisionLevelMax.pth",
        "https://zenodo.org/record/3987831/files/Cnn14_DecisionLevelMax_mAP%3D0.385.pth?download=1",
        "DD3B4043A87D4EC13DF8082C0FCFEE3FB5084151808E47E060987A95EABDD142",
    ),
    (
        "Cnn14_mAP=0.431.pth",
        "https://zenodo.org/record/3987831/files/Cnn14_mAP%3D0.431.pth?download=1",
        "0DC499E40E9761EF5EA061FFC77697697F277F6A960894903DF3ADA000E34B31",
    ),
]


def sha256sum(path):
    digest = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest().upper()


def download_data_files(base_dir):
    os.makedirs(base_dir, exist_ok=True)
    for filename, url, expected_sha256 in DATA_FILES:
        dest = os.path.join(base_dir, filename)
        if os.path.exists(dest) and sha256sum(dest) == expected_sha256:
            continue
        print("Downloading {} to {}".format(url, dest))
        urllib.request.urlretrieve(url, dest)
        got = sha256sum(dest)
        if got != expected_sha256:
            raise RuntimeError(
                "SHA256 mismatch for {}. expected {}, got {}".format(
                    dest, expected_sha256, got
                )
            )


class install_with_data(install):
    def run(self):
        super().run()
        base_dir = os.path.join(self.install_lib, "panns_inference", "panns_data")
        download_data_files(base_dir)


class develop_with_data(develop):
    def run(self):
        super().run()
        base_site_packages = getattr(self, "install_dir", None)
        if not base_site_packages:
            return
        base_dir = os.path.join(base_site_packages, "panns_inference", "panns_data")
        download_data_files(base_dir)

setuptools.setup(
    name="panns-inference", # Replace with your own username
    version="0.1.1",
    author="Qiuqiang Kong",
    author_email="qiuqiangkong@gmail.com",
    description="panns_inference: audio tagging and sound event detection inference toolbox",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/qiuqiangkong/panns_inference",
    packages=setuptools.find_packages(),
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
    install_requires=['matplotlib', 'librosa', 'torchlibrosa', 'requests'],
    cmdclass={
        "install": install_with_data,
        "develop": develop_with_data,
    },
    python_requires='>=3.6',
)
