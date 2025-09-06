def euclidean_to_score(distance, max_distance, correct_threshold=0.1, scaling_factor=2):
    """
    Convert Euclidean distance to a similarity score out of 100 with consideration for correct answers and scaling factor.

    Parameters:
    distance (float): The Euclidean distance to be converted.
    max_distance (float): The maximum Euclidean distance observed, used for scaling.
    correct_threshold (float): The distance below which answers are considered correct and receive a high score.
    scaling_factor (float): A factor to adjust the score scaling for distances above the threshold. 

    Returns: The similarity score out of 100. (dtype=float)
    """
    if distance < 0:
        raise ValueError("Distance cannot be negative")
    
    if distance <= correct_threshold:
        # High score for distances below or equal to the threshold
        score = 100
    else:
        # Adjusted transformation formula with scaling factor for distances above the threshold
        score = 100 * (1 - ((distance - correct_threshold) / (max_distance - correct_threshold)) ** scaling_factor)
        # score = 100*(1-((0.7215611-0.7)/(0.77981627-0.7))**2)
    # Ensure score stays within 0 to 100 range
    score = max(0, min(100, score))
    
    return score

# Example usage
distances = [0.32079196, 0.03624633, 0.10671668, 0.14182113, 0.12448519, 0.08560003, 0.39060837, 0.77981627, 0.7215611, 0.26951647, 0.35700902, 0.07313314, 0.19810283, 0.05746725, 0.2955258, 0.14558354]
max_distance = max(distances)

correct_threshold = 0.75  # Adjust this threshold to define what is considered a correct answer
scaling_factor = 2  # Adjust this factor to control the scaling for distances above the threshold

scores = [euclidean_to_score(d, max_distance, correct_threshold, scaling_factor) for d in distances]
print(scores)
