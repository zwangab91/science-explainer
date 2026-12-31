// Reiter snow-crystal automaton on hex lattice. args: size beta gamma alpha steps out
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <cmath>
#include <algorithm>
using namespace std;
int main(int c,char**v){int n=atoi(v[1]);float be=atof(v[2]),ga=atof(v[3]),al=atof(v[4]);int st=atoi(v[5]);vector<float>s(n*n,be),u(n*n),r(n*n),age(n*n,0);int m=n/2;s[m*n+m]=1;
 int D[6][2]={{1,0},{-1,0},{0,1},{0,-1},{1,-1},{-1,1}};int R=3;int t;auto hd=[&](int x,int y){int a=x-m,b=y-m;return max(max(abs(a),abs(b)),abs(a+b));};
 for(t=1;t<=st;t++){int W=min(m-3,R+90),nr=R;
 for(int y=m-W-1;y<=m+W+1;y++)for(int x=m-W-1;x<=m+W+1;x++){int I=y*n+x;bool q=s[I]>=1;for(auto&d:D)q|=s[I+d[1]*n+d[0]]>=1;r[I]=q;u[I]=q?0:s[I];}
 for(int y=m-W;y<=m+W;y++)for(int x=m-W;x<=m+W;x++){if(abs(x+y-2*m)>W)continue;int I=y*n+x;float k=0;for(auto&d:D)k+=u[I+d[1]*n+d[0]];float w=u[I]+al*.5f*(k/6-u[I]);float o=s[I];s[I]=w+(r[I]?o+ga:0);if(s[I]>=1&&o<1){age[I]=t;nr=max(nr,hd(x,y));}}
 R=nr;if(R>m*.86)break;}
 fprintf(stderr,"steps %d R %d\n",t,R);FILE*f=fopen(v[6],"wb");fwrite(s.data(),4,n*n,f);fwrite(age.data(),4,n*n,f);fclose(f);}
