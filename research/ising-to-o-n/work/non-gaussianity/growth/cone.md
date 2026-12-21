# 在一列普通增长纪录上使用锥势，允许连续过程被杀死

**研究推导，待复核。** 三维临界自由 XY，取 W，允许有纯接触子列。用[两种区间](budget.md)的长段，以 $s$ 表起始尺度，$k$ 固定，$s\to\infty$，此前选入的区间数也趋于无穷。只要求 $X_l/X_s\le 2^p(l/s)^p$ 于 $1\le l\le s$，其中 $p=1+\eta$。仍用[入盒测度](stop.md) $\mathbb Q_i,\mathbb M_i$，真实终点在 $D_C$ 内求和。$m_s=s^3 b_s$，$T$ 只计主层入步以后的绝对时间，以 $m_s$ 定标后记为 $\mathcal T$。当前几何只用 $C$ 及其固定加厚内的窗口。

给定 $0<\xi<1/4$，有 $c>0,V<\infty$，使每个固定二进比例 $0<r<1/4$ 均满足
$$
 \boxed{\quad
   \limsup_s
      \frac{\displaystyle\int_{\{b\in C+Q_s\}}
         \exp\!\left(-V\sum_{rs\le d\le s}
                          \frac{X_s\,T_{Y_d}}{m_s X_d}\right)
                                             d\mathbb M_i}
            {r^{-\xi}\sqrt{X_{rs}/X_s}}\le C_\xi ,
 \quad}                                                               \tag{1}
$$
其中 $d$ 取二进长度，
$$
         Y_d=\{y:d\le|y-b|_2<2d,\quad e_C\cdot(y-b)>c d\}.
$$
$e_C$ 为到达时已知的任一单位方向。常数不依赖 $k$ 和 $r$，但格距极限在各参数固定后取。注意换成了按**盒和之比**的时间单位，不使用每个 $d$ 的未平滑二荷轴值。

## 在当前尺度读连续时间

取共同聚点，按 $g_s$ 归一的磁核为 $G$，按 $b_s^2$ 归一的二荷核为 $K_2$，链系数 $\alpha$。由[单列固定倍率的终点补偿](../radius/local.md)，只须给出该页内区探针的恢复，即可得到[有序时间律 (1)](../height/chain.md)。这里各主层不一定等比，所需的探针恢复正是[向上取已选区间](stop.md#长段开始时的局部恢复)的结论。该页证明中恢复以后只在当前图上使用固定完整倍率下的估计，故允许区间之间有任意大空档。特别，对以终点为中心平移的任一连续非负紧支时间势，可以按[首标记 (4)](../height/chain.md#可用的移动时间势)读出极限，以下另说明常数杀死项。

由[单列合格性](../ratio/record.md)及[宽指数磁链](../branch/range.md)，可用 $G(t)\lesssim t^{-(3-p)}$ 于 $0<t\le1$，且
$$
              G(1)=1,\qquad K_2(1)=1,\qquad
             2\alpha^2G^2\le K_2\le4\alpha^2G^2.
$$
在当前尺度没有接触质量，紧支条件无须排除其它列有接触质量。写
$$
 \widehat G(q)=\phi(|q|_2^2),\quad
           \psi(x)=1/(\alpha\phi(x)),\qquad
                      \Phi(t)=1/\psi(t^{-2}).
$$
由[质量谱 (3)–(4)](../spectrum/rank.md#从格点轴谱到质量谱)，$G$ 是正 Yukawa 混合。逐质量在半径 $t$ 的球上积分，所得与 $\Phi(t)$ 可比；立方体只改变固定常数。于是对任意固定 $t>0$，
$$
 \boxed{\quad
       \Phi(1)\asymp1,\qquad
       \lim_s X_{\lfloor ts\rfloor}/X_s\asymp\Phi(t),\qquad
         (l/t)^2\le\Phi(l)/\Phi(t)\le1\quad(0<l\le t).
 \quad}                                                               \tag{2}
$$
第一式由 $X_s\asymp s^3g_s$ 及 $\alpha\asymp1$，后两项由质量积分和 Stieltjes 表示。这里不使用 $\Phi(t)\lesssim t^3G(t)$ 的全区间形式。

## 常数项与首个时间标记

写 $\kappa=\psi(0+)\ge0$。由[逆核表示](../spectrum/rank.md#逆核的正质量)保留常数项，$\psi_0=\psi-\kappa$ 是非负的一次项及 $x/(x+v)$ 的正混合。按[全空间构造](../passage/whole.md#时间律)取相应的各向同性过程 $Z$ 从零出发，独立于均值 $1/\kappa$ 的死亡时间 $\partial$，$\kappa=0$ 即永不死亡。$\psi_0$ 不恒为零，因为 $\phi$ 没有常数项。对未死时刻积分给出的势核为 $\alpha G$。

给定记号 $\omega$（包括 $e_C$），用平滑终点窗 $f$ 得到该页的平移响应 $H_f^\omega$，其局部各阶导数由[固定加厚响应 (2)](stop.md#统一的几何和输入)一致控制。取 $f\ge1$ 于终点胞的所用加厚内。对支于长度小于 $3/2$ 的非负连续势 $v$，记首个速率 $v(Z_t)$ 的响铃时刻为 $\tau$。极限为对 $\omega$ 积分以下量，
$$
                 H_f^\omega(0)-
            \mathbb E_0[H_f^\omega(Z_\tau);\ \tau<\partial].
                                                                      \tag{3}
$$
确实反向读最末端开始的标记，任一固定阶中，势核 $\alpha G$ 的乘积用独立增量及 $e^{-\kappa t}$ 给出，$t$ 是最后的时间。按[移动势公式的展开](../interior/maximum.md#随终点移动的势)求和即为 (3)。只在终点及可见标记位于局部观测区时使用，不需要把格点桥延拓到全部时间的概率极限。

## 比较到达和死亡

在[锥内时间势](../height/cone.md)中取同一个大常数 $B_0$，用该页 (3) 的连续势构造。该证明只需 (2) 中两个方向的**非严格**比例。记出球半径为 $D=B_0 l$，从任一 $|x|_2\le l$ 起步，$\sigma_D$ 为首次超过该半径的时间。置
$$
             \rho=\tau\wedge\partial\wedge\sigma_D .
$$
有原证明所需的两个界，
$$
   \mathbb E_x \rho\lesssim\sqrt{\Phi(l)\Phi(D)},\qquad
   \Pr_x\{\sigma_D=\rho,\ |Z_{\sigma_D}|\ge t\}
                 \lesssim\frac{\sqrt{\Phi(l)\Phi(D)}}{\Phi(t)}
                                                    \quad(t\ge D).  \tag{4}
$$
第二式的长度取欧氏范数。核实第一式在 $\kappa>0$ 时的每个改动。

* $\sup_{|y|_2\le D}\mathbb E_y(\sigma_D\wedge\partial)\lesssim\Phi(D)$，对死亡后取零的余弦用补偿鞅，补偿率为 $\psi(D^{-2})$。这也可直接用 $Z$ 的补偿鞅乘生存指示并加回常数速率。
* 对第一坐标超过 $3l$ 的时间 $\sigma$，仍可用均值为 $\Phi(D)$ 的独立指数时间 $\mathbf a$。在[最大值变换 (3)](../passage/record.md#指数时间内的最大值)中，$\lambda=1/\Phi(D)\ge\kappa$，故 $\lambda+\psi_0(l^{-2})\ge1/\Phi(l)$。仍有 $\Pr_x(\mathbf a<\sigma)\lesssim\sqrt{\Phi(l)/\Phi(D)}$。截去死亡以后的时间只减少此段的费用。
* $\sigma$ 以后在位移小于 $l$ 且未出界时，标记速率足够大。位移先超过 $l$ 的概率仍由未杀死余弦的停止公式给出，上界只需 $\psi_0\le\psi$。若需继续则用首项的均时估计。最后在 $\rho$ 对位移余弦同样停止，得到过冲上界。

从实际落点继续，取 $A(t)=t^{-\xi}\sqrt{\Phi(t)}$ 于 $t\le1$，以 $\sqrt{\Phi(1)}$ 延拓。由 (4)，在未标记未死的出球上，$A$ 的期望至多 $C B_0^{-\xi} A(l)$，同[不向上取整的过冲 (5)](../height/cone.md#不把落点向上取整到下一档)。故从零点、初始半径参数 $l=r$ 开始，停止于标记、死亡或半径超过 $1/B_0$ 的总时间 $S$ 满足
$$
       \mathbb E S+\Pr\{S<\tau\}
                  \lesssim_\xi r^{-\xi}\sqrt{\Phi(r)} .
$$
这里在每次跨过当前出球半径后才更新半径，死亡另付 $\Pr(S=\partial)\le\kappa\mathbb E S$，$\kappa\le1/\Phi(1)$。$S<\tau$ 的其它项按过冲级数估计。用未杀死过程对截断的光滑 $H_f^\omega$ 在 $S$ 的 Fourier 补偿估计（$\psi_0(x)\lesssim 1+x$），即得 (3) 至多同一上界。

最后在 $|z|_2\in[t,2t)$，$t=d/s$，所需连续势至多 $B_0^4/\Phi(t)$。由 (2)，选统一的 $V$ 使格点的 $V X_s/X_d$ 在所有固定后再取极限的档上覆盖它，$c$ 取小于 $1/B_0$。这就证明了 (1)。没有要求 $m_d$ 与 $m_s X_d/X_s$ 在所有内层双向可比。
