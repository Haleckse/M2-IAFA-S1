import numpy as np
import icp
import datatools
import matplotlib.pyplot as plt


if __name__ == "__main__":

    # Load pre-processed model point cloud
    print("Extracting MODEL object...")
    model = datatools.load_XYZ_data_to_vec('data/data01_segmented.xyz')[:,:3]

    # Load raw data point cloud
    print("Extracting DATA02 object...")
    data02_object = datatools.load_XYZ_data_to_vec('data/data02_object.xyz')

    # Load raw data point cloud
    print("Extracting DATA03 object...")
    data03_object = datatools.load_XYZ_data_to_vec('data/data03_object.xyz')

    ref = model
    test_objects = [
        ("data02", data02_object, "data/data02_registered.xyz"),
        ("data03", data03_object, "data/data03_registered.xyz"),
    ]

    print('Reference size : ' + str(ref.shape))

    for idx, (name, data, output_path) in enumerate(test_objects):
        print(f'\n--- {name} ---')
        print('Raw data  size : ' + str(data.shape))

        ##########################################################################
        # Call ICP:
        matrix, errors, iterations, total_time = icp.icp(
            data, ref, init_pose=None, max_iterations=100, tolerance=0.001
        )
        print(
            f"[{name}] Iterations: {iterations}, "
            f"Temps: {total_time:.2f}s, "
            f"Erreur initiale: {errors[0]:.4f}, "
            f"Erreur finale: {errors[-1]:.4f}"
        )

        # Draw results
        fig = plt.figure(2 * idx + 1, figsize=(20, 5))
        fig.suptitle(f'Quality check - {name}')
        ax = fig.add_subplot(131, projection='3d')
        datatools.draw_data(ref, title='Reference', ax=ax)

        ax = fig.add_subplot(132, projection='3d')
        datatools.draw_data_and_ref(data, ref=ref, title='Raw data', ax=ax)

        ##########################################################################
        # Apply transformation found with ICP to data:
        homogeneous_data = np.ones((data.shape[0], 4))
        homogeneous_data[:, 0:3] = np.copy(data)
        transformed_data = np.dot(matrix, homogeneous_data.T).T
        transformed_data = np.delete(transformed_data, 3, 1)

        np.savetxt(output_path, transformed_data, delimiter=' ')
        print(f"[{name}] Nuage recalé sauvegardé dans {output_path}")

        ##########################################################################
        # Results display:
        ax = fig.add_subplot(133, projection='3d')

        ### Draw transformed data and reference:
        datatools.draw_data_and_ref(transformed_data, ref, title='Registered data', ax=ax)

        ### Display error progress over time
        fig1 = plt.figure(2 * idx + 2, figsize=(20, 3))
        it = np.arange(0, len(errors), 1)
        plt.plot(it, errors)
        plt.ylabel('Residual distance')
        plt.xlabel('Iterations')
        plt.title(f'{name} - Total elapsed time : {total_time:.3f} s.')
        fig1.show()

    plt.show(block=True)
