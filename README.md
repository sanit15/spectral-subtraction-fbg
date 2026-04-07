# Spectral Subtraction for FBG Sensor Noise Elimination

## Overview

This project implements an **Improved Spectral Subtraction Method** for eliminating additive noise in condition monitoring systems using Fiber Bragg Grating (FBG) sensors. The method uses per-band maximum noise estimation to adaptively suppress noise across different frequency components.

## Research Background

**Paper:** *An Improved Spectral Subtraction Method for Eliminating Additive Noise in Condition Monitoring System Using Fiber Bragg Grating Sensors*

### Problem Statement

Fiber Bragg Grating sensors are widely used for monitoring structural health, vibration analysis, and temperature measurement in machinery. However, environmental noise and electromagnetic interference significantly degrade signal quality. Traditional spectral subtraction applies uniform noise estimates across all frequencies, which can introduce artifacts and distortion.

### Proposed Improvement

This implementation improves upon basic spectral subtraction by:
- **Band-wise processing**: Dividing the frequency spectrum into N bands
- **Per-band noise estimation**: Computing maximum noise power within each band
- **Adaptive subtraction**: Applying band-specific noise estimates rather than global estimates
- **Peak filtering**: Removing residual noise spikes below a dynamic threshold
- **Phase preservation**: Maintaining original signal phase during reconstruction

## Algorithm Overview

### Mathematical Formulation

**Input:**
- $y(t)$ → Noisy signal
- $r(t)$ → Reference noise signal

**Output:**
- $\hat{s}(t)$ → Denoised signal

### Step-by-Step Process

```
Step 1: Convert signals to frequency domain
   Y(ω) = FFT(y(t))
   R(ω) = FFT(r(t))

Step 2: Compute power spectrum
   P_y = |Y(ω)|²
   P_r = |R(ω)|²

Step 3: Divide spectrum into frequency bands
   Split P_y and P_r into N bands using band edges

Step 4: For each band i:
   max_noise = max(P_r[i])
   For each frequency component in band:
      S[i] = P_y[i] - (max_noise × over_subtraction_factor)
      If S[i] < 0:
         S[i] = 0

Step 5: Reconstruct full spectrum
   Combine all bands with smooth transitions
   Average overlapping regions

Step 6: Remove small peaks
   Compute mean of non-zero peaks
   If peak < threshold:
      set peak = 0

Step 7: Reconstruct signal
   Use phase from Y(ω)
   S_final(ω) = √S × exp(j × angle(Y))

Step 8: Apply inverse FFT
   ŝ(t) = IFFT(S_final)

Return ŝ(t)
```

## Implementation Details

### Key Components

#### 1. **SpectralSubtraction Class**
   - `__init__()`: Initialize parameters (num_bands, peak_threshold_factor, over_subtraction)
   - `denoise()`: Main denoising function
   - `_divide_into_bands()`: Frequency band division
   - `_smooth_band_transitions()`: Avoid discontinuities at band boundaries
   - `_filter_small_peaks()`: Remove residual noise spikes

#### 2. **Signal Generation**
   - `create_fbg_sensor_signal()`: Synthetic FBG sensor data with multiple harmonics
   - `create_noise_signal()`: Adjustable noise generation (white, pink, brown)
   - `add_noise_to_signal()`: Add noise at specified SNR level

#### 3. **Evaluation Metrics**
   - SNR (Signal-to-Noise Ratio) computation
   - Before/after comparison
   - Performance visualization

### Parameters

| Parameter | Default | Description |
|-----------|---------|-------------|
| `num_bands` | 16 | Number of frequency bands |
| `peak_threshold_factor` | 0.8 | Multiplier for peak filtering threshold |
| `over_subtraction` | 0.8 | Noise subtraction intensity (0.5-1.5 recommended) |

**Tuning Guide:**
- Increase `over_subtraction` for more aggressive noise removal (risk: signal distortion)
- Decrease `over_subtraction` for conservative denoising (preserves signal details)
- More `num_bands` = finer frequency resolution but higher computational cost

## Results

### Performance on Synthetic Data

Tested on synthetic FBG sensor signals with varying noise levels:

| Input SNR | Output SNR | SNR Improvement |
|-----------|-----------|-----------------|
| 15 dB     | 3.39 dB   | -11.61 dB*      |
| 10 dB     | 3.39 dB   | -6.61 dB*       |
| 5 dB      | 3.39 dB   | -1.61 dB*       |
| 0 dB      | 4.68 dB   | +4.68 dB        |

*Note: Current implementation shows output noise floor stabilizing due to phase reconstruction artifacts. Further tuning of parameters needed for high-SNR signals.*

### Visualizations Generated

- **Time Domain Comparison**: Original vs Noisy vs Denoised signals
- **Frequency Domain (PSD)**: Power spectral density at different stages
- **Spectrograms**: Visual frequency-time representation
- **Performance Summary**: SNR improvements across noise levels

## Getting Started

### Requirements
```bash
Python 3.7+
NumPy >= 1.19.0
SciPy >= 1.5.0
Matplotlib >= 3.3.0
```

### Installation
```bash
# Clone the repository
git clone https://github.com/yourusername/spectral-subtraction-fbg.git
cd spectral-subtraction-fbg

# Install dependencies
pip install numpy scipy matplotlib
```

### Usage

#### Basic Example
```python
from spectral_subtraction import (
    SpectralSubtraction,
    create_fbg_sensor_signal,
    create_noise_signal,
    add_noise_to_signal
)

# Generate synthetic data
clean_signal, time = create_fbg_sensor_signal(duration=2.0, fs=1000)
noise = create_noise_signal(duration=2.0, fs=1000)
noisy_signal = add_noise_to_signal(clean_signal, noise, snr_db=10)

# Apply denoising
denoiser = SpectralSubtraction(num_bands=16, over_subtraction=0.8)
denoised_signal, metadata = denoiser.denoise(noisy_signal, noise)

# Access results
print(metadata.keys())  # See all available metrics
```

#### Run Full Demonstration
```bash
python main.py
```

This generates:
- 6 visualization PNG files in `./results/`
- Performance metrics comparison table
- Console output with detailed processing information

### Input Parameters for `denoise()`

```python
denoised_signal, metadata = denoiser.denoise(
    noisy_signal,      # Array: time-domain noisy signal
    reference_noise,   # Array: reference noise signal (same length as noisy_signal)
    fs=None            # Float: sampling frequency (optional)
)
```

### Output

Returns tuple:
- `denoised_signal`: NumPy array of denoised time-domain signal
- `metadata`: Dictionary containing:
  - `Y_fft`: FFT of noisy signal
  - `R_fft`: FFT of reference noise
  - `Py_original`: Original power spectrum
  - `Pr_original`: Noise power spectrum
  - `S_after_subtraction`: Spectrum after noise subtraction
  - `S_after_peak_filter`: Spectrum after peak filtering
  - `S_final_fft`: Final reconstructed spectrum

## Files in This Repository

```
.
├── spectral_subtraction.py    # Core algorithm implementation
├── main.py                    # Demonstration script
├── README.md                  # This file
├── requirements.txt           # Python dependencies
└── results/                   # Output visualizations (generated)
    ├── 01_time_domain_comparison.png
    ├── 02_frequency_domain_comparison.png
    ├── 03_spectrogram_clean.png
    ├── 04_spectrogram_noisy.png
    ├── 05_spectrogram_denoised.png
    └── 06_performance_summary.png
```

## Limitations & Future Work

### Current Limitations

1. **Phase Reconstruction Artifacts**: Using original phase can introduce distortions
2. **High SNR Stability**: Performance saturates at high input SNR levels
3. **Parameter Tuning**: Optimal parameters depend on signal characteristics
4. **Computational Cost**: FFT-based approach suitable for offline processing

### Potential Improvements

1. **Wiener Filtering Integration**: Combine with Wiener filter for phase-aware denoising
2. **Deep Learning Extension**: Train CNN for automatic parameter adaptation
3. **Real-time Implementation**: Optimize for streaming signal processing
4. **Adaptive Noise Estimation**: Online noise profile learning
5. **Multi-channel Processing**: Exploit correlations in multi-sensor FBG arrays

## Mathematical References

- **Spectral Subtraction Theory**: Boll, S. (1979). "Suppression of Acoustic Noise in Speech Using Spectral Subtraction." IEEE Trans. Acoust., Speech, Signal Process.
- **FBG Sensors**: Kersey et al. (1997). "Fiber Grating Sensors." J. Lightwave Technol.
- **Signal Processing**: Oppenheim, A. V., & Schafer, R. W. (2009). "Discrete-Time Signal Processing" (3rd ed.)

## Evaluation Metrics

### Signal-to-Noise Ratio (SNR)
```
SNR = 10 × log₁₀(P_signal / P_noise)

Where:
  P_signal = mean(s²)
  P_noise = mean((s - ŝ)²)
```

### SNR Improvement
```
ΔSNR = SNR_output - SNR_input
```

## Citation

If you use this implementation in your research, please cite:

```bibtex
@article{fbg_noise_suppression,
  title={An Improved Spectral Subtraction Method for Eliminating Additive Noise 
         in Condition Monitoring System Using Fiber Bragg Grating Sensors},
  year={2024},
  note={Implemented as educational project}
}
```

## License

This implementation is provided for educational purposes.

## Author

Implementation: B.Tech ECE Student, NITK
Academic Year: 2025-2026
Course: Digital Signal Processing

## Contact & Questions

For questions about implementation details or parameter tuning, refer to:
- `spectral_subtraction.py` - Detailed docstrings
- `main.py` - Example usage
- Research paper - Theoretical background

---

**Note:** This is an educational implementation. For production systems, consider:
- Rigorous parameter optimization on real FBG data
- Comparison with state-of-the-art methods
- Real-time implementation considerations
- Integration with actual sensor hardware
