# 同一批路径在各条观测带上的平方距离

以下用[弱记录](../center-plane/record.md)的真实柱
$$
 P:\Lambda\times[-L,L],\qquad Q:\Lambda\times[-L,L+1],
                 \qquad P':\Lambda\times[-L+1,L+1],
       \qquad \Lambda=[-L,L]^2 .
$$
$P'$ 是 $P$ 向正向平移一格，$Q$ 关于轴向位置 $1/2$ 对称。所有柱均取自由边界、零场、单位球面，固定 $N\ge2,\ \beta>0$。这里对一个有界标签使用似然截断和平方可和的条件均值增量，得到比单次高斯通道比较多一个对数因子的距离下界。

## 一　两种比较

取 $P_0=P$，按下列两种方式分别取 $P_1$ 和嵌套区域 $D_j$。所有区间均包含两端，各乘以 $\Lambda$。
$$
 \begin{array}{c|c|c|c}
       &P_1&D_j&S_j=D_j\setminus D_{j-1}\\ \hline
   \text{一侧}& Q&[-L,j]&\{j\}\\
   \text{两侧}&P'&[1-j,j]&\{1-j,j\}
 \end{array}
$$
例如后者把两带合在一起比较。对任意两份自旋样本 $s,s'$ 和区间 $I$ 记
$$
      d_I(s,s')=\sum_{j\in I}\sum_{x\in S_j}|s_x-s'_x|^2 .
$$
$d_I$ 本身已是平方距离。总变差取最大事件差。假设有 $\delta>0$ 和固定 $j_0\ge1$，使沿给定的体积列有
$$
                \|(P_0)_{D_{j_0}}-(P_1)_{D_{j_0}}\|_{\rm TV}
                            \ge \delta.                              \tag{1}
$$
若 $m_*=0$ 且原点固定的普通自由立方体有一个局部聚点异于唯一平移不变 Gibbs 态，则沿该子列每根轴及两种比较都可用 (1)。理由见[弱记录 (4)](../center-plane/record.md#检验同一自由柱)，可将读数及其关于 $1/2$ 的镜像同时放入固定窗。

**定理。** 取任意固定 $0<\epsilon<1$。存在与 $L$ 无关的 $c>0$ 和确定性整数区间 $J\subset[L/8,L/4]$，$|J|\ge cL$，使在 $P_0,P_1$ 的**任意耦合**下，充分大 $L$ 有
$$
 \boxed{\quad
 \Pr\left\{
       d_I(s,s')\ge c\,\frac{|I|}{\log(2L)}
       \quad\text{对每个整数区间 } I\subset J,\quad |I|\ge L^\epsilon
     \right\}\ge c .
 \quad}                                                              \tag{2}
$$
$J$ 可依赖 $L$ 和两份柱律，但在选择耦合之前确定。特别地，只需比较 $J$ 上的整份自旋边缘，便有
$$
    W_2^2\big((P_0)_{\bigcup_{j\in J}S_j},
                   (P_1)_{\bigcup_{j\in J}S_j}\big)
                           \ge c'\,\frac{L}{\log(2L)} .              \tag{3}
$$
这里 $W_2^2$ 使用环境欧氏平方距离。常数可依赖 $N,\beta,\delta,\epsilon$。可预先将 $[L/8,L/4]$ 换成 $[\alpha L,\alpha'L]$，其中 $0<\alpha<\alpha'<1/3$，此时常数还可依赖这两个端点。

## 二　只截断一次的三份律

令 $m=\lfloor L/3\rfloor$，将 $P_0,P_1,Q$ 都限制到 $D_m$。下文在这些边缘上计算。由[端面位移熵](radial.md#三同心立方壳上的端面位移)及关于 $1/2$ 的反射，
$$
                 D(P_l\Vert Q)\le C\log^2(2L),\qquad l=0,1 .         \tag{4}
$$
$P_0$ 对 $Q$ 的密度只依赖最外一张正向层，第一个情形中 $P_1=Q$，第二个情形中 $P_1$ 对 $Q$ 的密度只依赖最外一张负向层。这由端部同一 Gibbs 核直接得到。

取 $0<\eta<\delta/8$，其具体值稍后固定。记 $\rho_l=dP_l/dQ$，$M=C_\eta\log^2(2L)$，令
$$
  d\widetilde P_l=\frac{\rho_l\wedge e^M}{Q(\rho_l\wedge e^M)}dQ,
             \qquad \lambda=\tfrac12(\widetilde P_0+\widetilde P_1).
$$
由 $\mathbb E_{P_l}(\log\rho_l)_-\le1$ 和 (4)，取 $C_\eta$ 充分大即有
$$
 \|P_l-\widetilde P_l\|_{\rm TV}\le\eta,\qquad
                 d\lambda/dQ\le 2e^M .
                                                                    \tag{5}
$$
第一项可先删去质量至多 $P_l(\log\rho_l>M)$ 的部分后归一化。所有截断只做一次，不在每条带上重新删去例外。新密度仍只看 $S_m$，给定任一 $S_j$ 后其以内的条件核不变。

在混合中把 $\widetilde P_0,\widetilde P_1$ 的标签分别记作 $\xi=1,-1$。写
$$
          r_j=\mathbb E_\lambda[\xi\mid s_{D_j}],\qquad
          b_j=\mathbb E_\lambda|r_j-r_{j-1}|^2\quad (2\le j\le m).
$$
$r_j$ 是按 $D_j$ 读入的有界鞅，实际上只读 $S_j$。由正交性，$\sum b_j\le1$。对 $j\ge j_0$，
$$
 \begin{aligned}
    \mathbb E_\lambda |r_j|
        &=\|(\widetilde P_0)_{D_j}-(\widetilde P_1)_{D_j}\|_{\rm TV}
                        \ge\delta-2\eta,\\
   \mathbb E_{\widetilde P_0}r_j-\mathbb E_{\widetilde P_1}r_j
        &=2\mathbb E_\lambda r_j^2\ge 2(\delta-2\eta)^2 .
 \end{aligned}                                                       \tag{6}
$$

## 三　一个记录的预测及其噪声方差

固定 $j_0\le a<b\le m$。在 $a<j<b$ 的 $S_j$ 上按[弱记录](../center-plane/record.md)做逐点独立的全分量观测 $Y_x=\sqrt{t_j}s_x+Z_x$，$Z_x$ 为独立标准高斯。记 $W=\sum_{a<j<b}\min(t_j,1)$ 和
$$
 f(Y)=\mathbb E_\lambda[\xi\mid Y],\qquad
         H(s)=\mathbb E_Z f(Y),\qquad v(s)=\operatorname{Var}_Z f(Y).
$$
当 $W\ge C_\eta'\log^2(2L)$，有
$$
 \boxed{\quad
       \mathbb E_\lambda[(H(s)-r_a(s))^2+v(s)]
           \le 2\sum_{a<j\le b} b_j + C L^{-10}.
 \quad}                                                              \tag{7}
$$
$L^{-10}$ 可换成任一固定负幂。注意这给出了同一标签在每条带上的恢复估计，右端的局部项在不交的 $(a,b]$ 上可直接相加。

证明时按共同 Gibbs 核，令
$$
      u(s_{S_b},Y)=\mathbb E_Q[r_a\mid s_{S_b},Y],
      \qquad q(Y)=\mathbb E_Q[r_a\mid Y].
$$
$u$ 在 $\lambda$ 下仍是给定相同记录的条件均值。按[带噪观测的互信息界](../continuity/noisy-path.md#在所有分量上加噪声后的远区影响)，在 $Q$ 下
$$
          \mathbb E_Q|u-q|^2
             \le2 I_Q(s_{S_a};s_{S_b}\mid Y)\le C L^4 e^{-c W}.
$$
任何从 $S_a$ 到 $S_b$ 的路都要付 $W$，若是两侧，则无论从哪侧离开都如此。用 (5)，得到 $\mathbb E_\lambda|u-q|^2\le C L^{-10}$。由于 $f$ 也是 $r_b$ 给定 $Y$ 的条件均值，有
$$
   \mathbb E_\lambda[(H-r_a)^2+v]=\mathbb E_\lambda|f-r_a|^2
      =\mathbb E_\lambda\operatorname{Var}(r_a\mid Y)
        +\mathbb E_\lambda|\mathbb E_\lambda[r_b-r_a\mid Y]|^2 .
$$
第二项至多 $\sum_{a<j\le b} b_j$。为估计第一项，将 $r_a$ 在 $Y$ 给定后的方差分为给定 $s_{S_b},Y$ 后的方差和 $u$ 的条件方差。前者的期望至多 $\mathbb E_\lambda|r_a-r_b|^2$，因为 $r_b$ 已可用，后者至多 $\mathbb E_\lambda|u-q|^2$。即得 (7)。

当 $t_j=t$ 时，函数 $H$ 在带内自旋的环境欧氏空间上有光滑延拓，对任意 $n\ge1$，
$$
      \|\nabla^n H(s)\|_{\rm HS}^2\le n!\, t^n v(s),\qquad
   |H(s')-H(s)|^2
       \le v(s)\left(\exp(t\,d_{(a,b)}(s,s'))-1\right).               \tag{8}
$$
对第一式，把 $f(\sqrt t s+Z)$ 作为 $Z$ 的函数在标准高斯下展开，$n$ 阶导数的系数正是第 $n$ 阶 Hermite 系数乘 $t^{n/2}$，按全体有序指标求平方和需乘 $n!$。去掉常数后的范数平方是 $v(s)$。也可直接对高斯密度求导后用 Hermite 正交性。第二式把均值变换为高斯平移似然后，用中心化和 Cauchy，平移似然的方差为括号内的量。

## 四　一份正概率事件和全部区间

先在 $\widetilde P_0,\widetilde P_1$ 的任意耦合下证明。由 (6)，写 $\gamma=\delta^2/4$，则对每个 $j\ge j_0$，
$$
           \Pr(r_j(s)-r_j(s')\ge 2\gamma)\ge\gamma .
$$
确实期望至少 $2(3\delta/4)^2$，随机量至多二。以后固定 $\eta\le\min(\delta/8,\gamma/16)$。将 $[L/8,L/4]$ 切成充分大的固定数目 $K$ 个整数段。由 $\sum b_j\le1$，可取其中一段 $J=[l,r]$，使 $\sum_{l<j\le r}b_j\le1/K$。在 $\lambda$ 下用鞅最大不等式，再用 $\widetilde P_0,\widetilde P_1\le2\lambda$，
$$
   \mathbb E\left[\sup_{j\in J}|r_j(s)-r_l(s)|^2
            +\sup_{j\in J}|r_j(s')-r_l(s')|^2\right]\le16/K .
$$
取 $K$ 充分大，使概率至少 $\gamma/2$ 的同一事件上，
$$
                         r_j(s)-r_j(s')\ge\gamma
                                         \qquad(j\in J).             \tag{9}
$$

令 $w=\lceil C_\eta'\log^2(2L)\rceil$。从 $l$ 起按间隔 $w+1$ 取相邻的分点 $a,b$，直到将超出 $r$ 为止。对各块 $(a,b)$ 用 $t=1$ 的 (7)、(8)。由 (7) 及两份边缘受 $2\lambda$ 支配，全部块的
$$
       |H(s)-r_a(s)|^2+|H(s')-r_a(s')|^2+v(s)+v(s')
$$
之和的期望有固定上界。故以概率 $1-o(1)$ 此和至多 $L^{\epsilon/4}$。在此事件上，各块中上述量超过 $L^{-\epsilon/4}$ 的至多 $L^{\epsilon/2}$ 个。对其余块与 (9) 取交，当 $L$ 充分大时 $|H(s)-H(s')|\ge\gamma/2$。由 (8)，
$$
                   d_{(a,b)}(s,s')\ge c_\epsilon\log(2L).            \tag{10}
$$
每个长至少 $L^\epsilon$ 的子区间 $I\subset J$ 均包含至少 $c|I|/w$ 个这样的完整好块，因为未满块只在两端，坏块总数 $L^{\epsilon/2}=o(L^\epsilon/w)$。按 (10) 求和便得 (2)。

最后，对原柱两份边缘的任意耦合，分别将每一边以最大耦合改为对应的截断边缘。由 (5) 改变至少一边的概率至多 $2\eta$。原来的耦合故以概率至少 $\gamma/2-o(1)-2\eta$ 满足同样的纯距离条件，即为 (2)。$J$ 内任意边缘耦合均可各自以条件概率延拓，取 $I=J$ 和下确界即得 (3)。

此证明还允许真正微弱的观测。取 $0<\theta<\epsilon/2$，块内层数改为 $w=\lceil L^\theta\rceil$，$t=C_\eta'\log^2(2L)/w$，同一计算在每个完整好块上给出 $d_{(a,b)}\ge c_{\epsilon,\theta}w/\log(2L)$。块总数的比较仍然成立。这里得到的是异常时所有耦合的必要代价，还没有给真实边缘构造代价更小的耦合。
