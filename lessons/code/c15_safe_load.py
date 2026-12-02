# Load model weights in a format that can't run code. Pickle-based files can.
import numpy as np, os, tempfile
from safetensors.numpy import save_file, load_file

weights = {"layer1.weight": np.random.rand(4, 4).astype(np.float32)}
path = os.path.join(tempfile.mkdtemp(), "model.safetensors")
save_file(weights, path)            # tensors only: no code inside the file
loaded = load_file(path)
print(list(loaded), loaded["layer1.weight"].shape)

# With PyTorch checkpoints, prefer: torch.load(path, weights_only=True)
# (the default since PyTorch 2.6).
# Never load untrusted pickles with weights_only=False.
