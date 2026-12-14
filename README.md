# Mushroom Disease Detection and Automation

An undergraduate mechatronics project exploring **deep-learning-based mushroom disease classification and Arduino stepper motor control**.

This repository preserves selected source code from the original project: binary image-classification experiments, a webcam experiment, manual USB serial communication, and motor-control sketches. It demonstrates work across computer vision, Python, and embedded control. It is an archival prototype, not a verified turnkey autonomous machine.

## Components

| File | Purpose |
| --- | --- |
| `python/train_densenet201.py` | Frozen ImageNet DenseNet201 backbone with a trainable binary classification head; saves model and epoch metrics |
| `python/train_inceptionv3.py` | Corresponding InceptionV3 experiment |
| `python/webcam_training_experiment.py` | Trains InceptionV3, captures a webcam image, and predicts on it |
| `python/serial_command_experiment.py` | Sends manually entered strings to a selected Arduino COM port |
| `arduino/Combined_version_submited_one/` | Original combined X/Y/Z motion sequence and serial-triggered Z movement |
| `arduino/Python_output/` | Simpler serial-triggered single-axis sketch |

### What connects to what?

The AI scripts train an image classifier. The separate serial utility sends keyboard-entered commands to Arduino at 9600 baud. The Arduino sketches respond to `I` with a motion sequence. **An automatic prediction-to-motor bridge was not found in the reviewed files**, so this repository does not claim that the included scripts implement a complete autonomous detection-and-removal loop.

## Classification setup

The training scripts use 180 × 180 RGB images, batches of 32, a 90/10 directory-based training/validation split, and 10 epochs. Their head contains a 512-unit ReLU layer followed by one sigmoid output. The backbone is frozen; this is transfer learning rather than a newly invented network architecture.

Provide your own dataset (not included), with exactly two class folders:

```text
dataset/Front/
  Disease_Front/
  Healthy_Front/
```

The scripts print the class order inferred by Keras. Verify that order when interpreting the sigmoid output; do not assume label mappings from filenames alone.

Dependencies used by these files are TensorFlow/Keras, NumPy, Matplotlib, pandas, OpenCV, openpyxl (Excel export), and pyserial. The original dependency lockfile was not recovered, so no reproducible historical environment is claimed.

In PyCharm:

1. Open this repository in a separate project/environment.
2. Install compatible versions of the dependencies above.
3. Set the working directory to the repository root. Place your dataset at `dataset/Front`, or set `MUSHROOM_DATA_DIR` to its location.
4. Run **one** training script, such as `python/train_densenet201.py`.

Running a training script trains a model, may download ImageNet weights, and writes model/metric outputs in the working directory. The webcam script also trains first; it is not a standalone saved-model inference app.

## Arduino setup and known issues

Open each `.ino` file in its matching Arduino sketch folder. The code uses step/direction outputs for A4988-style motor drivers. Board selection, power, wiring, travel calibration, and the physical machine must be checked before uploading.

- The combined sketch assigns step pins X=2, Y=3, Z=4; direction pins X=5, Y=6, Z=7; all enable macros use pin 8.
- The single-axis sketch uses step=2, direction=5, enable=8. Its wiring differs from the combined sketch's Z axis.
- The combined sketch moves X/Y repeatedly even without a serial command. Long blocking delays limit command responsiveness. No homing, end-stop, or emergency-stop handling appears in these sketches.
- `90000` steps are passed to an `int` parameter. That exceeds a signed 16-bit integer on AVR boards such as an Uno, so board-dependent overflow must be corrected before hardware use.
- The Python prompt says `YES/NO/exit`, but the sketches act on the exact string `I`. The Python utility has no implemented exit command or robust invalid-port handling.

The archived motor code was **not executed or uploaded to hardware during repository preparation**. Do not treat it as a safe machine controller without addressing these issues.

## Evaluation limitations

The archive uses image-level splitting and does not enforce bag/session independence or keep augmented relatives together. No independently verified performance figure is claimed here. The newer MycoInspect results must not be attributed to this undergraduate code.

The original scripts also omit application-specific ImageNet preprocessing. The webcam path predicts from OpenCV BGR data while training loads RGB images. These behaviors are preserved and documented, rather than silently changing the original experiment. They need review before reuse.

## Archive scope and provenance

Selected from the original `Mushrrom data` and `Arduino Codes` folders. Python filenames were made descriptive and personal dataset paths replaced by an environment-variable configuration. Training logic and Arduino sketches are otherwise preserved. Older motor experiments, third-party GRBL source, datasets, model weights, videos, environments, and personal documents are excluded.

The two main training scripts came from `Mushroom_diseases_new`; the webcam experiment from `pythonProject1/Mushroom.py`; the serial utility from `Arduino comunication/Arduino communication.py`. Arduino folder names retain their original spelling. The submitted-version folder name is provenance, not proof of hardware validation.

Python files passed a syntax-only check during preparation. Training, camera capture, serial communication, and Arduino compilation were not rerun.

## Later development

[MycoInspect](https://github.com/chamodipalihapitiya-dot/MycoInspect) is the separate later application: four-class MambaOut-Femto inference, reduced-resolution JPEG decoding, human review, and inspection history. This repository records the undergraduate foundation; MycoInspect records the subsequent AI application work.
