// PUI89 Coconut Harvest AI — non-cutting instrumented bench stand concept.
// VISUAL STUDY ONLY. Not structurally verified, not a lift plan, not for fabrication.
// No blade, powered boom, or live tree operation. Dimensions are editable placeholders.
$fn=48;
base_l=1800; base_w=1200; base_t=120;
mast_h=2500; mast_w=160; mast_d=160;
outrigger=900; ballast_h=250; mast_tilt=0;
module plate(l,w,t){cube([l,w,t],center=true);}
module foot(x,y){translate([x,y,base_t/2]) plate(260,220,80);}
module stand(){
 color("#596b7a") translate([0,0,base_t/2]) plate(base_l,base_w,base_t);
 for(x=[-1,1],y=[-1,1]){
  translate([x*(base_l/2+outrigger/2-100),y*(base_w/2+outrigger/2-100),0]) plate(outrigger,100,base_t/2);
  foot(x*(base_l/2+outrigger-100),y*(base_w/2+outrigger-100));
 }
 color("#b18b3b") translate([0,0,base_t/2+mast_h/2]) rotate([0,mast_tilt,0]) plate(mast_w,mast_d,mast_h);
 color("#7b8791") translate([0,0,base_t/2+mast_h+200]) plate(500,500,120);
 color("#3e596e") translate([0,0,-base_t/2-ballast_h/2]) plate(base_l*.65,base_w*.65,ballast_h);
}
stand();
