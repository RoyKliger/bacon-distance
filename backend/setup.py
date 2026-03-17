from setuptools import setup, find_packages

setup(
    name="bacon_distance",
    version="1.0.0",
    author="Roy Kliger",
    packages=find_packages(),
    include_package_data=True,
    python_requires=">=3.8",
    install_requires=["pytest", "pandas", "flask", "flask-cors", "neo4j"],
)
