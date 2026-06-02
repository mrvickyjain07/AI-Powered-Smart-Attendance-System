import setuptools
from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="face_recognition_system",
    version="1.0.0",
    author="Author",
    author_email="author@example.com",
    description="A sophisticated face recognition system with GUI",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/username/face_recognition_system",
    packages=find_packages(),
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
    python_requires=">=3.8",
    install_requires=[
        "pillow==10.0.0",
        "opencv-python==4.8.0.76",
        "opencv-contrib-python==4.6.0.66",
        "mysql-connector-python==8.1.0",
        "numpy==1.24.3",
        "tk==0.1.0",
        "dlib==19.24.1",
        "face-recognition==1.3.0",
        "cmake==3.27.0",
        "imutils==0.5.4",
        "tqdm==4.65.0",
    ],
    entry_points={
        'console_scripts': [
            'face_recognition_system=main:main',
        ],
    },
    include_package_data=True,
    package_data={
        "": ["*.xml", "*.png", "*.jpg", "*.ico"],
    },
) 