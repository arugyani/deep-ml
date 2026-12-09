import numpy as np

def chances(scores):
    # scores: one number per option, any size, can be negative
    # return one chance per option
    exps = [np.exp(s) for s in scores]
    norm = [x / sum(exps) for x in exps]
    return norm
