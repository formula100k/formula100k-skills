// Aquí se registra cada escena. Para una escena nueva: copia src/escenas/ejemplo, renómbrala
// y agrega su <Composition> abajo (id sin espacios, 1080x1920, 30 fps).
import React from "react";
import { Composition } from "remotion";
import { Ejemplo, EJEMPLO_FRAMES } from "./escenas/ejemplo/Ejemplo";

export const Root: React.FC = () => (
  <>
    <Composition id="Ejemplo" component={Ejemplo} durationInFrames={EJEMPLO_FRAMES} fps={30} width={1080} height={1920} />
  </>
);
