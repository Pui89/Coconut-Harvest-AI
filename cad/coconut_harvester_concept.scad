// PUI89 Coconut Harvester — concept visualisation only; not for fabrication.
$fn=32;
base_L=2.6; base_W=1.5; base_H=.45; wheel_R=.28; wheel_W=.16;
outrigger_span=4.0; boom_length=20.0; boom_angle=72;
show_full_reach=true; export_2d=false;
module wheel(x,y,z){translate([x,y,z]) rotate([90,0,0]) cylinder(r=wheel_R,h=wheel_W,center=true);}
module base(){
 color("#45515e") translate([0,0,base_H/2+wheel_R]) cube([base_L,base_W,base_H],center=true);
 for(x=[-.88,.88],y=[-base_W/2-.02,base_W/2+.02]) wheel(x,y,wheel_R);
 for(side=[-1,1]) for(x=[-.9,.9]){
  translate([x,side*.45,.32]) rotate([0,0,side*18]) cube([1.25,.12,.12],center=true);
  translate([x,side*outrigger_span/2,.06]) cylinder(r=.10,h=.12,center=true);
 }
}
module boom(){
 color("#d4a72c") translate([0,0,base_H+wheel_R+.4]) cylinder(r=.24,h=.8,center=true);
 if(show_full_reach) for(i=[0:3]){
  len=boom_length/4;
  translate([0,0,base_H+wheel_R+.8+i*len*cos(boom_angle)])
   rotate([0,boom_angle,0]) color(i%2==0?"#687d91":"#8ea1b1")
    translate([0,0,len/2]) cube([.22-i*.025,.22-i*.025,len+.15],center=true);
 }
 if(show_full_reach)
  translate([boom_length*cos(boom_angle),0,base_H+wheel_R+.8+boom_length*sin(boom_angle)])
   color("#7a8b55") cube([.8,.65,.45],center=true); // dummy cradle; no cutter
}
if(export_2d) projection(cut=false) rotate([90,0,0]) {base();boom();}
else {base();boom();}
