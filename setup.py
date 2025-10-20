from setuptools import setup, find_packages
import codecs
import os


VERSION = '0.0.1'
DESCRIPTION = 'Python package to encrypt data for Adyen payment processing'
LONG_DESCRIPTION = "A package that allows you do take information and encrypt it to be submitted to Adyen's payment processor"

# Setting up
setup(
    name="Py Adyen Encrypt Checkout",
    version=VERSION,
    author="lovable821",
    author_email="ben2006821@gmail.com",
    description=DESCRIPTION,
    url="https://github.com/lovable821/py-adyen-encrypt-checkout",
    packages=find_packages(),
)

