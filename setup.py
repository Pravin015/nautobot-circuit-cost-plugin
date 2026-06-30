"""Setup for the Circuit Cost Tracking Nautobot Plugin."""

from setuptools import setup, find_packages

setup(
    name="nautobot-circuit-cost",
    version="1.0.0",
    author="Techademy Training Lab",
    author_email="training@techademy.com",
    description="Circuit Cost Tracking plugin for Nautobot — tracks monthly costs, contracts, and SLAs",
    long_description="A custom Nautobot plugin that adds circuit cost tracking capabilities. "
                     "Integrates with the Circuit Cost Dashboard web app for bidirectional data sync.",
    url="https://github.com/Pravin015/nautobot-circuit-cost",
    packages=find_packages(),
    include_package_data=True,
    install_requires=[
        "nautobot>=2.0.0",
    ],
    classifiers=[
        "Development Status :: 4 - Beta",
        "Programming Language :: Python :: 3",
        "Framework :: Django",
    ],
)
