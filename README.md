# Cube Solver


![](/Users/philipp/funspace/cubesolver/render.png)


This project contains code and building instructions for a lego mindstorms rubiks cube solver robot.<br>
Code is written in micro-python using the [pybricks](https://docs.pybricks.com/en/latest/index.html) module.<br>
The algorithm is my own implementation of the classic [Thistlethwaite algorithm](https://www.jaapsch.net/puzzles/thistle.htm).<br>
It includes [pdf building instructions](instructions.pdf) for the robot and a [brinklink studio savefile](instructions.io).<br>
All parts needed are included in the [Lego Mindstorms 51515 set](https://www.lego.com/de-de/product/robot-inventor-51515).<br>
This solver robot will work with a cube of any colors, as long as they are sufficiently apart, but it is recommended to use a light turning one.<br>

## Getting started

Set your mindstorms brick up with the pybricks firmware. Follow the [official tutorial](https://pybricks.com/learn/getting-started/install-pybricks/#installing-pybricks-on-the-hub).<br>
Build the robot according to the [instructions](instructions.pdf) and ensure that all motors and sensors are wired to the correct ports. (If unsure, check wiring in the code)<br>
Make sure you have a python 3.13 installation on your system.<br>
Then follow these steps from the root of this repo clone.<br>
It will install the requirements, precompute offline pruning tables, then load everything on the brick and start executing.<br>
Once you ran it once like this, the program can be run on the brick directly without any bluetooth connection, by just pressing the main button after boot up.<br>

### Create virtual environment
```shell
python -m venv .venv
```

### Activate virtual environment
```shell
source venv/bin/activate  # macOS/Linux
```

### Install dependencies
```shell
pip install -r requirements.txt
```

### Run tests (optional)
```shell
python -m unittest discover -v -b
```

### Build and execute on robot via bluetooth (robot needs to be turned on before)
```shell
python build.py
```

### Open tasks

- add turntable calibrating
- refactor encoders
- revisit phase 3 invariants / encoders
- fine tune phase 4 pruning tables
- add typehints everywhere
- replace debugging prints with logging

