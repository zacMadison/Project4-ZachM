import csv



"""
    Main is where calls to perceptron() are prepared and run, and where output is printed
        starts by parsing dataset1 and passing into the perceptron algorithm
        prints out the weights from on run and the percentage correct
        after the perceptron is run once the program allows for the user to input a file name to be run through the 
            perceptron algorithm
        The new weight will be printed after one run, as well as the correct_rate for this run of the function
"""
def main():
    filename = input("Input file name to run through algorithm: ")
    data = parse_file(filename)
    correct_rate = 0
    weight, results = perceptron(data)
    for r in results:
        if r == 1:
            correct_rate += 1
    correct_rate = correct_rate/len(results)*100
    print("RESULTS\n----------------------------")
    print(f"Percentage Correct: {correct_rate}%")
    print(f"Final Weight: {weight}")

    running = True
    while running:
        filename=input("\n\nInput file name for new data (must have the same dimensions as previous data), or press enter to quit: ")
        if filename:
            correct_rate = 0
            data = parse_file(filename)
            weight, results = perceptron(data, weight)
            for r in results:
                if r == 1:
                    correct_rate += 1
            correct_rate = correct_rate / len(results) * 100
            print("New Results\n----------------------------")
            print(f"Percentage Correct for this file: {correct_rate}")
            print(f"New Weight: {weight}")
        else:
            running = False



"""
    This function represents a perceptron/perceptron algorithm
    It accepts a data set, and optionally allows predetermined weights to re-run or apply the same weight to another
        data set
    Function obtains inputs for each entry, adds them and multiplies by the weight and sets the result to 1 or 0
    once the predicted output is found, the weights are adjusted through adjust_weights()
    Returns:
        weights: represents the weight used in the perceptron
        results: returns a list of results with 1 meaning correct and 0 meaning incorrect
"""
def perceptron(data, weights=None):
    inputs = len(data[0]) - 1
    result = 0
    old_weights = []
    results = []
    index = 0
    if weights == None:
        weights = []
        for i in range(inputs):
            weights.append(1)
        weights.append(1)

    for d in data:
        percept_inputs, expected_output = get_inputs(d)
        for i in percept_inputs:
            result += i * weights[index]
            index += 1
        if result > 0:
            result = 1
        else:
            result = 0

        old_weights.append(weights)
        weights = adjust_weights(weights, percept_inputs, expected_output, result)
        if result == expected_output:
            results.append(1)
        else:
            results.append(0)


        result = 0
        index = 0
    return weights, results


"""
    This function looks through a single data entry consisting of multiple numbers and returns the seperated input and
        output
    Returns: 
        inputs: the input for the dataset, all numbers not at the end of an entry. Additional has a 1 at the end for bias
        output: the output of the dataset, a single number at the end of an entry 
"""
def get_inputs(data):
    inputs = []
    output = data.pop()
    inputs = data
    inputs.append(1)
    return inputs, output



"""
    Adjusts all weights by the formula   w+a(e-p)*x
        Where
            w= value of current weight being adjusted
            a= learning rate
            e= expected value
            p= predicted value (value predicted by perceptron)
            x= input value
    Args:
        weights: an array of weights to be adjusted
        input_value: an array of inputs for that correspond to the actual_value
        actual_value: the result value for the input
        predicted_value: the value predicted by the perceptron
        learning_rate: learning rate for the perceptron
    Returns:
        new_weights: an array of weights that have been adjusted
"""
def adjust_weights(weights,input_value, actual_value, predicted_value, learning_rate=1 ):
    new_weights=[]
    for w in range(len(weights)):
        new_weights.append(weights[w] + learning_rate * (actual_value-predicted_value)*input_value[w])
    return new_weights


# Only difference from starter is that the filename is now and argument
def parse_file(file):
    with open(file) as f:
        read = csv.reader(f)
        rows = list(read)
        header = rows[0]
        data = rows[1:]
        for row in data:
            for i in range(len(row)):
                row[i] = float(row[i])
    return data



if __name__ == "__main__":
    main()
