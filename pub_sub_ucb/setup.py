from setuptools import find_packages, setup

package_name = 'pub_sub_ucb'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='mariel',
    maintainer_email='mariel@todo.todo',
    description='TODO: Package description',
    license='Apache-2.0',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'pub_nodo1 = pub_sub_ucb.pub_nodo1:main',
            'pub_nodo2 = pub_sub_ucb.pub_nodo2:main',
            'pub_nodo3 = pub_sub_ucb.pub_nodo3:main',
            'pub_sub_nodo4 = pub_sub_ucb.pub_sub_nodo4:main',
            'sub_nodo5 = pub_sub_ucb.sub_nodo5:main',
        ],
    },
)
