# Can you restore the wedding before clearing a drive?

Imagine the working SSD disappears tonight. Could you open the right catalog, see the finished crop and export the original at full resolution? Run that test on a copy before you decide what can go.

## Count physical devices

Two folders named Working and Backup on the same SSD share one point of failure. Identify the physical device behind each path. Check where a synced folder stores its files and whether deletions propagate. Keep an independent copy in a separate location.

> Suppose the working wedding is on drive A and a verified copy is on drive B. Erasing A leaves just B. Make and verify another independent copy before clearing A.

## Define what the backup must contain

- All camera folders, including the second photographer’s files and any audio or video you promised.
- The current Lightroom Classic catalog and its matching .lrcat-data file when present.
- Sidecars, external edits such as TIFFs and PSDs, and the exact delivered exports if you need to reproduce the delivery.

Lightroom’s catalog backup covers the catalog. Back up the original photographs separately. An offline preview can look convincing even when the source file is missing.

## Compare, then restore

Compare the relative paths and counts by camera. A matching total can hide a missing folder if another folder was copied twice. If your backup software verifies file contents, read the mismatch report and resolve each discrepancy.

Restore a small sample to an empty location. Include a frame from each camera, a photograph with a distinctive crop and one external edit. Open the restored catalog copy. Verify the source path points to the restored files, then export a full-resolution sample. Otherwise Lightroom might quietly use the working drive.

## Keep a short record

Write down the date, devices, restored filenames and any unresolved differences. A sample restore checks the workflow. It cannot establish that every file is intact. If one check fails, keep the working copy and investigate before clearing space.

## Further reading

- [Verify a wedding backup before deleting files](https://solonski.com/blog/verify-wedding-photo-backup/)
- [Free up space on a Mac with Lightroom Classic](https://solonski.com/blog/free-up-space-lightroom-classic-mac/)
- [Adobe · Catalog files and edit data](https://helpx.adobe.com/lightroom-classic/desktop/technical-support/workflow-issues/catalog-issues/catalog-faq-lightroom.html)
