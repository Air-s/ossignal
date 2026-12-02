# tensorflow/tensorflow 发布 v2.22.0

来源: https://github.com/tensorflow/tensorflow/releases/tag/v2.22.0

---

# Release 2.22.0

## TensorFlow

### Breaking Changes

* The TensorBoard dependency is no longer included by default. If you use `tf.summary.*` APIs or `tf.keras.callbacks.TensorBoard`, please install the `tensorboard` package separately (`pip install tensorboard`). Otherwise, TensorFlow will raise an `ImportError`.
* In `tensorflow/c/experimental/filesystem/filesystem_interface.h`, removed `TF_TransactionToken` and associated APIs.

### Major Features and Improvements

* Added official support for Python 3.14 (`cp314`) across Linux, macOS, and Windows (supporting Python 3.10–3.14).
* Added initial CUDA 13.0 + cuDNN 9.12 support via the dedicated `tensorflow-cuda13` package (`pip install tensorflow-cuda13`), alongside default CUDA 12.5 + cuDNN 9.10 wheels.
* Upgraded Intel oneDNN to v3.14.1 with optimized convolution and transpose kernels.
* Pinned stable `keras >= 3.12.0` (replacing `keras-nightly`).
* `tf.lite`:
  * Adds support for QUI4 (Quantized Unsigned 4-bit) in the `Dequantize` operator.
  * Adds support for FP16 and BF16 in the `Unpack` operator.
  * Adds support for FP16 in the `Transpose` and `DynamicUpdateSlice` operators.
  * `Transpose` now supports up to 8D tensors.
  * Adds support for `FLOAT8_E4M3FN` and `FLOAT8_E5M2` data types.

### Bug Fixes and Other Changes

* **Custom-Op Shim & Build Rules:** Exported `tf_op_shim` sources (`shape.cc`, `tf_op_shim.cc`, `tf_tensor_view.cc`), fixed protobuf attribute lookup across shared-library boundaries for downstream custom-op libraries, and fixed boolean parsing of `USE_PYWRAP_RULES` ([#129858](https://github.com/tensorflow/tensorflow/pull/129858)).
* **`CheckpointReader`:** Releases the Python GIL during synchronous read operations to prevent deadlocks under multithreading.
* **CUDA Driver Logging:** Demoted missing CUDA driver messages from warning/info to `VLOG(1)` on CPU-only machines to eliminate noisy STDERR output on import.
* **oneDNN (MKL) Kernels:** Raises `InvalidArgumentError` instead of aborting the process for rank-mismatched `Conv3DBackpropFilterV2` inputs and scalar `ConjugateTranspose`. Fixes [#118340](https://github.com/tensorflow/tensorflow/issues/118340) and [#118345](https://github.com/tensorflow/tensorflow/issues/118345).
* **`BatchFunction` Operator:** Adds `num_warmup_batch_threads` and `per_criticality_batch_timeout_micros` op attributes.
* **TensorFlow API:** Exports `__new__` in public API golden files for subclasses of `tuple` (e.g., `tf.io.FixedLenFeature`) to fix false positives during static type checking.
* **`tf.data`:** Fixes a bug in `tf.data.Dataset.scan` where the shape of the state returned by `scan_func` was not strictly validated against the initial state.
* **`tf.image.adjust_contrast`:** Registers the missing Python gradient for `AdjustContrastv2` so it can be differentiated with `GradientTape`. Fixes [#126083](https://github.com/tensorflow/tensorflow/issues/126083).
* **`tf.nn.softsign`:** Fixes second-order gradie
