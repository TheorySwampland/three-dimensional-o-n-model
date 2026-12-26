# 有空隙的端记录可在全变差下换成有限个磁窗乘积

**条件定理，研究推导待复核。** 取三维最近邻零场自由 XY 在 $\beta_\chi$，假定[非零全格距磁场极限](../normalization.md)、[标准柱曲率](../../os/vector/twist.md)一致有界和[单盒镜像检验 (P)](../entropy/grid.md)。本页把[磁壳的有限谱投影](riesz.md)用于报告后的总变差。只对需要检验的两个小端保留空隙，中间可读任意资料。

## 一端的有限表

用格步为单位。$A$ 为原点附近 $Q_r$ 内的全部原格角，$C$ 为 $Q_{Dr}$ 外全部原格角的任意通道，$D\ge64$。对随机变量 $F$，记 $E[F;C]$ 为作用在 $C$ 所在空间的有号测度。用 $\|\cdot\|_1$ 表变差质量。

任取 $q>0$。存在固定 $k$，一张[光滑磁窗](riesz.md)的 $k$ 个实单项式 $F_{i,r}$，各支在 $Q_{8r}\setminus Q_{4r}$，以及 $A$ 上的实有号测度 $\lambda_{i,r}$，使
$$
 \begin{gathered}
     \|\lambda_{i,r}\|_1\le C_q,\qquad
     \|F_{i,r}\|_p\le C_{p,q}\quad(1\le p<\infty),\\
   \boxed{\quad
       \limsup_{r\to\infty}
        \left\|\mathcal L(A,C)-
          \sum_{i=1}^k \lambda_{i,r}\otimes E[F_{i,r};C]\right\|_1
                              \le C_q D^{-q} .
      \quad}                                                        \tag{1}
 \end{gathered}
$$
表和测度独立于 $D,C$。上界逐个固定 $D$ 成立，外端可随格距变化。原点可任意平移。格半径略作取整或把比例 $D$ 缩小固定倍数不影响结论。

给定 $|f(A)|\le1$，取[中间权的证明 (7)](riesz.md#在每个格距选择系数)中 $Z_r=f$，把投影精度提高到任意所需的固定幂。每个所选系数对 $f$ 是线性的，即
$$
   \lambda_{i,r}(f)=E[E(f(A)\mid\partial Q_{6r})D_{i,n(r),r}] .
$$
这是范数一致有界的有号测度。取最大的 $j\ge0$ 使 $16 b^j\le D$。通过[固定倍数的条件预测 (8)](riesz.md#先取固定倍数的预测)和真壳分隔，得
$$
    \limsup_{r\to\infty}\sup_{|f|,|g|\le1}
            \left|E\left[\left(f(A)-\sum_i\lambda_{i,r}(f)F_{i,r}\right)
                                        g(C)\right]\right|
                                   \le C_q D^{-2q}.                 \tag{2}
$$
$D<16b$ 时只用常数。若上确界不满足上式，按反例列选 $f_r$，其 $\partial Q_{6r}$ 预测与首壳磁窗有一份联合收敛子列，原证明即适用。这只用真壳外的任意测试，不要求它有磁极限。

$\mathcal L(A,C)$ 相对一对概率乘积有迹范数一致有界的核，由[分隔壳的两次 Hilbert–Schmidt 分解](../../ising-ii/compact.md#不同参考律之间的分解)即可。中间壳可在半径 $16r$ 取，所需的两处删边费用由[固定比例分片](../stress/volume.md#一张切口的代价)给出。为将 (1) 的其余项也放在这对参考上，分别在每端的参考加入相应各个有号因子的变差测度再归一。新旧总质量比一致有界，故原核迹范数至多乘一常数，新增有限项是二阶范数一致有界的秩一核。对差核使用[共同高斯取号 (1)](../channel/round.md#一次开方)，由 (2) 开方即得 (1)。

## 条件联合律

取两只半径 $r$ 的盒记录 $A,B$，中心相距至少 $4Dr$。$Y$ 是两只半径 $Dr$ 盒以外原角的任意共同通道。以 $F_i,G_j$ 表上述固定表在两处的平移，$\lambda_i,\eta_j$ 表相应有号测度，略去格距标记。则
$$
 \begin{aligned}
 \Sigma&=\mathcal L(A,B,Y)-\int
       \mathcal L(A\mid y)\otimes\mathcal L(B\mid y)\otimes\delta_y
                                                   \,d\mathcal L_Y(y),\\
 \Sigma_*&=\sum_{i,j}\lambda_i\otimes\eta_j\otimes
                         (\operatorname{Cov}(F_i,G_j\mid Y)d\mathcal L_Y),\\
       \boxed{\quad
           \limsup_{r\to\infty}\|\Sigma-\Sigma_*\|_1\le C_q D^{-q}.
               \quad}                                                \tag{3}
 \end{aligned}
$$
只需对 (1) 的表预先取更大的固定指数，例如 $4q$。此式不以 $Y$ 的似然下界为前提。

先在第一份联合律对 $A$ 用 (1)，保留 $B,Y$。其后需要在 $E[F_i;B,Y]$ 中替换 $B$。对 $(F_i,Y)$ 作为 $B$ 外侧的记录，再用 (1)，在两侧把 $F_i$ 截到 $D^q$ 取加权边缘。变差的上极限至多 $C_q D^{-3q}$。放开截断时每个余项都只需估计
$$
                E[|F_i|(1+|G_j|); |F_i|>D^q]\le C_q D^{-q},
$$
由各自的固定高矩即可。故第一份联合律以所需精度换成
$$
                 \sum_{i,j}\lambda_i\otimes\eta_j\otimes
                                  E[F_i G_j;Y] .
$$

再对第二份用 (1)。条件于 $Y$ 的 $A$ 核与 $\sum_i \lambda_i E[F_i\mid Y]$ 的变差距离在真实 $Y$ 下的均值至多 $C_q D^{-4q}+o_r(1)$，对 $B$ 同理。两种距离的任一固定阶矩一致有界，由条件 Jensen 和表的矩界即可。故分别在条件乘积中替换这两个核，由一阶与三阶插值的二阶估计及 Cauchy 见误差上极限至多 $C_q D^{-q}$。两式相减即为 (3)。特别地，以 $d$ 表平均条件总变差，
$$
 \limsup_{r\to\infty}d(A,B\mid Y)
           \le C_q D^{-q}+C_q\limsup_{r\to\infty}
                      \sum_{i,j} E|\operatorname{Cov}(F_i,G_j\mid Y)|.
                                                                    \tag{4}
$$

若两端再各自有独立报告或后处理，直接对 $A,B$ 作私有通道只减小 $d$。若条件中增加这两处独立报告的输出，则按[分开更新](wedge.md#有限条带)，$d$ 至多增加到原来的固定倍数。此时不需要 $Y$ 中有任何磁窗。误差只取决于两处空隙，允许另一端之外的观察数目随 $r$ 增长。
