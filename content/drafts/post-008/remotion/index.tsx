import React from "react";
import {AbsoluteFill, Composition, registerRoot, useCurrentFrame, interpolate, spring, useVideoConfig} from "remotion";

const PALETTE=["#e4572e","#f2a007","#2f7fc1","#2ea36b","#e84393"];
const Xiaohei:React.FC<{x:number;y:number;s?:number}> = ({x,y,s=1}) => (
 <div style={{position:"absolute",left:x,top:y,transform:`scale(${s})`,transformOrigin:"top left"}}>
  <div style={{width:150,height:210,background:"#000",borderRadius:"50% 50% 48% 48%",position:"relative"}}>
   <div style={{position:"absolute",left:42,top:62,width:16,height:16,borderRadius:8,background:"#fff"}}/>
   <div style={{position:"absolute",left:92,top:62,width:16,height:16,borderRadius:8,background:"#fff"}}/>
   <div style={{position:"absolute",left:8,top:-72,width:0,height:0,borderLeft:"62px solid transparent",borderRight:"62px solid transparent",borderBottom:"105px solid #c0392b",transform:"rotate(14deg)"}}/>
   <div style={{position:"absolute",left:118,top:-82,width:34,height:34,borderRadius:17,background:"#fff",border:"3px solid #000"}}/>
  </div>
  <div style={{display:"flex",gap:62,marginLeft:32}}><div style={{width:9,height:105,background:"#000"}}/><div style={{width:9,height:105,background:"#000"}}/></div>
 </div>
);

const Reel:React.FC = () => {
 const frame=useCurrentFrame(); const {fps}=useVideoConfig();
 const snow=Array.from({length:90},(_,i)=>({x:(i*137)%1080,y:((i*211+frame*(2+i%4))%1980)-30,r:3+(i%5)}));
 const titleY=spring({frame,fps,config:{damping:14}});
 const show=(a:number,b:number)=>interpolate(frame,[a,a+18,b-18,b],[0,1,1,0],{extrapolateLeft:"clamp",extrapolateRight:"clamp"});
 const lights=Array.from({length:12},(_,i)=>i);
 return <AbsoluteFill style={{background:"#fff",fontFamily:"Georgia,serif",color:"#000"}}>
  {snow.map((s,i)=><div key={i} style={{position:"absolute",left:s.x,top:s.y,width:s.r*2,height:s.r*2,borderRadius:s.r,background:"#bcd9ea",opacity:.85}}/>)}
  <div style={{position:"absolute",top:110,width:"100%",textAlign:"center",fontSize:74,fontWeight:800,transform:`translateY(${(1-titleY)*-60}px)`}}>god jul 🎄</div>
  <div style={{position:"absolute",top:230,width:"100%",display:"flex",justifyContent:"center",gap:34}}>
   {lights.map(i=><div key={i} style={{width:34,height:34,borderRadius:17,background:PALETTE[i%5],border:"3px solid #000",opacity:Math.sin(frame/7+i)>-0.2?1:0.25,transform:`translateY(${Math.sin(i)*14}px)`}}/>)}
  </div>
  <Xiaohei x={90} y={520} s={1.55}/>
  <div style={{position:"absolute",left:430,top:620,right:70,fontSize:58,fontWeight:700,lineHeight:1.25,opacity:show(20,150)}}>one small light<br/>is nothing.</div>
  <div style={{position:"absolute",left:430,top:620,right:70,fontSize:58,fontWeight:700,lineHeight:1.25,opacity:show(150,280)}}>a thousand together<br/><span style={{color:"#c0392b"}}>is Christmas.</span></div>
  <div style={{position:"absolute",left:80,right:80,top:1250,fontSize:52,lineHeight:1.35,textAlign:"center",opacity:show(280,430)}}>random sparks,<br/>same warm shape —<br/>like people.</div>
  <div style={{position:"absolute",bottom:120,width:"100%",textAlign:"center",fontSize:46,fontWeight:800,opacity:show(400,9999)}}>wait... think again.</div>
 </AbsoluteFill>;
};

const Root:React.FC=()=><Composition id="Christmas" component={Reel} durationInFrames={480} fps={30} width={1080} height={1920}/>;
registerRoot(Root);
