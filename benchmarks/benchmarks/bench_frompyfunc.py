import numpy as np
from .common import Benchmark


class NumPyFromPyFuncBuiltins(Benchmark):
    def setup(self):
        self.A = np.array([f'i: {i}' for i in range(10000)], dtype=object)
        self.isalpha = np.frompyfunc(str.isalpha, 1, 1)
        self.capitalize = np.frompyfunc(str.capitalize, 1, 1)
        self.find = np.frompyfunc(str.find, 2, 1)
        self.concat_string = np.frompyfunc(str.__add__, 2, 1)

    def time_isalpha(self):
        self.isalpha(self.A)

    def time_capitalise(self):
        self.capitalize(self.A)

    def time_find(self):
        self.find(self.A, '9')

    def time_concat_string(self):
        self.concat_string(self.A, self.A)


class NumPyFromPyFuncLambda(Benchmark):
    def setup(self):
        self.A = np.array([i for i in range(10000)], dtype=object)
        self.const_lambda = np.frompyfunc(lambda x: 1, 1, 1)
        self.add2_lambda = np.frompyfunc(lambda x, y: x + y, 2, 1)
        self.add3_lambda = np.frompyfunc(lambda x, y, z: x + y + z, 3, 1)
        self.add4_lambda = np.frompyfunc(lambda x, y, z, u: x + y + z + u, 4, 1)
        self.add5_lambda = np.frompyfunc(lambda x, y, z, u, v: x + y + z + u + v, 5, 1)
        self.add6_lambda = np.frompyfunc(lambda x, y, z, u, v, k: x + y + z + u + v + k, 6, 1)
        self.add6_2_lambda = np.frompyfunc(lambda x, y, z, u, v, k: ((x + y + z), (u + v + k)), 6, 2)

    def time_const_lambda(self):
        self.const_lambda(self.A)

    def time_add2_lambda(self):
        self.add2_lambda(self.A, self.A)

    def time_add3_lambda(self):
        self.add3_lambda(self.A, self.A, self.A)

    def time_add4_lambda(self):
        self.add4_lambda(self.A, self.A, self.A, self.A)

    def time_add5_lambda(self):
        self.add5_lambda(self.A, self.A, self.A, self.A, self.A)

    def time_add6_lambda(self):
        self.add6_lambda(self.A, self.A, self.A, self.A, self.A, self.A)

    def time_add6_2_lambda(self):
        self.add6_2_lambda(self.A, self.A, self.A, self.A, self.A, self.A)
