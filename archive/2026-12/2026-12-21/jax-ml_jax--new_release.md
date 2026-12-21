# jax-ml/jax 发布 jax-v0.12.2

来源: https://github.com/jax-ml/jax/releases/tag/jax-v0.12.2

---

* New features
  * Promoted `jax.experimental.thunky` to `jax.executor` (available via
    explicit `import jax.executor`) for authoring, inspecting, splicing, and
    executing XLA GPU `ThunkExecutor` programs, with integration support added
    for the oneAPI PJRT plugin.
  * Added `jax.lax.dot_general_ext` along with
    `jax.lax.BlockScaling` and `jax.lax.StructuredSparsity`,
    extending `jax.lax.dot_general` with per-block scale factors (and
    optional zero points and `block_sizes`) and `1:m` structured sparsity.
  * Added `jax.execution_options` to pass runtime-defined custom options
    to each execution of jitted and AOT-compiled functions without retracing or
    recompiling. Nested contexts merge their options, with inner values taking
    precedence.
  * Setting configuration option `jax_embedded_constants_max_bytes=-1` now
    embeds all closed-over constants in the lowered HLO code (disabling hoisting
    constants as executable arguments). Use this instead of the removed
    `jax_use_simplified_jaxpr_constants=False`; see [the constants note](https://docs.jax.dev/en/latest/internals/constants.html).
  * Added configuration option `jax_allowed_constants_max_bytes` to enforce an
    upper limit on closed-over constant size in lowered code, raising an error
    identifying the first use site when exceeded; see [the constants note](https://docs.jax.dev/en/latest/internals/constants.html).
  * Added the `jax_cpu_flush_subnormals` boolean configuration option (default
    `True`); set `False` to disable flushing subnormal floats to zero on CPU.
  * Added `grad` and `reread` keyword options to `jax.ref.new_ref`
    to disable differentiation (`grad=False`) or allow `jax.remat` (under
    `jax_remat3=True`) to re-read an unmutated `Ref` in the backward pass
    (`reread=True`).
  * `jax.scipy.linalg.polar` with `method="qdwh"` now supports all matrix
    shapes and both `side="right"` and `side="left"`.
  * Added `jax.scipy.special.cosm1` to accurately compute `cos(x) - 1`
    for small `x` (and near multiples of `2 * pi`), with forward-, reverse-,
    and higher-order differentiation and `bfloat16`/`float16` support.
  * Added `jax.scipy.special.betaincinv`, the inverse of the regularized
    incomplete beta function in its last argument, with gradients with respect
    to that argument only, like `jax.scipy.special.betainc`.
  * Added `jax.scipy.stats.truncnorm.ppf` and
    `jax.scipy.stats.truncnorm.isf` with forward-, reverse-, and
    higher-order differentiation, and added `bfloat16` and `float16` support
    across `jax.scipy.stats.truncnorm` (evaluated internally in `float32`).
  * Enabled `complex32` and `bcomplex32` (`float16` and `bfloat16` complex
    types) in `jax.lax.complex`, `jax.lax.real`,
    `jax.lax.imag`, `jax.lax.conj`, `jax.lax.abs`, and
    `jax.numpy.iscomplexobj`.
  * Added `float8_e5m3fnu` support to `jax.ffi`, and
    declared oneAPI linear algebra and `threefry2x32

## README 摘录

<div align="center">
<img src="https://raw.githubusercontent.com/jax-ml/jax/main/images/jax_logo_250px.png" alt="logo"></img>
</div>

# Transformable numerical computing at scale

[![Continuous integration](https://github.com/jax-ml/jax/actions/workflows/ci-build.yaml/badge.svg)](https://github.com/jax-ml/jax/actions/workflows/ci-build.yaml)
[![PyPI version](https://img.shields.io/pypi/v/jax)](https://pypi.org/project/jax/)

[**Transformations**](#transformations)
| [**Scaling**](#scaling)
| [**Install guide**](#installation)
| [**Change logs**](https://docs.jax.dev/en/latest/changelog.html)
| [**Reference docs**](https://docs.jax.dev/en/latest/)


## What is JAX?

JAX is a Python library for accelerator-oriented array computation and program transformation,
designed for high-performance numerical computing and large-scale machine learning.

JAX can automatically differentiate native
Python and NumPy functions. It can differentiate through loops, branches,
recursion, and closures, and it can take derivatives of derivatives of
derivatives. It supports reverse-mode differentiation (a.k.a. backpropagation)
via [`jax.grad`](#automatic-differentiation-with-grad) as well as forward-mode differentiation,
and the two can be composed arbitrarily to any order.

JAX uses [XLA](https://www.openxla.org/xla)
to compile and scale your NumPy programs on TPUs, GPUs, and other hardware accelerators.
You can compile your own pure functions with [`jax.jit`](#compilation-with-jit).
Compilation and automatic differentiation can be composed arbitrarily.

Dig a little deeper, and you'll see that JAX is really an extensible system for
[composable function transformations](#transformations) at [scale](#scaling).

This is a research project, not an official Google product. Expect
[sharp edges](https://docs.jax.dev/en/latest/notebooks/Common_Gotchas_in_JAX.html).
Please help by trying it out, [reporting bugs](https://github.com/jax-ml/jax/issues),
and letting us know what you think!

```python
import jax
import jax.numpy as jnp

def predict(params, inputs):
  for W, b in params:
    outputs = jnp.dot(inputs, W) + b
    inputs = jnp.tanh(outputs)  # inputs to the next layer
  return outputs                # no activation on last layer

def loss(params, inputs, targets):
  preds = predict(params, inputs)
  return jnp.sum((preds - targets)**2)

grad_loss = jax.jit(jax.grad(loss))  # compiled gradient evaluation function
perex_grads = jax.jit(jax.vmap(grad_loss, in_axes=(None, 0, 0)))  # fast per-example grads
```

### Contents
* [Transformations](#transformations)
* [Scaling](#scaling)
* [Current gotchas](#gotchas-and-sharp-bits)
* [Installation](#installation)
* [Citing JAX](#citing-jax)
* [Reference documentation](#reference-documentation)

## Transformations

At its core, JAX is an extensible system for transforming numerical functions.
Here are three: `jax.grad`, `jax.jit`, and `jax.vmap`.

### Automatic differentiation with `grad`

Use [`jax.grad`](https://docs.jax.dev/en/latest/jax.html#jax.grad)
to efficiently compute reverse-mode gradients:

```python
import jax
import jax.numpy as jnp

def tanh(x):
  y = jnp.exp(-2.0 * x)
  return (1.0 - y) / (1.0 + y)

grad_tanh = jax.grad(tanh)
print(grad_tanh(1.0))
# prints 0.4199743
```

You can differentiate to any order with `grad`:

```python
print(jax.grad(jax.grad(jax.grad(tanh)))(1.0))
# prints 0.62162673
```

You're free to use differentiation with Python control flow:

```python
def abs_val(x):
  if x > 0:
    return x
  else:
    return -x

abs_val_grad = jax.grad(abs_val)
print(abs_val_grad(1.0))   # prints 1.0
print(abs_val_grad(-1.0))  # prints -1.0 (abs_val is re-evaluated)
```

See the [JAX Autodiff
Cookbook](https://docs.jax.dev/en/latest/notebooks/autodiff_cookbook.html)
and the [reference docs on automatic
differentiation](https://docs.jax.dev/en/latest/jax.html#automatic-differentiation)
for more.

### Compilation with `jit`

Use XLA to compile your functions end-to-end with
[`jit`](https://docs.jax.dev/en/latest/jax.html#just-in-time-compilation-jit),
used either as an `@jit` decorator or as a higher-order function.

```python
import jax
import jax.numpy as jnp

def slow_f(x):
  # Element-wise ops see a large benefit from fusion
  return x * x + x * 2.0

x = jnp.ones((5000, 5000))
fast_f = jax.jit(slow_f)
%timeit -n10 -r3 fast_f(x)
%timeit -n10 -r3 slow_f(x)
```

Using `jax.jit` constrains the kind of Python control flow
the function can use; see
the tutorial on [Control Flow and Logical Operators with JIT](https://docs.jax.dev/en/latest/control-flow.html)
for more.

### Auto-vectorization with `vmap`

[`vmap`](https://docs.jax.dev/en/latest/jax.html#vectorization-vmap) maps
a function along array axes.
But instead of just looping over function applications, it pushes the loop down
onto the function’s primitive operations, e.g. turning matrix-vector multiplies into
matrix-matrix multiplies for better performance.

Using `vmap` can save you from having to carry around batch
