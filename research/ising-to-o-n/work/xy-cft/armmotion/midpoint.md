# 同一局域代数上两态的模中线一阶比较

**研究推导，待复核。** 一个相对步的局部估计。对同一局域量子代数的两份态，只按标准正锥向量的距离计费。模中线配对任意固定阶时间导数都可保留距离的整一次幂。允许非有界探针。此处要求两侧的探针对应同一代数上的同一元。未从磁场律的弱距离推出这个相对距离。

## 结论

取标准形式 $(M,\mathcal H,J,\mathcal P)$。令 $\xi_i\in\mathcal P$ 为两份忠实正规态的单位向量，$\Delta_i$ 相应的模算子，$\sigma_i^t=\operatorname{Ad}\Delta_i^{it}$。记
$$
 \delta=\xi_1-\xi_0,\quad d=\|\delta\|,\quad
 F_i(t)=\langle A\xi_i,\Delta_i^{1/2+it}B\xi_i\rangle .
$$
$A,B$ 是同一份 $M$ 从属的自伴算子，在两态下都有任意固定阶绝对矩。只另要求 $\xi_0$ 侧的 $B\xi_0$ 和 $\xi_1$ 侧的 $A\xi_1$ 分别对 $\log\Delta_0,\log\Delta_1$ 光滑。可交换两侧的选择。则在任意紧 $t$ 区间上，对每个整数 $j\ge0$，
$$
       \boxed{\qquad |F_1^{(j)}(t)-F_0^{(j)}(t)|\le C_j d.\qquad}     \tag{1}
$$
只用有限多个上述矩上界。第零阶仅须两侧的四阶物理矩。对有界 $A,B$，第零阶常数可取 $C(1+|t|)\|A\|\|B\|$，不需要模矩。实部、虚部分开即可用于非自伴有界探针及有同一实虚分解的探针。对原格有限因子，$d$ 正是 $\|\sqrt{\rho_1}-\sqrt{\rho_0}\|_{\rm HS}$，$F_i(t)$ 在 $t=0$ 是[圆盘的交错迹](../aperture/site.md#极限与判据)。

还有一份显式两端展开。记 $R=\Delta_{\xi_1|\xi_0}$ 为相对模算子，令
$$
   w=\frac{2\sqrt R}{1+\sqrt R}\xi_0,\qquad
   e_i=\xi_i-w,\qquad v_t=(R^{it}-1)w,\qquad j(B)=JBJ .
$$
在下式中 $\mathcal C_i(t)$ 是向量，
$$
   \mathcal C_1(t)=\sigma_1^{-t}(A)j(B)\xi_1,\qquad
   \mathcal C_0(t)=A j(\sigma_0^t B)\xi_0 .
$$
则任意 $\epsilon>0$、任意固定阶 $k\ge0$，
$$
 \begin{aligned}
       L(t)&=2\Re\big(
                  \langle e_1,\mathcal C_1(t)\rangle
                  -\langle e_0,\mathcal C_0(t)\rangle
                  +\langle v_t,\mathcal C_0(t)\rangle\big),\\
   \boxed{\quad
       \partial_t^k(F_1-F_0-L)(t)=O_{k,\epsilon}(d^{2-\epsilon}) .
           \quad}                                                   \tag{2}
 \end{aligned}
$$
三个系数 $e_1,e_0,v_t$ 都是 $\delta$ 经过有界谱乘子所得，谱乘子使用两侧的相对模算子，尚未把它们取成只依赖基态的导数。

## 用同一份中间向量

标准形式给出
$$
    R^{1/2}\xi_0=\xi_1,\qquad
    \operatorname{Ad}R^{it}(X j(Y))
                      =\sigma_1^t(X) j(\sigma_0^t(Y))\quad (X,Y\in M).
                                                                    \tag{3}
$$
可在 $M\bar\otimes M_2$ 的标准形式中直接读出。取正锥向量 $\xi_1\otimes E_{11}+\xi_0\otimes E_{00}$，两个对角部分各为用矩阵单位切出的正锥向量。它循环分离，模共轭为 $J\otimes *$。Tomita 图按四块计算，$10$ 块到 $01$ 块正是 $X\xi_0\mapsto X^*\xi_1$，两对角块为原模作用。将平方根作用于 $10$ 块的 $\xi_0$ 即得第一式。左右两个对角投影由模群固定，两只角上的自同构由各自对角块上的忠实作用确定，故在 $10$ 块给第二式。有限因子中 $R$ 即左乘 $\rho_1$、右乘 $\rho_0^{-1}$。

由谱演算，
$$
        e_1=\frac{\sqrt R}{1+\sqrt R}\delta,\qquad
        e_0=-\frac{1}{1+\sqrt R}\delta,\qquad
        v_t=\frac{2\sqrt R(R^{it}-1)}{R-1}\delta .
$$
最后一项在谱值一处连续补值。于是
$$
   \|e_i\|\le d,\qquad
   \|v_t\|\le 2|t|d,\qquad
   \|\partial_t^m v_t\|\le C_m d\quad (m\ge1).                       \tag{4}
$$
关键为 $y^m/\sinh(y/2)$ 有界，$m\ge1$。这一步避开了要求 $\xi_i$ 自己有相对模对数矩。

先取有界探针，以 $C_i(t)$ 表定义 $\mathcal C_i(t)$ 的自伴算子。由 $S_i=J\Delta_i^{1/2}$ 及 $\Delta_i^{it}\xi_i=\xi_i$，有 $F_i(t)=\langle\xi_i,C_i(t)\xi_i\rangle$。而 (3) 给
$$
           \langle w,C_1(t)w\rangle
                    =\langle w+v_t,C_0(t)(w+v_t)\rangle .
$$
第一侧在 $\xi_1$ 展开，第二侧在 $\xi_0$ 展开，立刻得到
$$
 \begin{aligned}
 F_1-F_0-L
    &=\langle v_t-e_0,C_0(t)(v_t-e_0)\rangle
                            -\langle e_1,C_1(t)e_1\rangle,\\
 |F_1-F_0-L|&\le C(1+t^2)\|A\|\|B\|d^2 .                          \tag{5}
 \end{aligned}
$$
最粗的第零阶界直接用中间向量的等式，两侧各一阶作差即可。上式本身只在有界截断时使用。

## 末端的物理矩

先注意 $A\xi_i\in\operatorname{Dom}\Delta_i^{1/2}$，且 $\|\Delta_i^{1/2} A\xi_i\|=\|A\xi_i\|$。由有界自伴截断和闭图即得，$B$ 也同样。因此 $F_i$ 在 $|\Im t|<1/2$ 有解析延拓，闭带范数至多 $\|A\xi_i\|\|B\xi_i\|$。用谱积分，在实参数时可把 $\Delta_i^{1/4}$ 分到两侧。任意固定阶导数在实轴一致有界。

对 $A,B$ 取绝对谱值至多 $M_0\ge1$ 的截断，记作 $A^{[M_0]},B^{[M_0]}$。由任意高矩，所失的 $F_i$ 及其定阶导数为 $O_N(M_0^{-N})$，对任意固定 $N$。对 $\mathcal C_i$ 的向量误差，在实轴有同一界。确实对强对易的自伴 $X,j(Y)$，有
$$
       \|Xj(Y)\xi_i\|^2
             \le\|X^2\xi_i\|\,\|Y^2\xi_i\|.
$$
取 $X,Y$ 为相应截断或尾，且各自的模变换不改变本态下的谱矩。仅有四阶物理矩时，改在 $M_0=d^{-1/2}$ 截断，$F_i$ 的尾用
$$
     |\langle A_{\rm tail}\xi_i,j(\sigma_i^t B)\xi_i\rangle|
       \le \||A_{\rm tail}|^{4/3}\|_{L^1(\xi_i)}^{3/4}
                                         \,\|B\|_{L^4(\xi_i)}
       \le C M_0^{-2}
$$
及另一端的对称估计，$L^p$ 在这里是单个自伴元谱分布的矩。于是 (4)、(5) 给第零阶的 (1)。

为控制 $\partial_t^m\mathcal C_0$，只按 $A$ 的绝对谱值分成初段 $|A|\le1$ 及二进段 $A_l$，$2^l<|A|\le 2^{l+1}$。后者满足
$$
 \begin{aligned}
    \sup_t\|A_l j(\sigma_0^t B)\xi_0\|&\le C_N 2^{-Nl},\\
    \sup_t\|\partial_t^r(A_l j(\sigma_0^t B)\xi_0)\|
       &\le 2^{l+1}\|(\log\Delta_0)^r B\xi_0\| .
 \end{aligned}
$$
次式因为 $j(\sigma_0^t B)\xi_0=\Delta_0^{it}J B\xi_0$。两界之间可用实有限差分插值。以 $0<m<r$ 为例，步长 $b$ 的 $r$ 个固定节点差分给出 $m$ 阶导数上界
$$
              C_{m,r}(b^{-m}\sup\|f\|+b^{r-m}\sup\|f^{(r)}\|) .
$$
取 $b=2^{-2l},r=m+1,N>2m+1$ 即可求和。故 $\mathcal C_0$ 各定阶导数一致有界，$\mathcal C_1$ 交换两侧同证。由 (4) 得 $L^{(m)}=O_m(d)$。

## 从有界余项转到任意固定阶

现在设 $0<d<1$。在 (5) 取 $M_0=d^{-\alpha}$，$\alpha>0$ 可任意小，再以足够高的固定物理矩撤去截断，得实轴任意紧区间上 $|F_1-F_0-L|\le C_\alpha d^{2-2\alpha}$。要控制 $k$ 阶导数，已知余项的每个固定高阶导数有共同常数。于稍大的紧区间用同一有限差分界，取 $b=d^{(2-2\alpha)/r}$，得
$$
           O_{k,r,\alpha}(d^{(2-2\alpha)(1-k/r)}).
$$
先取 $\alpha$ 小，再取 $r$ 大，即得 (2) 与 (1)。所有用到的物理矩和模矩阶数只依赖所求精度及阶数。若 $d=0$ 则两个标准向量相同，若 $d\ge1$ 用定阶的直接上界即可。

在三维 XY 的每个磁聚点上，用[双时向估计](heat.md#直到实轴)可从双锥中有余量的磁窗得到所需的谱矩。若读数本身有界并且 $A\Omega,A^*\Omega$ 在一只较小盘图内，也可先作局部实时间光滑平均。这里的结论仅在有共同代数和相应态距离上盖时适用于比较两份实际磁场。
## 在固定基态的真正一阶项

令 $\xi_0,\xi_1$ 同时趋于同一忠实标准向量 $\xi$，两侧上节的矩界一致。取同一对 $A,B$，写 $\Delta,\sigma$ 为 $\xi$ 的模数据。则在任意紧参数区间上，任意固定 $k$，
$$
  \boxed{\begin{aligned}
    G_t&=\frac{\Delta^{1/2-it}-1}{\sqrt\Delta-1}
                                    A j(\sigma^t B)\xi,\\
    \partial_t^k(F_1-F_0)
       &= 2\Re\langle\delta,\partial_t^k G_t\rangle+o(d).
  \end{aligned}}                                                    \tag{6}
$$
谱商在一处补为 $1-2it$。这里用整个向量函数的导数。即使表面上的乘子求导产生无界项，也不单独作用在未验证的域上。

确实 $R,\Delta_i$ 的预解式强收敛到 $\Delta$ 的预解式。为说明这一点，在 $M\bar\otimes M_2$ 上取 (3) 所用向量；它们趋于循环分离向量。对任何有界元，真空及伴随真空的两槽图向量收敛。在对易代数作同样比较，给伴随图核心的逼近。后一图经两槽互换及变号就是原图的正交补，故两份图投影强收敛，压回首槽即得预解式。有限或无穷端没有极限谱质量，因为 $\Delta$ 正且核为零。于是谱值 $(0,\infty)$ 上的有界连续乘子均强收敛，带 $t$ 时只要谱的每个紧子区间上一致连续且整体一致有界，结论在紧 $t$ 区间上一致。

对有界 $A,B$，两份向量函数 $\mathcal C_i$ 趋于各自在 $\xi$ 下的向量函数。对一般 $A,B$ 先作谱截断，前节估计一致撤去。其各定阶导数也强收敛，由前节的一致高阶导数界和有限差分。于是将 (2) 的每项写成与 $\delta$ 的配对后，式 (4) 的有界谱乘子及其导数都可换成基态上的值，所失 $o(d)$。用
$$
        \sigma^{-t}(A)j(B)\xi=\Delta^{-it} A j(\sigma^t B)\xi
$$
先在零阶合并乘子，得到
$$
 \frac{\sqrt\Delta}{1+\sqrt\Delta}\Delta^{-it}
      +\frac1{1+\sqrt\Delta}
      +\frac{2\sqrt\Delta(\Delta^{-it}-1)}{\Delta-1}
            =\frac{\Delta^{1/2-it}-1}{\sqrt\Delta-1}.
$$
导数在合并前取，故 (6) 成立。这是对**两份**趋近基态的输入的相对估计，误差单位为两输入之间的距离。对固定基态的弱收敛割线 $\delta/d$，所有这些局域中线测试归一后的极限都只读同一根割线。
