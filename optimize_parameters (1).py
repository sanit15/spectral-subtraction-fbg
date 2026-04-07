"""
OPTIMIZATION & PARAMETER TUNING GUIDE
======================================

This guide helps you optimize the spectral subtraction algorithm for your specific needs.
Test different parameter combinations and use this framework to evaluate performance.
"""

import numpy as np
import matplotlib.pyplot as plt
from spectral_subtraction import (
    SpectralSubtraction,
    create_fbg_sensor_signal,
    create_noise_signal,
    add_noise_to_signal,
    compute_snr
)


class ParameterOptimizer:
    """
    Systematically test different parameter combinations and log results.
    """
    
    def __init__(self, clean_signal, reference_noise, noisy_signal):
        self.clean_signal = clean_signal
        self.reference_noise = reference_noise
        self.noisy_signal = noisy_signal
        self.results = []
    
    def test_parameters(self, num_bands_list, over_subtraction_list, peak_threshold_list):
        """
        Test all combinations of parameters.
        
        Args:
            num_bands_list: List of band numbers to test [8, 16, 32, 64]
            over_subtraction_list: List of over-subtraction factors [0.5, 0.8, 1.0, 1.2]
            peak_threshold_list: List of peak thresholds [0.5, 0.8, 1.0, 1.5]
        """
        
        total_tests = len(num_bands_list) * len(over_subtraction_list) * len(peak_threshold_list)
        test_num = 0
        
        print(f"\nTesting {total_tests} parameter combinations...")
        print("=" * 80)
        
        for num_bands in num_bands_list:
            for over_sub in over_subtraction_list:
                for peak_thresh in peak_threshold_list:
                    test_num += 1
                    
                    # Create denoiser with these parameters
                    denoiser = SpectralSubtraction(
                        num_bands=num_bands,
                        over_subtraction=over_sub,
                        peak_threshold_factor=peak_thresh
                    )
                    
                    # Apply denoising
                    denoised, _ = denoiser.denoise(self.noisy_signal, self.reference_noise)
                    
                    # Compute metrics
                    metrics = compute_snr(self.clean_signal, self.noisy_signal, denoised)
                    
                    result = {
                        'num_bands': num_bands,
                        'over_subtraction': over_sub,
                        'peak_threshold': peak_thresh,
                        'snr_improvement': metrics['snr_improvement_db'],
                        'snr_output': metrics['snr_output_db']
                    }
                    self.results.append(result)
                    
                    # Progress indicator
                    if test_num % 5 == 0:
                        print(f"Progress: {test_num}/{total_tests} tests completed")
        
        print("=" * 80)
        print(f"All {total_tests} tests completed!\n")
    
    def print_best_results(self, top_n=10):
        """Print top N parameter combinations by SNR improvement."""
        print(f"\nTop {top_n} Parameter Combinations by SNR Improvement:")
        print("-" * 80)
        print(f"{'Rank':<6} {'Bands':<8} {'Over-Sub':<12} {'Peak Thresh':<15} {'SNR Impr (dB)':<15}")
        print("-" * 80)
        
        sorted_results = sorted(self.results, key=lambda x: x['snr_improvement'], reverse=True)
        
        for i, result in enumerate(sorted_results[:top_n], 1):
            print(f"{i:<6} {result['num_bands']:<8} {result['over_subtraction']:<12.2f} "
                  f"{result['peak_threshold']:<15.2f} {result['snr_improvement']:<15.2f}")
    
    def visualize_parameter_effects(self):
        """Create visualization showing parameter effects."""
        
        # Organize results by single parameter variation
        base_result = self.results[0]
        
        # Effect of over_subtraction
        fig, axes = plt.subplots(2, 2, figsize=(14, 10))
        
        # Plot 1: Over-subtraction effect
        over_subs = sorted(set(r['over_subtraction'] for r in self.results))
        over_sub_snr = []
        for over_sub in over_subs:
            matching = [r['snr_improvement'] for r in self.results 
                       if r['over_subtraction'] == over_sub and r['num_bands'] == 16]
            if matching:
                over_sub_snr.append(np.mean(matching))
        
        axes[0, 0].plot(over_subs, over_sub_snr, 'o-', linewidth=2, markersize=8, color='blue')
        axes[0, 0].set_xlabel('Over-Subtraction Factor')
        axes[0, 0].set_ylabel('SNR Improvement (dB)')
        axes[0, 0].set_title('Effect of Over-Subtraction Factor')
        axes[0, 0].grid(True, alpha=0.3)
        
        # Plot 2: Number of bands effect
        num_bands_list = sorted(set(r['num_bands'] for r in self.results))
        num_bands_snr = []
        for nb in num_bands_list:
            matching = [r['snr_improvement'] for r in self.results 
                       if r['num_bands'] == nb and r['over_subtraction'] == 0.8]
            if matching:
                num_bands_snr.append(np.mean(matching))
        
        axes[0, 1].plot(num_bands_list, num_bands_snr, 's-', linewidth=2, markersize=8, color='green')
        axes[0, 1].set_xlabel('Number of Frequency Bands')
        axes[0, 1].set_ylabel('SNR Improvement (dB)')
        axes[0, 1].set_title('Effect of Number of Bands')
        axes[0, 1].grid(True, alpha=0.3)
        
        # Plot 3: Peak threshold effect
        peak_threshs = sorted(set(r['peak_threshold'] for r in self.results))
        peak_thresh_snr = []
        for pt in peak_threshs:
            matching = [r['snr_improvement'] for r in self.results 
                       if r['peak_threshold'] == pt and r['over_subtraction'] == 0.8]
            if matching:
                peak_thresh_snr.append(np.mean(matching))
        
        axes[1, 0].plot(peak_threshs, peak_thresh_snr, '^-', linewidth=2, markersize=8, color='red')
        axes[1, 0].set_xlabel('Peak Threshold Factor')
        axes[1, 0].set_ylabel('SNR Improvement (dB)')
        axes[1, 0].set_title('Effect of Peak Threshold Factor')
        axes[1, 0].grid(True, alpha=0.3)
        
        # Plot 4: Summary statistics
        all_snr_improvements = [r['snr_improvement'] for r in self.results]
        axes[1, 1].hist(all_snr_improvements, bins=20, color='purple', alpha=0.7, edgecolor='black')
        axes[1, 1].axvline(np.mean(all_snr_improvements), color='red', linestyle='--', linewidth=2, label=f'Mean: {np.mean(all_snr_improvements):.2f} dB')
        axes[1, 1].set_xlabel('SNR Improvement (dB)')
        axes[1, 1].set_ylabel('Frequency')
        axes[1, 1].set_title('Distribution of SNR Improvements')
        axes[1, 1].legend()
        axes[1, 1].grid(True, alpha=0.3, axis='y')
        
        plt.tight_layout()
        plt.savefig('results/parameter_optimization_analysis.png', dpi=150, bbox_inches='tight')
        print("✓ Saved: parameter_optimization_analysis.png")
        return fig


def run_optimization_study():
    """Run comprehensive parameter optimization study."""
    
    print("\n" + "="*80)
    print("SPECTRAL SUBTRACTION - PARAMETER OPTIMIZATION STUDY")
    print("="*80)
    
    # Generate test data
    print("\n[1] Generating test signals...")
    clean_signal, time = create_fbg_sensor_signal(duration=2.0, fs=1000, vibration_freq=50)
    noise = create_noise_signal(duration=2.0, fs=1000, noise_type='white')
    noisy_signal = add_noise_to_signal(clean_signal, noise, snr_db=10)
    print(f"    ✓ Generated 2-second signal at 10 dB SNR")
    
    # Run optimization
    print("\n[2] Running parameter optimization...")
    optimizer = ParameterOptimizer(clean_signal, noise, noisy_signal)
    
    # Test parameter ranges
    num_bands_list = [8, 16, 32, 64]
    over_subtraction_list = [0.5, 0.7, 0.8, 1.0, 1.2, 1.5]
    peak_threshold_list = [0.5, 0.8, 1.0, 1.5, 2.0]
    
    optimizer.test_parameters(num_bands_list, over_subtraction_list, peak_threshold_list)
    
    # Display results
    print("\n[3] Optimization Results:")
    optimizer.print_best_results(top_n=15)
    
    # Visualize effects
    print("\n[4] Creating parameter effect visualizations...")
    optimizer.visualize_parameter_effects()
    
    # Statistics summary
    print("\n[5] Statistical Summary:")
    snr_improvements = [r['snr_improvement'] for r in optimizer.results]
    print(f"    Mean SNR Improvement:    {np.mean(snr_improvements):>8.2f} dB")
    print(f"    Median SNR Improvement:  {np.median(snr_improvements):>8.2f} dB")
    print(f"    Max SNR Improvement:     {np.max(snr_improvements):>8.2f} dB")
    print(f"    Min SNR Improvement:     {np.min(snr_improvements):>8.2f} dB")
    print(f"    Std Deviation:           {np.std(snr_improvements):>8.2f} dB")
    
    return optimizer


def recommend_parameters():
    """
    Print recommendations for parameter selection based on use case.
    """
    print("\n" + "="*80)
    print("PARAMETER SELECTION RECOMMENDATIONS")
    print("="*80)
    
    recommendations = {
        "Conservative Denoising (Preserve signal details)": {
            "num_bands": 16,
            "over_subtraction": 0.5,
            "peak_threshold_factor": 1.5,
            "reason": "Low over-subtraction preserves signal, higher peak threshold removes less"
        },
        "Balanced Denoising (Default)": {
            "num_bands": 16,
            "over_subtraction": 0.8,
            "peak_threshold_factor": 0.8,
            "reason": "Moderate settings balancing noise reduction and signal preservation"
        },
        "Aggressive Denoising (Maximum noise removal)": {
            "num_bands": 32,
            "over_subtraction": 1.2,
            "peak_threshold_factor": 0.5,
            "reason": "High over-subtraction and more bands for aggressive noise removal"
        },
        "Real-time Processing (Speed priority)": {
            "num_bands": 8,
            "over_subtraction": 0.8,
            "peak_threshold_factor": 0.8,
            "reason": "Fewer bands reduce computational load for real-time systems"
        }
    }
    
    for scenario, params in recommendations.items():
        print(f"\n{scenario}")
        print("-" * 80)
        print(f"  num_bands:              {params['num_bands']}")
        print(f"  over_subtraction:       {params['over_subtraction']}")
        print(f"  peak_threshold_factor:  {params['peak_threshold_factor']}")
        print(f"  Rationale: {params['reason']}")


if __name__ == "__main__":
    # Run optimization study
    optimizer = run_optimization_study()
    
    # Print recommendations
    recommend_parameters()
    
    print("\n" + "="*80)
    print("OPTIMIZATION COMPLETE")
    print("="*80)
    print("\nNext steps:")
    print("1. Review parameter_optimization_analysis.png")
    print("2. Select best parameters based on your specific use case")
    print("3. Update main.py with optimized parameters")
    print("4. Test on your actual FBG sensor data")
