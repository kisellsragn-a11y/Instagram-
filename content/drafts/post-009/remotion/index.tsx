import React from "react";
import {AbsoluteFill, Composition, Img, registerRoot, staticFile, useCurrentFrame, interpolate, Sequence} from "remotion";
const Scene:React.FC<{src:string;text:string;sub?:string}> = ({src,text,sub}) => {
 const frame=useCurrentFrame();
 const scale=interpolate(frame,[0,150],[1.08,1.22]);
 const op=interpolate(frame,[0,15,135,150],[0,1,1,0],{extrapolateRight:"clamp"});
 const ty=interpolate(frame,[10,35],[40,0],{extrapolateRight:"clamp"});
 return <AbsoluteFill style={{background:"#000",opacity:op}}>
  <Img src={staticFile(src)} style={{width:"100%",height:"100%",objectFit:"cover",transform:`scale(${scale})`}}/>
  <AbsoluteFill style={{background:"linear-gradient(to top, rgba(0,0,0,.72), transparent 45%)"}}/>
  <div style={{position:"absolute",bottom:210,left:70,right:70,color:"#fff",fontFamily:"Georgia,serif",transform:`translateY(${ty}px)`}}>
   <div style={{fontSize:76,fontWeight:800,lineHeight:1.15,textShadow:"0 4px 24px rgba(0,0,0,.6)"}}>{text}</div>
   {sub?<div style={{fontSize:42,marginTop:22,opacity:.92}}>{sub}</div>:null}
  </div>
 </AbsoluteFill>;
};
const Reel:React.FC=()=><AbsoluteFill style={{background:"#000"}}>
 <Sequence from={0} durationInFrames={150}><Scene src="scene1.webp" text="Malmö, Christmas Eve." sub="the city twists toward the light"/></Sequence>
 <Sequence from={140} durationInFrames={150}><Scene src="scene2.webp" text="7 hours of daylight." sub="so we make our own"/></Sequence>
 <Sequence from={280} durationInFrames={170}><Scene src="scene3.webp" text="god jul." sub="wait... think again."/></Sequence>
</AbsoluteFill>;
const Root:React.FC=()=><Composition id="RealChristmas" component={Reel} durationInFrames={450} fps={30} width={1080} height={1920}/>;
registerRoot(Root);
