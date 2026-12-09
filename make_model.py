import tensorflow as tf
m = tf.keras.Sequential([
    tf.keras.layers.Input((224, 224, 3)),
    tf.keras.layers.GlobalAveragePooling2D(),
    tf.keras.layers.Dense(7, activation="softmax"),
])
m.save("food_classifier_model.h5")
print("selesai")