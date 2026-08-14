import numpy as np
import random


class Neuron:
    def __init__(self, geno_type):
        self.w1, self.w2, self.w3, self.w4 = round(random.random(), 2), round(random.random(), 2), round(
            random.random(), 2), round(random.random(), 2)
        self.geno_type = geno_type
        self.weight = 0.0

    def accuracy_calculator(self, weight1, weight2, weight3, geno_type):
        weights = [weight1, weight2, weight3]
        max_weight = max(weights)

        if max_weight == weight1:
            return 1 if geno_type == "setosa" else 0
        elif max_weight == weight2:
            return 1 if geno_type == "versicolor" else 0
        elif max_weight == weight3:
            return 1 if geno_type == "virginica" else 0
        return 0

    def neuron_point_calculator(self, Cu, Cg, Tu, Tg):
        return Cu * self.w1 + Cg * self.w2 + Tu * self.w3 + Tg * self.w4

    def weight_reviser(self, l0, l1, l2, l3, n1, n2, n3, typo):
        neurons = [n1, n2, n3]
        max_neuron = max(neurons, key=lambda n: n.weight)
        min_neuron = min(neurons, key=lambda n: n.weight)

        target_neuron = next(n for n in neurons if n.geno_type == typo)

        if max_neuron != target_neuron:
            max_neuron.w1 -= l0 * 0.01
            max_neuron.w2 -= l1 * 0.01
            max_neuron.w3 -= l2 * 0.01
            max_neuron.w4 -= l3 * 0.01

            target_neuron.w1 += l0 * 0.01
            target_neuron.w2 += l1 * 0.01
            target_neuron.w3 += l2 * 0.01
            target_neuron.w4 += l3 * 0.01


if __name__ == "__main__":
    steosa = Neuron("setosa")
    versicolor = Neuron("versicolor")
    virginica = Neuron("virginica")

    with open("iris.data.txt", "r") as file:
        lines = file.readlines()

    for _ in range(100):
        for line in lines:
            data = line.strip().split(",")
            l0, l1, l2, l3 = map(lambda x: float(x) / 10.0, data[:4])
            l4 = data[4].split("-")[1]

            steosa.weight = steosa.neuron_point_calculator(l0, l1, l2, l3)
            versicolor.weight = versicolor.neuron_point_calculator(l0, l1, l2, l3)
            virginica.weight = virginica.neuron_point_calculator(l0, l1, l2, l3)

            steosa.weight_reviser(l0, l1, l2, l3, steosa, versicolor, virginica, l4)

    counter = 0
    for line in lines:
        data = line.strip().split(",")
        l0, l1, l2, l3 = map(lambda x: float(x) / 10.0, data[:4])
        l4 = data[4].split("-")[1]

        steosa.weight = steosa.neuron_point_calculator(l0, l1, l2, l3)
        versicolor.weight = versicolor.neuron_point_calculator(l0, l1, l2, l3)
        virginica.weight = virginica.neuron_point_calculator(l0, l1, l2, l3)

        counter += steosa.accuracy_calculator(steosa.weight, versicolor.weight, virginica.weight, l4)

    final = counter * 100 / 150
    print(f"0.01 lambda değeri ile 50 epok boyunca eğitilmiş programın doğruluk çıktısı: %{final}")



class Neuron:
    def __init__(self, geno_type):
        self.w1, self.w2, self.w3, self.w4 = round(random.random(), 2), round(random.random(), 2), round(
            random.random(), 2), round(random.random(), 2)
        self.geno_type = geno_type
        self.weight = 0.0

    def accuracy_calculator(self, weight1, weight2, weight3, geno_type):
        weights = [weight1, weight2, weight3]
        max_weight = max(weights)

        if max_weight == weight1:
            return 1 if geno_type == "setosa" else 0
        elif max_weight == weight2:
            return 1 if geno_type == "versicolor" else 0
        elif max_weight == weight3:
            return 1 if geno_type == "virginica" else 0
        return 0

    def neuron_point_calculator(self, Cu, Cg, Tu, Tg):
        return Cu * self.w1 + Cg * self.w2 + Tu * self.w3 + Tg * self.w4

    def weight_reviser(self, l0, l1, l2, l3, n1, n2, n3, typo):
        neurons = [n1, n2, n3]
        max_neuron = max(neurons, key=lambda n: n.weight)
        min_neuron = min(neurons, key=lambda n: n.weight)

        target_neuron = next(n for n in neurons if n.geno_type == typo)

        if max_neuron != target_neuron:
            max_neuron.w1 -= l0 * 0.01
            max_neuron.w2 -= l1 * 0.01
            max_neuron.w3 -= l2 * 0.01
            max_neuron.w4 -= l3 * 0.01

            target_neuron.w1 += l0 * 0.01
            target_neuron.w2 += l1 * 0.01
            target_neuron.w3 += l2 * 0.01
            target_neuron.w4 += l3 * 0.01


if __name__ == "__main__":
    steosa = Neuron("setosa")
    versicolor = Neuron("versicolor")
    virginica = Neuron("virginica")

    with open("iris.data.txt", "r") as file:
        lines = file.readlines()

    for _ in range(100):
        for line in lines:
            data = line.strip().split(",")
            l0, l1, l2, l3 = map(lambda x: float(x) / 10.0, data[:4])
            l4 = data[4].split("-")[1]

            steosa.weight = steosa.neuron_point_calculator(l0, l1, l2, l3)
            versicolor.weight = versicolor.neuron_point_calculator(l0, l1, l2, l3)
            virginica.weight = virginica.neuron_point_calculator(l0, l1, l2, l3)

            steosa.weight_reviser(l0, l1, l2, l3, steosa, versicolor, virginica, l4)

    counter = 0
    for line in lines:
        data = line.strip().split(",")
        l0, l1, l2, l3 = map(lambda x: float(x) / 10.0, data[:4])
        l4 = data[4].split("-")[1]

        steosa.weight = steosa.neuron_point_calculator(l0, l1, l2, l3)
        versicolor.weight = versicolor.neuron_point_calculator(l0, l1, l2, l3)
        virginica.weight = virginica.neuron_point_calculator(l0, l1, l2, l3)

        counter += steosa.accuracy_calculator(steosa.weight, versicolor.weight, virginica.weight, l4)

    final = counter * 100 / 150
    print(f"0.01 lambda değeri ile 50 epok boyunca eğitilmiş programın doğruluk çıktısı: %{final}")
