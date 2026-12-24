# 一个平移周期和连通集上的观测

研究推导，待复核。固定三维最近邻单位球面 $N\ge2,\ m_*(\beta)=0$。$\pi$ 是唯一平移不变 Gibbs 态，在全体 Gibbs 态中极端。固定内部正交轴 $X,Y$，令 $E=\{X,Y\}^\perp$、$u_i=P_Es_i$。以下 $\mathcal A$ 为如下有限图律在局部的所有弱极限。指数为
$$
   \sum_{ij}\left[J_{ij}(X_iX_j+Y_iY_j)+u_i^{\mathsf T}L_{ij}u_j\right]
    +\sum_i\left[q_i X_i+H_i\cdot u_i-u_i^{\mathsf T}B_i u_i\right],
 \quad J_{ij}\ge\|L_{ij}\|_{\rm op},\quad q_i\ge0,\quad B_i\succeq0 .
$$
在每个固定窗内及所有接触窗的边上，最终只有原格边，参数趋于零场最近邻模型的参数。外图和场可变化。这个紧集包含全部零场有限铁磁图的可逼近态，也允许确定性外界有 $Y=0,\ X\ge0$ 和任意 $E$ 分量。这里始终固定同一对轴。可以用子列的内部旋转处理随体积变化的两轴。

## 结论

对任意局部弱拓扑的相容度量 $d_0$、任意 $\epsilon>0$，
$$
 \boxed{\qquad
 \sup_{\eta\in\mathcal A,\ |A|=n,\ A\text{ 连通}}
      \#\{x\in A:d_0(\tau_x\eta,\pi)\ge\epsilon\}=o_\epsilon(n).
 \qquad}                                                            \tag{1}
$$
特别地
$$
 \boxed{\qquad
   \eta\in\mathcal A,\quad\tau_v\eta=\eta
            \text{ 对某个 }v\in\mathbb Z^3\setminus\{0\}
                \quad\Longrightarrow\quad\eta=\pi .
 \qquad}                                                            \tag{2}
$$
(1) 也适用于 $\mathcal A$ 的闭凸包。另有任意有限最近邻连通 $A$ 上 $u_A$ 的密度比较，以先验投影的乘积为参考，
$$
   \sup_{\eta,\zeta\in\mathcal A,\ |A|=n,\ A\text{ 连通}}
       \left\|\log\frac{p_{A,\eta}}{p_{A,\zeta}}\right\|_\infty=o(n).
                                                                       \tag{3}
$$
相对[两个独立周期的唯一性](../../../ising-to-o-n/work/os/vector/surface.md#局部偏差的计数)，此处只要一个周期，但有可逼近性限制。相对[线形试验](../../../ising-to-o-n/work/ward/rod.md)，去掉条件流方差等式，且允许保留 $N-2$ 个分量和一类外场。尚未排除孤立的异常，也没有涵盖任意确定性外角。

## 插入局部权

取 $H$ 为 $A$ 上若干仿射因子 $1+b\cdot u_i$ 的乘积，$|b|\le1/2$，每点至多 $k$ 个，$k$ 固定。证明一致地
$$
                  |\log\eta(H)-\log\pi(H)|=o(n).                     \tag{4}
$$
令 $H_t$ 将每个 $b$ 乘以 $t\in[0,1]$。取[连通集的远壁](path.md)且 $|S|\le C n R$，这样的层由 $|A_{4R}|\le C nR^2$ 存在。在有限逼近中先将 $A_{4R}$ 上的参数精确改回原模型，对固定 $A,R$ 不改变局部极限。在 $A$ 加齐次 $hX$ 场，在 $S$ 加齐次 $sX$ 场，另乘 $H_t$，记对数配分为 $P(t,h,s)$。以 $D=P(1,h,s)-P(0,h,s)$ 记插入代价。

由[只留一轴的协方差比较 (1)](../../../ising-to-o-n/work/continuity/last-axis.md#两个比较)，
$$
 |\partial_t\partial_s P|\le C_k\sum_{i\in A,j\in S}K(i,j)
                              = C_k T/(hs) \qquad(h,s>0).
$$
这里无场轴为 $Y$。求 $t$ 导数时一次取一个因子，先在去掉它的律下计算 $b\cdot u_i$ 与 $X_j$ 的协方差，再除以该因子的均值平方。去掉因子后的横核受原横核常数倍控制，因为给定所有 $Y^\perp$ 投影后 $Y_iY_j$ 的条件均值非负。该比较允许余下所有仿射因子、任意实可见场与负半定二次权。给定 $E$ 后的圆周场始终非负，故[远壁曲率 (1)](path.md#结论)给 $T=o(n/\log R)$。

比较两张不同有限图，$\Delta$ 记两图之差。按[内场与圆柱壁](../../../ising-to-o-n/work/ward/rod.md#内场与圆柱壁)，
$$
 \frac1n|\Delta D(0,0)|\le C(h+R^{-2})+
     \frac{C_k}{nh}\sum_{\rm 两图}
       \int_0^1\!dt\int_{R^{-3}}^{R^6} T\,\frac{ds}s .
$$
确实增加 $h$ 场花费 $O(h n)$。最小壁场花费 $O(R^{-3}|S|)$。当 $s=R^6$ 时将壁上每个自旋固定成正 $X$ 轴，花费 $O(R^{-3}|S|)$。可在固定壁的权下，将单点强场积分归一为概率，以上下两次 Jensen 比较。沿途的最近邻场一致有界，各点到所定方向的平均距离不超过 $C R^{-3}$。壁固定后内部分离，$D$ 与外图无关。固定 $h>0$，先取局部极限，再令 $R\to\infty,\ 4R\le n$，最后 $h\downarrow0$，得到 (4)。

由[投影密度的高斯逼近](../../../ising-to-o-n/work/ward/rod.md#完整投影的线密度)得 (3)。该证明只用每点对数密度在改变投影时的统一 $1/2$ 阶连续模和实仿射乘积。在给定 $u_i$ 后剩余为圆周，半径到零时该连续模仍成立。

## 投影可以辨别异常

若 $\eta\in\mathcal A$ 满足 $\eta_u=\pi_u$，则 $\eta=\pi$。证明不要求 $\eta$ 平稳。给定完整投影，写 $X_i+\mathrm iY_i=r_i e^{\mathrm i\theta_i}$，$r_i=\sqrt{1-|u_i|^2}$，各 $r_i>0$ 几乎必然。对任一有限整数荷 $l$，由圆周 Ginibre 比较，在任意足够大的固定盒 $Q$ 上有
$$
   \langle \cos(l\cdot\theta)\rangle^{\rm free}_{Q,r}
       \le \eta(\cos(l\cdot\theta)\mid u)
       \le \langle \cos(l\cdot\theta)\rangle^{+}_{Q,r}.
$$
两端内部用耦合 $\beta r_i r_j$，左端自由，右端将外邻的角都锁在零角，外邻半径仍取所给的 $r$。确实在有限图上，给定全投影后撤去接触外部的边和内部场可得下界，将外邻场增至无穷给上界。先乘任意非负连续投影柱函数再取极限，固定盒两端方向读数关于半径连续。真自旋转到角变量在 $r=0$ 的例外集合为零测。正弦期望由 $Y$ 反号恒为零。

以 $\pi_u$ 作环境，两端分别取全格极限。每个余弦矩分别单调，外盒穷竭的选择不影响极限，故两份合成的自旋律均平移不变。给定 $u$ 的角律均满足同一角 Gibbs 更新。按[固定一个方向块](../../../ising-to-o-n/work/ising-ii/quartet.md#固定一个方向块)，两份合成律对 $\pi$ 的盒相对熵均为表面积阶，因为具有同一投影律且内部条件角核相同。于是这两份平移不变律都满足原自旋的 Gibbs 更新，必为 $\pi$。故两端几乎处处都给 $\pi$ 的条件角律，证明了辨别性。$N=2$ 时投影为空，此步直接完成证明。

## 从密度到任意连通集

现在可沿用[连通集的反对称测试](../../../ising-to-o-n/work/ward/rod.md#任意连通集合)，说明替换的依据。若在某态下，全部 $E$ 投影局部多项式与其任意坐标半整面反射像的期望都相同，则投影律在三个轴的二步平移下不变。按这些平移在大盒平均，任何全态聚点仍是 Gibbs 态且在有限指标子群下不变。把它的有限个平移平均即得 $\pi$，由 $\pi$ 的 Gibbs 极端性知每项都是 $\pi$。故原投影律就是 $\pi_u$，由上一节知该态也是 $\pi$。

由紧性，在 $d_0(\eta,\pi)\ge\epsilon$ 的 $\mathcal A$ 中，只用有限个形如 $D=F-F\circ\theta$ 的投影多项式即可检出，即某个期望至少为固定 $a>0$。若 (1) 失败，在一列连通集中同一个 $D$ 的平移在正比例位置有期望至少 $a$。在这些点中取固定正比例稀疏集 $I$，按[线形测试 (8)、(13)](../../../ising-to-o-n/work/ward/rod.md#线的平移不变性)取间距，使
$$
      \log\pi\prod_{i\in I}(1+t D_i)
                      \le |I|(a t/3+C t^2)
$$
对小的正 $t$ 成立。该证明对稀疏位置的层数没有限制，用的是[逐层的反对称插入](../../../ising-to-o-n/work/ising-ii/lateral.md#局部平方和)和有限窗消层。各测试只读原连通集的固定加厚，仍是至多 $C_D n$ 点的连通集。由 (3) 将期望换成 $\eta$，对数仅多 $o(n)$。而 Jensen 下界为 $|I|(a t-C_D t^2)$，固定足够小的 $t$ 即矛盾。这证明 (1)。

用相容度量的有界性，(1) 等价于连通集上 $d_0$ 的平均一致趋零。先取由可数稠密柱测试加权绝对差定义的凸度量，立即扩展到闭凸包，再由紧性换回其它相容度量。最后将 $0,v,\dots,mv$ 用至多 $1+m|v|_1$ 个点连通便得 (2)。
