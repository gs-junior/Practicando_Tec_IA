import React from "react";
import { Composition } from "remotion";
import { Prueba } from "./Prueba";

export const Root: React.FC = () => (
  <Composition id="Prueba" component={Prueba} durationInFrames={90} fps={30} width={1080} height={1920} />
);
