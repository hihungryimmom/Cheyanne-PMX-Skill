# Porting checklist

1. Inspect the destination skeleton, bind matrices, influence limits, material slots, texture formats, morph support and physics update order. Record unsupported features before conversion.
2. Match wrists, eyes, nose, soles and pelvis. For point transform sRx + t, use sR for morph deltas. Correct winding, normal direction and tangent handedness after reflections. Check importer UV orientation before flipping V.
3. Match bones by hierarchy and rest transforms. Resolve inherited rotation, IK and deformation chains. Merge weights before and after remapping, prune, normalize and correct quantization sums. Compare bind and bent poses.
4. Map source vertices to every exported duplicate. Apply deltas in the correct space. Reconstruct bone morphs with local translations and XYZW rotations. Test neutral, left and right wink, blink, mouth vowels and expression planes.
5. Compare draw coverage, culling, depth, alpha, color space, tangents and UV channels against [materials](materials.md). Inspect the sampled shader variant. Check hair silhouettes and eye occlusion from front, profile and above.
6. Rebuild body frames and constraints using the destination units. Check group masks in both directions and confirm both objects share a simulation world. Test turning, walking, jumping, landing and resetting the pose. Inspect skirt, coat, hair and attachments separately.
7. Record missing draws, weight loss and deformation errors. Distinguish offline checks from observations in the destination renderer.
