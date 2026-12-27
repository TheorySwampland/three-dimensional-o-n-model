# 单点导数的对偶与法向二阶

**S63，固定共形聚点上的恒等式，待复核。** 采用[正侧测试和单点导数](point.md#上半空间测试)。本页把相应检验的对偶写成正半空间内的一枚随机加法向量场。法向两次微分可换成在同一概率空间上有界可逆的一组移位伸缩导数。没有断言所有这些加法向量场都来自可以应用于真实概率的有限流。

## 变量代换

写 $y=(w,\eta)$，$\eta>0$，$x_*=(0,0,1)$。沿用 $V(w,\eta)$ 为先共同伸缩再作切向平移的保测作用。取两色真场测试 $\psi$，设 $\psi\in L^{p'}$，$1/p+1/p'=1$，加法导数以 $L^p$ 计。对任意实数 $b$ 写
$$
 \begin{aligned}
     v_{b,\psi}(y)&=\eta^b V(w,\eta)\psi,\\
     \lambda_{b,\psi}(F)&=E\int_{\eta>0}\delta_y F\cdot
                                         v_{b,\psi}(y)\,dw\,d\eta .
 \end{aligned}
$$
$F$ 只读正开半空间的紧集，在此范围所有积分仅付支撑几何的多项式。则
$$
      \boxed{\quad E[\psi\cdot\Lambda_F(x_*)]
                            =\lambda_{1-\Delta,\psi}(F).\quad}       \tag{1}
$$
确实对 $(z,s)$ 的读数，有
$$
      \delta_{x_*}(V(z,s)F)
             =s^{\Delta-3} V(z,s)(\delta_{(-z/s,1/s)} F).
$$
换 $(w,\eta)=(-z/s,1/s)$，有 $dz\,ds=s^4 dw\,d\eta$。在期望内将 $V(z,s)$ 转给另一槽得到 $V(w,\eta)$，总系数为 $s^{\Delta-1}=\eta^{1-\Delta}$。

## 两枚移位伸缩导数

以 $P$ 为法向平移生成元，$D_*$ 为平图中的伸缩生成元，$L=D_*-P$ 为以 $x_*$ 为中心的伸缩。则
$$
       \lambda_{b,\psi}(PF)=\lambda_{b-1,(L+b)\psi}(F).
                                                                    \tag{2}
$$
先对各群导数都存在的测试计算。法向平移后再作加法导数，所用位置要减去平移量。故
$$
       \delta_y(PF)=P(\delta_yF)-\partial_\eta \delta_yF .
$$
用保测性和紧支积分分部，(2) 左边在 $\delta_y F$ 上的系数为 $(\partial_\eta-P)v_{b,\psi}$。再用
$P V(w,\eta)=\eta^{-1}V(w,\eta)P$、
$\partial_\eta V(w,\eta)=\eta^{-1}V(w,\eta) D_*$ 即得。这一步也可只沿 $L$ 要求 $\psi$ 的导数。事实上对小 $t$，相应有限法向位移的作用在系数上为
$$
 e^{-tP} v_{b,\psi}(w,\eta+t)
   =(\eta+t)^b V(w,\eta)
                       e^{\log(1+t/\eta)L}\psi .
$$
因此在原核的固定紧支上可直接取强导数。

对 $c>0$，
$$
  (L+c)^{-1}=\int_0^\infty e^{-ct} e^{-tL}\,dt,\qquad
  (L-c)^{-1}=-\int_0^\infty e^{-ct}e^{tL}\,dt .
$$
均按保测等距作用的强积分，范数至多 $1/c$，沿一参数群取差商直接核对。两个逆交换，乘积将 $L^{p'}$ 送入两次生成元作用的定义域。因此对任意真场两色 $\varphi\in L^{p'}$，取
$$
        \psi=(L+1-\Delta)^{-1}(L-\Delta)^{-1}\varphi .
$$
两次 (2) 和 (1) 给出
$$
 \boxed{\quad
      |\lambda_{-1-\Delta,\varphi}(g)|
        =|E[\psi\cdot\Lambda_{P^2g}(x_*)]|
        \le \frac{\|\varphi\|_{p'}\|\Lambda_{P^2g}(x_*)\|_p}
                     {\Delta(1-\Delta)} .
       \quad}                                                       \tag{3}
$$
固定 $g$ 时，这只需要它及两次法向变化满足所用的加法微分条件。

反过来，在[平滑表的多项式几何](point.md#上半空间测试)下，若一切固定阶运动导数均满足同样的多项式 $L^p$ 界，则
$$
 \sup_{\|\varphi\|_{p'}\le1}|\lambda_{-1-\Delta,\varphi}(g)|
     =O(N^{-\infty})
      \quad\Longleftrightarrow\quad
            \|\Lambda_{P^2g}(x_*)\|_p=O(N^{-\infty}).                \tag{4}
$$
为见剩余方向，置
$Z_g=\int\eta^{-1-\Delta}V(w,\eta)^{-1}\delta_y g\,dw\,d\eta$。
左端上确界就是 $\|Z_g\|_p$。取任何固定阶 $L$ 导数，仍只有多项式上界，因为支撑在多项式大小和离边界负幂的紧集内，移动后的共轭系数仍是多项式。差商插值给 $\|L Z_g\|_p$ 和 $\|L^2 Z_g\|_p$ 也任意负幂小。将 (2) 中的 $L$ 转回作用在 $Z_g$ 上，得到
$$
       \Lambda_{P^2g}(x_*)=(-L-\Delta)(-L+1-\Delta) Z_g .
$$
这证明 (4)。它不要求对 $L^{p'}$ 单位球中的任意向量预先给出群导数界。
