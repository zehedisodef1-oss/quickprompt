from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="quickprompt",
    version="1.0.0",
    author="zehedisodef1-oss",
    description="⚡ Lightning-fast AI prompts from your terminal",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/zehedisodef1-oss/quickprompt",
    packages=find_packages(),
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Environment :: Console",
        "Topic :: Utilities",
    ],
    python_requires=">=3.7",
    install_requires=[
        "openai>=1.0.0",
        "rich>=13.0.0",
        "click>=8.0.0",
    ],
    entry_points={
        "console_scripts": [
            "qp=quickprompt.cli:main",
            "quickprompt=quickprompt.cli:main",
        ],
    },
)
