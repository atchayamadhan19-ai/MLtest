import numpy as np
import tensorflow as tf

x=np.array([[8,90,85],
           [2,40,30],
           [7,85,80],
           [1,30,25],
           [9,95,90],
           [3,50,45],
           [6,80,75],
           [2,35,20],
           [8,92,88],
           [4,60,55]],dtype=float)

y=np.array([1,0,1,0,1,0,1,0,1,0])
model=tf.keras.Sequential([
    tf.keras.layers.Input(shape=(3,)),
    tf.keras.layers. Dense(units=8,activation='relu'),
    tf.keras.layers.Dense(units=4,activation='relu'),
    tf.keras.layers.Dense(units=1,activation='sigmoid')
])

model.compile(optimizer='adam',
              loss='binary_crossentropy',
              metrics=['accuracy'])

model.fit(x,y,epochs=5,batch_size=2)
new_student=np.array([[8,90,85]])
predication=model.predict(new_student)
print("probability:",predication[0][0])