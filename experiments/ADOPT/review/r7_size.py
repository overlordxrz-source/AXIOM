from base import *
F["plain early rate"] = ke / Ne; F["size only: more early papers"] = np.repeat(np.log(Ne), M, 1); F["size only: more later papers"] = np.repeat(np.log(Nl), M, 1)
x, y, m = P.T; s = np.sqrt(1 / (kl[x, m] + .5) + 1 / (kl[y, m] + .5)); table("clear pairs", L, P[np.abs(L[x, m] - L[y, m]) >= 2 * s])
near = (np.abs(np.log(Nl[x, 0] / Nl[y, 0])) < np.log(1.5)) & (np.abs(np.log(Ne[x, 0] / Ne[y, 0])) < np.log(1.5)); table("like-sized subfields, plain rates", kl / Nl, P[near])
