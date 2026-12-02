#!/usr/bin/env python
"""
File: setup.py
Author: Keith Tauscher
Date: 25 Aug 2017

Description: Installs pylinex.
"""

from setuptools import setup, find_packages

setup(
    name='pylinex',
    version='0.1',
    description='Linear signal extraction in Python',

    packages=find_packages(
        include=['pylinex', 'pylinex.*']
    ),

    python_requires='>=3.12',

    install_requires=[
        'distpy @ git+https://github.com/daba9359/distpy.git@David_Update',
        'numpy>=2.0',
        'scipy>=1.15',
        'matplotlib',
        'h5py',
        'emcee',
        'tqdm',
    ],
)