#!/usr/bin/env python3

from setuptools import setup

setup(
    name='botbot',
    version='0.5.4',
    description='A meta-bot for Euphoria.',
    author='Rishov Sarkar',
    url='https://github.com/ArkaneMoose/BotBot',
    license='MIT',
    packages=['botbot'],
    install_requires=['eupy >=1.2, <2.0', 'simpleeval >=0.9, <0.10'],
    dependency_links=['git+https://github.com/ArkaneMoose/EuPy.git@75777c49503acb32e09f4c36f6f65cc35157694a#egg=eupy-1.2', 'git+https://github.com/jeremyredhead/simpleeval.git@284b686c2e5479fafa08d4fd62dc64113b14f57b#egg=simpleeval-0.9.2'],
    entry_points={
        'console_scripts': [
            'botbot = botbot.__main__:main'
        ]
    }
)
