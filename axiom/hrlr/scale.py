"""H3-E2 preflight. Normalize whole items, retaining relative slot magnitudes."""
import math
from torch import nn
from torch.nn import functional as F


def fixed_rms(z):
    flat = z.flatten(1)
    return (math.sqrt(flat.shape[1])*F.normalize(flat, dim=1, eps=1e-8)).reshape_as(z)


class Workspace(nn.Module):
    kind = 'iter'

    def __init__(self, base, fixed):
        super().__init__()
        self.base = base
        self.fixed = fixed

    def project(self, z):
        return fixed_rms(z) if self.fixed else z

    def encode(self, ids, pad):
        return self.project(self.base.encode(ids, pad))

    def step(self, state, op):
        return self.project(self.base.step(state, op))

    def decode(self, state):
        return self.base.decode(state)

    def flat(self, state):
        return self.base.flat(state)
