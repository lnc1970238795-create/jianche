from setuptools import setup, find_packages

setup(
    name='crack-detection-system',
    version='1.0.0',
    description='基于深度学习的老旧小区外墙裂缝智能检测与修复材料推荐系统',
    author='Your Team',
    author_email='your-email@example.com',
    packages=find_packages(),
    install_requires=[
        'numpy==1.26.4',
        'pandas==2.2.1',
        'matplotlib==3.8.3',
        'seaborn==0.13.2',
        'tensorflow==2.15.0',
        'pytorch==2.1.2',
        'torchvision==0.16.2',
        'opencv-python==4.9.0.80',
        'Pillow==10.2.0',
        'scikit-learn==1.4.1.post1',
        'albumentations==1.3.1',
        'flask==2.1.3',
        'django==5.0.3',
        'tqdm==4.66.2',
        'argparse==1.4.0',
        'requests==2.31.0',
        'scikit-image==0.22.0',
        'python-dotenv==1.0.0',
    ],
    entry_points={
        'console_scripts': [
            'crack-detect=src.models.train:main',
        ],
    },
    classifiers=[
        'Programming Language :: Python :: 3',
        'License :: OSI Approved :: MIT License',
        'Operating System :: OS Independent',
    ],
    python_requires='>=3.8',
)