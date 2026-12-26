# 在若干光面读数的小开盒中传递能量界

**研究推导，待复核。** 采用[光向复制](pair.md)的 W、$p,H,\mu,Q,D$。实函数 $f_j$ 取有限张光滑紧支表。令
$$
              z=(p,\sqrt Q,P_{f_1},\ldots,P_{f_m}) .
$$
各统计量在同一光面谱上。以下对有界开长方体 $O$ 及其内紧长方体 $K$，要求 $p$ 坐标的闭区间远离零。向量支在某集合内指 $z$ 在其上有相应谱支撑。

## 局部检验

给定一份单位向量 $\xi\in\operatorname{Dom}H\cap\operatorname{Dom}D$，支在 $O$ 内。用以下三个实数作检验，
$$
     e(\xi)=\|H^{1/2}\xi\|,\qquad d(\xi)=\|D\xi\|,\qquad
     a(\xi)=\langle\xi,D\xi\rangle-2\Im\langle H\xi,Q\xi\rangle .     \tag{1}
$$
最后一项正是物理伸缩与[抛物线能量一次项](../modular/oscillator.md#差算子的交换子界)的差，内积第二槽线性。假设在所有这样的 $\xi$ 上有某一条关于 $(e,d,a)$ 的闭条件，例如
$$
                          |a|\le F(1+e+d)
$$
且 $F$ 连续。则同一条件适用于任意有限张量积中、支在 $K$ 内的所有同类向量。这里 $p,H,P_f,Q,D$ 都按各份求和，$\sqrt Q$ 在求和后开方。没有改变测试常数。关键在于将局部支撑保留到两枚无界算子都能作用时。

## 热传播

在 $p\le b$ 的带内，$L=P_f$ 有如下传播控制，
$$
  \boxed{\quad
    \mathbf1_{[r,\infty)}(L)\cos(t\sqrt H)\mathbf1_{(-\infty,q]}(L)=0
           \quad\text{若 }r-q>|t|\sqrt b\,\|f'\|_\infty/2 .
       \quad}                                                       \tag{2}
$$
用[光面热比较 (1)](../action/cost.md#一个二次代价)。令 $\lambda>0$，因
$$
           (\lambda f)_s\ge\lambda f-s\lambda^2\|f'\|_\infty^2/4 ,
$$
有 $\|e^{\lambda P_f} e^{-sH}e^{-\lambda P_f}\|
       \le e^{s b\lambda^2\|f'\|_\infty^2/4}$。在两端投影并优化 $\lambda$，得到 $e^{-(r-q)^2/(s b\|f'\|_\infty^2)}$ 的上界。导数恒零时为常数统计量，直接用 $p$ 与 $H$ 的交换。用[热核到余弦](../action/radial.md#热核的支撑结论)即得 (2)。伴随给另一个方向。对 $\sqrt Q$，同一式的速度为 $1/2$，见[倒置振子](../modular/oscillator.md#根号的有限传播)。

因此取实偶 Schwartz 函数 $F$，Fourier 变换光滑紧支且 $F(0)=1$，$F(\epsilon\sqrt H)$ 只让每一坐标的支撑扩大 $C\epsilon$。$p$ 本身不动。施以 $G_t$ 时 $\sqrt Q$ 变成 $e^t\sqrt Q$，$P_f$ 变成 $P_{f(e^t\cdot)}$，这是 $G_{-t}(\cdot)G_t$ 的作用。因 $f$ 光滑紧支，$p$ 有界，每一坐标的改变在当前有界盒内一致趋零。

## 保持传播范围的平滑

取实 $\chi\in C_c^\infty(O)$，在 $K$ 邻域等于一。令 $g_\delta$ 为光滑紧支非负的近似恒等核，积分为一，支在 $(-\delta,\delta)$。令
$$
         M_{\epsilon,\delta}
              =\left(\int g_\delta(t)G_t\,dt\right)
                              F(\epsilon\sqrt H)\chi(z).
$$
对充分小的 $\epsilon,\delta>0$，其像支在 $O$ 中，其上的 $Q$ 有界。对 $D$ 的作用移至 $g_\delta$ 的导数，对 $H$ 的作用则用 $G_{-t}HG_t=e^{-2t}H$，
$$
       H M_{\epsilon,\delta}
          =\left(\int e^{-2t}g_\delta(t)G_t\,dt\right)
                                     H F(\epsilon\sqrt H)\chi(z).
$$
故 $M_{\epsilon,\delta},D M_{\epsilon,\delta},H M_{\epsilon,\delta}$ 都是[复制 (1)](pair.md#有界连续函数)允许的有界算子词。$Q M_{\epsilon,\delta}$ 可在左端乘截断到充分大常数的连续 $Q$ 函数同样书写。一份以及任何有限张量积上有同一支撑结论。后者也可以只用复制，例如在 $M_{\epsilon,\delta}$ 左边用连续函数测 $O$ 内的一个略小闭盒之外的读数。

取两份张量中的任意向量 $\zeta$，以 $(\xi_l)$ 代表 $J\zeta$。对 $M_{\epsilon,\delta}\xi_l$ 归一后使用 (1) 的闭条件。先设 $M_{\epsilon,\delta}^{\rm sum}\zeta\ne0$，其中上标代表按张量和作的同一函数与同次序乘积。刚才的四种向量列都有所需交织，故对应矩阵元逐个收敛，闭条件即传到归一后的 $M_{\epsilon,\delta}^{\rm sum}\zeta$。再让 $\zeta$ 取为所需的单位测试，支在 $K$ 内，属于 $H,D$ 张量和的算子域。先令 $\epsilon\downarrow0$，$F(\epsilon\sqrt H)$ 在 $H$ 图范数趋于恒等，$D$ 的作用仍由 $g_\delta$ 的导数控制。再令 $\delta\downarrow0$，$G_t$ 在 $D,H$ 的共同图范数强连续，前式及 $G_t$ 与 $D$ 交换即给。整个过程中 $Q$ 都可用同一截断，且在足够靠后的步骤归一化分母非零。这样得到原检验。对多份也可沿[有限次嵌套](pair.md#有界连续函数)逐次作，或在 $K,O$ 间预先再放有限层开盒逐步传递。

同样的平滑还说明，若某一内盒的联合谱投影非零，可在稍大的开盒内找到同时属于 $\operatorname{Dom}H,\operatorname{Dom}D$ 的单位向量。只须对一个非零投影向量作上述平滑，在原范数按两次极限逼近。
