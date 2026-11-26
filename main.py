import math

data = [
    (0, 0, 0),
    (1, 0, 1),
    (0, 1, 1),
    (1, 1, 0)
]

data_or = [
    (0, 0, 0),
    (1, 0, 1),
    (0, 1, 1),
    (1, 1, 1)
]

data_nand = [
    (0, 0, 1),
    (1, 0, 1),
    (0, 1, 1),
    (1, 1, 0)
]

neuron1 = {
"w" : 0.5, 
"b":  0,
"w2":  0.5 
}

neuron2 = {
"w" : 0.5, 
"b":  -2,
"w2":  0.5 
}

neuron3 = {
"w" : 0.5, 
"b":  -2,
"w2":  0.5 
}

def neuron(data, x, x2):
    w = data['w']
    b = data['b']
    w2 = data['w2']
    z = x*w + x2*w2 + b
    p=1/(1+math.exp(-z))
    return p 

def train(params, data, epochs):
    for i in range(epochs):
        for x, x2, target in data:
            lr = 0.1
            z = x*params['w'] + x2*params['w2'] + params['b']
            p = 1/(1+math.exp(-z))
            ERROR1 = (target - p)**2
            gradientw = 2 * (p - target) * p * (1-p) * x
            gradientb = 2 * (p - target) * p * (1-p)
            gradientw2 = 2 * (p - target) * p * (1-p) * x2
            params['w'] = params['w'] - lr*gradientw
            params['b'] = params['b'] - lr*gradientb
            params['w2'] = params['w2'] - lr*gradientw2

def evelute(neuronn, data, name):
    correction = 0
    print(name)
    error_list = []
    for x, x2, target in data:    
        c = neuron(neuronn, x, x2)
        
        if c >= 0.5:
            prediction1 = 1
        else:
            prediction1 = 0 
        
        if prediction1 == target:
            correction += 1
        total1 = len(data)
    accuraccy1 = (correction/total1) * 100
    if accuraccy1 != 100:
        error = [prediction1, target]
        error_list.append(error)
    return accuraccy1, error_list, prediction1
train(neuron1, data_or, 1000)
train(neuron2, data_nand, 1000)

list_ab = []
for x, x2, target in data:
    a = neuron(neuron1, x,x2)
    b = neuron(neuron2, x,x2)
    list_ab.append([a, b, target])

result = train(neuron3, list_ab, 1000)

correct = 0
for x, x2, target in data:
    a = neuron(neuron1, x,x2)
    b = neuron(neuron2, x,x2)
    c = neuron(neuron3, a, b)
    if c >= 0.5:
        prediction = 1
    else:
        prediction = 0 
    if prediction == target:
        correct += 1
    print(a, b, prediction)
total = len(data)
accuraccy = (correct/total) * 100
penis = evelute(neuron1, data_or, 'OR')
print(penis)