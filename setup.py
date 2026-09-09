# -*- coding: utf-8 -*-

import os
from codecs import open
from os import path

from setuptools import Extension, find_packages, setup


here = path.abspath(path.dirname(__file__))


# ============================================================
# Cython build configuration
#
# Compile:
#   BUILD_CYTHON=1 python setup.py build_ext --inplace
#
# Release install:
#   pip install -e .
# ============================================================

build_cython = os.environ.get("BUILD_CYTHON", "0") == "1"
ext_modules = []

if build_cython:
    from Cython.Build import cythonize

    extensions = [
        Extension(
            "ckanext.dquality.quality",
            ["ckanext/dquality/quality.py"],
            define_macros=[
            ("Py_LIMITED_API", "0x03090000"),
            ],
            py_limited_api=True,
        ),
        Extension(
            "ckanext.dquality.cli.quality",
            ["ckanext/dquality/cli/quality.py"],
            define_macros=[
            ("Py_LIMITED_API", "0x03090000"),
            ],
            py_limited_api=True,
        ),

        # เปิดใช้เมื่อไฟล์เหล่านี้ Compile ผ่านแล้ว
        # Extension(
        #     "ckanext.dquality.lib.quality",
        #     ["ckanext/dquality/lib/quality.py"],
        # ),
        # Extension(
        #     "ckanext.dquality.cli.db",
        #     ["ckanext/dquality/cli/db.py"],
        # ),
    ]

    # ตรวจสอบว่า source ที่จะ Compile ยังอยู่ครบ
    for extension in extensions:
        for source_file in extension.sources:
            if not path.exists(path.join(here, source_file)):
                raise FileNotFoundError(
                    "Cython source file not found: {}".format(source_file)
                )

    ext_modules = cythonize(
        extensions,
        compiler_directives={
            "language_level": "3",
            "binding": True,
        },
        annotate=False,
    )


# อ่าน README
with open(path.join(here, "README.md"), encoding="utf-8") as f:
    long_description = f.read()


setup(
    name="ckanext-dquality",

    version="1.0.0",

    description="",

    long_description=long_description,
    long_description_content_type="text/markdown",

    url="https://github.com/dga-devops/ckanext-dquality",

    author="Open-D Team",
    author_email="open-d@nectec.or.th",

    license="AGPL",

    classifiers=[
        "Development Status :: 4 - Beta",
        (
            "License :: OSI Approved :: "
            "GNU Affero General Public License v3 or later (AGPLv3+)"
        ),
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.9",
    ],

    keywords="CKAN, Open Data, Data Quality, Data Catalog",

    packages=find_packages(
        exclude=[
            "contrib",
            "docs",
            "tests",
            "tests.*",
        ]
    ),

    namespace_packages=["ckanext"],

    install_requires=[
        # Dependencies แยกไว้ใน requirements.txt
    ],

    include_package_data=True,

    package_data={
        # ช่วยกรณีภายหลังต้องติดตั้งแบบ non-editable
        "ckanext.dquality": [
            "*.so",
            "cli/*.so",
            "lib/*.so",
        ],
    },

    data_files=[],

    entry_points="""
        [ckan.plugins]
        dquality=ckanext.dquality.plugin:dqualityPlugin

        [babel.extractors]
        ckan = ckan.lib.extract:extract_ckan
    """,

    message_extractors={
        "ckanext": [
            ("**.py", "python", None),
            ("**.js", "javascript", None),
            ("**/templates/**.html", "ckan", None),
        ],
    },

    ext_modules=ext_modules,

    zip_safe=False,
)