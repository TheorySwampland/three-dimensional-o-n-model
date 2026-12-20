# Q1　用偶点记录恢复磁化与重入的指数分离

沿用[偶点投影](parity.md)，写 $m_t=m_*(t)$，$\nu_t^v$ 为磁化向量 $m_t v$ 的平移遍历态，$|v|=1$，$v=(v_X,v_\perp)$。令 $\Lambda$ 为边长 $l$ 的立方体，$D=E\cap\Lambda$，$V=|\Lambda|$。用 $w_\Lambda$ 记录 $D$ 上的 $r_i$、所有接触 $D$ 的奇点的 $c_j$，以及计算后者所需的全部外邻偶点 $r_i$。所需位置至多超出盒两步。定义
$$
  A_{t,\Lambda}(w)=\frac1{|D|}\sum_{i\in D}r_i M_i^D(t,w),
       \qquad B_\Lambda=\frac1{|D|}\sum_{i\in D}u_i .
$$
$A$ 只用标量记录，$B$ 另外使用真实的偶点横向向量。这里 $M_i^D$ 用全正的**外部偶点符号**。记 $\lambda_{t,\Lambda}^v$ 为记录在 $\nu_t^v$ 下的联合律。

## 一　恢复纯态中的磁化分量

对每个 $t>0$，
$$
 \boxed{\quad A_{t,\Lambda}\longrightarrow m_t|v_X|
             \quad\text{在 }\nu_t^v\text{ 下几乎处处且在 }L^1\text{ 中}.\quad}       \tag{1}
$$
盒沿同一中心的整数边长增长。对无序点结论给零。令
$$
 p_t^E(q)=\lim_{l\to\infty}V^{-1}\log Z_{\Lambda,t}
                    \left(q\sum_{i\in D} X_i\right),\qquad
 I_t^E(x)=\sup_{q\ge0}\{qx/2-p_t^E(q)+p_t^E(0)\},
$$
其中 $Z$ 为零场背景上的自由盒配分，括号内为新增指数。则对任意 $x\ge0$ 和任意零场 Gibbs 态 $\nu$，
$$
 \boxed{\quad
 \limsup_{l\to\infty} V^{-1}\log\nu(A_{t,\Lambda}\ge x)
                              \le -I_t^E(x),\qquad
 I_t^E(x)>0\ \text{若 }x>m_t .
 \quad}                                                               \tag{2}
$$
甚至允许每个 $l$ 取不同的 $\nu$。该指数界至关重要，因为试图从原温度传递有序时可以舍掉具有次体积熵代价的限制。

### 施加偶点场

有 $p_t^E{}'(0+)=m_t/2$。确实，以保持奇偶的平移为子群用两点一胞的压强变分原理，导数是零场下胞平移不变 Gibbs 态中偶点纵分量均值上确界的一半。每个这样的态 $\eta$ 其实全平移不变。把 $\eta$ 与其一个单位步平移平均成 $\bar\eta$，有 $\eta\le 2\bar\eta$。由[球面分类](../continuity/sphere.md)及[纯性](../continuity/glue.md)，$\bar\eta$ 的平移遍历分量在该子群下仍遍历，故子群不变的密度只改变分量的混合权。最大均值就是 $m_t$，得到导数和 (2) 的严格性。内部正交不变使同一公式适用于任一单位方向。

### 正符号条件均值的上尾

条件于全部偶点横向自旋和外部偶点符号，奇点互不邻接，故 $D$ 内符号的条件规格正是[偶点式 (1)](parity.md)。直接使用 DLR 的区域 $D$ 加上所有接触它的奇点即可。任意外符号改成全正，只有横跨边界的奇点因子发生改变。每个因子的对数一致有界，所以这两份条件概率的密度比至多 $e^{C l^2}$。

取单位向量 $a=(a_X,a_\perp)$，置 $Y_{a,\Lambda}=a_X A_{t,\Lambda}+a_\perp\cdot B_\Lambda$。先在正符号条件律中应用 Jensen，再用上述密度比，得到
$$
 \mathbb E_\nu e^{q|D|Y_{a,\Lambda}}
   \le e^{C l^2}\mathbb E_\nu
                     \exp\left(q\sum_{i\in D} a\cdot s_i\right)
   \le e^{C' l^2}\frac{Z_{\Lambda,t}(q\sum_{i\in D} X_i)}
                          {Z_{\Lambda,t}(0)} .                       \tag{3}
$$
第二步用原自旋的 DLR 去掉盒外作用。取 $a=e_X$ 得 (2)。对可数稠密的方向和正有理偏差应用同一估计及 Borel–Cantelli，得到
$$
                \limsup_l |(A_{t,\Lambda}, B_\Lambda)|\le m_t
                                      \quad\nu\text{ 几乎处处}.        \tag{4}
$$
在 $\nu_t^v$ 下 $B_\Lambda\to m_t v_\perp$，故 $A$ 的上极限至多 $m_t |v_X|$。

### 下界与条件极限

给定偶点横向向量后，任意外符号下的根符号均值的绝对值都不超过全正情形。这一步要注意奇点纵振幅还没有给定。用[奇点式 (5)](parity.md)同时保留奇点变量 $b$ 和所有符号，由同一混合律证明下述比较。对固定 $b$，正外符号时的 Ising 均值支配任意固定外符号时均值的绝对值，可由普通符号单调性得到。两种固定外符号下的符号配分比 $Z_{\rm mixed}(b)/Z_+(b)$ 随任一 $b_j$ 非增。确实，求导读出的每条边二点都被全正边界读数支配。内部边用[混号场比较 (1)](../embedding/association/sandwich.md)，对接固定号的边则用单点比较。去掉与内部无关的因子时，应在两边都保留接触 $D$ 的奇点的全部六条边。故混号的 $b$ 律由正号的 $b$ 律乘一个非增函数得到，后者满足 FKG，正号单点均值随 $b$ 非降。比较传至积分之后。

记 $\mathcal U$ 为全格偶点横向向量生成的域。对原态实际的外符号作条件平均，得
$$
 A_{t,\Lambda}\ge
    \left|\frac1{|D|}\sum_{i\in D}\nu_t^v(X_i\mid\mathcal U)\right|
               \ \longrightarrow\ m_t|v_X| .
$$
末步由胞平移遍历性，条件期望取平移协变版本。结合 (4) 及有界性即得 (1)。此处也得到
$$
                  \nu_t^v F_t(w)=m_t |v_X| ,                        \tag{5}
$$
其中 $F_t$ 是[正符号无限域极限](parity.md)。下界用刚才的条件比较，先取单点再放大区域。上界因 $A$ 支配 $F_t$ 的盒平均。特别是有序态中选一个垂直于磁化的轴，该轴的正符号条件磁化几乎处处为零。

## 二　允许坏点和平均误差的两温度比较

固定 $\alpha<\theta$ 和紧区间，取[严格增益](parity.md)中的 $\kappa,\gamma$，$\Delta=\theta-\alpha$。对两张记录定义
$$
 d_\Lambda(w,w')=\frac1V\left[
 \sum_{i}\big(e^{-\kappa\Delta}r_i-r'_i\big)_+
 +\sum_j\big(c'_j-c_j-\kappa\Delta\big)_+\right].                   \tag{6}
$$
两组求和恰在所用记录的位置。它只罚不利移动中超出容许范围的部分。

取 $z\ge0$，令 $G_z=\{w:A_{\alpha,\Lambda}(w)\ge z\}$，并记
$$
 G_z^\epsilon=\{w': \exists w\in G_z,\ d_\Lambda(w,w')\le\epsilon\}.
$$
可取记录空间为全部允许范围内的数表。有限条件均值连续，故以上集合紧。对任一目标零场 Gibbs 态的记录律 $\lambda'_{\theta,\Lambda}$，
$$
 \boxed{\quad
 \limsup_l V^{-1}\log\lambda'_{\theta,\Lambda}(G_z^\epsilon)
 \le C\epsilon
      -\sup_{0\le q\le1}\{q e^{\gamma\Delta} z/2
                              -p_\theta^E(q)+p_\theta^E(0)\}.
 \quad}                                                              \tag{7}
$$
若 $e^{\gamma\Delta}z>m_\theta$，右侧对充分小的固定 $\epsilon>0$ 严格负。

**证明。** 对一张 $w'\in G_z^\epsilon$ 取见证 $w$，把 $r'_i$ 向上截到至少 $e^{-\kappa\Delta}r_i$，把 $c'_j$ 向下截到至多 $c_j+\kappa\Delta$，得到 $w''$。不必实现为真实自旋，有限符号模型仍有定义。由[跨温度比较 (3)](parity.md)，$A_{\theta,\Lambda}(w'')\ge e^{\gamma\Delta}z$。

在目标温度的两张记录 $w',w''$ 下，任意给定符号的对数权之差至多 $C\epsilon V$。这是因为 $\log\Phi_N$ 是一 Lipschitz，欧氏范数也是，且每个偶点至多涉及六个奇点。新增读数 $q\sum_{i\in D} r_i\sigma_i$ 的变化也至多 $q\epsilon V$。因此，记 $\mathcal L_q(w')$ 为目标温度正边界下该读数的指数矩，对 $0\le q\le1$ 有
$$
     \mathcal L_q(w')\ge e^{-C\epsilon V}\mathcal L_q(w'')
          \ge\exp\left(q|D| e^{\gamma\Delta}z-C\epsilon V\right).
$$
第一步比较分子及分母，第二步用 Jensen。另一方面 (3) 的条件密度比较直接给出 $\mathbb E_{\lambda'_{\theta,\Lambda}}\mathcal L_q\le e^{C l^2} Z_{\Lambda,\theta}(q\sum_D X_i)/Z_{\Lambda,\theta}(0)$。故 (7) 成立，整个论证不需要在所有见证之间作并集估计。

## 三　Q1 的含义

若 $\alpha$ 有序，对任何 $v_X\ne0$ 和 $0<z<m_\alpha |v_X|$，由 (1) 原温度 $\lambda_{\alpha,\Lambda}^v(G_z)\to1$。若发生重入，同一事件经 (6) 中的单向扩大，目标概率仍至多 $e^{-cV}$。这对所有有限 $N\ge3$ 成立，且不要求目标磁化率有限。

例如对任一全格耦合，第一边缘取 $\nu_\alpha^v$ 的记录，第二边缘可取目标的任一零场 Gibbs 态记录。若
$$
                    m_\theta<e^{\gamma\Delta}m_\alpha |v_X|,
$$
则存在不依赖耦合的 $\epsilon>0$ 使
$$
         \liminf_{l\to\infty}d_\Lambda(w,w')\ge\epsilon
                               \qquad\text{几乎处处}.               \tag{8}
$$
因原边缘几乎处处最终在 $G_z$，目标边缘几乎处处最终不在 $G_z^\epsilon$，其中 $z$ 选到 $m_\theta<e^{\gamma\Delta}z$。甚至在有限盒耦合中，可以把第二边缘换成相对目标记录律的熵为 $o(V)$ 的任意概率。由二元事件的相对熵下界，此时 (8) 中每盒坏偏差概率 $\Pr(d_\Lambda\le\epsilon)$ 仍趋零。故只要对**某个**有非零纵向分量的原方向、某个目标态，构造一列此种耦合使 $d_\Lambda$ 以不消失的概率趋零，就有 $m_\theta\ge e^{\gamma\Delta}m_\alpha |v_X|>0$。方向可依赖温度对，无需取与磁化完全平行的轴。

该判据给了每个坐标确定的温差余量，还可再牺牲次体积个坐标。它不自动产生所需耦合。尤其在深低温，真实磁化的增长可能远小于某条给定的相对下界，因而不能默认平行取向在所有温度对都是合适的。
