# Fashion-MNIST transfer learning

**PyTorch team project · 2026**

We compared a task-specific residual CNN with pretrained classifiers on Fashion-MNIST. I contributed to the team benchmark. The central question was how much transfer learning could improve classification when the input consists of small grayscale images.

## Evaluation design

We used the official training split to fit models and held out a validation subset for selecting settings and checkpoints. We used the official test split for the final comparison. Beyond test accuracy, the experiment tracked macro metrics, confusion matrices, and per-class accuracy.

## Archived notebook run

| Model | Test accuracy |
| --- | ---: |
| ResNet-18 | **91.43%** |
| Custom residual CNN with squeeze-and-excitation blocks | 89.35% |
| MobileNetV3-Small | 84.48% |

ResNet-18 led the custom CNN by 2.08 percentage points in this run. The comparison shows where the task-specific model stood relative to two pretrained backbones on the same test split.

Dataset and benchmark description are available from [Fashion-MNIST](https://github.com/zalandoresearch/fashion-mnist).
