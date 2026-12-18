# One Groove MIDI recording: selection frozen before outcomes

December 13, 2026 cycle. No augmentation has been run or inspected.

Use the official Google Magenta Groove MIDI Dataset v1.0.0 MIDI-only archive, after checking its published SHA256. Read its info.csv metadata, select rows with split=train, beat_type=beat, time_signature=4-4, and exclude any session whose name contains eval. Sort by the exact midi_filename string in ascending Unicode order. Choose the first such row whose MIDI has at least two distinct positive-velocity percussion note pitches; inspect only this suitability condition, not any timing-feasibility statistic. Stop at the first suitable row. Record any skipped rows and reason. No genre, timing, simultaneity, or augmentation-outcome selection is allowed.

Keep the selected performance's original MIDI onset times as the target of the declared later augmentation. They are recorded performed times, not a claim of perceptually optimal groove. Retain native tempo events/ticks for exact time conversion. This selection supplies one annotation example, not a representative sample or denoising benchmark. Do not download audio or install MIDI libraries.
