import {NodeIO} from '@gltf-transform/core';import {ALL_EXTENSIONS} from '@gltf-transform/extensions';import draco from 'draco3dgltf';import sharp from 'sharp';
const io=new NodeIO().registerExtensions(ALL_EXTENSIONS).registerDependencies({'draco3d.decoder':await draco.createDecoderModule()});
const d=await io.read('/home/claude/v3d/nasa/3D Models/Apollo Lunar Module/Apollo Lunar Module.glb');
for(const t of d.getRoot().listTextures()){if(t.getMimeType()==='image/webp'){t.setImage(new Uint8Array(await sharp(Buffer.from(t.getImage())).png().toBuffer()));t.setMimeType('image/png')}}
for(const e of d.getRoot().listExtensionsUsed())if(/draco|webp/i.test(e.extensionName))e.dispose();
await io.write('/home/claude/v3d/lm.glb',d);console.log('ok')
