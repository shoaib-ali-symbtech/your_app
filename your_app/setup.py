from setuptools import setup, find_packages

setup(
    name="your_app",
    version="0.1.0",
    packages=find_packages(),
    include_package_data=True,
    install_requires=[
        "Django>=3.2,<3.3",
    ],
    entry_points={
        "lms.djangoapp": [
            "your_app = your_app.apps:YourAppConfig",
        ],
    },
)
