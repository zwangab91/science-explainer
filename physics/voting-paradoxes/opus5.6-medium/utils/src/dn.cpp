#include <OpenImageDenoise/oidn.h>
#include <cstdio>
#include <cstring>
static OIDNDevice d;static OIDNFilter f=nullptr;static OIDNBuffer B[4];static int W=0,H=0;
extern "C" void dn(int w,int h,int nth,float*c,float*a,float*n){size_t z=(size_t)w*h*12;
 if(!d){d=oidnNewDevice(OIDN_DEVICE_TYPE_CPU);oidnSetDeviceInt(d,"numThreads",nth);oidnSetDeviceBool(d,"setAffinity",false);oidnCommitDevice(d);}
 if(w!=W||h!=H){W=w;H=h;f=oidnNewFilter(d,"RT");const char*nm[4]={"color","albedo","normal","output"};for(int i=0;i<4;i++){B[i]=oidnNewBuffer(d,z);oidnSetFilterImage(f,nm[i],B[i],OIDN_FORMAT_FLOAT3,w,h,0,0,0);}
  oidnSetFilterBool(f,"hdr",true);oidnSetFilterInt(f,"quality",OIDN_QUALITY_FAST);oidnCommitFilter(f);}
 memcpy(oidnGetBufferData(B[0]),c,z);memcpy(oidnGetBufferData(B[1]),a,z);memcpy(oidnGetBufferData(B[2]),n,z);oidnExecuteFilter(f);const char*e;if(oidnGetDeviceError(d,&e))fprintf(stderr,"oidn %s\n",e);memcpy(c,oidnGetBufferData(B[3]),z);}
