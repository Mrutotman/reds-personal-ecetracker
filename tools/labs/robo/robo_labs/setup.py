from glob import glob
from setuptools import setup

P = "robo_labs"
NODES = ["drive", "locate", "arm_ik", "find_block", "patrol", "pid", "safety", "mission", "check"]
setup(
    name=P, version="1.0.0", packages=[P],
    data_files=[("share/ament_index/resource_index/packages", ["resource/" + P]), ("share/" + P, ["package.xml"])]
    + [(f"share/{P}/{d}", glob(d + "/*")) for d in ("urdf", "worlds", "launch", "config", "meshes")],
    install_requires=["setuptools"], zip_safe=True, maintainer="ECE Personal Tracker",
    maintainer_email="student@example.com", description="Robotics labs", license="MIT",
    entry_points={"console_scripts": [f"{n} = {P}.{n}:main" for n in NODES]},
)
