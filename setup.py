from setuptools import setup, find_packages

setup(
    name='file-transfer',
    version='0.1.0',
    description='A simple file transfer utility using Python sockets.',
    author='Your Name',
    author_email='your.email@example.com',
    url='https://github.com/yourusername/file-transfer',
    packages=find_packages(),
    classifiers=[
        'Programming Language :: Python :: 3',
        'License :: OSI Approved :: MIT License',
        'Operating System :: OS Independent',
    ],
    python_requires='>=3.6',
    entry_points={
        'console_scripts': [
            'start-server=file_transfer.server:start_server',
            'send-file=file_transfer.client:send_file',
        ],
    },
)