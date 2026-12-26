# 从一条有限积分的磁轨道得到全阶共形

**条件定理，研究推导待复核。** 三维自由 XY 在 $\beta_\chi$ 取 [W](../normalization.md)。在[外楔交半径的质量空间](../atlas/causal.md)记
$$
 \begin{gathered}
 H=\mathsf M^2/4,\quad Q=R^2,\quad R=\widehat R,\quad
 E=\operatorname{Dom}\sqrt H,\quad V=E\cap\operatorname{Dom}R,\qquad
 d=\Delta-1/2\in(0,1/4),\\
 L=i[Q,H],\qquad H[e^{-iuQ}v]=H[v]+uL[v]+u^2 Q[v] .
 \end{gathered}
$$
$L$ 为 $V$ 上的[连续 Hermitian 形式](../copy/harmonic.md#半径截断的基本式)。$S_t$ 为物理伸缩。以 $\gamma$ 表[第一磁分量的点标签](../copy/oscillator.md)，在一次质量谱 $m^{2d-1}dm$ 上是常数一。取
$$
                      g_r=e^{-rH}\gamma,\qquad g=g_1 .
$$
只用这一枚固定的 $g$ 作输入。本页结合[正向热终点](../weakform/outward.md)、[时间平均的参照能量](../weakform/tail.md)和[平均标签](../weakform/label.md)、[参照一次空间](rebuild.md)及[一枚热腿的混合比较](../copy/mixed.md)。不要求压强、角向算子域、任何瞬时反向曲率界、整条轨道的 Hilbert 空间稠密性或两能量形式可比。

## 三个可以单独使用的输入

以下任一条足以推出全阶磁共形。第一条是只用物理算子的标量积分。对 $x\in\mathbb R\setminus\{0\},\ s\ge0$ 写
$$
             F_{ix}(s)=e^{-ie^{-s}Q/x}e^{-ix(e^s-1)H}e^{iQ/x}.
$$

* 只需
$$
  \boxed{\qquad
       \int_0^\infty e^{-(1-2d)s}\int_{\mathbb R}
             \frac{\|(F_{ix}(s)-F_{-ix}(s))g\|^2}{x^2}\,dx\,ds
                    <\infty .
       \qquad}                                                     \tag{1}
$$
* 或在 $b>0$ 时用增长权与一次热步
$$
        F_b(s)=e^{e^{-s}Q/b}e^{-b(e^s-1)H}e^{-Q/b},\qquad
        D_s[g]=\lim_{b\downarrow0}
                     \frac{\|g\|^2-\|F_b(s)g\|^2}{2b}.
$$
只须 $\sum_{n\ge1} e^{-(1-2d)n} D_n[g]<\infty$。
* 或存在从 $z(0)=g$ 出发的原空间连续轨道，$z\in L^2_{\rm loc}([0,\infty);V)$，满足
$$
   \partial_s\langle w,z(s)\rangle=iL(w,z(s))\quad(w\in V),\qquad
         \boxed{\quad\int_0^\infty e^{2ds}H[z(s)]\,ds<\infty .\quad} \tag{2}
$$
导数按分布解释。此时无需指定轨道由哪一种近似产生。

条件 (1) 没有指定数值上界，允许在有限时刻损失任意大的有限系数。尚未在实际 XY 证明这个积分有限。

## 从热终点取出一条轨道

[热步的 Poisson 恒等式 (2)](../weakform/outward.md#端点与实时间积分)给 $4\pi D_s[g]$ 等于 (1) 的内积分，$D_s[g]$ 随 $s$ 不降，后一项也由热步的耗散恒等式直接得到。因此前两条等价，且给每个有限 $s$ 上 $D_s[g]<\infty$。在[该文的极限证明](../weakform/outward.md#等距半群与平均能量取等)中，只取给定的 $g$，在使用有限读数域稠密性以前，已经有 $F_b(s)g$ 的紧时间一致强极限 $z(s)$，并且
$$
             D_T[g]=\int_0^T e^s H[z(s)]\,ds .
$$
[流动截断](../weakform/outward.md#流动截断的配对)用同一极限轨道作两槽，给 $z(s)$ 的半径谱测度为 $g$ 的半径谱测度经 $r\mapsto e^s r$ 推出。具体地对光滑有界支撑、零附近常值的 $h$，$\langle z(s),h(e^{-s}R)z(s)\rangle$ 恒定，取遍这样的测试即可。$g\in V$，故在每段有 $L^2(V)$，该文的弱导数可用 $V$ 测试。最后按非负积分交换次序，
$$
        \int_0^\infty e^{-(1-2d)T}D_T[g]\,dT
            =\frac1{1-2d}\int_0^\infty e^{2ds}H[z(s)]\,ds .
$$
所以只须从第三条证明结论。

## 允许初值只在一个子空间内

取全部有 (2) 这类轨道的初值组成线性空间 $\mathcal Z$，即把 $g$ 改为任意 Hilbert 向量，仍要求原空间连续、局部 $L^2(V)$、弱导数及有限加权积分。两条轨道的内积恒定。确实弱导数在 $L^2_{\rm loc}(V^*)$，由[两槽的乘法法则](../weakform/focus.md#两条轨道的配对)和 $L$ 的 Hermitian 性，两项抵消。这也给唯一性。记 $U_s v$ 为初值 $v$ 在 $s$ 时刻的值，$s\ge0$。时间右移的轨道仍满足所有要求，故得到等距半群，强连续地延到
$$
                           \mathcal K_0=\overline{\mathcal Z}.
$$
本页的 $\mathcal K_0$ 是这份闭包，不表示 $\ker R$。由 $S_t$ 保持 $L$ 且使 $H$ 按 $e^{-2t}$ 缩放，$\mathcal Z$ 及闭包对 $S_t$ 双向不变，$U_s$ 与 $S_t$ 交换。

对 $h$ 光滑实紧支、零附近常值，$h(e^{-s}R)U_s v$ 是以 $h(R)v$ 为初值的轨道。弱导数的额外一项恰由[流动截断的交换式](../weakform/outward.md#流动截断的配对)消去。对全程能量用
$$
          \sqrt{H[h(e^{-s}R)w]}
                   \le C_h\big(\sqrt{H[w]}+e^{-s}\|w\|\big)
$$
即可，由[径向相位](../modular/pencil.md#局部相位的精确系数)作 Fourier 积分得到。因 $d<1$，第二项的加权平方可积。于是 $\mathcal K_0$ 约化 $R$，并且
$$
                    U_s h(R)=h(e^{-s}R)U_s
$$
按完整有界谱演算成立。特别 $R U_s=e^s U_s R$。$\mathcal Z$ 中初值都属于 $\operatorname{Dom}R$，由轨道几乎每刻在该域和前式即知。但本页没有要求每个初值都在 $E$。

## 在此子空间上闭合能量

设 $\lambda=2(1-d)>0$，取
$$
                      A[v]=\lambda\int_0^\infty
                                      e^{2ds}H[U_s v]\,ds
                                  \qquad(v\in\mathcal Z).           \tag{3}
$$
这是 $\mathcal K_0$ 中稠定可闭的非负形式。实际将右侧定义在 $\mathcal K_0$ 中所有有限积分输入上即为闭扩张，按时间逐点强收敛和 Fatou 即知。以下取 $\mathcal Z$ 上形式的闭包，记 $E_A=\operatorname{Dom}\sqrt A,\ V_A=E_A\cap\operatorname{Dom}R$。此域仍有 (3)，且
$$
        A[S_t v]=e^{-2t}A[v],\qquad
        A[U_s v]\le e^{-2ds}A[v] .                                 \tag{4}
$$
先在 $\mathcal Z$ 用交换和换元再闭合。$U_s,S_t$ 也在 $E_A$ 强连续，由原空间强连续、图弱收敛和零点范数上极限可知。

以下核对在 $A,H$ 两份图上都需要的局部化。对固定实光滑有界径向乘子 $h$，先取偶 Schwartz 函数、常数或两者之和，有
$$
   \sqrt{A[h(R)v]}\le C_h\big(\sqrt{A[v]}+\|v\|\big).
$$
由前节的不等式代入 (3) 即得；可直接将流动截断证明扩到偶 Schwartz 函数。具体先使 $h$ 在零附近恒值并截去远端，用一致斜率界及按原半径轴的一阶光滑逼近即可；乘子变化所需的 $H$ 图控制还可用
$h=\|h\|_\infty\cos(\arccos(h/\|h\|_\infty))$ 和相位界，$\arccos$ 的复合在有界二阶导数时为 Lipschitz。对趋于常数的差，可先以 $H$ 算子域输入用[切开式](../copy/harmonic.md#半径截断的基本式)得到图收敛，再用一致图上界推广。尤其 $\chi(R/n)$ 在 $E_A$ 强趋恒等，其中 $\chi$ 光滑偶紧支、零附近为一，因按 (3) 用支配收敛即可。$E_A$ 上 $e^{-uQ}$ 对 $u$ 在有界非负段一致有界，在零点强连续。上述结论也可先只对紧支光滑的 $Q$ 函数作：在轨道弱导数中使用此类函数时，混合交换式在零端成立，因对 $R$ 的导数在那里为零。远端再以固定轮廓的 $\chi(R/n)$ 撤去。

$\mathcal Z$ 在 $V_A$ 中图稠密。对 $v\in V_A$ 先作半径截断以控制 $R$，再将 $E_A$ 图逼近乘共同的稍大截断即得。$v\in V_A$ 时，
$$
        U_\cdot v\in L^2_{\rm loc}([0,\infty);V),\qquad
   \partial_s\langle \xi,U_s v\rangle=iL(\xi,U_s v)
                                          \quad(\xi\in V).          \tag{5}
$$
确实按 $V_A$ 逼近时，$L^2(E)$ 的差由 (3) 和等距性控制，半径部分由 $R U_s=e^s U_s R$ 控制。于是 (5) 在分布中传到极限。这一式允许第一槽 $\xi$ 在整个实际空间，完全不要求 $\xi\in\mathcal K_0$。

## 参照能量的一次项

对有界半径支撑的 $v,w$，用 (3) 中每个 $H$ 的相位公式。由 $2d-2=-\lambda$，得到
$$
 \begin{aligned}
       A[e^{-iuQ}v]&=A[v]+u L_A[v]+u^2Q[v],\\
       L_A(w,v)&=\lambda\int_0^\infty
                      e^{-\lambda s}L(U_s w,U_s v)\,ds .
 \end{aligned}                                                      \tag{6}
$$
确实在 $s$ 时刻的相位系数为 $u e^{-2s}$，二次项的半径矩再乘 $e^{2s}$。相位系数的极化及 Cauchy 保证积分收敛，也可先在 $\mathcal Z$ 上对单个相位用流动乘子证明。非负性给 $|L_A[v]|\le2\sqrt{A[v]Q[v]}$，截断后延拓到 $V_A$。径向切开式也相同，每个 $H$ 中的导数平方付 $e^{-2s}$，按 (3) 的权恰积为一。由此对斜率至多一的两端常值光滑实函数 $F$，
$$
         \Re A(e^{-uF(R)}v,e^{uF(R)}v)
                                  \ge A[v]-u^2\|v\|^2/4 .
$$
按[热核到余弦](../action/radial.md#热核的支撑结论)，$\cos(t\sqrt A)$ 在半径上的传播宽度至多 $|t|/2$。

对 $v,w\in V_A$ 有
$$
       \partial_t\langle w,U_t v\rangle=i L_A(w,U_t v).             \tag{7}
$$
事实上对于每个 $s$，
$\langle w,U_t v\rangle=\langle U_s w,U_{s+t}v\rangle$。
对几乎每个 $s$，右边第一槽在 $V$，可在 $t$ 上用 (5)。乘 $\lambda e^{-\lambda s}$ 积分，得 (7) 的分布式，换序由 (3)、半径伸缩及 $L$ 的形式界保证。具体在紧 $t$ 段，$\int e^{(2d-1)s}\sqrt{H[U_s w]}\,ds$ 有限，按 Cauchy 后第二因子只须 $\int e^{-2(1-d)s}ds<\infty$，另一槽同理。因 $U_t$ 在 $V_A$ 强连续，(7) 也可在零点取右导数。由 (4)、(7) 得
$$
                     \Im L_A(Av,v)\ge d A[v]
$$
在有界半径支撑的 $\operatorname{Dom} A^2$ 向量上成立，取 $w=Av$ 比较 $A[U_t v]-A[v]$ 与 $2\Re\langle Av,(U_t-1)v\rangle$ 即得。至此所有单侧低谱论证都只在 $A$ 中进行。

## 磁点沿时间平均

沿用[时间平均标签](../weakform/label.md)的方法。由于 $E_A$ 未必包含于 $E$，不能直接将 $\gamma$ 限制到 $E_A$。对任意实 $f\in C_c^\infty(0,\infty)$ 取
$$
             \ell_f(v)=\int_0^\infty f(s)
                                 \langle\gamma,U_s v\rangle\,ds,
                                      \qquad v\in E_A.              \tag{8}
$$
这是连续线性泛函，记所表示的对偶向量为 $\gamma_f$。用到 (3) 保证的几乎处处 $U_s v\in E$ 及 $\gamma\in E^*$。由 $S_t\gamma=e^{dt}\gamma$、$S_t U_s=U_s S_t$ 及 $e^{-uQ}\gamma=\gamma$，
$$
             \ell_f(S_t v)=e^{-dt}\ell_f(v),\qquad
             \ell_f(e^{-uQ}v)=\ell_f(v)\quad(u\ge0).
$$
$\gamma_f$ 也只支在 $R=0$，由 $U_s$ 的半径交织和实际磁迹支撑即得。以第一式优化伸缩，有
$$
           |\ell_f(v)|\le C_f\|v\|^{1-d} A[v]^{d/2}.                \tag{9}
$$
特别它消去 $\ker A$。

若 $\gamma_f\ne0$，以 $\gamma_f$ 在 $\mathcal K_0$ 中使用[参照质量重建](rebuild.md#同一枚标签的质量谱)。说明其输入。由 (4)、(6)–(7) 及余弦传播，$A$ 满足[单侧低谱定理](../copy/harmonic.md#结论)的条件。对 $0\le l<d$，$\eta=\mathbf1_{[0,l]}(A+Q)\eta$，有
$$
     \|e^{uQ}\eta\|\le C_l(1-u)^{-l/2}\|\eta\|,\qquad
     A[e^{uQ}\eta]\le C_l(1-u)^{1-l}\|\eta\|^2\qquad(u\uparrow1).
$$
于是用 (9) 及 (8) 的半径不变性得到 $\ell_f(\eta)=0$。这就给所重建磁迹的 $[0,d)$ 谱为零。M32 从[同阈值谱序](rebuild.md#有限传播给整个一次半径谱序)到[参照高斯取等](rebuild.md#参照高斯必须取等)仅用物理齐性、$R=0$ 支撑、该低谱结论及有限传播，未用 $A,H$ 比较。因而
$$
             w_t=e^{-tA}\gamma_f
$$
在 $A$ 的一次空间中是半径的精确高斯，$R$ 在此空间交织一次半径。

## 精确高斯在两种伸缩中相同

对这些 $w_t$，
$$
             U_s w_t=S_s w_t=e^{ds}w_{e^{2s}t}\quad(s\ge0).         \tag{10}
$$
第二式由物理齐性。对第一式，在重建的一次空间中 $A$ 是 Bessel 动能的四分之一，$Q$ 就是半径平方。该空间约化二者，故 $iL_A$ 在 $w_t$ 上的弱作用是 $-(r\partial_r+d)$，可直接用一次高斯和微分式计算。于是 $\partial_s S_s w_t=i L_A S_s w_t$ 按 $V_A$ 测试成立。用 $S_s w_t$ 与 (7) 的 $U_s w_t$ 同时配对，导数为零，由两者等距得 (10)。

(3) 与 (10) 保证 $w_t\in E$。确实对几乎处处 $s$ 有 $S_s w_t\in E$，而 $S_s$ 双向保持 $E$。还得到 $H[w_t]=A[w_t]$，在 (3) 中用 $e^{-2s}$ 即可。故
$$
       \ell_f(w_t)=m_f\langle\gamma,w_t\rangle,\qquad
                   m_f=\int_0^\infty f(s)e^{-ds}\,ds .
$$
若 $m_f=0$，$\gamma_f$ 只能为零，否则左端等于 $\|e^{-tA/2}\gamma_f\|^2>0$。由线性性存在同一个泛函 $\ell_*$ 使 $\ell_f=m_f\ell_*$。

对每个 $v\in V\cap V_A$，还有
$$
                       \ell_*(v)=\langle\gamma,v\rangle .           \tag{11}
$$
事实上由 (5) 用 $v$ 作第一槽，等距性给
$$
     \|U_s v-v\|^2
       \le 2\int_0^s |L(v,U_r v)|\,dr = O_v(s^{1/2}).
$$
取非负 $f_\epsilon$ 支在 $[\epsilon,2\epsilon]$，积分一且上盖 $C/\epsilon$。按[实际磁迹插值](orbit.md#用磁迹看预解向量)及 (3)，
$$
 \begin{aligned}
  |\ell_{f_\epsilon}(v)-\langle\gamma,v\rangle|
    &\le C_v\,\epsilon^{(1-d)/4}
             \left(\epsilon^{-1}
                  \int_0^{2\epsilon} H[U_s v-v]\,ds\right)^{d/2}\\
    &\le C'_v\,\epsilon^{(1-3d)/4}\longrightarrow0 .
 \end{aligned}
$$
因 $m_{f_\epsilon}\to1$ 就有 (11)。特别 $g\in V\cap V_A$，其磁迹严格正，故 $\ell_*\ne0$。以下 $w_t$ 固定用一份 $m_f=1$ 的 $\gamma_f$，即与 $\ell_*$ 对应的对偶向量。

## 只在高斯一侧比较两份一次项

令 $\xi\in V\cap V_A$。由 (10) 及 $w_t\in E$，轨道 $U_s w_t$ 在实际 $V$ 中连续。$R$ 项由伸缩成立。$E$ 项由物理伸缩的图连续性成立。因此 (5) 用右端连续性可在 $s=0$ 取右导数，与 (7) 比较得
$$
                         L(\xi,w_t)=L_A(\xi,w_t).
$$
没有声称两形式在全部共同域相同。设 $D=A-H$，仅对两个共同域向量作配对。取第一槽使 $Q\xi$ 也在两形式域，便有
$$
                         D(Q\xi,w_t)=D(\xi,Q w_t).                 \tag{12}
$$
这里 $Qw_t$ 在两形式域内，因 $w_s=(t/s)^d e^{-(1/s-1/t)Q}w_t$ 对 $s<t$ 成立，可从略大的时间乘高斯得到 $Qw_s$。两份 $L$ 的交换子公式可先作共同半径截断，再在两种图范数中撤去。

对 $r>0$，$g_r$ 仍属 $V\cap V_A$，由 $g=g_1$ 与物理伸缩得到。固定 $0<s<t$，置 $q=1/s-1/t$。沿 $0<u<q$ 对
$$
                      D(e^{-uQ}g_r,e^{-(q-u)Q}w_t)
$$
求导。第二槽始终为常数乘另一枚正时间 $w$，故 (12) 给导数为零。正指数衰减乘子可在两图中直接求导，端点由强连续性取得。于是
$$
   |D(g_r,w_s)|=(t/s)^d |D(e^{-qQ}g_r,w_t)|
                  \le C_{r,s}t^{(d-1)/2}\longrightarrow0 .
$$
用到两份第一槽图范数的一致上盖及 $H[w_t]=A[w_t]=C t^{-1-d}$。故 $H(g_r,w_s)=\langle g_r,A w_s\rangle$。

## 两个初值都能在共同域读取

如[一枚热腿的混合配对](../copy/mixed.md#混合内积)，设 $B(r,s)=\langle g_r,w_s\rangle$，则
$$
           \partial_r B=-H(g_r,w_s)
                     =-\langle g_r,A w_s\rangle=\partial_s B .
$$
在 $r+s=t$ 上此量 $B$ 恒定。这里两条热轨道自身都在共同域，故两端可如下读取。

* $r\downarrow0$ 时 $g_r\to\gamma$ 于 $E^*$，$w_{t-r}\to w_t$ 于 $E$，由 (10) 的伸缩。极限是 $\langle\gamma,w_t\rangle=\ell_*(w_t)$。
* $s\downarrow0$ 时 $w_s\to\gamma_f$ 于 $E_A^*$，$g_{t-s}\to g_t$ 于 $E_A$，由 (4) 的伸缩。极限是 $\overline{\ell_*(g_t)}=\langle g_t,\gamma\rangle$。

两端的等式都用了 (11)。因而
$$
               \langle g_s,w_s\rangle=\|g_s\|^2=\|w_s\|^2 ,
$$
即 $w_s=g_s$。实际的一次高斯遂有相同的精确半径二次矩，由[高斯取等的谱序推论](../copy/oscillator.md#高斯向量和半径误差)得到全部磁矩共形。

若从第三项直接开始，也能确认每个 $D_T[g]$ 有限。用[两轨道配对 (7)](../weakform/outward.md#流动截断的配对)于 $z$ 和 $F_b(\cdot)g$，$b>0$，再展开终点差的平方，得
$$
    \int_0^T e^s H[F_b(s)g]\,ds
      \le \int_0^T e^s\Re H(z(s),F_b(s)g)\,ds
      \le \left(\int_0^T e^s H[z(s)]\,ds
                  \int_0^T e^s H[F_b(s)g]\,ds\right)^{1/2}.
$$
故热损失有界，强极限按唯一性为 $z$。由 $U_s g=S_s g$ 及[热终点和轨道积分的等式](../weakform/outward.md#等距半群与平均能量取等)，反过来只要前述证明得到取等，必有 $D_T[g]=(1-e^{-T})H[g]$。未用这个精确系数作为输入。
