import sys, pathlib
R0 = pathlib.Path(__file__).resolve().parents[3]; sys.path[:0] = [str(R0/"experiments/PROPOSE2"), str(R0/"experiments/PROPOSE2/rules"), str(R0/"experiments/PROPOSE1")]
from simple3 import *; from simple3 import FOUND3
S3 = FOUND3[list(FOUND3)[2]]
