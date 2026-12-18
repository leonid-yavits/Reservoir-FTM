# Datasets

All 20 datasets are public. Obtain each one from its distributor under its own license, then convert it to `data/<name>.npz` with the command given below. Images are converted to RGB and resized to 32×32 with bilinear interpolation.

Split rules:

- **Official split:** the distributor's training and test sets (`load_imagefolder.py <name> <train_root> 32 <test_root>`).
- **Track split (GTSRB):** the official training set, split 80/20 by physical track within each class, so that no track appears in both splits.
- **Stratified split:** all other datasets. A stratified 80/20 split, seed 0 (`load_imagefolder.py <name> <root> 32`, one subfolder per class).

In every case, `split_val` in `src/prep_images.py` (called by `src/prep_esn.py`) takes a random 10% of the training split as the validation split (seed 0).

| Name (`<name>`) | Dataset | Source publication | Classes | Split |
|---|---|---|---|---|
| `fmnist` | Fashion-MNIST | Xiao et al., arXiv:1708.07747 | 10 | Official. Place the gzip files of the original distribution in `data/fmrepo/data/fashion/` |
| `plantvillage` | PlantVillage | Hughes and Salathé, arXiv:1511.08060 | 38 | Stratified |
| `fruits360` | Fruits-360 | Mureşan and Oltean, doi:10.2478/ausi-2018-0002 | 131 | Official (Training / Test folders) |
| `mtile` | Magnetic tile defects | Huang et al., doi:10.1007/s00371-018-1588-5 | 6 | Stratified |
| `signdigits` | Sign-language digits | Mavi, arXiv:2011.08927 | 10 | Stratified |
| `facemask` | Face mask | Deb, github.com/chandrikadeb7/Face-Mask-Detection | 2 | Stratified |
| `pavements` | Pavement types (Deep Pavements) | Vestena et al., doi:10.3390/ijgi13120422 | 10 | Stratified |
| `pets` | Oxford-IIIT Pet | Parkhi et al., CVPR 2012 | 37 | Stratified |
| `animals6` | Animals (6) | | 6 | Official (train / test folders) |
| `cub200` | CUB birds (199 classes of CUB-200-2011) | Wah et al., 2011 | 199 | Official (train / test folders) |
| `carbon` | Carbon defects | Silenzi et al., doi:10.3390/s23177607 | 3 | Stratified |
| `brainmri` | Brain tumor MRI | Nickparvar, kaggle.com/datasets/masoudnickparvar/brain-tumor-mri-dataset | 4 | Official |
| `intel6` | Intel scenes | kaggle.com/datasets/puneet6060/intel-image-classification | 6 | Official |
| `eurosat` | EuroSAT (RGB) | Helber et al., doi:10.1109/JSTARS.2019.2918242 | 10 | Stratified |
| `malaria` | Malaria cells | Rajaraman et al., doi:10.7717/peerj.4568 | 2 | Stratified |
| `crack` | Concrete crack | Özgenel, doi:10.17632/5y9wdsg2zt.2 | 2 | Stratified |
| `gtsrb` | GTSRB | Stallkamp et al., doi:10.1016/j.neunet.2012.02.016 | 43 | Track split (`load_gtsrb.py <Final_Training/Images> 32`) |
| `weather` | Multi-class weather | Ajayi, doi:10.17632/4drtyfjtfy.1 | 4 | Stratified |
| `ham10000` | HAM10000, 5,008 image subset with all 7 classes | Tschandl et al., doi:10.1038/sdata.2018.161 | 7 | Stratified |
| `fer2013` | FER-2013 | Goodfellow et al., doi:10.1007/978-3-642-42051-1_16 | 7 | Official |

Example:

```bash
python3 src/load_imagefolder.py eurosat /path/to/EuroSAT_RGB 32
python3 src/load_imagefolder.py fruits360 /path/to/fruits-360/Training 32 /path/to/fruits-360/Test
python3 src/load_gtsrb.py /path/to/GTSRB/Final_Training/Images 32
```
