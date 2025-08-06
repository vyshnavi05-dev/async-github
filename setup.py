from setuptools import setup, find_packages

setup(
    name="async-github",  # your package name on PyPI
    version="0.1.0",       # version of your library
    packages=find_packages(),
    install_requires=[
        "aiohttp>=3.8",
    ],
    python_requires=">=3.8",
    author="Your Name",  # put your real name here baby
    description="Async GitHub API wrapper",
    long_description=open("README.md").read(),
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/async-github",  # update this when you push to GitHub!
    classifiers=[
        "Programming Language :: Python :: 3.8",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
)
