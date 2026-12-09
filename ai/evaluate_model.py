from split_data import x_test,y_test,x_train,y_train
from train_model import model
from sklearn.metrics import accuracy_score,confusion_matrix

y_pred=model.predict(x_test)

print("Real labels:", y_test.to_numpy())
print("Predicted labels:", y_pred)
print("Predictions shape:", y_pred.shape)

model_accuarcy=accuracy_score(
    y_test,y_pred
)
print("Model accuracy:", model_accuarcy)
print("Model accuracy percentage:", model_accuarcy * 100)

cm=confusion_matrix(
    y_test,y_pred,labels=[0,1]
)
print("confusion martix:")
print(cm)

y_train_pred = model.predict(x_train)

train_accuracy = accuracy_score(y_train, y_train_pred)

gap = train_accuracy - model_accuarcy

print("Train accuracy:", train_accuracy * 100)
print("Test accuracy:", model_accuarcy * 100)
print("Generalization gap:", gap * 100)