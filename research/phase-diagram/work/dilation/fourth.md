# 四荷测量下的条件热响应

研究推导，待复核。采用[两根轴](pair.md)的 $X,Y,q,p,K$，写 $z=X+\mathrm iY$。先在有限零场铁磁球面图上取任意 $N\ge2$。对任意点对 $e=ij$ 记
$$
       Q_e=\tfrac12\Re(z_i^2 z_j^2),\qquad
       C_{ef}(q)=\operatorname{Cov}_{q}(X_i X_j,X_k X_l),
                              \qquad f=kl.
$$
下标 $q$ 表示给定 $q$ 后的零场符号图，边强用 $J_{ij}\sqrt{q_iq_j}$。因此 $C_{ef}(q)$ 是在固定表上只改变 $J_e$ 时 $K_f(q)$ 的导数。所有 $K$ 使用当前边强。被测方向 $f$ 不要求是真边。以下期望符号 $\mathbb E$ 也用于平方表上的读数。

## 两种投影

给定所有坐标的绝对值，$Q_e$ 的条件均值是[两轴读数](pair.md#结论) $Z_e^J$。设 $B$ 是一批真边，其强度至少为 $a>0$ 且两个端点的总入射强度各至多 $A$。存在只依赖 $N,a,A$ 的 $c>0$，使任意非负有限表 $w_e$ 满足
$$
 \boxed{\begin{aligned}
 \operatorname{Var}\sum_e w_e Q_e
    &\ge\operatorname{Var}\sum_e w_e Z^J_e
        + 8\sum_{e,f} w_e w_f
                       \mathbb E[C_{ef}(q) K_e(p)K_f(p)]\\
    &\ge \operatorname{Var}\sum_e w_e Z^J_e
          +c\sum_{e\in B,\ f}w_e w_f\mathbb E[C_{ef}(q) K_f(p)]
          +c\sum_{e,f\in B}w_e w_f\mathbb E C_{ef}(q).
 \end{aligned}}                                                     \tag{1}
$$
第一行的差额恰为 $4\sum_{e,f}w_e w_f\mathbb E[C_{ef}(q) C_{ef}(p)]$。其非负性和 $C_{ef}\ge0$ 均由 Ising Griffiths。证明只须把
$$
    Q_e=\tfrac12(q_i-p_i)(q_j-p_j)-2(X_i X_j)(Y_i Y_j)
$$
按两份条件独立的符号展开。保留无符号的 $Z^J$ 项十分重要。即使 $e,f$ 同为真边，也没有断言 $\mathbb E C_{ef}(q)$ 逐项受 $\mathbb E Q_e Q_f$ 控制。

第二行须从乘积里去掉一份或两份 $K(p)$。先对真边 $e=ij$ 的两个端点，固定其它全部自旋，把各自的 $Y$ 正交补乘以独立的 $\sqrt\theta$，其中 $\theta$ 在 $[1/4,1/2]$ 均匀，$Y$ 符号不变，恢复自旋全长一。这样 $q_i,q_j$ 各乘以对应的 $\theta$，$p_i,p_j$ 增至至少 $1/2$，所以新 $K_e(p)$ 至少为 $\frac14\tanh a$，新 $K_f(p)$ 不小于原值。由[两端压缩](pair.md#压低两个端点)，新 $C_{ef}(q)$ 至少为原值的固定正常数倍。这次操作也可在两条真边的端点并集上同时进行。确实给定两个符号副本的同号区与异号区后，两个区域各出现一对测试端点，在每区先后压缩两点，两次应用单端比较。相合点只压缩一次，视作对角二点即可。

有限能量给出这些位置恢复后的律相对于原律的有界上密度。为核对这一点，只须在独立 Haar 下作比较，$1-p$ 的律为 $\operatorname{Beta}((N-1)/2,1/2)$，余方向与 $Y$ 符号都未动。把该数乘独立均匀 $\theta$ 后，在 $0<s<1/2$ 的密度至多为
$$
      4\int_{2s}^{\min(4s,1)}\frac{d\omega(t)}t
                     \le C_N s^{(N-3)/2}
$$
其中 $\omega$ 为上面的 Beta 律。$s\le1/8$ 时积分只及 $t\le1/2$，否则用总质量一即可。这就给去掉 $K_e(p)$ 的单项比较，两条真边同样可去掉两因子。将第一行的正项分半使用，得到第二行。

## 平移到任意长度的点对

三维最近邻，$\beta$ 在正紧区间内且 $m_*(\beta)=0$，取零场周期极限 $\pi$。给定平方表后均用全格自由符号图。对每个 $d\in\mathbb Z^3$，
$$
   \boxed{\qquad
      \sum_{e\ {\rm 最近邻}}\mathbb E_\pi
                 [ K_{0d}(p)\, C_{e,0d}(q)]\le C.
           \qquad}                                                 \tag{2}
$$
特别可在 $d$ 为最近邻时去掉 $K_{0d}(p)$。齐次改变冻结符号逆温度的导数在此指对有限条边的导数求和再递增穷尽，没有交换全格极限与均匀温度导数。另一种写法是给定 $q,p$ 后同时改变两张符号图，计算 $K_{0d}(q)K_{0d}(p)$ 的全部单边响应。按两轴交换对称后，它们的和在原表上平均至多 $2C$，与 $d$ 无关。放回同温度的真实表，原乘积的均值为
$$
 \mathbb E_\pi[K_{0d}(p)K_{0d}(q)]
      =\pi(X_0Y_0 X_dY_d)
      =\frac{N\pi((s_0\cdot s_d)^2)-1}{N(N-1)(N+2)} .
$$
(2) 还没有估计抽表律自身的温度变化。

说明 (1) 的全格使用。在 $m_*=0$ 的周期极限，条件符号是唯一的零场符号态，见[符号替换及条件识别](../resample/mass.md#无磁化发散点)。这一步只需原分量转动不变和零场平移不变 Gibbs 态的唯一性，不需要点积不可和。后者的依据和适用条件见[相分类](../../input/README.md#阈值与重入)，不对任意外界预设平移不变。给定两张平方表后，两份符号条件独立，由先给定一轴以外的所有分量并使用唯一性即知。压缩比较在自由盒可用，极限时对任意固定有限处成立。因而 (1) 对有限支撑 $w$ 仍可直接用。

对任意 $d$ 及 $w$，有一致的界
$$
       \operatorname{Var}_\pi\sum_x w_x Q_{x,x+d}
                         \le C\sum_x w_x^2 .                       \tag{3}
$$
这是三维格距的输入。固定 $x,y,d$，取窗 $u=e_x+e_{x+d},v=e_y+e_{y+d}$，$e_x$ 为单位点表。由转动对称、非负荷配对及[同号源的对数凹性](../../../ising-to-o-n/work/phase-diagram/charge.md)，
$$
 \begin{aligned}
  0\le\pi Q_{x,x+d} Q_{y,y+d}
  &\le\tfrac18\pi z_u^4\bar z_v^4
     \le \tfrac{4!}8(\pi z_u\bar z_v)^4\\
  &\le C\sum_{\epsilon\in\{0,\pm1\}}
                    (1+|x-y+\epsilon d|_\infty)^{-4}.
 \end{aligned}
$$
为得第一个四次矩上界，只须在有限图上将
$\langle\exp(\bar z_v+t z_u)\rangle$ 按 $t$ 展开。它是实非正根多项式的紧一致极限，常数一，一次项系数 $\langle z_u\bar z_v\rangle$，四次项为 $\langle z_u^4\bar z_v^4\rangle/(4!)^2$。只用该多项式的实根性，见[两荷近似](../../../ising-to-o-n/work/continuity/cone-source.md#两个独立荷源及定向作用)，即可比较系数。最后一步是[最大相关界 (1)](../../../ising-to-o-n/work/continuity/maximal.md)取点窗。零磁化时 $\pi$ 平移混合，沿偶周期继承整面、半整面及面对角面反射正性。末行在 $y$ 上的和一致有界，故得 (3)。

在 (1) 取 $B$ 为 $Q_R$ 内全部真边，另加 $x,x+d$ 的点对，$x\in Q_R$，各给权一。若重合则加权。由 (3) 分四组给左侧上界 $C|Q_R|$。右侧第二行的第一份和只留 $e$ 是真边，$f=(x,x+d)$。除体积，平移，再送 $R\to\infty$ 用非负性及 Fatou 得 (2)。同理由 (1)、(3) 的真边部分得到任意有限真边表的冻结符号热导二次式上界 $C\sum w_e^2$，有符号表先取逐项绝对值即可。
