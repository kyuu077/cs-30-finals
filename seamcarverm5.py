#!/usr/bin/env python3
import math
from picture import Picture


class SeamCarver(Picture):
    ## TO-DO: fill in the methods below
    def energy(self, i: int, j: int) -> float:
        '''
        Return the energy of pixel at column i and row j

        Milestone 1 (pytest -m m1)
        '''
        H, W = self.height(), self.width()
        if not (0 <= i < W and 0 <= j < H):
            raise IndexError("outside range")

        RGB = self[i, j]
        red = RGB[0]
        green = RGB[1]
        blue = RGB[2]

        leftRGB = self[(i - 1) % W, j]
        leftRed = leftRGB[0]
        leftGreen = leftRGB[1]
        leftBlue = leftRGB[2]

        rightRGB = self[(i + 1) % W, j]
        rightRed = rightRGB[0]
        rightGreen = rightRGB[1]
        rightBlue = rightRGB[2]

        horizontalDiff = (rightRed - leftRed) ** 2 + (rightGreen - leftGreen) ** 2 + (rightBlue - leftBlue) ** 2

        UpperRGB = self[i, (j - 1) % H]
        UpperRed = UpperRGB[0]
        UpperGreen = UpperRGB[1]
        UpperBlue = UpperRGB[2]

        LowerRGB = self[i, (j + 1) % H]
        LowerRed = LowerRGB[0]
        LowerGreen = LowerRGB[1]
        LowerBlue = LowerRGB[2]

        VerticalDiff = (LowerRed - UpperRed) ** 2 + (LowerGreen - UpperGreen) ** 2 + (LowerBlue - UpperBlue) ** 2

        energy = math.sqrt(horizontalDiff + VerticalDiff)
        return energy

        raise NotImplementedError

    def find_vertical_seam(self) -> list[int]:
        '''
        Return a sequence of indices representing the lowest-energy
        vertical seam

        Milestone 2 (pytest -m m2)
        '''

        H, W = self.height(), self.width()

        M = [[self.energy(i, 0) for i in range(W)]]
        parent = [[0] * W]

        for j in range(1, H):
            previous = M[j - 1]
            M_row, parent_row = [], []
            for i in range(W):
                if i == 0:
                    top = range(0, min(2, W))
                elif i == W - 1:
                    top = range(i - 1, W)
                else:
                    top = range(i - 1, i + 2)
                least = top[0]
                for x in top:
                    if previous[x] < previous[least]:
                        least = x
                M_row.append(self.energy(i, j) + previous[least])
                parent_row.append(least)
            M.append(M_row)
            parent.append(parent_row)

        lowest = 0
        for x in range(W):
            if M[H - 1][x] < M[H - 1][lowest]:
                lowest = x

        seam = [0] * H
        seam[H - 1] = lowest
        for j in range(H - 1, 0, -1):
            lowest = parent[j][lowest]
            seam[j - 1] = lowest

        return seam

        raise NotImplementedError

    def _transposed(self) -> 'SeamCarver':
        '''
        Return a NEW SeamCarver that is the transpose of this one.
        The original picture is never touched.
        '''
        t = SeamCarver.__new__(SeamCarver)
        t._width, t._height = self._height, self._width
        for (i, j), pixel in self.items():
            t[j, i] = pixel
        return t

    def find_horizontal_seam(self) -> list[int]:
        '''
        Return a sequence of indices representing the lowest-energy
        horizontal seam

        Milestone 3 (pytest -m m3)
        '''
        return self._transposed().find_vertical_seam()

    def remove_vertical_seam(self, seam: list[int]):
        '''
        Remove a vertical seam from the picture

        Milestone 4 (pytest -m m4)
        '''
        H, W = self.height(), self.width()

        # Validate everything BEFORE modifying the picture.
        if W == 1:
            raise SeamError("cannot remove a seam from a picture of width 1")
        if len(seam) != H:
            raise SeamError("seam has the wrong length")
        for j in range(H):
            if not (0 <= seam[j] < W):
                raise SeamError("seam entry out of range")
            if j > 0 and abs(seam[j] - seam[j - 1]) > 1:
                raise SeamError("seam entries differ by more than 1")

        # Shift pixels to the right of the seam one place left, row by row.
        for j in range(H):
            for i in range(seam[j], W - 1):
                self[i, j] = self[i + 1, j]
            del self[W - 1, j]

        self._width = W - 1

    def remove_horizontal_seam(self, seam: list[int]):
        '''
        Remove a horizontal seam from the picture

        Milestone 5 (pytest -m m5)
        '''
        H, W = self.height(), self.width()
        
        t = self._transposed()
        t.remove_vertical_seam(seam)

        for (x, y), pixel in t.items():
            self[y, x] = pixel

        for i in range(W):
            del self[i, H - 1]

        self._height = H - 1


class SeamError(Exception):
    pass
