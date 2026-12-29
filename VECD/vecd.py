import numpy as np


class VECD:

    def calculate_gradient(self, frame):
        frame = frame.astype(np.float32)

        gx = frame[1:-1, 2:] - frame[1:-1, :-2]
        gy = frame[2:, 1:-1] - frame[:-2, 1:-1]

        return gx, gy

    def calculate_gradient_products(self, gx, gy):

        ix2 = gx * gx
        iy2 = gy * gy
        ixy = gx * gy

        sxx = self.sum_neighbourhood(ix2)
        syy = self.sum_neighbourhood(iy2)
        sxy = self.sum_neighbourhood(ixy)

        return sxx, syy, sxy

    def sum_neighbourhood(self, array):
        # Sum the values around each pixel using a 3x3 window
        output = (array[:-2, :-2] + array[:-2, 1:-1] + array[:-2, 2:] + array[1:-1, :-2] + array[1:-1, 1:-1] + array[1:-1, 2:] + array[2:, :-2] + array[2:, 1:-1] + array[2:, 2:])

        return output.astype(np.float32)

    def calculate_harris_response(self, sxx, syy, sxy):
        # Harris corner response
        k = 0.04

        determinant = (sxx * syy) - (sxy * sxy)
        trace = sxx + syy

        return determinant - k * (trace * trace)
    
    def threshold_response(self, response, threshold_ratio):
        threshold = response.max() * threshold_ratio
        return response > threshold

    def spatial_suppression(self, response, corner_mask, min_distance, max_corners):
        # Process stronger corners first
        points = np.argwhere(corner_mask)

        if len(points) == 0:
            return np.zeros(response.shape, dtype=bool)

        strengths = response[corner_mask]
        points = points[np.argsort(strengths)[::-1]]


        height, width = response.shape
        output = np.zeros((height, width), dtype=bool)

        # Divide the image into cells to avoid checking every selected point
        cell_size = min_distance

        grid_height = (height + cell_size - 1) // cell_size
        grid_width = (width + cell_size - 1) // cell_size

        grid = [[[] for _ in range(grid_width)] for _ in range(grid_height)]

        min_distance_sq = min_distance * min_distance
        selected_count = 0

        for y, x in points:
            if selected_count >= max_corners:
                break

            cell_y = y // cell_size
            cell_x = x // cell_size

            too_close = False

            # Only nearby cells need to be checked
            for gy in range(max(0, cell_y - 1), min(grid_height, cell_y + 2)):
                for gx in range(max(0, cell_x - 1), min(grid_width, cell_x + 2)):
                    for sy, sx in grid[gy][gx]:

                        distance_sq = (y - sy) ** 2 + (x - sx) ** 2

                        if distance_sq < min_distance_sq:
                            too_close = True
                            break

                    if too_close:
                        break

                if too_close:
                    break

            if too_close:
                continue

            output[y, x] = True
            grid[cell_y][cell_x].append((y, x))
            selected_count += 1

        return output
