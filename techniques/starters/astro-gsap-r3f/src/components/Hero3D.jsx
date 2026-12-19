import { Canvas } from '@react-three/fiber';
import { MeshTransmissionMaterial, Environment, Float } from '@react-three/drei';

export default function Hero3D() {
  return (
    <div className="hero3d" aria-hidden="true">
      <div className="hero3d__poster" />
      <Canvas dpr={[1, 2]} frameloop="demand" camera={{ position: [0, 0, 5], fov: 40 }} gl={{ alpha: true }}>
        <ambientLight intensity={0.6} />
        <directionalLight position={[3, 3, 3]} intensity={2} />
        <Float speed={1.5} rotationIntensity={1} floatIntensity={1}>
          <mesh>
            <torusKnotGeometry args={[1, 0.35, 128, 24]} />
            <MeshTransmissionMaterial samples={4} resolution={512} thickness={0.6} roughness={0.1} distortion={0.4} chromaticAberration={0.05} />
          </mesh>
        </Float>
        <Environment preset="city" environmentIntensity={0.8} />
      </Canvas>
    </div>
  );
}
