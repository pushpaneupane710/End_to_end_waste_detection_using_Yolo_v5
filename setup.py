from setuptools import find_packages, setup

setup(
    name = 'wasteDetection',
    version= '0.0.0',
    author= 'Pushpa Neupane',
    author_email= 'pushpaneupane710@gmail.com',
    packages= find_packages(), #find_packages will look for contructor file, wherver is constructore, it will try to install that folder local package
    install_requires = []

)
