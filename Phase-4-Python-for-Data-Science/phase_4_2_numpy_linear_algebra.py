import numpy as np

def basics():
    student_features = np.array([80, 90, 70])
    feature_weights = np.array([0.3, 0.5, 0.2])
    # dot product
    print(np.dot(student_features,feature_weights))
    print(student_features @ feature_weights)

    hours_studied = np.array([2, 4, 6])
    performance_weights = np.array([5, 3, 2])
    element_product = hours_studied * performance_weights
    print(element_product)
    dot_result = np.dot(hours_studied,performance_weights)
    print(dot_result)
    dot_result_at = hours_studied @ performance_weights
    print(dot_result_at)

def matrix_multiplication():
    student_data = np.array([
        [2, 4, 6],
        [3, 5, 7]
    ])

    weights = np.array([
        [5],
        [3],
        [2]
    ])
    predicted_scores = student_data @ weights

    print(predicted_scores)
    print(predicted_scores.shape)

    print(student_data @ np.array([1, 2, 3]))

def matrix_shapes():
    weights_1d = np.array([5, 3, 2])
    column_vector = weights_1d.reshape(-1,1)
    print(column_vector)
    row_vector = weights_1d.reshape(1,-1)
    print(row_vector)
    r_x_c = row_vector @ column_vector
    print(r_x_c)
    print(r_x_c.shape)
    c_x_r = column_vector @ row_vector
    print(c_x_r)
    print(c_x_r.shape)

def linear_alg():
    v = np.array([3,4])
    print(np.linalg.norm(v))

    # solving 2 equations => 2x + y = 8 ; x + 3y = 9
    A = np.array([
        [2,1],
        [1,3]
    ])
    b = np.array([8, 9])
    solution = np.linalg.solve(A,b)
    print(solution)

    A_inverse = np.linalg.inv(A)
    print(A_inverse)
    print(A @ A_inverse)


    v = np.array([6, 8])
    print(np.linalg.norm(v))
    A = np.array([
        [3,2],
        [1,2]
    ])
    b = np.array([16,8])
    solution = np.linalg.solve(A,b)
    print(solution)
    A_inverse = np.linalg.inv(A)
    print(A_inverse)
    print(np.allclose(A_inverse @ A,np.eye(2)))

    A = np.array([
        [1,2],
        [3,4]
    ])
    b = np.array([5,6])
    print(A @ b)
    
linear_alg()
