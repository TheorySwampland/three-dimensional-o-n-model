# 键能与可实现磁化的权衡

取三维最近邻单位球面铁磁模型，$2\le N<\infty$，固定 $0<\beta<\infty$，零外场。记平移不变 Gibbs 态的集合为 $\mathcal G_\beta$。对 $\nu\in\mathcal G_\beta$ 记
$$
 e_\nu=\sum_{k=1}^3\nu(s_0\cdot s_{\mathbf e_k}),\qquad
 M_\nu=\nu(s_0).
$$
这里 $e_\nu$ 是每点的正号键读数，通常的内能取相反符号。记 $e_-,e_+$ 为 $e_\nu$ 的最小值、最大值。对 $e_-\le e\le e_+$ 定义
$$
 M(e)=\max_{e_\nu=e}|M_\nu|,\qquad m_*=\max_e M(e).
$$

## 定理

1. 上面每个最大值都可以由平移遍历、尾平凡的 Gibbs 态实现。取任意单位方向 $u$，可令其均值为 $M(e)u$，且对固定 $u$ 的正交群不变。
2. 函数 $e\mapsto M(e)^2$ 在闭区间上连续且凹。等价地，取任意可行的两个键能、磁化长度对 $(e_1,m_1),(e_2,m_2)$，对每个 $0\le t\le1$，存在平移遍历 Gibbs 态具有
$$
 e_\nu=t e_1+(1-t)e_2,\qquad
 |M_\nu|^2\ge t m_1^2+(1-t)m_2^2 .                                        \tag{1}
$$
3. 若 $m_*>0$，固定磁化长度 $r\in[0,m_*]$ 时所有平移不变态可取的键能组成闭区间 $[E_-(r),E_+(r)]$，且
$$
 \boxed{\quad E_-(\sqrt q),\ -E_+(\sqrt q)
   \ \text{均为 }q\in[0,m_*^2]\text{ 的凸不减函数}.\quad}                   \tag{2}
$$
若有潜热 $e_+>e_-$，此区间对每个 $r<m_*$ 都有正长度，至少是
$$
 (e_+-e_-)\left(1-\frac{r^2}{m_*^2}\right).                              \tag{3}
$$
第 3 项包含旋转混合，没有声称其整个区间均由给定长度的纯态实现。第 1 项在 $M(e)=0$ 时仍然要求**给定的键能**由纯态实现。

## 压强的方向导数

固定轴 $u$，记 $X_i=u\cdot s_i$。以 $p(b,h)$ 表示逆温度 $b$、纵场 $h$ 的单位体积对数配分函数。对实数 $t$ 及 $\lambda\ge0$，有
$$
 \begin{aligned}
 \Phi(t,\lambda)
 &=\lim_{\epsilon\downarrow0}
   \frac{p(\beta+\epsilon t,\epsilon\lambda)-p(\beta,0)}{\epsilon}\\
 &=\max_{\nu\in\mathcal G_\beta}
      (t e_\nu+\lambda\,u\cdot M_\nu)
  =\max_{e_-\le e\le e_+}\big(t e+\lambda M(e)\big).
 \end{aligned}                                                          \tag{4}
$$
压强存在及偶周期立方体边长 $L$ 的压强误差 $O(1/L)$ 可由平铺、逐条边的有界代价得到，在参数紧集上一致。方向导数由凸性存在。在任一 $\nu$ 下，对有限盒内的键和自旋加相应指数倾斜，单位体积对数矩母函数极限等于压强差，因为 Gibbs 条件边与自由边只差表面积项。Jensen 给 (4) 的下界。反过来，可用 $L\epsilon\to\infty$ 的周期格计算第一行，差商至多为在新参数下的对应线性平均。取任意局部极限，都是 $\mathcal G_\beta$ 中的态，故不超过右侧的最大值。最后等号由旋转不变的模型得到。此证明还说明，若 $t_\epsilon,\lambda_\epsilon$ 收敛，依然 $L\epsilon\to\infty$，则新参数下每个极限都在相应支撑面上。确实参数的有界改变量对差商的影响至多 $3|t_\epsilon-t|+|\lambda_\epsilon-\lambda|$。

## 正场方向没有磁化跳跃

在任意偶周期立方体，写 $F=\sum_i X_i$，令 $m_L(h)=L^{-3}\langle F\rangle_h$，暂略去逆温度。由[轴向纵横协方差比较](branch.md#一轴向有限图极限的纯性)，对 $h>0$ 有
$$
 0\le m'_L(h)=L^{-3}\operatorname{Var}_h(F)
 \le L^{-3}\sum_{ij}K_h(i,j)=\frac{m_L(h)}h .                              \tag{5}
$$
这里 $K_h$ 是横向任一分量的二点，末步用全局旋转。故对给定逆温度，压强对 $h$ 凸，对 $h^2$ 凹。取 $h=\epsilon\lambda$，极限 (4) 对固定 $t$ 也同时关于 $\lambda$ 凸、关于 $\lambda^2$ 凹。对 $\lambda>0$，凸性使左右导数不减，另一凹性使它们除以 $2\lambda$ 后反向排序；所以左右导数相等。记 $m_t(\lambda)=\partial_\lambda\Phi(t,\lambda)$，则
$$
 0\le m_t(\lambda)\le m_*,\qquad
 m_t(\lambda)\text{ 不减},\qquad
 m_t(\lambda)/\lambda\text{ 不增}.                                     \tag{6}
$$
特别地，$m_t$ 在 $(0,\infty)$ 局部 Lipschitz，所有支撑点均有同一轴向磁化。若 $t\ne0$，键能也由 $t e=\Phi-\lambda m_t$ 唯一确定。对 $t=-1$，$m_t(0+)=M(e_-)$ 且 $m_t(\infty)=m_*$；对 $t=1$，起点换为 $M(e_+)$。这些端值由 (4) 的最大化与紧致性即得。

## 从斜率得到平方磁化的凹性

紧性、凸组合与整体旋转说明给定 $e$ 的均值恰填满半径 $M(e)$ 的闭球。$M$ 凹且上半连续，因而在闭区间连续。相同理由说明 $f(r)=E_-(r)$ 和 $f(r)=-E_+(r)$ 都闭、凸且不减，在 $[0,m_*]$ 连续。分别取 $t=-1,1$，有
$$
 \Phi(t,\lambda)=\max_{0\le r\le m_*}\{\lambda r-f(r)\}.
$$
对 $0<r_1<r_2<m_*$ 及任意次梯度 $\lambda_j\in\partial f(r_j)$，有 $0\le\lambda_1\le\lambda_2$。若 $\lambda_1>0$，则由可微性 $m_t(\lambda_j)=r_j$，故 (6) 给
$$
 \frac{\lambda_1}{r_1}\le\frac{\lambda_2}{r_2}.
$$
$\lambda_1=0$ 时自动成立。因此 $f(\sqrt q)$ 的单侧斜率按 $q$ 递增，由连续性即得 (2)。相应的可行集
$$
 \left\{(e,q):0\le q\le m_*^2,\ E_-(\sqrt q)\le e\le E_+(\sqrt q)\right\}
 =\left\{(e,q):e_-\le e\le e_+,\ 0\le q\le M(e)^2\right\}
$$
是凸的。这证明平方磁化的凹性。再把 $q=0$ 的整条能量区间与 $q=m_*^2$ 的任一点相连即得 (3)。$m_*=0$ 时平方磁化恒为零。

## 给定能量的纯态实现

先设 $e_-<e<e_+$。取偶边长 $L$ 的周期立方体，令
$$
 h_L=L^{-1/2},\qquad \beta_L=\beta+h_L t_L .
$$
可以在有界区间内选 $t_L$，使有限周期格的期望每点键能恰为 $e$。事实上对固定的充分大 $T$，(4) 在 $t=\pm T,\lambda=1$ 的所有支撑点分别在 $e$ 的严格两侧，因为磁化至多为一而 $T|e_\pm-e|>1$。所以充分大 $L$ 时两个固定端点上的实际能量也已夹住 $e$。用有限图连续性即可。沿子列令 $t_L\to t$，取任一局部极限 $\eta$。它在 $(t,1)$ 的支撑面上且键能为 $e$，所以其轴向磁化恰为 $M(e)$。它是平移不变、轴向可逼近的 Gibbs 态。

验证其空间平均磁化为确定向量。周期格中，$h_L>0$，故 (5) 和横向 Ward 给出全格平均自旋的方差至多 $N/(L^3 h_L)$。对固定 $Q_r$ 内均值减去全格均值，周期高斯支配给方差上界
$$
 \frac{N}{\beta_L}\langle f_{r,L},L_{\rm lat}^{-1} f_{r,L}\rangle,
 \qquad f_{r,L}=|Q_r|^{-1}\mathbf1_{Q_r}-L^{-3}\mathbf1 .
$$
这里 $L_{\rm lat}$ 是周期格的正格点 Laplace 算子，逆只作用在零和空间。使用[周期高斯支配](https://www.math.ucla.edu/~biskup/PDFs/papers/Prague-School.pdf#page=40)时，只需把相同的 $e^{h_L X}$ 并入各点先验；该证明所用的空间反射不改变此先验。先令 $L\to\infty$，逆核二次型趋于无穷格的相应值，至多 $C/r$，见[端点的低频截断](../../continuity/endpoint.md#周期盒的穿越)。因此 $\eta$ 在 $Q_r$ 内平均自旋的方差趋零，空间平均磁化为确定向量。由[轴向纯性引理](branch.md#一轴向有限图极限的纯性)，$\eta$ 平移遍历且尾平凡。

若 $e$ 是非退化区间的一端，取内点趋近它，用 $M$ 的连续性和[统一块混合率](../../continuity/maximal.md)过局部弱极限。若 $e_-=e_+$，直接取 $t_L=0$ 并用同一论证。这样完成所有 $e$ 上的纯态实现及 (1)。

## 在高温侧端点再向下补齐

若特别取 $\beta=\beta_*$，则每个 $0\le r\le M(e_-)$ 也能在同一个最低键能 $e_-$ 上由纯态实现。$r=0$ 用[高温侧临界纯态](fixed.md#从高温侧直接选取临界纯态)。其键能为 $e_-$，因为在 $\beta_j<\beta_*$ 先取零场周期极限后，键能是该温度压强的次梯度，$\beta_j\uparrow\beta_*$ 时其极限为左导数，恰为 $e_-$。

对 $0<r<M(e_-)$，取任意 $\delta_j\downarrow0$，逆温度取 $\beta_*-\delta_j$。对每个固定 $\lambda>0$，沿 $h=\lambda\delta_j$、$L\delta_j\to\infty$ 的全部偶周期格，由 (4) 和 (6) 有
$m_L(h)\to m_{-1}(\lambda)\ge M(e_-)>r$。另一方面零场 $m_L(0)=0$。取一列 $L_j\delta_j\to\infty$ 的偶周期格，使达到 $r$ 的唯一场 $h_j$ 同时满足 $L_j^3 h_j\to\infty$。确实固定 $j$ 时，若沿无穷子列 $L^3h$ 有界，则由 (5) 的 $m_L(h)/h$ 不增，
$$
 m_L(h)\le h\chi_L(\beta_*-\delta_j)/N\longrightarrow0 ,
$$
与 $r>0$ 矛盾，故每个 $j$ 可把 $L_j$ 取到足够大。于是 $h_j/\delta_j\to0$，因为每个固定 $\lambda>0$ 都是最终上界。再用 (4) 于 $t=-1,\lambda=0$ 和前段方差证明，得到指定 $r$、键能 $e_-$ 的纯态。合并给定能量的最大磁化实现，得在 $\beta_*$，**最低键能曲线上的每个长度** $r\in[0,m_*]$ 均可由一纯态实现。这里对 $r>M(e_-)$ 用 $M(E_-(r))=r$，由 $M$ 连续及最小性的定义即知。
