# 两磁点间的真实迹在光面中点的严格检验

**条件推导，待复核。** 前半的二次矩只用[非零全格距磁极限 W](../normalization.md)。应力部分另用[光面推进荷](boost.md)的 H、单盒检验 (P)，亦可取 W 与正场检验 U。未假设四点共形。用同一实磁分量的两个类空点 $x_A,x_B$，$u_B<r<u_A$，记
$$
 \begin{gathered}
        a=u_A-r,\quad b=r-u_B,\quad X=a+b,\quad
        z=(b-a)/X,\qquad w=\operatorname{arctanh} z,\\
        S=\langle\phi(x_B)\phi(x_A)\rangle
          =c\big((y_A-y_B)^2-X(v_A-v_B)\big)^{-\Delta},\\
        d=\Delta-\tfrac12,\qquad \nu=1-d,\qquad
          B_o(t)=1-\|u(t+i)\|^2 .
 \end{gathered}
$$
最后一行 $u(\cdot)$ 是[外楔交一次嵌入](../atlas/causal.md#质量差与零半径)的重数向量，$B_o$ 是该处的 $b_{\rm out}$，为实解析偶函数，$0\le B_o\le1$。定义
$$
      F(z)=\frac{2^{d-1}}{4\pi\Gamma(d)}
             (1-z^2)^{\nu/2}\!
              \int_{\mathbb R} B_o(t)
                 \left|\Gamma\left(\frac{1+d+it}{2}\right)\right|^2
                              e^{itw}\,dt .                         \tag{1}
$$
$F$ 在除去两条实射线 $(-\infty,-1],[1,\infty)$ 的平面上全纯且偶，分支在零取正。因 $|\Im w|<\pi/2$，Gamma 函数指数衰减使积分在内紧集一致收敛。

## 结论

$Q=P_{y^2}$ 为外楔交，$Q_1$ 为磁一次截锥本身的生成元。用 $H=P_u$。以外槽的局部光滑测试解释，
$$
 \boxed{\quad
 \left\langle e^{-irH}\phi(x_B)\Omega,\,
           (Q_1-Q)e^{-irH}\phi(x_A)\Omega\right\rangle
                      =-i X S F(z).
 \quad}                                                            \tag{2}
$$
在应力假设下，对 $\Theta=4T_{uv}-T_{yy}$ 有
$$
 \boxed{\quad
  \int_{\mathbb R^2}
       \left\langle\phi(x_B)[\Theta(r,v,y),\phi(x_A)]\right\rangle
                                                    \,dv\,dy
                       =-\frac{8i}X S F''(z).
 \quad}                                                            \tag{3}
$$
先对外槽涂抹再按[应力迹公式](trace.md)的二进带取值，亦可按右边光滑代表读点。若磁场不共形，必有
$$
        F(0)>0,\qquad -F''(0)>0,\qquad
                    \liminf_{t\to\infty} F(it)/t>0 .                \tag{4}
$$
所以只要 (3) 在任意一份点对的中点为零，即足以推出全部磁矩共形。只用 W 时，(2) 的中点取零或 $F(it)=o(t)$ 也足够。尚未在真实 XY 证明这几个消失条件。

## 一次质量的积分

按[质量导数乘子](../coboundary/parabola.md#结论)及[半径与导数的等距](../atlas/causal.md#质量差与零半径)，(2) 左侧的形式在 $m^{2d-1}dm$ 中先对两槽取 $\partial_m$，再在 $\log m$ 的 Fourier 变量乘 $B_o$，外面用 $dp\,dk$。频率反号由偶性无影响。两磁点对应的正频指数为
$$
           \exp\!\left(i(u_j-r)(m^2+k^2)/(4p)+ip v_j+ik y_j\right),
                       \qquad p,m>0 .
$$
与此对照，$S$ 不取导数，外面用 $dp\,dk/p$。令 $Y=y_A-y_B,\ V=v_A-v_B$。两槽共用相位
$$
                 e^{ipV+ikY+iX k^2/(4p)} .
$$
对 $S$，余下质量积分为
$$
           \tfrac12\Gamma(d)(4p/X)^d e^{i\pi d/2}.
$$
对二次矩差，导数给 $-ab/(4p^2)$ 及每槽一个 $m$。按酉 Fourier 约定，对正实 $a$，
$$
   \mathcal M\!\left(m e^{ia m^2/(4p)}\right)(t)
            =\frac1{2\sqrt{2\pi}}
                 (4p/a)^{(1+d-it)/2}
                 e^{i\pi(1+d-it)/4}
                      \Gamma\!\left(\frac{1+d-it}2\right).
$$
左槽共轭后换为 $b,-t$，故二次矩差在同样提出 $dp\,dk/p$ 后的质量因子是
$$
   -\frac{ab}{4p}\,\frac{(4p/\sqrt{ab})^{1+d}}{8\pi}
         e^{i\pi(1+d)/2}
        \int B_o(t)
            \left|\Gamma\!\left(\frac{1+d+it}2\right)\right|^2
                                     e^{itw}\,dt .
$$
这里可按偶性改变 $t$ 的符号。两因子之比不依赖 $p,k$，用 $\sqrt{ab}=X\sqrt{1-z^2}/2$ 得 (2)。

严格地，可先在两槽加任意小正时间热隙，使两式中的 $a,b$ 分别加小正虚部，$V$ 也加正虚部。待积函数有高斯衰减，质量变换给同一 Gamma 公式，只须按连续支取幂，$w=\tfrac12\log(b/a)$。比值同样与 $p,k$ 无关。撤热隙时，外槽涂抹后可按一次质量导数图范数取极限。事实上热乘子的 $m$ 导数另给 $O(\epsilon m/p)$，在 $p|\partial_m\cdot|^2$ 权下由 $m^2/p\le4\ell$ 控制，$\ell=P_u$ 的谱变量。对任一外槽光滑紧支窗的 Fourier 变换可作可积支配。右边在所取类空开集内局部一致收敛。作为常数核对，若形式上置 $B_o\equiv1$，由质量直接积分得 $F(z)=d(1-z^2)/4$。

## 从二次矩到迹

在 $v_A<v_B$ 情形沿 $v$ 平移，使两点分处右、左楔。对一般上述类空点对，先作保持 $u$ 的零向旋转，将 $V$ 换成 $V-Y^2/X<0$。该旋转只平移同一光面上的 $v,y$ 并作行列式一的剪切，迹为标量，故 (3) 不变。$Q_1-Q$ 的压缩也只涉及质量，与零向旋转交换。

对相反楔中的磁涂抹，[迹公式 (1)](trace.md)可将有界制备换成单枚磁窗。具体先取实 Gevrey 窗，用指数差商并在略小的庞加莱群邻域作平均，再依次撤去差商和平均。作用于真空及两磁窗乘积的各固定能量、空间旋转图范数收敛由[联合整向量](../modular/local.md#联合整向量)的同样展开给出，旋转只需逐项微分一枚窗。因而[二进带上界 (3)](trace.md#因果支撑及大负时间)一致，有限带经点场图界取极限。左侧用[磁词的高矩估计](moment.md#微分后的制备)，$Q$ 图范数及平移导数所需的差均由有限次推进微分及伴随真空差控制。任意光滑窗再按测试拓扑逼近。

在一次质量表示，$Q_1$ 的共同 $u$ 平移给二次多项式，二次项为 $H$，见[一次压缩](../weakform/curvature.md#一次压缩的非负凹差)。所以 (2) 关于 $r$ 的二阶导数是两倍曲率差，亦即 (3) 左边的一半。用 $dz/dr=2/X$ 即得 (3)。

## 两种非零性

对 (1) 取零点值及二阶导数的负值，积分内分别多乘 $1$ 和 $\nu+t^2$。若非共形，[真实截锥的逐频下界](../atlas/lower.md#结论)及[内外谱序](../atlas/causal.md#质量差与零半径)给
$$
                   B_o(t)\ge \frac{c_*}{1+|t|}\qquad(c_*>0).
$$
故二者均严格正。另一方面，取 $z=iL$，$L\ge2$，有 $w=i\arctan L$。在 $-2L\le t\le-L$ 上，Gamma 平方至少为 $c L^d e^{-\pi |t|/2}$。该指数乘 $e^{itw}$ 一致离开零，故 (1) 的正积分至少为 $c' L^d$。再乘 $(1+L^2)^{\nu/2}$ 得 (4)。上盖 $B_o\le1$ 则给 $F(iL)=O(1+L^2)$。这里的虚轴检验针对 (1) 的解析函数，未对 (3) 的类时积分擅自改变积分面。
