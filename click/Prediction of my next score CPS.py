#Prediction of my next score CPS 

def predict_next_score(scores):
    if len(scores) < 2:
        return "Not enough data to make a prediction."
    
    # Calculate the average change in scores
    changes = [scores[i] - scores[i-1] for i in range(1, len(scores))]
    average_change = sum(changes) / len(changes)
    
    # Predict the next score
    predicted_score = scores[-1] + average_change
    return predicted_score  

# Example usage
scores = [36, 35, 31, 20, 33,]
predicted_score = predict_next_score(scores)
print(f"Predicted next score: {predicted_score:.2f}")   
