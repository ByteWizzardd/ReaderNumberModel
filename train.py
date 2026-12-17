import tensorflow as tf

#download the photos and answers
#x is for inputs(photos of numbers) and y is for the answers corrects about the inputs(x)
(x_train, y_train),(x_test,y_test) = tf.keras.datasets.mnist.load_data()

#debugging
print("size of training: ",x_train.shape)
print("answers of training: ", y_train.shape)
print("first answer: ", y_train[0])


#normalize, for minimize numbers to 0(black) and 1 (white)
x_train=x_train/255.0
x_test = x_test/255.0

model = tf.keras.models.Sequential([
    tf.keras.layers.Flatten(input_shape=(28,28)),
    tf.keras.layers.Dense(128,activation='relu'), 
    tf.keras.layers.Dense(10,activation='softmax')
])

#resume of model
model.summary()

model.compile(
    optimizer='adam',                        
    loss='sparse_categorical_crossentropy',   
    metrics=['accuracy']                     
)

model.fit(x_train, y_train, epochs=5)

print("\n--- Final Test ---")
model.evaluate(x_test, y_test)

model.save('model.keras')
print("\nModel save as model.keras")