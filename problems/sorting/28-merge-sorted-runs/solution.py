class Solution:
    def mergeSortedRuns(self, nums: List[int]) -> List[int]:
        n = len(nums)
        if n <= 1:
            return list(nums)
        arr = list(nums)
        tmp = [0] * n

        runs: List[int] = [0]
        for i in range(1, n):
            if arr[i] < arr[i - 1]:
                runs.append(i)
        runs.append(n)

        while len(runs) > 2:
            next_runs = [0]
            num_runs = len(runs) - 1
            for r_idx in range(0, num_runs, 2):
                l = runs[r_idx]
                if r_idx + 1 < num_runs:
                    mid = runs[r_idx + 1]
                    end = runs[r_idx + 2]
                    i, j, k = l, mid, l
                    while i < mid and j < end:
                        if arr[i] <= arr[j]:
                            tmp[k] = arr[i]
                            i += 1
                        else:
                            tmp[k] = arr[j]
                            j += 1
                        k += 1
                    while i < mid:
                        tmp[k] = arr[i]
                        i += 1
                        k += 1
                    while j < end:
                        tmp[k] = arr[j]
                        j += 1
                        k += 1
                    next_runs.append(end)
                else:
                    end = runs[r_idx + 1]
                    tmp[l:end] = arr[l:end]
                    next_runs.append(end)
            arr, tmp = tmp, arr
            runs = next_runs

        return arr
