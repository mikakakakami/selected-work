# Fashion-MNIST transfer learning

**PyTorch team project · June 2026**

Our team compared a task-specific residual squeeze-and-excitation CNN with two ImageNet-pretrained classifiers. I contributed to the benchmark of training, model selection, and test-set evaluation.

## Experimental design

We split the 60,000 official training images into 54,000 training examples and a stratified 6,000-image validation set. A 15,000-image subset of the training split supported pilot experiments. We used validation results to select checkpoints, test-time augmentation, calibration, and ensemble weights, then reported metrics on the official 10,000-image test set.

## Results from the final notebook

| Model | Test accuracy | Macro F1 |
| --- | ---: | ---: |
| ResNet-18 after continuation | 94.40% | 0.9439 |
| **Validation-selected two-model ensemble** | **94.34%** | **0.9432** |
| Custom residual SE-CNN after continuation | 93.52% | 0.9350 |
| EfficientNet-B0 | 91.89% | 0.9186 |

The ensemble was selected at 95.07% validation accuracy, compared with 94.35% for the continued ResNet-18. ResNet-18 finished 0.06 percentage points higher on the test set. We retained the ensemble as the reported final model to preserve the validation-based selection protocol.

## Error analysis

The selected ensemble correctly classified **809 of 1,000 shirts**. Shirts were most often confused with T-shirts/tops, coats, and pullovers. The row-normalized matrix shows where errors concentrate across all ten classes.

![Row-normalized confusion matrix for the validation-selected ensemble](fashion-mnist-confusion.svg)

Cells show proportions rounded to two decimals, as in the project notebook. The [Fashion-MNIST dataset](https://github.com/zalandoresearch/fashion-mnist) provides the image and label splits.
