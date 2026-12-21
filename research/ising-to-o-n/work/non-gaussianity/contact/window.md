# 纯接触长区间内两种谱的共同窗口

**研究稿，待复核。** 三维最近邻临界自由 XY。记
$$
             R_i=2^i,\qquad \eta_i=R_i^3g_{R_i}/X_{R_i},
             \qquad U_i=\log_2(g_{R_i}/g_{R_{i+1}}).
$$
本页 $U_i$ 是磁轴值降幅，$U(R)$ 仍为角流切向轴值。若方差归一有纯接触子列，则可选 $s<t$，$d=t-s\to\infty$，使
$$
        \sup_{s<i<t}\eta_i\to0,\qquad
                \sum_{i=s}^{t-1}U_i\le3d+o(d) .                    \tag{1}
$$
按[首次恢复](linear.md#选出轴值可比的纯接触列)，取 $\eta_s$ 小、$\eta_t\ge\eta_s$ 即可。若有 W 且 $p_+>3/2$，可直接取[单臂必须下降的长区间](../ratio/cliff.md#结论)，另外保留
$$
           d=o(s),\qquad R_i^{3/2}g_{R_i}\ge R_i^{c_*}
                                   \quad(s\le i\le t)
$$
的严格幂振幅。因为后一选择中 $\eta_s$ 有统一上界，而 $|\log\eta_t|=o(d)$，也有 (1)。

## 保留大多数半径

对某个固定 $C_0<\infty$，可以同时取至少 $9d/10$ 个 $j$ 满足
$$
 \begin{gathered}
      s+d/100\le j\le t-d/100,\\
      \sum_{i=j-h}^{j-1}U_i\le C_0 h\quad(1\le h\le j-s),\qquad
      \sum_{i=j}^{j+h-1}U_i\le C_0 h\quad(1\le h\le t-j).
 \end{gathered}                                                     \tag{2}
$$
确实对两方向用[单侧最大函数](../ratio/cliff.md#用一个二进比检测另一种异常)，各损失至多 $(3d+o(d))/C_0$ 个指标。此处无需假定法向单步有统一上界。

沿任意所选列 $R=R_j$，由[实相位下界 (1)](phase.md#结论)有 $Y_R\gtrsim1$。若 $Y_R$ 有界，则
$$
   \boxed{\qquad
       R^4\min(N(R),U(R))\gtrsim1,\qquad
       1/4+c\le b(2R)/b(R)\le 1-c .
   \qquad}                                                         \tag{3}
$$
这里 $c>0$ 可依赖角流振幅上界和 $C_0$，全程允许 $R^3g_R/X_R\to0$。更具体，取[角流质量轮廓 (3)](profile.md#归一的角流测度)的任一极限 $f$，则
$$
              \frac{f(u)}u\ \gtrsim\
                       \exp(-C\sqrt{1+|\log u|})\qquad(u>0).        \tag{4}
$$
因此对每个 $0<\epsilon<1$，极限质量概率满足
$$
                 \int M^{1+\epsilon}d\nu(M)=\infty,\qquad
                 \int M^{-1-\epsilon}d\nu(M)=\infty ,                \tag{5}
$$
端点处的被积式按极限解释，允许仅由原子 $\infty$ 和 $0$ 承担发散。特别若有限处没有零原子，必有正质量趋零；若无无穷端原子，则有限质量支撑无界。

### 对两端用相位

固定二进位移 $k\in\mathbb Z$，取极限 $y_k=\lim_R Y_{2^kR}=Y_R^{\rm lim}2^k f(2^{-k})$，其中 $Y_R^{\rm lim}$ 表所选有限振幅极限。记 $H=\log_2^+(1/y_k)$。$f$ 的正值由质量概率公式直接给出。若 $H$ 很大，则对 $0\le l\le H/2$，因 $b$ 不增，
$$
                    \lim_R Y_{2^{k+l}R}\le 2^{-H/2}.
$$
由相位下界，每个这样的整数 $l$ 都迫使
$\sum_{i=j+k+l-3}^{j+k+l+1} U_i\gtrsim H$，对充分大的所选 $R$ 成立。各 $U_i$ 至多重复五次，而 (2) 对整个区间的上界至多 $C(1+|k|+H)$。所以 $H^2\lesssim1+|k|+H$，得 (4) 的二进版本。固定倍率的 $b$ 比较给任意 $u$。

若正幂矩有限，则无 $\infty$ 原子，且 $u\ge1$ 时
$$
 \frac{f(u)}u=\int\frac{u(1+M^2)}{u^2+M^2}\,d\nu(M)
                  \le C u^{-\epsilon}\int (1+M^{1+\epsilon})\,d\nu.
$$
按 $M\le u$ 及 $M>u$ 即证，与 (4) 矛盾。负幂矩用 $M,u$ 同时取倒数，积分核不变。尤其 $\nu=\delta_0$ 与 $\delta_\infty$ 均不可能。由[轴值与逃逸判据](profile.md#逃逸的精确判据)即得 (3)，如无一致常数可在违例子列上再取极限。

## 另保留磁质量的下端

若只需固定正比例的指标，可在 (2) 的左侧比较中把 $C_0$ 改为 $15/4$，右侧保留 $C_0$ 充分大。计数只额外损失至多 $4d/5+o(d)$。取分离磁极限 $G$，有
$$
         G(x)\lesssim |x|^{-15/4}\quad (0<|x|\le1),\qquad
         G(x)\gtrsim |x|^{-C_0}\quad (|x|\ge1).
$$
由[分离磁图](../../embedding/association/harmonic-array.md#解析图)及位置比较得到。第一式的幂严格小于四，故[两点复转角](../../embedding/association/harmonic-angle.md#二点)时按立方周期 $\pi/2$ 已可消掉全部非零谐波。确实正深度的转移谱与锥先给复角增长 $O(e^{(15/4)|\Im\theta|})$，同[分离单质量的转角](../ratio/separated.md#一荷与一枚二荷的分离图)。无穷远有 $G(x)\lesssim |x|^{-1}$，由[逐点尺度比较](../../continuity/prediction.md#逐点的尺度比较)。故用[正深度的质量表示](../spectrum/charge.md#只用一荷和二荷取得分离核)，有 $G(x)=\int Y_m(x)d\mu(m)$。此处只在分离点取表示，未声称零点附近可积。第二式排除严格正的质量下端。特别若仅有有限个质量就必有零原子，[连续角流谱 (1)](pair.md)在 $Y_R$ 有界时给 $Y\,d\rho\ge dM/(8\pi)$。

## 不要求振幅有界的二择一

在 (1) 的任何区间上，对全部充分大的 $d$，以下至少有一项成立。

1. $Y_{R_s}\ge 2^{d/10}$。
2. 在满足 (2) 的指标中，有至少 $d/10$ 个具有
$$
          R_j^4 \min\{N(R_j),U(R_j)\}\ge c Y_{R_j}\ge c'
$$
   其中 $c,c'>0$ 固定。

事实上由[逃逸判据](profile.md#逃逸的精确判据)，只要 $Y_{2R}/Y_R\ge 2^{-1/2}$，就有 $R^4\min(N(R),U(R))\gtrsim Y_R$。这一步无需 (2)。若第二项不成立，(2) 中至少 $8d/10$ 个指标的振幅比小于 $2^{-1/2}$，其余指标至多为二。取最后一个满足 (2) 的指标 $j_*$，它有 $Y_{R_{j_*}}\gtrsim1$。只算到它以前的乘积，得到 $\log_2(Y_{R_s}/Y_{R_{j_*}})\ge d/5-O(1)$，故第一项成立。

这些选列没有要求单臂比例的下降本身发生在所选的多数步上。也未排除大振幅从区间左端进入后按接触项衰减。
