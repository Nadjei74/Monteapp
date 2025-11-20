"""import random
import numpy as np
import pandas as pd
from scipy.stats import norm
import sympy as sp


class Random_distribute:
    def __init__(self, std=None, mean=None, ub=None, lb=None):
        self.std = std
        self.mean = mean
        self.ub = ub
        self.lb = lb

    def uni(self):
        return random.uniform(self.lb, self.ub)

    def normal(self):
        return random.gauss(self.mean, self.std)


class Monte_Carlo:
    def __init__(self, num_iter, temp_df, alpha,var,user_input):
        self.num_iter = num_iter
        self.temp_df = temp_df
        self.alpha = alpha
        self.sim_results = None
        self.var = var
        self.user_input = user_input

        # Create Random_distribute instance based on distribution type

    def sim(self):
        try:
            expr = sp.sympify(self.user_input)
            print(f"\nParsed expression: {expr}")

            list_out = []
            for i in range(self.num_iter):
                list_in = []
                for _, row in self.temp_df.iterrows():
                    if row[2] == "Normal":
                        dist = Random_distribute(mean=row[1], std=row[0])
                        val = dist.normal()
                    elif row[2] == "Uniform":
                        dist = Random_distribute(lb=row[0], ub=row[1])
                        val = dist.uni()
                    else:
                        raise ValueError(f"Unsupported distribution type: {row[2]}")
                    list_in.append(val)

                subs_dict = {self.var[i]: list_in[i] for i in range(len(list_in))}
                list_out.append(expr.subs(subs_dict))
            self.sim_results=list_out
            return self.sim_results
        except (sp.SympifyError, ValueError) as e:
            print(f"Invalid expression: {e}")
            return []

    def summary(self):
        data_N = self.num_iter
        sim_results = [float(val) for val in self.sim_results]
        data_mean = round(np.mean(sim_results), 2)
        data_std = round(np.std(sim_results), 2)
        data_var = round(data_std ** 2, 2)

        data_min = round(np.min(sim_results), 2)
        data_quart = round(np.percentile(sim_results, 25), 2)
        data_median = round(np.median(sim_results), 2)
        data_3quart = round(np.percentile(sim_results, 75), 2)
        data_max = round(np.max(sim_results), 2)

        data_range = round((data_max - data_min), 2)

        # Confidence score
        z_score = norm.ppf(1 - self.alpha / 2)

        mean_confidence = [round(float(data_mean - z_score * data_std), 2),
                           round(float(data_mean + z_score * data_std), 2)]
        median_confidence = [round(float(data_median - z_score * data_std), 2),
                             round(float(data_median + z_score * data_std), 2)]
        std_confidence = [round(float(data_std - z_score * data_std), 2),
                          round(float(data_std + z_score * data_std), 2)]

        return [data_N, data_mean, data_std, data_var, data_min, data_quart, data_median,
                data_3quart, data_max, data_range, mean_confidence, median_confidence, std_confidence
                ]










"""