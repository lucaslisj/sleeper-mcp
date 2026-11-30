"""this program contains the functions required for statistical analysis of data. will not call NBA API
or sleeper API, receives only purely numerical inputs and outputs"""

from statistics import mean, stdev
import math

def zscore(window,baseline):
    """Given a window of recent games and a baseline set of games to compare against, return 
    the z score of the average of the recent games"""

    window_mean = mean(window)
    benchmark_mean = mean(baseline)
    benchmark_stdev = stdev(baseline)
    z_score = (window_mean - benchmark_mean) / (benchmark_stdev / math.sqrt(len(window)))
    return z_score


def shrunk_baseline(games,prior_mean,m):
    """Bayesian method to compute a simple weighted posterior mean given a sample of games, a prior mean, and a weight of how many 
    games the prior mean should have"""

    games_mean = mean(games)
    posterior_mean = (games_mean * len(games) + prior_mean * m) / (len(games) + m)
    return posterior_mean

def cusum(values, mu0,k):
    """Cumulative sum method across a series of games. Make sure the list of inputs starts from the oldest game
     and goes to most recent games """
    up, down = 0, 0 
    upcusum, downcusum = [],[]
    for value in values:
        deviation = value - mu0
        up = max(0, up + (deviation - k))
        down = max(0, down + (- deviation - k))
        upcusum.append(up)
        downcusum.append(down)
    return (upcusum,downcusum)

    


if __name__ == "__main__":
    z = zscore([34, 36, 32], [40, 36, 44, 38, 42])
    print(z)
    assert abs(z - (-3.29)) < 0.01
    print("ok")
    print(shrunk_baseline([28.8]*5, 38, 20))
    up, down = cusum([41, 38, 35, 33, 36, 40, 45, 47, 44, 50], 40, 2)
    assert up == [0, 0, 0, 0, 0, 0, 3, 8, 10, 18]
    assert down == [0, 0, 3, 8, 10, 8, 1, 0, 0, 0]
    print("ok")