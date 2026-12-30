# Fixes for the team's tools

**30 patches for the Vesuvius Challenge team's own programs ([ScrollPrize/villa](https://github.com/ScrollPrize/villa), MIT): 27 faults mended, one new option, two ways to run faster. All apply to one version
of 14 December 2026. We could not build the whole of VC3D here, so nobody has run them all together in the finished programs.**

Take any of them. Except for the last one, we have not offered them to the team. They were made in December 2026 and may need fitting to the newest main version; some of the faults may be mended there by now.

## How to apply them

```
git clone https://github.com/ScrollPrize/villa && cd villa
git checkout 2546c088cca73607fcbfd2a657177c39524183cf
git apply /path/to/fixes-for-the-team-tools/volume-cartographer/*.patch
```

- Inside a folder take the patches in the order of their numbers. We checked in fresh copies of this version that every folder applies cleanly.
- The folders also go on top of each other, with one exception: `volume-cartographer-dry-run` goes on the bare version only, not on top of `volume-cartographer`.
- Each patch begins with a longer account of the fault.

## Which ones have we run?

| patches | how far they were tried |
|---|---|
| `volume-cartographer` 01 to 05 and 11 | Run on a public segment of PHerc 0814, before and after the change. We built each tool from its real source, one by one, not the whole of VC3D |
| `volume-cartographer` 06 to 10 and 12 | Their tests only |
| `volume-cartographer` 13 | A help text. Not tested |
| `volume-cartographer-dry-run` | Its test only, over a small server on the same machine |
| `spiral-fitting`, `lasagna` | Their tests only: each fails on the old version and passes after the change. None was run on scan data |
| `vc_reader`, `vc_object_store` | Their tests only: each fails before and passes after. The catalog commands ran against the real catalog; the containers were made up |
| `ink-inference` | Timed on a public crop of PHerc Paris 4, with the same bytes out. A whole inference was not timed |
| `spiral-fitting-metal` | Its tests on the processor and on an Apple graphics chip, and a short fit on the published centre line of PHerc 0826 that matches the old version |

## volume-cartographer

| | what was wrong | what the patch does | its test |
|---|---|---|---|
| [01](volume-cartographer/01-vc-render-tifxyz-exit-with-an-error-when-the-output-zarr-cannot-be.patch) | `vc_render_tifxyz` wrote nothing and still reported success when the output could not be created, for example with a wrong compressor name | It ends with an error | none; run on PHerc 0814 |
| [02](volume-cartographer/02-vc-render-tifxyz-create-the-pyramid-levels-for-a-single-part-resume.patch) | A render in one part, started with `--resume`, made the finest level only and failed at the coarser ones, every time | It makes all six levels. The bytes are those of a plain render | none; run on PHerc 0814 |
| [03](volume-cartographer/03-vc-obj2tifxyz-keep-the-grid-points-on-a-mesh-s-outer-and-hole.patch) | `vc_obj2tifxyz` lost the points on the outer edge of a mesh and round its holes: 2,037 of 41,349 points of a segment sent there and back | Points on an edge now count: 0 lost | yes |
| [04](volume-cartographer/04-vc-objrefine-refine-the-points-on-a-surface-s-last-row-and-column-and.patch) | `vc_objrefine` left the last row and column, and the rims of holes, where they were: 2,038 of 41,349 points | It moves every point that belongs to a complete square: 1 left | yes |
| [05](volume-cartographer/05-batch-tifxyz2obj-sh-advertise-keep-instead-of-the-removed.patch) | The example in `batch_tifxyz2obj.sh` used an option that no longer exists, so it failed on every folder | It names the new option, `--keep` | none; run on PHerc 0814 |
| [06](volume-cartographer/06-vc-ngrids-vis-ply-without-crop-exports-the-slices-the-directory.patch) | `vc_ngrids --vis-ply` without `--crop` looked up about 1.6 billion slices that aren't there | It takes the slices that the folder holds | yes |
| [07](volume-cartographer/07-vc-ngrids-refuse-a-fit-normals-step-below.patch) | `vc_ngrids --step 0` crashed or never ended | It refuses a step below 1 | yes |
| [08](volume-cartographer/08-gridstore-report-a-grid-file-that-could-not-be-written.patch) | A grid file cut short by a full disk counted as finished and was never made again | Saving reports the error | yes |
| [09](volume-cartographer/09-vc-obj2tifxyz-legacy-skip-faces-without-texture.patch) | `vc_obj2tifxyz_legacy` read foreign memory when a face had no texture coordinates | It leaves such faces out | yes |
| [10](volume-cartographer/10-vc-obj2tifxyz-read-quads-v-vn-corners-and-relative-indices-of-obj.patch) | `vc_obj2tifxyz` read only the first triangle of a square, and misread two common ways of writing a face | It reads squares, polygons, `v//vn` and negative indices | yes |
| [11](volume-cartographer/11-vc-obj2tifxyz-size-grid-cap-s-decimation-on-the-tifxyz-source.patch) | `--grid-cap` with `--tifxyz-source` made the grid about 20 times too coarse along each side: 30 x 8 points instead of 559 x 151 | The limit is applied to the grid it is meant for | yes |
| [12](volume-cartographer/12-vc-objrefine-refine-an-obj-in-place-and-report-objs-it-cannot-read-or.patch) | `vc_objrefine` with the same file as input and output emptied the file and reported success | It writes beside the file first and moves it when it is whole | yes |
| [13](volume-cartographer/13-vc-tifxyz2obj-say-in-keep-s-help-that-any-value-below-100-keeps-at.patch) | The help of `vc_tifxyz2obj --keep` promised about 90 % of the points for `--keep=90`; it keeps 25 % | The help says so | none |

## volume-cartographer-dry-run

| | what was wrong | what the patch does | its test |
|---|---|---|---|
| [01](volume-cartographer-dry-run/01-vc-render-tifxyz-dry-run-lists-the-chunks-a-render-reads-and-what-it.patch) | Nothing told you beforehand how much a render would download | A new option, `--dry-run`, lists the blocks that a render reads and what it would download. Nothing is fetched or written | yes |

## spiral-fitting

| | what was wrong | what the patch does | its test |
|---|---|---|---|
| [01](spiral-fitting/01-spiral-fitting-import-sys-in-extract-surface-tracks-so-slab-workers.patch) | `extract_surface_tracks` stopped at once with `--slab-workers`: an import was missing | The import | yes |
| [02](spiral-fitting/02-spiral-fitting-a-sample-count-of-0-stays-0-when-counts-are-scaled-to.patch) | A sample count of 0 is meant to switch a part of the fit off. The command line made 1 of it, so the part stayed on | 0 stays 0 | yes |
| [03](spiral-fitting/03-spiral-fitting-flatten-spiral-checkpoint-reads-fits-at-fit-volume.patch) | `flatten_spiral_checkpoint` turned round a wrong axis when the fit had been made on a coarser level of the scan | It scales the axis as the fitter does. Fits on the finest level don't change | yes |

## lasagna

| | what was wrong | what the patch does | its test |
|---|---|---|---|
| [01](lasagna/01-lasagna-import-torch-in-dataset-vis-load-model-so-dataset-vis-model.patch) | `dataset vis --model` said "inference failed" for every sample: an import was missing | The import | yes |
| [02](lasagna/02-lasagna-crop-depth-slices-depth-windings-with-the-layers-it.patch) | After a model had been cropped in depth, its saved files could not be loaded again | The list of windings is cropped too | yes |
| [03](lasagna/03-lasagna-fit-py-passes-the-config-s-voxel-size-um-to-its-final-tifxyz.patch) | `fit.py` forgot the voxel size before the export, so the result had no area in cm² | It keeps the size | yes |
| [04](lasagna/04-lasagna-convert-fit-zarr-to-vc3d-omezarr-derives-the-base-shape-from.patch) | `convert_fit_zarr_to_vc3d_omezarr` took the shape of the coarse input for the finest level and failed at the first write | It scales the shape up | yes |
| [05](lasagna/05-lasagna-fitted-to-unet-labels-writes-the-dir-tifs-as-pages-instead-of.patch) | `fitted_to_unet_labels` stopped at the direction files in every run | It writes them as pages | yes |
| [06](lasagna/06-lasagna-readme-las-manager-prefetch-takes-connections-and-fit2tifxyz.patch) | The README named options that don't exist | It names the right ones | yes |

## vc_reader

| | what was wrong | what the patch does | its test |
|---|---|---|---|
| [01](vc_reader/01-vc-reader-images-read-page-past-a-stack-raises-indexerror-instead-of.patch) | Asking for a page past the end of a stack gave a black page and no error | It gives an error | yes |
| [02](vc_reader/02-vc-reader-refuse-compressed-tiff-tiles-deeper-than-one-plane-instead.patch) | Of packed TIFF tiles deeper than one plane only the first plane was read; the rest was old memory | It refuses such files with a message | yes |
| [03](vc_reader/03-vc-reader-a-catalog-download-times-out-when-it-stalls-not-when-it-is.patch) | The catalog could never be loaded over a slow line: the time limit ran for the whole download | The limit runs only while nothing arrives | yes |

## vc_object_store

| | what was wrong | what the patch does | its test |
|---|---|---|---|
| [01](vc_object_store/01-vc-object-store-resolve-a-packed-container-s-directory-through.patch) | A packed container made through a symbolic link could not find its parts. On a Mac that is every one made in the standard temporary folder | The real folder is used | yes |
| [02](vc_object_store/02-vc-object-store-rebase-external-locators-from-a-store-s-real.patch) | A copy of a project written through a symbolic link could lose its track files without a word | Paths are worked out from the real folder | yes |

## ink-inference

| | what was wrong | what the patch does | its test |
|---|---|---|---|
| [01](ink-inference/01-ink-inference-read-flat-patches-straight-into-z-y.patch) | Each patch of a flat ink reader's input was copied and turned several times | It is copied once. Fetching a patch took .61 to .65 of the time (six pairs in each of four settings, on a busy Mac). The bytes are the same | yes |

## spiral-fitting-metal

| | what was wrong | what the patch does | its test |
|---|---|---|---|
| [01](spiral-fitting-metal/01-metal-kernels-for-the-spiral-fit.patch) | The spiral fit had no fast path for Apple graphics chips | Two of its steps, the gap expander and the flow integration, as programs for the chip (Metal), and smaller mends round them. Public in large part as [pull request 2646](https://github.com/ScrollPrize/villa/pull/2646), which was closed without being merged; here it is one patch, with a few later mends | yes |

## Limits

- "Its test" is a small made-up case in the patch. It shows the fault and that it is gone, no more.
- Other tests of the same programs failed here with and without our changes, because parts were missing on our Mac: 46 of them in lasagna with ours and 47 without, 5 in the spiral fit and 8 in vc_reader both ways.
- The code belongs to its makers, the Vesuvius Challenge team and the people who worked on villa, under the MIT licence. Our changes are under the same licence.
