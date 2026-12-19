
import random
from time import perf_counter
from flask import Blueprint, render_template, request, jsonify

sorting_bp = Blueprint("sorting", __name__)


# ==========================================
# NUMBER INPUT
# ==========================================

def parse_numbers(raw_values):
    if not raw_values or not str(raw_values).strip():
        raise ValueError("Please enter numbers.")

    try:
        numbers = [
            int(value)
            for value in str(raw_values).replace(",", " ").split()
        ]
    except ValueError:
        raise ValueError(
            "Please enter valid whole numbers separated by spaces or commas."
        )

    if len(numbers) < 2:
        raise ValueError("Please enter at least two numbers.")

    if len(numbers) > 100:
        raise ValueError("Please enter no more than 100 numbers.")

    return numbers


# ==========================================
# BUBBLE SORT
# ==========================================

def bubble_sort(values):
    arr = values.copy()
    steps = []
    comparisons = 0
    swaps = 0
    n = len(arr)

    steps.append({
        "pass": 0,
        "action": "Starting Bubble Sort.",
        "array": arr.copy(),
        "highlight": [],
        "sorted": []
    })

    for i in range(n - 1):
        swapped = False

        for j in range(n - i - 1):
            comparisons += 1

            action = f"Compare {arr[j]} and {arr[j + 1]}."

            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swaps += 1
                swapped = True
                action += " Swap them because they are in the wrong order."
            else:
                action += " No swap is needed."

            steps.append({
                "pass": i + 1,
                "action": action,
                "array": arr.copy(),
                "highlight": [j, j + 1],
                "sorted": list(range(n - i, n))
            })

        if not swapped:
            break

    steps.append({
        "pass": n - 1,
        "action": "Bubble Sort completed. All numbers are sorted.",
        "array": arr.copy(),
        "highlight": [],
        "sorted": list(range(n))
    })

    return arr, steps, comparisons, swaps


# ==========================================
# INSERTION SORT
# ==========================================

def insertion_sort(values):
    arr = values.copy()
    steps = []
    comparisons = 0
    swaps = 0

    steps.append({
        "pass": 0,
        "action": "Starting Insertion Sort.",
        "array": arr.copy(),
        "highlight": [],
        "sorted": []
    })

    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1

        steps.append({
            "pass": i,
            "action": f"Select {key} to insert into the sorted portion.",
            "array": arr.copy(),
            "highlight": [i],
            "sorted": list(range(i))
        })

        while j >= 0:
            comparisons += 1

            if arr[j] > key:
                arr[j + 1] = arr[j]
                swaps += 1

                steps.append({
                    "pass": i,
                    "action": f"Move {arr[j]} one position to the right.",
                    "array": arr.copy(),
                    "highlight": [j, j + 1],
                    "sorted": list(range(i))
                })

                j -= 1
            else:
                steps.append({
                    "pass": i,
                    "action": f"{arr[j]} is not greater than {key}. Stop shifting.",
                    "array": arr.copy(),
                    "highlight": [j, j + 1],
                    "sorted": list(range(i))
                })
                break

        arr[j + 1] = key

        steps.append({
            "pass": i,
            "action": f"Insert {key} into its correct position.",
            "array": arr.copy(),
            "highlight": [j + 1],
            "sorted": list(range(i + 1))
        })

    steps.append({
        "pass": len(arr),
        "action": "Insertion Sort completed. All numbers are sorted.",
        "array": arr.copy(),
        "highlight": [],
        "sorted": list(range(len(arr)))
    })

    return arr, steps, comparisons, swaps


# ==========================================
# SELECTION SORT
# ==========================================

def selection_sort(values):
    arr = values.copy()
    steps = []
    comparisons = 0
    swaps = 0
    n = len(arr)

    steps.append({
        "pass": 0,
        "action": "Starting Selection Sort.",
        "array": arr.copy(),
        "highlight": [],
        "sorted": []
    })

    for i in range(n - 1):
        smallest_index = i

        steps.append({
            "pass": i + 1,
            "action": f"Find the smallest value starting at position {i + 1}.",
            "array": arr.copy(),
            "highlight": [i],
            "sorted": list(range(i))
        })

        for j in range(i + 1, n):
            comparisons += 1

            action = (
                f"Compare {arr[j]} with the current smallest value "
                f"{arr[smallest_index]}."
            )

            if arr[j] < arr[smallest_index]:
                smallest_index = j
                action += f" New smallest value: {arr[smallest_index]}."

            steps.append({
                "pass": i + 1,
                "action": action,
                "array": arr.copy(),
                "highlight": [smallest_index, j],
                "sorted": list(range(i))
            })

        if smallest_index != i:
            arr[i], arr[smallest_index] = arr[smallest_index], arr[i]
            swaps += 1

            action = (
                f"Swap {arr[smallest_index]} and {arr[i]} "
                "to place the smallest value."
            )
        else:
            action = "The smallest value is already in the correct position."

        steps.append({
            "pass": i + 1,
            "action": action,
            "array": arr.copy(),
            "highlight": [i, smallest_index],
            "sorted": list(range(i + 1))
        })

    steps.append({
        "pass": n,
        "action": "Selection Sort completed. All numbers are sorted.",
        "array": arr.copy(),
        "highlight": [],
        "sorted": list(range(n))
    })

    return arr, steps, comparisons, swaps


# ==========================================
# MERGE SORT
# ==========================================

def merge_sort(values):
    arr = values.copy()
    steps = []
    comparisons = 0
    swaps = 0  # counts every value written back during merging
    n = len(arr)
    merge_count = 0

    steps.append({
        "pass": 0,
        "action": "Starting Merge Sort.",
        "array": arr.copy(),
        "highlight": [],
        "sorted": []
    })

    def merge(left, mid, right):
        nonlocal comparisons, swaps, merge_count

        merge_count += 1
        left_part = arr[left:mid + 1]
        right_part = arr[mid + 1:right + 1]
        prefix = arr[:left]
        suffix = arr[right + 1:]
        merged = []
        i = 0
        j = 0

        steps.append({
            "pass": merge_count,
            "action": (
                f"Merge the sorted halves {left_part} and {right_part}."
            ),
            "array": arr.copy(),
            "highlight": list(range(left, right + 1)),
            "sorted": []
        })

        while i < len(left_part) and j < len(right_part):
            comparisons += 1

            left_head = left + len(merged)
            right_head = left_head + (len(left_part) - i)

            action = f"Compare {left_part[i]} and {right_part[j]}."

            if left_part[i] <= right_part[j]:
                merged.append(left_part[i])
                action += f" {left_part[i]} is smaller, so it goes next."
                i += 1
            else:
                merged.append(right_part[j])
                action += f" {right_part[j]} is smaller, so it goes next."
                j += 1

            swaps += 1

            display = (
                prefix + merged + left_part[i:] + right_part[j:] + suffix
            )

            placed_index = left + len(merged) - 1

            steps.append({
                "pass": merge_count,
                "action": action,
                "array": display,
                "highlight": [placed_index],
                "sorted": []
            })

        remaining = left_part[i:] + right_part[j:]

        if remaining:
            merged.extend(remaining)
            swaps += len(remaining)

        arr[left:right + 1] = merged

        is_final_merge = left == 0 and right == n - 1

        steps.append({
            "pass": merge_count,
            "action": (
                f"Merged result: {merged}."
                if not remaining
                else f"Copy the remaining {remaining} to finish the merge. "
                     f"Merged result: {merged}."
            ),
            "array": arr.copy(),
            "highlight": [] if is_final_merge else list(range(left, right + 1)),
            "sorted": list(range(n)) if is_final_merge else []
        })

    def sort(left, right):
        if left >= right:
            return

        mid = (left + right) // 2

        steps.append({
            "pass": merge_count,
            "action": (
                f"Split positions {left + 1} to {right + 1} into "
                f"{left + 1}-{mid + 1} and {mid + 2}-{right + 1}."
            ),
            "array": arr.copy(),
            "highlight": list(range(left, right + 1)),
            "sorted": []
        })

        sort(left, mid)
        sort(mid + 1, right)
        merge(left, mid, right)

    sort(0, n - 1)

    steps.append({
        "pass": merge_count,
        "action": "Merge Sort completed. All numbers are sorted.",
        "array": arr.copy(),
        "highlight": [],
        "sorted": list(range(n))
    })

    return arr, steps, comparisons, swaps


# ==========================================
# QUICK SORT
# ==========================================

def quick_sort(values):
    arr = values.copy()
    steps = []
    comparisons = 0
    swaps = 0
    n = len(arr)
    fixed = set()
    pass_count = 0

    steps.append({
        "pass": 0,
        "action": "Starting Quick Sort.",
        "array": arr.copy(),
        "highlight": [],
        "sorted": []
    })

    def sort(low, high):
        nonlocal comparisons, swaps, pass_count

        if low > high:
            return

        if low == high:
            fixed.add(low)

            steps.append({
                "pass": pass_count,
                "action": (
                    f"{arr[low]} is alone in its section, "
                    "so it is already in place."
                ),
                "array": arr.copy(),
                "highlight": [low],
                "sorted": sorted(fixed)
            })
            return

        pass_count += 1
        pivot = arr[high]
        i = low - 1

        steps.append({
            "pass": pass_count,
            "action": (
                f"Choose {pivot} (the last value in positions "
                f"{low + 1}-{high + 1}) as the pivot."
            ),
            "array": arr.copy(),
            "highlight": [high],
            "sorted": sorted(fixed)
        })

        for j in range(low, high):
            comparisons += 1

            action = f"Compare {arr[j]} with the pivot {pivot}."

            if arr[j] <= pivot:
                i += 1

                if i != j:
                    action += (
                        f" It is not larger, so swap {arr[i]} and {arr[j]}."
                    )
                    arr[i], arr[j] = arr[j], arr[i]
                    swaps += 1
                else:
                    action += " It is not larger and is already in position."
            else:
                action += " It is larger, so leave it on the right side."

            steps.append({
                "pass": pass_count,
                "action": action,
                "array": arr.copy(),
                "highlight": [j, high],
                "sorted": sorted(fixed)
            })

        pivot_index = i + 1

        if pivot_index != high:
            action = (
                f"Swap the pivot {pivot} with {arr[pivot_index]} "
                "to place the pivot in its final position."
            )
            arr[pivot_index], arr[high] = arr[high], arr[pivot_index]
            swaps += 1
        else:
            action = (
                f"The pivot {pivot} is already in its final position."
            )

        fixed.add(pivot_index)

        steps.append({
            "pass": pass_count,
            "action": action,
            "array": arr.copy(),
            "highlight": [pivot_index],
            "sorted": sorted(fixed)
        })

        sort(low, pivot_index - 1)
        sort(pivot_index + 1, high)

    sort(0, n - 1)

    steps.append({
        "pass": pass_count,
        "action": "Quick Sort completed. All numbers are sorted.",
        "array": arr.copy(),
        "highlight": [],
        "sorted": list(range(n))
    })

    return arr, steps, comparisons, swaps


# ==========================================
# LINEAR SEARCH
# ==========================================

def linear_search(values, target):
    arr = values.copy()
    steps = []
    comparisons = 0
    found_index = -1

    steps.append({
        "pass": 0,
        "action": f"Starting Linear Search for {target}.",
        "array": arr.copy(),
        "highlight": [],
        "checking": [],
        "found": [],
        "discarded": []
    })

    for index, value in enumerate(arr):
        comparisons += 1

        if value == target:
            found_index = index

            steps.append({
                "pass": index + 1,
                "action": f"Target {target} found at position {index + 1}!",
                "array": arr.copy(),
                "highlight": [index],
                "checking": [],
                "found": [index],
                "discarded": list(range(index))
            })

            break

        steps.append({
            "pass": index + 1,
            "action": f"Checking {value} at position {index + 1}. It is not the target.",
            "array": arr.copy(),
            "highlight": [index],
            "checking": [index],
            "found": [],
            "discarded": list(range(index))
        })

    if found_index == -1:
        steps.append({
            "pass": len(arr),
            "action": f"Target {target} was not found in the list.",
            "array": arr.copy(),
            "highlight": [],
            "checking": [],
            "found": [],
            "discarded": list(range(len(arr)))
        })

    return steps, comparisons, found_index


# ==========================================
# BINARY SEARCH
# ==========================================

def binary_search(values, target):
    arr = values.copy()

    if arr != sorted(arr):
        raise ValueError(
            "Binary Search requires numbers in ascending order. "
            "Please arrange your numbers from smallest to largest."
        )

    steps = []
    comparisons = 0
    found_index = -1

    low = 0
    high = len(arr) - 1

    steps.append({
        "pass": 0,
        "action": f"Starting Binary Search for {target}.",
        "array": arr.copy(),
        "highlight": [],
        "checking": [],
        "found": [],
        "discarded": [],
        "low": low,
        "high": high
    })

    while low <= high:
        mid = (low + high) // 2
        comparisons += 1

        discarded = [
            i for i in range(len(arr))
            if i < low or i > high
        ]

        if arr[mid] == target:
            found_index = mid

            steps.append({
                "pass": comparisons,
                "action": (
                    f"Middle value {arr[mid]} matches the target. "
                    f"Target found at position {mid + 1}!"
                ),
                "array": arr.copy(),
                "highlight": [mid],
                "checking": [],
                "found": [mid],
                "discarded": [
                    i for i in range(len(arr)) if i != mid
                ],
                "low": low,
                "high": high
            })

            break

        steps.append({
            "pass": comparisons,
            "action": (
                f"Check middle value {arr[mid]}. "
                f"{'Search the left half.' if target < arr[mid] else 'Search the right half.'}"
            ),
            "array": arr.copy(),
            "highlight": [mid],
            "checking": [mid],
            "found": [],
            "discarded": discarded,
            "low": low,
            "high": high
        })

        if target < arr[mid]:
            high = mid - 1
        else:
            low = mid + 1

    if found_index == -1:
        steps.append({
            "pass": comparisons,
            "action": f"Target {target} was not found in the list.",
            "array": arr.copy(),
            "highlight": [],
            "checking": [],
            "found": [],
            "discarded": list(range(len(arr))),
            "low": low,
            "high": high
        })

    return steps, comparisons, found_index

# ==========================================
# ALGORITHM DICTIONARIES
# ==========================================

ALGORITHMS = {
    "bubble": bubble_sort,
    "insertion": insertion_sort,
    "selection": selection_sort,
    "merge": merge_sort,
    "quick": quick_sort
}

SEARCHING_ALGORITHMS = {
    "linear": linear_search,
    "binary": binary_search
}

# ==========================================
# SORTING PAGE
# ==========================================

@sorting_bp.route("/sorting")
def sorting_page():
    return render_template("sorting.html")

# ==========================================
# EXECUTE SORTING OR SEARCHING
# ==========================================

@sorting_bp.route("/sorting/execute", methods=["POST"])
def execute_sorting():
    # Keep your existing execute_sorting code here.
    try:
        data = request.get_json(silent=True)

        if not data:
            return jsonify({
                "success": False,
                "error": "No valid data was received."
            }), 400

        numbers = parse_numbers(data.get("numbers", ""))
        algorithm = data.get("algorithm", "bubble")

        # SEARCHING ALGORITHMS
        if algorithm in SEARCHING_ALGORITHMS:
            try:
                target = int(data.get("target"))
            except (ValueError, TypeError):
                raise ValueError("Please enter a valid target number.")

            search_function = SEARCHING_ALGORITHMS[algorithm]

            start_time = perf_counter()

            steps, comparisons, found_index = search_function(numbers, target)

            end_time = perf_counter()

            execution_time = (end_time - start_time) * 1000

            found = found_index is not None

            result = (
                f"Target {target} found at position {found_index + 1}."
                if found
                else f"Target {target} was not found."
            )

            return jsonify({
                "success": True,
                "type": "search",
                "algorithm": algorithm,
                "original": numbers,
                "result": result,
                "target": target,
                "found": found,
                "found_index": found_index,
                "steps": steps,
                "comparisons": comparisons,
                "swaps": 0,
                "execution_time": round(execution_time, 6)
            })

        # SORTING ALGORITHMS
        elif algorithm in ALGORITHMS:

            sort_function = ALGORITHMS[algorithm]

            start_time = perf_counter()

            result, steps, comparisons, swaps = sort_function(numbers)

            end_time = perf_counter()

            execution_time = (end_time - start_time) * 1000

            return jsonify({
                "success": True,
                "type": "sort",
                "algorithm": algorithm,
                "original": numbers,
                "result": result,
                "steps": steps,
                "comparisons": comparisons,
                "swaps": swaps,
                "execution_time": round(execution_time, 6)
            })

        else:
            raise ValueError("Invalid algorithm selected.")

    except (ValueError, TypeError) as error:
        return jsonify({
            "success": False,
            "error": str(error)
        }), 400

    except Exception as error:
        print("SORTING ERROR:", error)

        return jsonify({
            "success": False,
            "error": "An unexpected server error occurred. Check your Flask terminal."
        }), 500

# ==========================================
# RANDOM NUMBER GENERATOR
# ==========================================

@sorting_bp.route("/sorting/random", methods=["POST"])
def generate_random():

    try:
        count = int(request.form.get("count", 10))

        if count < 2 or count > 100:
            raise ValueError

    except (ValueError, TypeError):
        return render_template(
            "sorting.html",
            random_error="Please enter a quantity between 2 and 100.",
            random_count=request.form.get("count", 10)
        )

    numbers = [random.randint(1, 100) for _ in range(count)]

    return render_template(
        "sorting.html",
        numbers=", ".join(map(str, numbers)),
        random_count=count
    )
