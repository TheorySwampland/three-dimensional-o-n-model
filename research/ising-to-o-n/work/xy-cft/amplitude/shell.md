# 从一枚弱窗出发的带场双流根迹有幂次长度下尾

**研究推导，待复核。** 给所有场边加一个共同幽灵点，暂时在此点也作配对。这样可对一条真正的带荷双流迹使用[逐层删环的矩阵估计](../../large-charge/prefixnorm.md)。端点的近似平移只平移起点的求和变量，图和纵场均不必平移。最后用开迹的访问数扣去第一次到达幽灵点以后的部分。

## 结论

取三维 $\beta_\chi$ 自由 XY，假设[非零全格距极限](../normalization.md)，全格零场核记为 $G_\infty$，$a_s^2=G_\infty(0,se_1)$，$\mathcal X_s=s^3a_s^2$。取边长 $s$ 的格盒 $Q$，$kQ$ 表同心放大。有限自由子图在 $LQ$ 内完整，$L$ 为充分大的固定常数，其余边允许削弱。非负纵场 $h$ 在 $4Q$ 内为零，且在 $4Q$ 内产生的磁化满足 $m_i\le\epsilon a_s$，$\epsilon$ 充分小。取 $f$ 为 $Q$ 上均匀概率，$m_f>0$。

用[双流根迹](bridge.md#定义)的 $\nu_x$，先按 $f_xm_x/m_f$ 取根，再按 $\nu_x/m_x$ 取迹 $\gamma_x$，其末边是接到固定角的场边。记此律为 $\mathbb P$。有固定 $c,C>0$，对 $0<z<1$，
$$
   \boxed{\qquad
        \mathbb P\{\#(\gamma_x\cap 2Q)\le z\mathcal X_s\}
                               \le C z^c .
   \qquad}                                                         \tag{1}
$$
只数不同格点。按[根迹终点公式](bridge.md#完整根迹的终点和一阶矩)，该律也是以 $K(f,h)$ 归一的双流横向桥 $\mu_{f,h}$。若只保留末边属标签 $b\le h$，则 (1) 上界乘 $K(f,h)/K(f,b)$。此处不控制任意给定末点的这一比值。

## 临时闭合场边

将场边改为有共同自由点 $g$ 的普通边，取没有外场的两份图。第一份加复荷 $x-g$，第二份真空。按差方向逐点配对，包括在 $g$ 的配对。以 $\widetilde\mu_x$ 表这份未归一测度，用两份无荷配分作分母。记唯一的开迹为 $\widetilde\gamma_x$。其质量为 $m_x$。忘掉 $g$ 的配对就得到 $\nu_x$，$\gamma_x$ 恰是 $\widetilde\gamma_x$ 第一次进入 $g$ 以前的部分，连同进点边。原因是全图总荷为零，$g$ 的流平衡由其他点的平衡自动决定，转角平均给出固定角模型的各个物理矩。

临时图的复二点记为 $C(i,j)$。在 $4Q$ 内
$$
 C(i,j)=2K(i,j)+\langle z_i z_j\rangle_h,\qquad
   2G_\infty(i,j)-c_L a_s^2-\epsilon^2 a_s^2
       \le C(i,j)\le 2G_\infty(i,j)+\epsilon^2 a_s^2,                \tag{2}
$$
其中 $c_L\to0$。上界用[同号矩比较](../../large-charge/ghost.md#边界定向和跨副本标记)。下界先在全格零场取二点，舍去退出 $LQ$ 的实颜色开路，留在其中的路径在当前有限图撤场时权只增。[小盒命中及出大盒](../channel/landing.md#两种端点的命中界)给两枚内点腿的退出代价至多 $C a_{\lfloor cLs\rfloor}^2$，再用 $G-K\le mm^{\mathsf T}/2$。因此在 $4Q$ 可用[好点下界](point.md#三维窗)，取 $L$ 足够大，整个 $4Q$ 的各行都是好行。特别
$$
                      \sum_{i\in4Q}m_i\le C s^3 m_f.                \tag{3}
$$

对 $Q,2Q$ 选一枚非负截断 $\rho$，在 $Q$ 上为 $s^{-3}$，支于 $3Q/2$，处处至多 $s^{-3}$，格点 Lipschitz 常数 $C s^{-4}$。写 $B=\sum_x\rho_xm_x$。由 (3)，$m_f\le B\le C m_f$。下文在临时图的开迹测度上对根用 $\rho$ 求和。

## 只对根求和作平移

取整数半径 $r_1>\cdots>r_k$，$r_1\le s/d$，$r_i/r_{i+1}\ge d$，$d$ 为充分大的固定整数。记
$$
       V_r(x)=\{w:r/4\le |w-x|_\infty\le4r\}.
$$
在每层按[随机环](../../large-charge/prefixnorm.md#随机环与端点平移)选禁点。即一半概率不选，另一半在内外半径分别独立均匀取自 $[r/4,r/2]$ 和 $[3r,4r]$ 的环上，各点独立投放均值 $1/\mathcal X_r$ 的 Poisson 标记，有标记即为禁点。小半径取下整并向外保留核心环 $[r,2r]$。半径的取整使区间过小时直接固定即可。

前 $j$ 层的禁点并记为 $W_j(x)$，以 $x$ 为中心。对格点偏移 $u$ 写
$$
    S_j(u)=\sum_x\rho_x\,
        \mathbb E_W\widetilde\mu_{x+u}
           \{\widetilde\gamma_{x+u}\cap W_j(x)=\varnothing\},
                \qquad S_j=S_j(0).
$$
这里 $S_0=B$，且 $S_{j+1}\ge S_j/2$。对 $|u|_\infty\le4r_{j+1}$ 有
$$
 |S_j(u)-S_j|
   \le C B |u|_\infty/s+
          C\sum_{i=1}^j(|u|_\infty/r_i)\, S_{i-1}
   \le C d^{-1}S_j .                                                 \tag{4}
$$
为证，将 $x+u$ 换成根求和变量。更改 $\rho$ 用 (3) 及 Lipschitz 界。剩下只需把环心从根减 $u$ 改回根。按最大范数，平移后的环夹在内外半径各向内或向外调整 $|u|_\infty$ 所得的两个同心环之间。用同一 Poisson 场，从最小的环起依次把半径分布改回。每次只付半径律总变差 $C|u|_\infty/r_i$ 乘外面各层的生存质量。带空环的硬币可以保留到这一步以后再平均。这样得到第一式。再用 $S_l\le 2^{j-l}S_j$ 得第二式。这个做法没有移动图、外场或终点 $g$。

## 矩阵递推

给出把[有限图逐层核](../../large-charge/prefixnorm.md#有限图上的逐层核)用于 (4) 的细节。以 $x$ 为环心，逐层披露碰到禁点的闭迹及其另一方向，不给这些闭迹任何范围限制。用该文的余耦合和背景 $q$，记
$$
 e=Z_{J^p}(q),\qquad H_{ab}=Z_{J^p}(q+a-b),\quad
 U_{ab}=p_a p_b H_{ab},\qquad v_z=p_g H_{zg}.
$$
此处 $p$ 是逐层删环后产生的振幅。以 $\int_j$ 表到第 $j$ 层的共用未归一披露积分，再含 $\sum_x \rho_x$。矩阵的下标都使用相对环心的格点偏移，故 $H_{ab}$ 的实际两点是 $x+a,x+b$，$C(a,b)$ 同理。终点 $g$ 固定。于是 $S_j(u)=\int_j p_u e v_u$。

对 $r$ 为任一后续半径，取 $P_j(r)$ 为
$$
    \int_j v_z
        \left\|\frac{F_{ab}-C(a,b)e}{C(a,b)+a_r^2}\right\|_{\ell^2(\lambda)}
$$
对 $F=H,U$、$|z|_\infty\le4r$ 和 $Q_{4r}(0)$ 中点对的任意概率 $\lambda$ 的上确界。这里 $Q_R(0)$ 表最大范数半径 $R$ 的盒。偏移 $z$ 和 $\lambda$ 不随环心变化。固定环心与旧披露后，[逐层核 (3)、(4)](../../large-charge/prefixnorm.md#有限图上的逐层核)原样成立。令 $R=r_{j+1}$，$r<R$ 为后续半径，得到
$$
   P_{j+1}(r)\le4P_j(r)+C(a_R/a_r)[S_j+P_j(R)] .                    \tag{5}
$$
确实对 $|z|_\infty\le4R$，利用 $U_{zz}=p_z^2e$ 和 (4) 有
$\int_j e v_z\le C[S_j+P_j(R)]$。新禁点概率至多 $\mathbf1_{V_R}/\mathcal X_R$，故逐层核 (4) 的根号项以 $\nu$ 为 $V_R(0)$ 上均匀概率，至多
$$
  \frac{C}{a_ra_R}
  \left(\|H_{aw}\|_{\lambda_1\otimes\nu}
                        +\|H_{wb}\|_{\nu\otimes\lambda_2}\right),
$$
$\lambda_1,\lambda_2$ 为边缘。各点对相隔固定倍 $R$，由 (2) 有 $C(a,w)+a_R^2\le C' a_R^2$，另一对同理。这两个概率都不依赖环心，乘 $v_z$ 对全部旧披露求和得 (5)。分母只需在固定环心时是确定的。因 $P_0=0$ 且 $a_R/a_r\le C(r/R)^\eta$ 对某个 $\eta>0$ 成立，展开 (5) 并用 $S_l\le 2^{j-l}S_j$ 得
$$
                       P_j(r_{j+1})\le C d^{-\eta} S_j .           \tag{6}
$$
具体地先假设所有 $l<j$ 的 $P_l(r_{l+1})\le S_l$，则几何级数的公比至多 $8d^{-\eta}$。取大 $d$ 可归纳封闭。

在新一层 $R$ 的核心环 $R\le |u|_\infty\le2R$ 上，只计 $e>0$ 且 $H_{0u}\le2 C(0,u)e$ 时开迹访问 $u$ 的指标 $I_u$。对旧生存源测度积分，用[修剪后的实际访问](../../large-charge/prefixnorm.md#以修剪后的实际访问数收缩)，有
$$
  \int I_u\ge c a_R^2 S_j,\qquad
  \int I_u I_w\le C a_R^2
                  [G_\infty(u,w)+a_R^2] S_j\quad(u\ne w).            \tag{7}
$$
第一式在余图取背景一访，质量为 $\int_j p_0 H_{0u} v_u$，用 $U_{0u}$ 从下估。不合格项由 $2|H_{0u}-C(0,u)e|$ 控制。因 (2) 在核心环给出 $C(0,u)\asymp a_R^2$，可把保留的主项从下估成 $c a_R^2 S_j(u)$，再用 (4)、(6)。第二式的两种时序按[背景二访](../../switch/background.md)估计，一种至多 $4\int_j C(0,u)H_{uw}v_w$，利用 (6) 和 (2) 即得。取 $d$ 大，使第一式误差小于主项的一半。

于是 $N=\mathcal X_R^{-1}\sum I_u$ 的一阶矩至少 $c S_j$，二阶矩至多 $C S_j$。由 Paley–Zygmund 和本层禁点律有 $S_{j+1}\le(1-c')S_j$。给定整条迹，其全部生存概率至少为 $\exp[-\sum_i\#(\widetilde\gamma_x\cap V_{r_i}(x))/\mathcal X_{r_i}]$。因此对小的固定 $\alpha>0$，
$$
 \sum_x\rho_x\widetilde\mu_x\left\{
       \sum_{i=1}^k\frac{\#(\widetilde\gamma_x\cap V_{r_i}(x))}
                              {\mathcal X_{r_i}}\le\alpha k\right\}
                  \le C B e^{-ck}.                                  \tag{8}
$$

## 扣除首次到达以后的部分

忘掉 $g$ 的配对后，$\widetilde\gamma_x$ 在首次到达 $g$ 以后的每一步都属于 $\nu_x$ 中不同于根迹的开迹。对普通边 $e=uv$，这些其他开迹在 $e$ 的访问重数之和记为 $L_{\rm rest}(e)$。有
$$
 \nu_x(L_{\rm rest}(e))
   =J_e\big[m_v\langle z_x z_u\rangle_h
                   +m_u\langle z_x z_v\rangle_h\big]
   \le 2J_e m_xm_um_v .                                             \tag{9}
$$
为证，在所选访问的边副本中点切开，把从切口后半边到幽灵点的一段反转 $D$。两半成为指走的端腿，且 $x$ 腿没有接到它们。再反转从 $x$ 到幽灵点的整段。所得三腿全部指走。反过来，先恢复 $x$ 段，切口两半任选一半反转就可接回，恰有两种恢复方向。每次切口系数 $J_e/2$，另一方向 $A$ 有两种。故剩下两份物理矩的乘积正是 (9) 中两项。最后一步用同号矩上界。

各环内无场边，故在这些环中额外的不同点都可由普通边的访问数上界。由 (9)，在 (8) 左端的测度下，额外的环分数之和的积分至多
$$
          C B\sum_i a_s^2/a_{r_i}^2
                         \le C B (r_1/s)^{2\eta}.
$$
于是 (8) 换成第一次进入 $g$ 前的根迹 $\gamma_x$，阈值换成 $\alpha k/2$，右端只须加 $C B(r_1/s)^{2\eta}/k$。

最后取 $0<b<1/6$，在 $s z^{2b}$ 到 $s z^b$ 之间取间隔固定倍率 $d$ 的半径。只需处理充分小的 $z$ 且 $z\mathcal X_s\ge1$，否则结论由调整常数或根必被访问给出。因 $a_s\le1$，有 $s z^{2b}\ge s^{1-6b}$。这样 $k\ge c_d\log(1/z)$，各环都在 $2Q$ 内。若 $\#(\gamma_x\cap 2Q)\le z\mathcal X_s$，则每环分数至多 $C z^{1-6b}$，这里用 $\mathcal X_s/\mathcal X_r\le(s/r)^3$。缩小 $z$ 便可用前面的估计。由 $f\le\rho$ 和 $B\le C m_f$ 得 (1)。
