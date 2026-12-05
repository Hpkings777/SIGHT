# INT8 dynamic quantization for a TURBO ONNX + structural check.
# Usage: venv_ort_python quantize_int8.py <in.onnx> <out.onnx>
import sys
from onnxruntime.quantization import quantize_dynamic, QuantType
import onnxruntime as ort

src, dst = sys.argv[1], sys.argv[2]
quantize_dynamic(src, dst, weight_type=QuantType.QUInt8)
sess = ort.InferenceSession(dst, providers=['CPUExecutionProvider'])
print('int8 session ok, inputs:', [(i.name, i.shape) for i in sess.get_inputs()])
print('outputs:', [(o.name, o.shape) for o in sess.get_outputs()])
