# 真实量子平面的逐尺度熵界

研究推导，待复核。三、四分量假想带的真图，先取[真面纯态及预读分离](guard.md)。本页是原格结论。除特别写明的轴向或单方向外，按同一次均匀转角和同一次格胞均匀平移取全部图形的格点，在真态上读熵或信息，**最后**作几何平均，记为 $S,I$。所用几何链是原单元[平均矩形](../../../ising-to-o-n/work/xy-cft/modular/mean.md)至[逐尺度估计](../../../ising-to-o-n/work/xy-cft/selection/bootstrap.md)。这里用测后分离先给任意方向的周长界，免去其中压强转到各个方向的步骤。

## 矩形和固定方向的条带

写 $S_\nu(T,w)$ 为切向 $\nu$、长 $T$、宽 $w$ 的格胞平均矩形熵。取
$$
          s_\nu(w)=\lim_{T\to\infty} S_\nu(T,w)/T,\qquad
          i_\nu(w)=s_{\nu,*}-s_\nu(w),\qquad
          s_{\nu,*}=\sup_{w>0}s_\nu(w),
$$
$J_\nu(H,T,w)$ 为两张同切向、深 $H$、长 $T$、间隙 $w$ 的对齐矩形的量子互信息之格胞平均。则一致于方向，
$$
 \boxed{\begin{gathered}
      s_{\nu,*}\le C,\qquad 0\le i_\nu(w)\le C/w\quad(w\ge1),\\
  \left|R i_\nu(zR)-D^{-2}J_\nu(DR,D^2R,zR)\right|
        \le C_z/D\qquad(zR\ge2,\ D\ge100(1+z)).
 \end{gathered}}                                                      \tag{1}
$$
$C_z$ 在紧正区间有界，$i_\nu$ 递减凸。以 $s,i,s_*$ 表作方向平均后的相应量。

对任意单次放置的矩形或圆盘 $A$，最长边或半径 $R$，向内退一格取 $A^-$。$A\setminus A^-$ 至多 $C(1+R)$ 点。真空为纯态，故直接有
$$
     2S(A)=I(A:A^c)\le I(A^-:A^c)+2S(A\setminus A^-)
                         \le C(1+R)
$$
未取平均也成立。最后一步按[真实量子分离 (4)](guard.md#上半壳及两次测量)取 $w=1$，窄到 $A^-$ 为空时只用单点熵。故平移平均及强次可加给各边实长度上凹且不减，单点熵给连续性，固定宽度的条带率存在且统一有界。$s_\nu(w)$ 凹且不减，平均的 $s_*$ 也等于平均率的上确界。轴向整边长的格胞平均与直接数格的熵相同。

以下用[保护片及整个贯穿切口](../../../ising-to-o-n/work/xy-cft/guard/strip.md)。说明可直接在无限真面调用的原因。给任意有限点集测真实自旋后，所得逐结果纯态的任一有限子系统熵在平均下有界，按[真面表示](guard.md#真实平面表示)。外部是全部补因子时用纯性换回有限子系统，故切分式、链式和任一次测量的熵差均可直接在真无限平面实施。每次只要求有限次测量，长条段数最后才趋于无穷。无需有限图任意边界的熵界。

具体地，$J_\nu(H,T,w)$ 等于 $2 S_\nu(T,H)-S_\nu(T,2H+w)-S_\nu(T,w)$ 加间隙条与外接矩形整个补部的互信息。先由矩形分离除以 $T$、送 $T$ 再送 $H$，得第一行。固定 $H\ge w$，裁掉间隙条两端长度 $H$ 后，其余离外部至少 $H$，送 $T$ 只余每单位长 $O(1/H)$。因此长极限率和 $i_\nu(w)$ 相差至多 $C/H$，两侧上、下极限都可用。按周期重复保留段，两次次可加和同侧段间分离给
$$
          J_\nu(H,T,w)/(T+H)\le i_\nu(w)+C/H\qquad(T\ge H).
$$
相反方向，长 $nL$、深 $G$ 的两条按[测量 (4)–(7)](../../../ising-to-o-n/work/xy-cft/guard/strip.md#读外侧保护片再读贯穿切口)，每个段界先测两边厚 $d$ 的保护片，再测横向半宽 $(d+\min(h,G-h))/4$ 的贯穿切口，$h$ 为局部深度。有
$$
 J_\nu(G,nL,w)\le
        n J_\nu(G+2d,L+2G,w-2d)+C n(1+\log(L/d)),
$$
当 $0<d\le w/8,\ G\ge w\ge1,\ L\ge8G$。每次贯穿切口用[真实测后的尖端界 (5)](guard.md#上半壳及两次测量)，合并时按**整对**展开，条件费用仍用同一尖端界，远处记录对本对的费用用外矩形分离。近处测量是扩大矩形内两道私有处理。若 $d<1$，非空点集间距至少一，尖端界可把 $d$ 换成一并减小几何常数。取目标间隙 $w=zR$，左侧读 $w+2d$，$G=DR/2,\ L=D^2R-2G,\ d=w/(4D)$，令 $n\to\infty$。再用凸性 $i_\nu(w)-i_\nu(w+2d)\lesssim d/w^2$，得 (1)。

## 平均矩形及直角

取完全平均，或只取原坐标整边长，后一种情形 $s_*$ 也取原坐标值。置
$$
    g(a,b)=(a+b)s_*-S(a,b),\quad g_j=g(2^j,2^j),\quad
    B_j=C_0+g_j-g_{j+1},\quad a=2^j .
$$
对于这两种平均均有
$$
           -C\le g_j\le C(1+j),\qquad B_j\ge1,\qquad
           \sum_{j=0}^m B_j\le C(1+m).                             \tag{2}
$$
对下界在边长 $2ka$ 大方形 $D$ 中按[交替格](../../../ising-to-o-n/work/xy-cft/intersect/oblique.md#格胞矩形熵)取奇奇格 $P$、偶偶格 $Q$、整偶行 $X$ 及整偶列 $Y$，小格边长 $a$。由 Araki–Lieb 和强次可加，
$$
                   S(P)+S(Q)\le S(D)+S(X)+S(Y).
$$
同组每格距已加部分至少 $a$，按矩形分离左边至少 $2k^2[S(a,a)-C]$。右边至多 $C(1+ka)+2k S(a,2ka)$。除以 $2k^2$ 送 $k$ 得 $S(a,a)\le 2a s(a)+C$。另一方向，矩形增量每单位长度至少为其条带率，故 $g(a+t,b)-g(a,b)\le Ct/b$。依次倍增两边给 (2)。由[矩形共同误差 (3)、(4)](../../../ising-to-o-n/work/xy-cft/entropy/corner.md#矩形的共同误差)，
$$
 \begin{aligned}
   0\le S(2a,b)-S(a,b)-a s(b)&\le C B_j &&(a\le b\le2a),\\
        S(2a,b)-S(a,b)&\le a s_*+C (b/a) B_j &&(b\ge a).
 \end{aligned}                                                       \tag{3}
$$
第二行由 $g(2a,b)$ 关于 $b$ 的凸性和第一行外推。

在三只呈 L 形的 $a$ 方格中，以中央拐角格为条件取两臂的量子条件信息 $J_j$。则 $0\le J_j\le C(1+j)$，$J_{j+1}-J_j\ge-C B_j$。直接用[直角相交](../../../ising-to-o-n/work/xy-cft/entropy/corner.md#扣去共同的界面)，把两臂加至 $2a$ 长，和中心反演像的并为方环，交为两角格。环内孔对整个外部及两角格间的信息均由矩形分离付常数，矩形熵扣半周长后按 (2)、(3) 为 $O(1+j)$。扩中央时依次用两次 (3)，再加长两臂，得下降界。因此
$$
             K_j=B_j+[J_{j+1}-J_j]_+,\qquad
                   \sum_{j=0}^m K_j\le C(1+m).                     \tag{4}
$$
九格中西、南、西南已给，东、北、东北未给，余下两个斜格各任取一整格给或不给。则中央格同九格外部给定已读邻格后的条件信息至多 $C K_j$，由[一格阶梯](../../../ising-to-o-n/work/xy-cft/entropy/turn.md#一类不需要任意背景的条件)的两份次模展开。外部条件可并给远端。边长在固定倍率内变化时可在 (3)、(4) 用相邻固定多项之和，按[实边长的夹逼](../../../ising-to-o-n/work/xy-cft/modular/anchor.md#一排方格)由中央扩大和两臂单调性即得。以下把所有转角的这些关系在同一次放置读出以后再平均。


## 圆盘、扇区和无限角

写 $h(E,z)$ 为给定 $E$ 内其余点的原点熵增量，根放在 $z$，作方向平均。无界给定按有限内增极限，强次可加使之递减，绝对值至多为单点熵。半径 $r$ 的圆盘平均熵记为 $D(r)$，$B_0(r)$ 为半径 $r$ 的半圆盘在直径中点的相应增量，$K(\theta,l)$ 为开角 $\theta$ 在一条边上距顶点 $l$ 处的增量。这里 $B_0(r)$ 带实自变量，不同于 (2) 的数列。下述原格公式在真面上成立。
$$
 \begin{gathered}
  D(r)/r\to\pi s_*,\qquad
      [D(r)-\pi r s_*]_++[D(r)-rD'(r)]_+\lesssim1,\\
  C_{\rm disk}(r)=D'(r)/\pi-s(2r)\ge0,\qquad
       \int_0^{2^m} C_{\rm disk}(r)\,dr\lesssim 1+m .                \tag{5}
 \end{gathered}
$$
$$
 \begin{gathered}
  0\le B_0(r)\lesssim (1+\log r)/r^2\quad(r\ge1),\qquad
       \int_0^r l K(\theta,l)\,dl\lesssim1+\log r
                           \quad(r\ge1,\ \pi/8\le\theta\le\pi),\\
       \int_0^\infty K(\theta,l)\,dl=\tfrac12 s_*\cot(\theta/2)
                                  \qquad(0<\theta<2\pi).             \tag{6}
 \end{gathered}
$$
以下说明推导次序。

1. [圆盘扫掠](../../../ising-to-o-n/work/xy-cft/modular/sweep.md#圆盘)第一步，平移平均的进入公式只按首次经过点求和，用单点熵作界。相切格点同时进入的并列集为零测。沿直线运动给 $C_{\rm disk}\ge0$。对固定凸多边形，边上置深度固定、长 $\sqrt r$ 的矩形，每份同同侧此前各份在几何上相隔正比，其总相关熵由矩形分离只付 $O_\epsilon(\sqrt r)$。因此[层集比较](../../../ising-to-o-n/work/ising-ii/disk.md#旋转平均与层集)中多边形下界及由矩形交集给出的上界不变。矩形渐近由 (2)、(3) 给出。圆盘用任意正多边形外包。故 $D(r)/r\to\pi s_*$。
2. [两弧扫掠](../../../ising-to-o-n/work/ising-ii/sweep.md#一次整圆运动)只需两块起始短弧扫过区间的信息、圆盘与三倍盘外部的信息，两项由[真实量子分离 (4)](guard.md#上半壳及两次测量)均为 $O(1)$。得 $D(3r)+D(r)\le4rD'(r)+O(1)$。对 $rD'(r)-D(r)$ 的负部向大尺度迭代时，核 $\frac34 e^{-u}1_{[0,\log3]}(u)\,du$ 总质量 $1/2$，指数权一时质量仍严格小于一。故得 (5) 第一行上盖，再用 (1) 的 $i$ 积分得末项。
3. [扇区移除](../../../ising-to-o-n/work/xy-cft/entropy/sector.md)只在原坐标做。按其 (3)、(4) 的两种方向逐档去角，每级固定多格、每格按 (4) 付款，**仅一次**特殊端格的四形法中，矩形及 L 形半周长误差为 $O(1+j)$，分离的角格及方环对整个外部为 $O(1)$。故总价为 $O(1+j)$。[双端射线扫掠](../../../ising-to-o-n/work/xy-cft/entropy/ray.md#从另一端读到半圆盘)只需此价、直角转动及真实平移反演对称。它给
$$
            a^2[B_0(3a)-B_0(6a)]\lesssim1+j,
$$
   并在同一次扫掠给出角的加权积分上界。$B_0(r)$ 单调趋零由 $B_0(2r)\le D'(r)/(2\pi r)$、周长界及 $D'(r)/r$ 不增即可。逐档求和得 (6) 第一个界。角的加权积分必须用射线扫掠本身，不能只积分这份点态上盖。
4. [梯形刚性平移](../../../ising-to-o-n/work/xy-cft/modular/trapezoid.md#刚性移动)对各凸角端点用 $B_0(c_\theta l)$ 支配，直角系数由 (3) 的方形割线极限确定。由此 (6) 对 $0<\theta<\pi$ 成立。任一有限段直线、圆弧轮廓两端最终仿射时，[两侧的力平衡](../../../ising-to-o-n/work/xy-cft/modular/force.md#轮流将一端放远)仍可用。该文有限高度恒等式用条带率及进入公式，先截定短层时，分开的矩形与所有远端的互信息由 (1) 以前的矩形分离直接付 $C_\epsilon$，窄缝由单点熵付 $O(\epsilon a T)$，按其先后顺序取极限即可。端部微倾只用 (6) 的凸角公式和 $B_0$ 可积。由[互补增量](../../../ising-to-o-n/work/xy-cft/modular/complement.md#无限轮廓的互补增量和两端的斜率)，凹角 $K(\theta,l)=-K(2\pi-\theta,l)$ 几乎处处，得整个 (6)。这里没有对两份无界条件直接套有限纯化对偶。


## 每个尺度上的费用

用[方形与两臂](../../../ising-to-o-n/work/xy-cft/secant/ring.md#方形和两臂)的 $a=2^j$，令
$$
 \begin{aligned}
    A_j&=\int_0^{\pi/2}db \int_0^{a/2} lK(\pi-b,l)\,dl,\qquad
             C_j=-g_j+4A_j,\\
    Z_j&=K_j+A_{j+1}-A_j,\qquad L_j=\sum_{i\ge0}2^{-|j-i|/2}Z_i.
 \end{aligned}
$$
则有原单元 [selection/bootstrap (11)](../../../ising-to-o-n/work/xy-cft/selection/bootstrap.md#闭口与局部求和)
$$
 \boxed{\qquad
          \sup_{j\ge0}\big(Z_j+L_j+|C_j|+|J_j-2A_j|\big)<\infty .
       \qquad}                                                       \tag{7}
$$

先由 (4)、(6) 得 $\sum_{j\le m} Z_j\lesssim1+m$。于是 $L_j<\infty$ 且有同一前缀界。按[钝角模板](../../../ising-to-o-n/work/xy-cft/selection/bootstrap.md#用一只钝角模板估计半圆盘)，
$$
      r^2 B_0(r)+r\int_r^\infty B_0(l)\,dl
                    \lesssim L_{\lfloor\log_2 r\rfloor}\quad(r\ge1).
                                                                    \tag{8}
$$
具体地，将 $b\le3\pi/8$ 的 $K(\pi-b,l)$ 由 $3\pi/8\le u\le\pi/2$ 上 $K(\pi-u,l)$ 的均值上盖，得其从 $c a$ 起的尾积分乘 $a$ 受 $C_c L_j$ 控制。在 $|y|<a,\ -4a<x<-|y|\tan(\pi/8)$ 上，把两斜边一起右移。平移比较使增量由 (3) 上盖为 $s_*+O(B_j/a)$。从各端扣去无限角的整条射线，主项由 (6) 正好相消，少扣的尾部用刚才的估计。各半边的截断误差非负，中段根值不低于 $B_0(8a)$。得 (8) 第一项，余项按 $L_{j+i}\le 2^{i/2}L_j$ 求和。

[有限半径的凹角和凸角](../../../ising-to-o-n/work/xy-cft/secant/corner.md#局部式)于是均有同一费用。即在开角 $\theta\in[\theta_0,2\pi-\theta_0]$ 的固定比例邻域内形状相合，读数沿边从顶点积到 $c a$ 时，
$$
          a\int_0^{ca}|h(E,z(l))-K(\theta,l)|\,dl\lesssim L_j .
$$
两份直角的截断误差用 (4) 的一格阶梯按进入次序及反序展开。凸角的内截断用相应两斜边模板和 (8)，凹角用切去一角的长弧八段外接多边形刚性平移，其余七个支撑角和两处直角已经控制。各处只用邻域内、外条件单调性及 (6)。由此给两个需要的局部结论。

* [斜截线](../../../ising-to-o-n/work/xy-cft/secant/ring.md#从中心到斜截线)的终点角相消，中央凸角和凹角各留 $A_j$，变宽中央矩形的费用按 (3)、(4)。故 $|J_j-2A_j|\lesssim L_j$。
* 在[平直薄口](../../../ising-to-o-n/work/xy-cft/armmotion/window.md#一次给定任意远区)的 $Q=(-4r,4r)\times(-2r,2r)$ 中，$e/r$ 充分小，有
$$
     G(r,e)=I((-r,r)\times(0,e):Q^c\mid Q\cap\{y<0\})
                    \lesssim (e/r)L_{\lfloor\log_2 r\rfloor}.       \tag{9}
$$
  使两端以缓坡落回平边，逐格扫过，顺、逆两份根增量之和非负。在每段固定比例内按[折线的双侧截断 (2)](../../../ising-to-o-n/work/xy-cft/selection/straight.md#一段折线的双侧截断)，一边的截断积分由保留完整矩形及 (3) 上盖，另一边同理，两份外侧截线角主项恰好减完，中央未乘速度的积分至多 $C L_j/r$，再乘 $e$ 即得。取相邻的固定比例框同样成立，包括[逐尺度薄口 (6)](../../../ising-to-o-n/work/xy-cft/selection/bootstrap.md#从中央格开始加一排)的几何。该处的双侧折线截断只依赖端角式，不用暂停的跨侧薄带比较。

沿宽 $a$ 的臂每排先给中心一格，边长 $a/256$，底边中点的框取半宽为该格的 $32$ 倍，水平缓坡长四格。按同一双侧截断付款 $C L_j$。再向右、向左加满该排，每格由 (4) 的一格阶梯计，整条臂只用固定格数。于是[方环](../../../ising-to-o-n/work/xy-cft/secant/ring.md#方环只剩闭口)的两根竖臂 $P,Q_1$ 给上横梁 $U$ 后有 $M(a)=I(P:Q_1\mid U)\lesssim L_j$。亦给[平均矩形](../../../ising-to-o-n/work/xy-cft/modular/mean.md#共同的尺度代价)中只给西邻的 $F_a\lesssim L_j$，该处的 $G_a^+$ 已是 (4) 所许情形。

闭口 $N(a)=I(U:V\mid P Q_1)$ 用[两臂同时开口](../../../ising-to-o-n/work/xy-cft/guard/ring.md#在两根臂上同时开口)的 (1)。$V$ 为底横梁。取 $r=a/16,\ s=r/20000$。两杆中线切口 $W$ 的各端只测一次邻域 $Y$ 的真自旋，测后用[真实矩形分离](guard.md#上半壳及两次测量)。全图是无限纯态，全部测量点和内区有限，外部始终作纯化系统，故原文 (3)–(5) 直接在真图成立。四端框内只剩 (9)，因而
$$
                     N(a)\le C(1+a/s)+4G(r,2s)\lesssim L_j.
$$
固定小 $a$ 按单点界吸收。方环[两桥等式 (5)](../../../ising-to-o-n/work/xy-cft/secant/ring.md#方环只剩闭口)中普通信息只付常数，于是 $|g_j-2J_j|+|C_j|\lesssim L_j$。

末步用端点而非内部的预算。任意 $0\le l\le m$，
$$
  \sum_{j=l}^m [B_j+4(A_{j+1}-A_j)]
                 = C_0(m-l+1)+C_{m+1}-C_l .
$$
用 $J_{j+1}-J_j\ge-C B_j$ 控制正增量总和，再在两端把 $J$ 换为 $2A$，得
$$
              \sum_{j=l}^m Z_j\lesssim m-l+1+L_l+L_{m+1}.
$$
固定中心 $k$，取 $l=(k-n)_+,\ m=k+n$，乘 $(1-e^{-\delta})e^{-\delta n}$ 求和。左为 $W_k=\sum_j e^{-\delta|j-k|} Z_j$，右至多 $C/\delta+C L_0+C'\delta W_k$，末项用定义中的几何权可和。取固定 $\delta$ 足够小吸收即得 (7)。

因此 (3)、(8)、(9) 以及[平均矩形 (1)](../../../ising-to-o-n/work/xy-cft/modular/mean.md#共同的尺度代价)中的 $V_j$ 都可使用统一常数。若仍保留[真周期余量](../track/thermal.md#结论)的原记号，$H_j\asymp1,\ P_n\asymp n+1$。由邻档比较，方形基准 $C(t)$ 及闭口 $N(a)$ 对一切实 $a=2e^t\ge1$ 都有界。这里未得到两臂的 $J_j$ 本身有界。
