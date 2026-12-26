# 物质流的任意固定阶方向导数

**研究推导，待复核。** 固定[高动量定理](ultraviolet.md)的参数和真空，取任意有限支实键表 $w$。记 $a=a_h,\ g=g_h,\ l=\ell_h,\ s=5^{N-h}$。令 $\mathcal C_\infty v=d w$，$h_v$ 为[对应帐篷向量](vertex.md#两次极限下的面窗)。在连续空间取
$$
                 \mathcal A w=\operatorname{curl}(-\Delta)^{-1}h_v .
$$
该横向势不依赖 $v$ 在核空间的选择。它的旋度为 $\Pi_T h_v$，故[物质流 $K$](../diagonal/matter.md#横向场)在此窗定义良好。取细实角 $B=b_s(w)/\sqrt s$，即 $Q_s B=w/s$ 的纯 Maxwell 临界代表，按[两种高斯消元](vertex.md)的归一。

## 结论

在 $n$ 的细环面上先用正数 $m$ 定义
$$
       D_{s,n,m}(u)=
       \frac{\det_{\mathbb C}(\mathcal L+m^2)}
            {\det_{\mathbb C}(\nabla_{uB}^*\nabla_{uB}+m^2)} .
$$
令 $D_s^{(k)}(0)$ 表示其在 $0$ 的 $k$ 阶导数先取 $n\to\infty$、再取 $m\downarrow0$ 的值。则对每个固定整数 $k\ge0$，
$$
  \boxed{\quad
        i^k\mathbb E_t K(a^{-1}\mathcal A w(\cdot/a))^k
                  =\lim_{s\to\infty}D_s^{(k)}(0)+o_h(1).
         \quad}                                                    \tag{1}
$$
右侧的行列式极限见[自由联络公式](determinant.md)，$s$ 按五的幂取值。参数 $t$ 在固定紧段中、$w$ 取固定有限维空间中的紧集时误差一致。此处是**已取连续极限的物质流**，然后 $h\to\infty$。证明只处理零点的有限次方向导数，无须估计原有限体积在实有限角位移下的概率密度比。

## 先消去一个大高斯因子

用[纯角变分](probe.md#读数与结论)的 $I=I_s(w)$、$k_w=(w,H_s w)$。固定 $k$，在[另选的高层宽窗](window.md)中取 $K'$ 足够大，并用这一份新 `WW`。写 $U=gA$ 为实角表，$Z$ 为实际标量。将局部作用按纯 Maxwell 部分和余项拆开，
$$
     \mathcal V(Z,A)=\tfrac12(A,H_s A)+\mathcal R(Z,gA).
$$
只对增量使用此式。局部表在外部延零，误差可按[实增量比较 (4)](probe.md#局部平移恒等式)做到 $O(g^M)$，$M$ 任意预给。相同地将 $I$ 的面表截至半径 $C_M l$，固定阶矩误差为 $O(g^M)$。读数在未截断式与截断式之间可以通过真实面次高斯矩核对，不在非小角的配置上取树势的全局确定界。

对于 $|\lambda|\le g^2$，将局部键沿 $g\lambda w$ 改变，在积分中用
$I(A+\lambda w)=I(A)+\lambda k_w$，即有局部等式
$$
 \begin{aligned}
 \mathbb E\exp(\lambda I-\lambda^2 k_w/2)
    =\mathbb E
       \exp[-\mathcal R(Z,gA+g\lambda w)+\mathcal R(Z,gA)]
                     +O(g^M).                                     \tag{2}
 \end{aligned}
$$
两边可只积[键增量证明的较大事件](probe.md#局部平移恒等式)。对固定起点保持同一实代表，变元平移后，纯 Maxwell 的一次与二次变化恰好消去左边的显式指数。像集与原集之间的差仍在守卫例外内，左边小角读数有对数幂界。若用真实面恢复左边的导数，例外概率小于任意幂，按次高斯性即可。

具体取 $P_0=k+3$，在 $0,g^{P_0},\ldots,k g^{P_0}$ 比较函数值并取 $k$ 次向前差分。固定阶方向导数在较大事件内有对数幂界，因 $\mathcal R$ 中剩余经典项至少含两个 $g Z$，使 $g^{-2}$ 因子精确抵消。每个方向导数涉及局部总和，指数尾足够。故差分恢复导数的误差至多 $C_k g^{P_0}l^{C_k}$，(2) 的值误差至多付 $C_k g^{M-kP_0}$。取 $M>k(P_0+1)+2$，再除以 $g^k$ 均趋零。令 $u=g\lambda$，得到
$$
 \begin{aligned}
 \left.\partial_u^k\right|_0
         \mathbb E\exp\{u I/g-u^2 k_w/(2g^2)\}
      &=
 \mathbb E\left.\partial_u^k\right|_0
         \exp[-\mathcal R(Z,gA+u w)+\mathcal R(Z,gA)]
                     +o_h(1).
 \end{aligned}                                                      \tag{3}
$$
因此没有把高斯指数增长的实倾斜带过近似误差。左边在每个固定 $h$ 先令体积、$s$ 趋于无穷。由[面窗换算](vertex.md#两次极限下的面窗)及[整数物质流的正概率恒等式](../diagonal/matter.md#横向场)，得到 (1) 的左侧。确实该源的 $\operatorname{curl}/e$ 是 $a^{-3/2}\Pi_T h_v(\cdot/a)/g$。

## 剩余标量和真空作用

令 $E_s(u;Z)$ 为[粗标量二次式](vertex.md#标量常量方向)，$\mathcal W_h(u)$ 为相同方向的零标量 `WW` 总和。在 (3) 右侧只保留
$$
       -E_s(u;Z)+E_s(0;Z)-\mathcal W_h(u)+\mathcal W_h(0).
\tag{4}
$$
为见此，对 $1\le j\le k$ 的角方向导数，先在 $gZ$ 展开经典部分。没有常量的剩余角项；标量相位消去奇次项。二次项以后的误差至多 $C_k g^2 l^{C_k}$。二次系数内把 $gA$ 换成零只付 $C_k g l^{C_k}$，把经典负质量换成零由[同数据的解](../diagonal/vacuum.md#同一数据的两个解)及小球 Cauchy 只付 $O_k(a^2l^{C_k})$。单独的 $\mathcal W$ 中将 $(gZ,gA)$ 换成零也只付 $C_k g l^{C_k}$。这些估计对每个导数先在半径 $C_k' l$ 内求和，外部用单开关的指数尾控制。乘积法则只产生有限个固定次项和对数幂，故全部误差趋零。

现在可在 (4) 的指数导数中把 $Z$ 换成[自由粗复高斯](step.md#统一的零阶极限)。它用原正律的辅助变量，改变证明用的窗口后实际增广律未变。系数的绝对和至多固定对数幂，所以该页的正幂误差仍足够。

## 高阶纯角行列式

对任意固定 $1\le j\le k$ 有
$$
          \mathcal W_h^{(j)}(0)
             =\partial_u^j\log\det_{\mathbb C} K_s(u)|_0+o_h(1),
       \qquad
       K_s(u)=\nabla_{uB}^*\nabla_{uB}
                         +\alpha_s s^{-2}U_u^*P_s U_u .
\tag{5}
$$
误差可取正幂，允许乘固定对数幂。$j=1$ 时由电荷共轭两边为零。$j=2$ 时由[累计 Hessian](../current/hessian.md#结论)。以下说明该证明对更高阶所需的估计。

* 在每一步的辅助位移，令显式耦合从 $g_i$ 到零。各站密度差的 $j$ 阶实角导数，按[逐站小量与梯度消去](../current/hessian.md#逐站消去小耦合)取更高阶有限差分，在任意固定 $0<\eta<1$ 下仍有 $C_{\eta,j}g_i^{2-\eta}$ 乘至最远坐标的指数尾；每个槽都消去实梯度。具体用差分步长 $g_i^{\eta/(4j)}$，Taylor 阶数充分高，最后和原局部指数界插值。相对尺度 $\lambda=5^{h-(i-1)}$ 时，将[逐站扣除的梯度](../current/hessian.md#对全部细层求和)代入所有槽，总量至多 $C_{\eta,j,w} g_i^{2-\eta}\lambda^{2j-3}$。对 $j\ge2$ 可和。耦合零时每一步为截断高斯。
* 对高斯积分的 $j$ 阶对数导数，按分拆展开，至多 $j$ 个二次插入。各个固定阶的标签 Hessian 方向导数的矩阵元绝对和至多 $C_{k,w}\lambda^{-3}$，见[标签窗估计 (5)](../current/hessian.md#去掉高斯步的标签窗)；同一证明只多用小球内的固定阶 Cauchy。截断和完整高斯各次坐标矩的误差至多 $C_k e^{-c\ell_i^{16}}$，由[单坐标分部积分](step.md#阶数与余项)。乘 $\lambda^{-3j}$ 后逐级求和仍小于 $g_h$ 任意幂。因此可以撤去全部标签窗。由[树规范合并](../diagonal/tree.md#合并高斯消元)，任意纯角背景下的经典标签 Hessian 块对角，角块不见背景。合并后的标量块正好给 (5) 的行列式，暂有 $-4\kappa\epsilon^2I$。
* 为撤去该负质量，取 $G_\tau=(K_s(0)-\tau I)^{-1}$，$0\le\tau\le4\kappa\epsilon^2$，$D_i=K_s^{(i)}(0)$。有
  $$
     \|G_\tau^{1/2}D_iG_\tau^{1/2}\|\le C_{i,w},\qquad
     \|G_\tau^{1/2}D_iG_\tau\|_{\rm HS}\le C_{i,w}s,\qquad
     |\operatorname{Tr}G_\tau^2D_i|\le C_{i,w}s^2\ (i\ge2).
  $$
  对 $i=1$ 用[二阶证明的差分行估计](../current/hessian.md)及 $\|G_\tau^{1/2}\nabla^*\|\le C$，$\|G_\tau^{1/2}\|\le Cs$。对 $i\ge2$，各行绝对和至多 $C_{i,w}s^{-2}$ 乘到支撑粗祖先的指数尾：跳跃项至少含两份 $B$，软钉项本身有 $s^{-2}$，各树相位一致有界。$G_\tau$ 行平方和至多 $Cs$。故 $D_iG_\tau$ 的 Hilbert–Schmidt 范数至多 $C_{i,w}$，另两界由行和及 $G_\tau^2$ 的核界直接得。在 $\partial_u^j\operatorname{Tr}(K_s(u)-\tau I)^{-1}|_0$ 中，单插入用第三界；多插入对两端用第二界，内部用第一界，均为 $O_{j,w}(s^2)$。对 $\tau$ 积分只付 $O(a^2)$，得 (5)。

## 最后的复高斯积分

在 (4) 中代入 (5)，再合并自由粗标量的期望。按[复行列式的积分次序](vertex.md#复行列式)，先在有限格加 $m^2$ 作正质量调节，带钉行列式和 $Z$ 的 Schur 补高斯积分相乘，恰好得到 $D_{s,n,m}(u)$。每个固定 $s$，先送体积再令 $m\downarrow0$。各阶等式均为 (5) 左右的有限个导数及高斯矩的多项式。在带钉的一边由该页的局部核收敛可直接逐项取极限，未钉的一边的存在性随之得到。固定 $h$ 再送 $s\to\infty$，得 (1)。仅在前述两极限的比较误差内使用了 $h$ 趋于无穷。

参数为单侧真空时，先用可微点。式 (3) 的左侧在固定 $h$ 只涉及已知有限个磁通矩，故可直接过单侧极限，误差仍统一。
