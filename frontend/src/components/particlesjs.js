import { useMemo } from "react";
import Particles, { ParticlesProvider } from "@tsparticles/react";
import { loadFull } from "tsparticles";

export default function ParticleBackground() {
  const options = useMemo(
    () => ({
      background: {
        color: "#141619"
      },
      particles: {
        number: { value: 50 },
        color: { value: "#ffffff" },
        links: {
          enable: false,
          color: "#ffffff",
          opacity: 0.2,
          distance: 300
        },
        move: {
          enable: true,
          speed: 2
        },
        size: {
          value: { min: 0.5, max: 1.5 }
        },
        opacity: {
          value: 0.6
        }
      },
      interactivity: {
        events: {
          onClick: { enable: true, mode: "push" },
          onHover: { enable: true, mode: "grab" }
        }
      }
    }),
    []
  );

  return (
    <ParticlesProvider init={loadFull}>
      <Particles
        id="tsparticles"
        options={options}
        style={{
          position: "fixed",
          inset: 0,
          zIndex: 0
        }}
      />
    </ParticlesProvider>
  );
}