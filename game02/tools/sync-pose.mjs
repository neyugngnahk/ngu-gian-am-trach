// Carry the source storyboard poses forward while preserving the Blender skins.
import fs from 'node:fs'
const src=fs.readFileSync(new URL('../../storyboard/stage.js',import.meta.url),'utf8')
const pose=src.slice(src.indexOf('function pose('),src.indexOf(' model.updateMatrixWorld(true)',src.indexOf('function pose(')))
if(!pose.includes('case \'09D\''))throw Error('Kiểm tra lại storyboard/stage.js')
fs.writeFileSync(new URL('../pose.js',import.meta.url),`// Synced from storyboard/stage.js by tools/sync-pose.mjs
import * as T from './three.js'
const vec=a=>new T.Vector3(...a),clamp=x=>Math.max(0,Math.min(1,x)),smooth=x=>clamp(x)**2*(3-2*clamp(x))
export ${pose}
}
`)
