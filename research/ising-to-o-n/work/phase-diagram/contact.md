# Q1　同址标签对的插入与真实热响应

固定三维最近邻零场偶周期立方体，$V=L^3$，$N\ge3$。写 $X,Y,Z$ 为三根正交轴分量，$\bar X=V^{-1}\sum_i X_i$。记
$$
  M_q=\langle\bar X^{2q}\rangle,\qquad \eta_q=M_q/M_{q-1},
               \quad M_0=1 .
$$
按 $M_q$ 的正权配对展开取图。即 $2q$ 个带编号的 $X$ 标签各自均匀选点，允许重合，逐点作球面配对，得到 $q$ 条路径和若干闭环，路径权一，闭环权 $N$。归一化图律记为 $\mathbb P_q$。$K$ 计所有格边副本，$P$ 计全部路径步数，$B=K-P$ 计闭环步数。定义
$$
   D=\sum_{a<b}\mathbf1_{\{x_a=x_b\}}
                     (1+(N-1)\mathbf1_{\{a\leftrightarrow b\}}).
$$
$x_a$ 为标签位置，$a\leftrightarrow b$ 表示同一条路径的两端。只要求两端同址，允许中间经过任意点。

## 一　精确插入

对总副本数的任意有界函数 $f$，
$$
 \boxed{\quad
 \mathbb E_q[D f(K)]=\frac{\binom{2q}2}{V\eta_q}\mathbb E_{q-1}f(K),
 \qquad
 \frac{\operatorname{Cov}_q(D,K)}{\mathbb E_qD}
    =\partial_{\log\beta}\log\mathbb E_q D
    =-\partial_{\log\beta}\log\eta_q .
 \quad}                                                             \tag{1}
$$
第一式可同时保留所有格边的副本数。选定两个标签并要求同址，付出 $1/V$，在该点把两个 $X$ 的乘积换为所有轴的平方和。若二者互接给 $N$，若分别接到其余标签只能选 $X$，给一。因此与 $D$ 的权完全相同。平方和恒为一，按格边幂逐系数即得。第二式用有限盒整函数逐项求导。

更具体地，从 $q-1$ 图均匀选点 $i$，设本点有 $n_i$ 个配对。以概率 $N/(N+2n_i)$ 将两个新标签直接配在一起，否则切断一个配对接入两标签，每个配对的两种顺序各有概率 $1/(N+2n_i)$。若切开闭环，损失的环权 $N$ 被新标签互接的权补回。若切开路径，新标签不互接。单点分母只增加 $N+2n_i$。随机选新标签编号后，所得正是 $\mathbb P_q$ 按 $D$ 乘权再归一化。该操作没有增加任何一步。

## 二　路径和闭环的精确分配

闭环 $C$ 的步数记为 $\ell_C$，令 $t_C=\sum_i 2n_i(C)/(N+2n_i)$，其中 $n_i(C)$ 计该环在 $i$ 的配对数。由上面的操作，切开已有路径时总路径步数不变，切开环时其全部步数归入路径。故
$$
  \frac{\operatorname{Cov}_q(D,P)}{\mathbb E_qD}
    =\mathbb E_{q-1}P-\mathbb E_q P+
                    \frac1V\mathbb E_{q-1}\sum_C t_C\ell_C .         \tag{2}
$$
闭环式中则把 $P$ 换为 $B$ 且最后一项反号。

固定 $q\ge1$，在 $\beta_L\to\beta$ 有序时写 $m,a,b$ 为[两种长度](loop.md)的磁化及单点、近邻纵横差，$d=3\beta b$。令 $n_q=N+2q$，则
$$
    \boxed{\begin{aligned}
     \frac{\operatorname{Cov}_q(D,P)}{V\mathbb E_qD}
          &\longrightarrow-\frac{2Nd(1-a)}{n_{q-1}n_q},\\
     \frac{\operatorname{Cov}_q(D,B)}{V\mathbb E_qD}
          &\longrightarrow \frac{2Nd(1-a)}{n_{q-1}n_q}.
    \end{aligned}}                                                   \tag{3}
$$
因 $d>0$ 和单点有限能量使 $a<1$，这里两项严格反号。

证明时记 $A_Y=\beta_L V^{-1}\sum_{ij}Y_iY_j$，$Q_Y=V^{-1}\sum_i Y_i^2$，无向边各一次。$\langle\cdot\rangle_j$ 为按 $\bar X^{2j}$ 倾斜的自旋律。剪边与[开环计数](length.md#二开环与一次额外访问)给出
$$
 \frac{\mathbb E_q P}{V}=\langle A_X-A_Y\rangle_q,\qquad
 \frac1{V^2}\mathbb E_{q-1}\sum_C t_C\ell_C
                  =N\langle Q_Y(A_Y-A_Z)\rangle_{q-1}.
$$
第一式中 $Y$ 两标签消去剪开闭环的贡献。第二式先给选点两个 $Y$ 标签，必须彼此连通。再用 $A_Y-A_Z$ 标记这条返回路径上的一步，其余 $X$ 路径均不受标记。把两枚 $Y$ 接回恢复闭环，需补 $N$，两次序给 $t_C$ 中的二。零步不贡献。

由[全盒方向极限](loop.md#局部与整盒的磁化方向)，在 $j$ 权下极限方向 $u$ 按 $u_X^{2j}$ 倾斜。$A_Y$ 趋于常数加 $d u_Y^2$，$Q_Y$ 趋于常数加 $a u_Y^2$。球面矩给两式右侧的极限分别为 $2qd/n_q$ 及 $2Nad/(n_{q-1}n_q)$。代入 (2) 即得第一行。总副本数除以 $V$ 在两种固定标签数下均趋于同一均值，因为 $\mathbb E_j K/V=\langle\sum_i A_i\rangle_j$（此处 $i$ 遍历分量），故由 (1) 得第二行。

## 三　让标签数增长

任取 $q\to\infty,\ q/V\to0$，$\beta_L\to\beta$，有
$$
       \eta_q\to m_*(\beta)^2,\qquad
       \frac{V\mathbb E_q D}{q(2q-1)}=\frac{1}{\eta_q}.             \tag{4}
$$
确实，对任意 $t>m_*(\beta)$，由压强右导数及 Chernoff 界，$\Pr(|\bar X|>t)\le2e^{-c_t V}$，见[全盒磁化界](recolor.md)式 (3) 的凸性论证。$m_*=0$ 时同样成立，因为零场全部平移不变态的均值为零。由[全盒方向](loop.md)给下界，于是 $M_q^{1/q},M_{2q}^{1/(2q)}\to m_*^2$。若 $m_*>0$，用矩对数凸性夹在 $M_q^{1/q}\le\eta_q\le(M_{2q}/M_q)^{1/q}$。若 $m_*=0$，由[单侧荷源](charge.md)式 (2) 对 $Z=\bar X+\mathrm i\bar Y$ 有 $\langle|Z|^{2j}\rangle/j!$ 对数凹；乘入圆周矩后得
$$
       \frac{\eta_{j+1}}{\eta_j}\le\frac{2j+1}{2j-1}.               \tag{5}
$$
因为 $M_j=\binom{2j}j4^{-j}\langle|Z|^{2j}\rangle$。故 $\eta_q\le C M_q^{1/q}$，直接把 $\eta_k\ge\eta_q(2k-1)/(2q-1)$ 从一乘至 $q$ 即可。这给零极限。

取 $q=\lfloor\sqrt V\rfloor$，则有序时 $\mathbb E_q D\to2/m_*^2$，无序时趋于无穷。对任意有序 $\alpha$ 及 $\theta>\alpha$，重入到 $\theta$ 等价于
$$
  \int_\alpha^\theta
       \frac{\operatorname{Cov}_q(D,K)}{\mathbb E_q D}
                        \frac{d\beta}{\beta}
      =\log\frac{\eta_q(\alpha)}{\eta_q(\theta)}
                    \longrightarrow+\infty .                         \tag{6}
$$
此式对每一列 $1\ll q\ll V$ 都成立。式 (3) 的常数则只对固定 $q$ 证明，不能直接代入增长的 $q$。

## 四　合并两项后的均方控制

在 $q\ge2$ 时，直接用自旋律得
$$
  \begin{aligned}
   \frac{\operatorname{Cov}_q(D,K)}{\mathbb E_q D}
       &=\beta\operatorname{Cov}_{\langle\cdot\rangle_q}
                        \left(\frac{\eta_q}{\bar X^2},U\right),\\
   \operatorname{Var}_{\langle\cdot\rangle_q}
                         (\eta_q/\bar X^2)
       &=\eta_q/\eta_{q-1}-1\le2/(2q-3).
  \end{aligned}                                                       \tag{7}
$$
$U$ 为所有无向近邻点积之和。第一行即 $\beta(\langle U\rangle_{q-1}-\langle U\rangle_q)$，第二行用 (5)。因此任意正紧逆温区间 $J$ 上
$$
 \boxed{\quad
     \int_J\left|\frac{\operatorname{Cov}_q(D,K)}{\mathbb E_q D}
           \right|^2\frac{d\beta}{\beta}\le C_J V/q .
       \quad}                                                         \tag{8}
$$
因为 $\partial_\beta\langle U\rangle_q=\operatorname{Var}_{\langle\cdot\rangle_q} U$，而 $|U|\le3V$。取 $q=\lfloor\sqrt V\rfloor$ 时均方根为 $O(V^{1/4})$。进一步对任意发散的慢尺度 $w_V=o(V)$，可取 $q=\lfloor V/w_V\rfloor$ 把均方根降到 $O(\sqrt{w_V})$，同时保留 (6)。

这里减慢上界的发散并不排除重入。事实上各点重复两次的项给 $M_q\ge (2q-1)!!(NV)^{-q}\prod_{j<q}(1-j/V)$。每个不同位置平方积至少为 $N^{-q}$，因为通过与另一未用分量平方相减并配对，$\langle X_i^2 F(X)\rangle\ge\langle F(X)\rangle/N$ 对非负系数单项式成立。故 $\eta_q\ge c q/V$（$q\le V/2$），而 (6) 右侧至多为 $\log w_V+O(1)$。需要进一步利用符号或矩随标签数的联合限制。
