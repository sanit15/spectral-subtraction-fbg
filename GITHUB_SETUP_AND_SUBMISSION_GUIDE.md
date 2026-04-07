# GitHub Setup & Submission Guide

## Step-by-Step GitHub Setup

### 1. Create Repository on GitHub

```bash
# Go to github.com and create a NEW repository
# Repository name: spectral-subtraction-fbg
# Description: Improved Spectral Subtraction for FBG Sensor Noise Elimination
# Make it PUBLIC
# Don't initialize with README (we have one)
```

### 2. Initialize Local Git Repository

```bash
# Navigate to your project directory
cd /path/to/your/project

# Initialize git
git init

# Add all files
git add .

# Create first commit
git commit -m "Initial commit: Spectral subtraction implementation for FBG sensors"
```

### 3. Connect to GitHub Remote

```bash
# Add the remote repository
git remote add origin https://github.com/YOUR_USERNAME/spectral-subtraction-fbg.git

# Push to GitHub
git branch -M main
git push -u origin main
```

### 4. Verify Repository Contents

Your GitHub repository should contain:

```
spectral-subtraction-fbg/
├── README.md                          # Main documentation
├── requirements.txt                   # Python dependencies
├── spectral_subtraction.py            # Core algorithm
├── main.py                            # Demonstration script
├── optimize_parameters.py             # Parameter tuning script
├── generate_report.js                 # Report generation script
├── Spectral_Subtraction_Report.docx   # Final report (optional to push)
└── results/                           # Generated visualizations
    ├── 01_time_domain_comparison.png
    ├── 02_frequency_domain_comparison.png
    ├── 03_spectrogram_clean.png
    ├── 04_spectrogram_noisy.png
    ├── 05_spectrogram_denoised.png
    └── 06_performance_summary.png
```

## Pre-Submission Checklist

### Code Quality
- [ ] All Python files have proper docstrings
- [ ] Code is well-commented, especially algorithm steps
- [ ] No unused imports or variables
- [ ] Variable names are descriptive
- [ ] Functions are modular and reusable

### Documentation
- [ ] README.md is comprehensive and clear
- [ ] Algorithm pseudocode is provided
- [ ] Parameter descriptions are complete
- [ ] Usage examples are included
- [ ] References are properly cited

### Functionality
- [ ] main.py runs without errors
- [ ] Results are generated correctly
- [ ] Visualization files are high-quality
- [ ] optimize_parameters.py provides meaningful analysis
- [ ] All metrics are correctly calculated

### Report
- [ ] 5-7 pages as required
- [ ] Introduction: Context and problem statement ✓
- [ ] Methods: Algorithm explanation ✓
- [ ] Pseudocode: Clear and complete ✓
- [ ] Results: Quantitative and qualitative ✓
- [ ] Conclusions: Summary of findings ✓
- [ ] Limitations: Honest assessment of constraints ✓
- [ ] GitHub link: Included and correct ✓

### File Organization
- [ ] All code files in root directory
- [ ] Results in /results/ subfolder
- [ ] No unnecessary files or clutter
- [ ] .gitignore includes __pycache__, *.pyc, .DS_Store

### Final Verification
- [ ] Repository is PUBLIC
- [ ] README renders correctly on GitHub
- [ ] Code examples in README work
- [ ] All images display properly
- [ ] Links are not broken

## File Descriptions for Your Reference

### `spectral_subtraction.py` (Core Algorithm)
**What it contains:**
- `SpectralSubtraction` class with 8-step algorithm
- Power spectrum computation
- Band-wise noise subtraction
- Peak filtering
- Phase reconstruction

**Key methods:**
- `denoise()` - Main denoising function
- `_divide_into_bands()` - Band division logic
- `_smooth_band_transitions()` - Smooth overlaps
- `_filter_small_peaks()` - Remove noise spikes

**Signal generation utilities:**
- `create_fbg_sensor_signal()` - Synthetic FBG data
- `create_noise_signal()` - White/pink/brown noise
- `add_noise_to_signal()` - Add noise at specified SNR
- `compute_snr()` - Performance metrics

**Lines of code:** ~400
**Time to understand:** 30-45 min (well-documented)

### `main.py` (Demonstration)
**What it does:**
1. Generates synthetic FBG sensor signal
2. Tests at 4 different SNR levels (15, 10, 5, 0 dB)
3. Applies spectral subtraction
4. Computes SNR improvements
5. Generates 6 visualization PNG files
6. Creates performance summary table

**Key features:**
- Progress indicators
- Detailed logging of each step
- Modular organization
- Easy to modify for custom experiments

**Expected runtime:** 10-15 seconds
**Output files:** 6 PNG images + console log

### `optimize_parameters.py` (Parameter Tuning)
**What it does:**
1. Tests all combinations of parameters
2. Evaluates performance for each combination
3. Ranks results by SNR improvement
4. Visualizes parameter effects
5. Provides scenario-based recommendations

**Parameter ranges tested:**
- num_bands: [8, 16, 32, 64]
- over_subtraction: [0.5, 0.7, 0.8, 1.0, 1.2, 1.5]
- peak_threshold: [0.5, 0.8, 1.0, 1.5, 2.0]

**Total tests:** 120 combinations
**Expected runtime:** 60-120 seconds
**Output:** parameter_optimization_analysis.png

### `README.md` (Documentation)
**Sections:**
1. Overview - Problem and solution
2. Algorithm Overview - Mathematical formulation
3. Step-by-Step Process - Detailed pseudocode
4. Implementation Details - Code architecture
5. Results - Performance metrics and visualizations
6. Getting Started - Installation and usage
7. Limitations - Honest assessment
8. Future Work - Improvement suggestions
9. References - Academic citations

**Size:** ~9.6 KB
**Completeness:** Covers all requirements

### `Spectral_Subtraction_Report.docx` (Final Report)
**Contents:**
- Professional formatting with proper sections
- 8+ pages covering all requirements
- Quantitative results with tables
- References to generated visualizations
- Conclusions and recommendations

**Generated by:** generate_report.js (Node.js script)
**Format:** .docx (Microsoft Word)

## Submission Instructions

### Step 1: Final Checks
```bash
# Run the main demonstration
python main.py

# Verify all outputs are generated
ls -la results/

# Check file sizes (ensure no large binary files)
du -sh *

# Verify GitHub repository
git status
git log --oneline
```

### Step 2: Create .gitignore (Optional but Good Practice)
```bash
# Create .gitignore file
cat > .gitignore << EOF
__pycache__/
*.pyc
*.pyo
*.pyd
.Python
*.egg-info/
dist/
build/
.DS_Store
*.swp
*.swo
.pytest_cache/
.venv/
env/
venv/
EOF

git add .gitignore
git commit -m "Add gitignore"
git push
```

### Step 3: Final Commit and Push
```bash
# Add any last-minute changes
git add .

# Create final commit
git commit -m "Final submission: Complete spectral subtraction implementation with report and visualizations"

# Push to GitHub
git push origin main
```

### Step 4: Document Your GitHub Link
```
GitHub Repository URL: https://github.com/YOUR_USERNAME/spectral-subtraction-fbg

Copy this link and paste it in:
1. Your report document (in References section)
2. Email submission to instructor
3. Course portal/submission system
```

### Step 5: Submission to Course Portal
**Due:** April 7, 2026, 5:00 PM

**Submit:**
1. Spectral_Subtraction_Report.docx (the Word document)
2. GitHub repository link (in the report or separately)
3. Brief note mentioning:
   - Total lines of code
   - Time to implement and optimize
   - Key challenges overcome
   - Optimization results (best SNR improvement)

## Important Reminders

### For Your Report
- [ ] Use your own words (don't copy-paste from README)
- [ ] Include visualizations from results/ folder
- [ ] Cite the research paper and implementation sources
- [ ] Add your GitHub link in References section
- [ ] Explain what the graphs show in your own words
- [ ] Be honest about limitations

### For Your Code
- [ ] Keep it readable and well-commented
- [ ] Use meaningful variable names
- [ ] Follow Python conventions (PEP 8)
- [ ] Add error handling where appropriate
- [ ] Include example usage in docstrings

### Testing Before Submission
```bash
# Clean test: remove results and run fresh
rm -rf results/
mkdir results/

# Run complete demonstration
python main.py

# Check all files are present
git status

# Verify GitHub is accessible
# Open https://github.com/YOUR_USERNAME/spectral-subtraction-fbg in browser
```

## Quick Reference: Common Issues & Solutions

**Issue:** "ModuleNotFoundError: No module named 'scipy'"
**Solution:** Run `pip install -r requirements.txt`

**Issue:** GitHub won't accept push
**Solution:** Check git remote: `git remote -v`

**Issue:** Results folder is empty
**Solution:** Verify matplotlib is working: `python -c "import matplotlib; print('OK')"`

**Issue:** Report won't generate
**Solution:** Install docx: `npm install -g docx` or `npm install docx`

**Issue:** Algorithm is too slow
**Solution:** Reduce num_bands or reduce signal duration in main.py

## Success Criteria

Your submission will be evaluated on:

1. **Code Quality** (30%)
   - Correct algorithm implementation ✓
   - Clean, readable code ✓
   - Proper documentation ✓

2. **Results & Analysis** (30%)
   - Quantitative metrics provided ✓
   - Visualizations are clear ✓
   - Performance compared across SNR levels ✓

3. **Report** (25%)
   - All required sections present ✓
   - Proper citations ✓
   - Clear explanations ✓

4. **GitHub Repository** (15%)
   - Well-organized ✓
   - Comprehensive README ✓
   - Proper file structure ✓

## Final Checklist Before Submission

```
FINAL SUBMISSION CHECKLIST
═══════════════════════════════════════════════════════════════

CODE QUALITY
  ☐ spectral_subtraction.py - algorithm implemented correctly
  ☐ main.py - runs without errors
  ☐ optimize_parameters.py - parameter analysis works
  ☐ All docstrings present
  ☐ No unused imports or code

DOCUMENTATION
  ☐ README.md - comprehensive and clear
  ☐ Code comments explain key steps
  ☐ Function docstrings included
  ☐ Parameter descriptions complete

RESULTS & EVALUATION
  ☐ main.py generates 6 visualization PNGs
  ☐ Performance metrics calculated correctly
  ☐ SNR improvements documented
  ☐ Results table shows data for 4 SNR levels

REPORT
  ☐ Spectral_Subtraction_Report.docx created
  ☐ 5-7 pages as required
  ☐ All 8 sections included
  ☐ References cited properly
  ☐ GitHub link included
  ☐ Visualizations referenced

GITHUB
  ☐ Repository created and public
  ☐ All files pushed
  ☐ README displays correctly
  ☐ Results folder visible with images
  ☐ No broken links

FINAL VALIDATION
  ☐ All requirements from assignment met
  ☐ Deadline is April 7, 2026, 5:00 PM
  ☐ GitHub link saved for submission
  ☐ Report downloaded and ready
  ☐ Everything works on a fresh clone

═══════════════════════════════════════════════════════════════
Ready to Submit? ✓
═══════════════════════════════════════════════════════════════
```

---

**Need Help?** 
- Review the README.md for technical details
- Check main.py for implementation examples
- See optimize_parameters.py for parameter selection guidance
- Test locally before pushing to GitHub

**Questions about the algorithm?** 
- Review the pseudocode in the README
- Check docstrings in spectral_subtraction.py
- Refer to the research paper for theoretical background

Good luck with your submission! 🚀
