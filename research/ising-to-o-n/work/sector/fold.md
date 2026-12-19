# 单份 XY 流的镜面折叠与临界二点下界

对三维最近邻铁磁圆自旋，记 $G_{ab}=\langle e^{i(\theta_a-\theta_b)}\rangle$，取零场无限体积自由态。$H=\{x_1=n\}$ 为过格点的镜面，$\vartheta$ 为关于 $H$ 的空间反射。记 $Q_n=[-n,n]^3\cap\mathbb Z^3$，$\beta_\chi$ 为磁化率发散阈值。下文证明固定 $\beta\ge\beta_\chi$ 时

$$
1\ \le\ 12G_{0,2ne_1}+
6\beta\sum_{\substack{x\in Q_{n-1},\ y\sim x}}
(G_{0x}-G_{0,\vartheta x})\,G_{y,\vartheta y}.
\tag{1}
$$

因此在 $\beta_\chi$ 或磁化阈值 $\beta_m$，第一项趋零，从而得到 [Duminil-Copin 与 Panis 的 Ising 反射估计 Theorem 1.2](https://www.unige.ch/~duminil/publi/2024_lower_bound_Ising.pdf#page=4) 的 XY 版本。本文给出研究推导，尚待复核。关键替换是把折叠流的边界连通集合换成每点一个 $[0,1]$ 参数，再对同一面独立抽两份参数。后一操作使访问代价与镜面差分开，不用假设这些参数的正关联。

## 有限图的折叠参数

先在关于点镜面对称的有限自由图上工作。记左内区为 $L$，镜面点集为 $S$，右内区为 $\vartheta L$。要求没有从 $L$ 到 $\vartheta L$ 的边。面内边将耦合平分给两半，其余各归一半。以 $J$ 记全图边耦合，$G$ 记当前全图二点函数。

**引理。** 有一个随机向量 $t\in[0,1]^L$。在面上及右侧延拓为零。记 $K_{uv}=\sqrt{t_ut_v}J_{uv}$，以及

$$
F_t(a,b)=\sqrt{t_a t_b}\,G_K(a,b).
$$

$G_K$ 取无源零场自由二点函数。对 $a,b,y\in L$，同一 $t$ 的律满足

$$
\boxed{\mathbb E(1-t_y)=G_{y,\vartheta y},\qquad
\mathbb E F_t(a,b)\le G_{ab}-G_{a,\vartheta b}.}
\tag{2}
$$

第一式也适用于面上 $y$。$b$ 在面上时第二式两边为零。

**证明。** 展开整图的一份有向流。折叠后把左半称为红层，右半称为蓝层。内边各编号副本有两种定向 $\eta,\alpha$。$\eta$ 是折叠后的原箭头方向，$\alpha$ 在红层等于 $\eta$，在蓝层等于 $-\eta$。给每条折叠边上 $m$ 个副本编号，其权为 $(J_e/2)^m/m!$，面内边用平分后的耦合。颜色与原方向恰好等价于两种定向。积分要求每个内点两种定向均平衡，外腿计入。**在镜面上只有 $\eta$ 要求平衡，$\alpha$ 的散度不限。** 这是同一份全图流的左右两半共用镜面自旋的结果。所有项非负，可按总次数截断后用单调收敛。

在 $L$ 各点独立对 $\alpha$ 入、出口取均匀双射，$k$ 对口的指定配对权为 $1/k!$。面上不配对。对于 $G_{ab}$ 的两条红色外腿，$\alpha$ 和 $\eta$ 的外荷都为 $a-b$。在 $\alpha$ 配对中，要么两条外腿直接接成一条完全位于 $L$ 的开迹，要么各自通到镜面。后一种质量恰为 $G_{a,\vartheta b}$。确实，把从 $b$ 端到镜面的那一段的 $\alpha$ 方向反过来，保持 $\eta$ 不动，沿途的配对仍合法，面上允许改变 $\alpha$ 的散度。$\alpha$ 的外荷变为 $a+b$，$\eta$ 仍为 $a-b$，对应红正腿 $a$、蓝负腿 $b$。反向时两条 $\alpha$ 外腿同号，必各通镜面，沿同一条段反转即可恢复。这一双射保权，也允许 $a=b$ 时的两个分别标号的端点。因此

$$
G_{ab}-G_{a,\vartheta b}
=\text{两条外腿在面外直接配对的归一化质量}.
\tag{3}
$$

以真空为主，披露所有接触镜面的 $\alpha$ 迹，包括只含一条面内边的迹。对 (3) 的直接配对项也作同样披露。记录这些迹的 $\eta$ 方向。设在内点 $v$ 披露了 $h_v$ 对口，未披露部分含 $m_v$ 对口，包括可能的外腿。若 $h_v>0$，拆

$$
\frac{1}{(h_v+m_v)!}
=\frac{1}{m_v!}\int_0^1 t_v^{m_v}
           \frac{(1-t_v)^{h_v-1}}{(h_v-1)!}\,dt_v .
\tag{4}
$$

若 $h_v=0$ 则取 $t_v=1$。给定披露部分，在余图不用附加任何回避条件，因为余图顶点都在 $L$，且所有已披露的内点配对完整保留。固定边上披露哪几份副本的二项系数恰把边重数阶乘拆为两个阶乘，重标号时各按原次序即可。每个未披露的半边及外端分到 $\sqrt{t_v}$，故余图耦合为 $K$。

在每个内点，已披露部分的 $\eta$ 散度是偶数，记为 $2q_v$。在镜面所有边均已披露，故 $\eta$ 仍满足镜面平衡。已披露部分在内点的 $\alpha$ 散度为零。因此在余图的两层都要插入相同的整数荷 $q$。以 $Z_K(q)$ 表示余图在 $L$ 上带荷 $q$ 的单份未归一化积分。用 $d\rho$ 收纳披露部分的权、(4) 的积分测度以及全图配分函数的倒数。对未披露的配对和定向求和，真空和直接配对的质量分别给出

$$
1=\int Z_K(q)^2\,d\rho,\qquad
G_{ab}-G_{a,\vartheta b}
=\int \sqrt{t_a t_b}\, Z_K(q+a-b)\,Z_K(q)\,d\rho .
\tag{5}
$$

直接配对项在余图中必然接通，因为没有其他未配对端。特别地，取 $a=b=y$，用 $G_{yy}=1$ 得 $\int t_y Z_K(q)^2 d\rho=1-G_{y,\vartheta y}$。故取 $d\mathbb P=Z_K(q)^2\,d\rho$ 后，(2) 第一式成立。

同时交换 $a,b$ 后，(5) 左边不变。由圆周 Ginibre 不等式，

$$
\frac{Z_K(q+a-b)+Z_K(q-a+b)}2
\ \ge\ Z_K(q)G_K(a,b).
$$

这是 $\cos(q,\theta)$ 和 $\cos(\theta_a-\theta_b)$ 在无荷自由律下的正协方差，证明见[自由态二点估计](../infrared/scale.md)。在 (5) 中取两种次序的平均即得 (2) 第二式。这里没有除以 $Z_K(q)$，零权扇区无妨。证毕。

## 带参数的 Simon 判据

回到任意有限 XY 图。给定 $t_v\in[0,1]$，定义 $K,F_t$ 如前。设 $a$ 在 $t$ 的支撑内，$b$ 在支撑外。则

$$
G_J(a,b)\ \le\ (1-t_a)G_J(a,b)
+\sum_{u,v}\frac{J_{uv}}2 F_t(a,u)(1-t_v)G_J(v,b),
\tag{6}
$$

其中求和遍历有向邻接对。这个不等式容许部分衰减而不要求 $t$ 是指示函数。

**证明。** 使用[有向路径的逐步删除展开](../infrared/scale.md)，也可参照 [Graham，式 (2)、(3) 与附录 A](https://hexagonmath.org/pdf/2612.03136v1#page=2)。将从 $a$ 到 $b$ 的一条完整路径写成 $p=(x_0,\ldots,x_k)$，每次到访包括末次停止都取一个标记 $s_i\in[0,1]$。令 $n_i=\#\{j>i:x_j=x_i\}$，$d_v=\prod_{i:x_i=v}\sqrt{s_i}$。路径带标记的权密度为

$$
Q_J(p;s)=
\left(\prod_{i<k}\frac{J_{x_i x_{i+1}}}2\right)
\left(\prod_{i=0}^k s_i^{n_i}\right)
\frac{Z(dJd)}{Z(J)} .
\tag{7}
$$

这里 $dJd$ 表示边权乘两端的 $d$。核对 (7) 时，每个较早的标记 $s_i$ 给同点后续的每次到访提供两个平方根，来自进出该点的两条边。若后续到访是末次停止，则出边的平方根由此前在目标点出发的附加因子补足。路径可以在目标点经过多次。

沿完整路径依次独立作概率为 $t_{x_i}$ 的存活试验，首次失败必存在，因为 $t_b=0$。若在 $a$ 初次即失败，得到首项。否则把路径切成存活的前段 $p_0:a\to u$、一步 $u\to v$ 和后段 $p_1:v\to b$，失败发生在所示的 $v$ 处。允许两段任一长度为零。以 $d^0$ 表示只用前段的标记，则由 (7)

$$
Q_J(p;s)=Q_J(p_0;s^0)\frac{J_{uv}}2\,d_v^0 d_b^0\,
 Q_{d^0Jd^0}(p_1;s^1).
$$

乘上前段各次的存活因子后，有

$$
\left(\prod_{x_i\in p_0}^{\text{按访问次数}}t_{x_i}\right)Q_J(p_0;s^0)
\le \sqrt{t_at_u}\,Q_K(p_0;s^0).
$$

确实，边权因子和端点平方根完全相符。对任意 $d_e'\in[0,1]$，$Z(d'J)/Z(J)$ 随每个 $J_e$ 递减，因对数导数为 $d_e'G_{d'J}(e)-G_J(e)\le0$。把 $J$ 缩为 $K$ 所以只会增大配分比。又 $d_v^0 d_b^0\le1$，对后段求和至多为 $G_J(v,b)$，这是 Ginibre 单调性。再乘 $1-t_v$，对前段和连接边求和便得 (6)。证毕。

若 $t$ 是 $\mathbb Z^3$ 上任意固定有限支撑的参数，取自由盒极限得 (6) 的无限体积版。在 $\beta\ge\beta_\chi$ 时必有

$$
\boxed{1\le1-t_0+\frac\beta2\sum_{u\sim v} F_t(0,u)(1-t_v).}
\tag{8}
$$

当 $t_0=0$ 显然。否则若右侧严格小于一，(6) 移项除以 $t_0$ 后，在原点及其平移有有限程且总质量小于一的递推。迭代到达目标距离之前的固定比例步数，给出指数衰减，与磁化率发散矛盾。阈值处发散可由[有限集合判据的连续性](../infrared/scale.md)得到。

## 两份同面参数

对盒的六个镜面 $H=\{x_j=\pm n\}$，每面取两份**独立**的 (2) 参数 $t^{H,1},t^{H,2}$。对每个面都只需有限大、关于该面对称的自由盒，再逐面穷竭。具体地，可只保留 $Q_n$ 的参数，在 $Q_n$ 外置零，这只会降低 $F$。这些参数在紧立方体上取弱收敛子列即可同时保留 (2) 所需的估计，因有限图的 $F$ 对参数连续。每面取极限后再作独立抽样。记

$$
T_v=\prod_{H,i}t^{H,i}_v.
$$

它支撑在 $Q_{n-1}$。给每个样本用 (8)，再取平均。由 $1-T_y\le\sum_{H,i}(1-t_y^{H,i})$ 及 $F_T\le F_{t^{H,3-i}}$，对 $x\in Q_{n-1},y\sim x$，

$$
\begin{aligned}
\mathbb E[(1-T_y)F_T(0,x)]
&\le\sum_{H,i}\mathbb E[(1-t^{H,i}_y)F_{t^{H,3-i}}(0,x)]\\
&\le2\sum_H G_{y,\vartheta_H y}
 (G_{0x}-G_{0,\vartheta_H x}).
\end{aligned}
\tag{9}
$$

同理 $\mathbb E(1-T_0)\le12 G_{0,2ne_1}$。代回 (8)，由立方对称即得 (1)。这个步骤只要求一份参数提供点的平均衰减，另一份提供剩余两点函数的平均上界。它既没有要求披露后的参数满足 FKG，也没有要求六个镜面来自同一个全图样本。

## 二点函数与平方泡图的直接推论

以下取三维、$\beta_\chi\le\beta\le\beta_m$，令 $g(k)=G_{0,ke_1}$，$\chi_n=\sum_{x\in Q_n}G_{0x}$，$B_n=\sum_{x\in Q_n}G_{0x}^2$。使用[自由态红外与单调估计](../infrared/scale.md)及其[到磁化阈值的延拓](../infrared/sharpness/extension.md)，特别是

$$
g(3|x|_\infty)\le G_{0x}\le g(|x|_\infty),\qquad
g(k)\le C/(1+k).
$$

取 $n$ 充分大，(1) 第一项至多 $1/2$。若 $x_1\le n/2$，则 $G_{y,\vartheta y}\le g(\lfloor n/4\rfloor)$，这部分的和至多 $6\chi_n g(\lfloor n/4\rfloor)$。

说明靠近镜面的离散梯度界。对于每个整数 $j\ge0$，横向卷积核
$K_j(z-z')=G_{0,(j,z-z')}$ 满足 $K_j-K_{j+1}\succeq0$。确实，对任意有限实横向测试 $v$，数列 $a_j=v^{\mathsf T}K_j v$ 由格点面和半格点面两种反射正性非负且对数凸，且由 $\|v\|_1^2$ 有界，故递减。对 $K_j-K_{j+1}$ 用 Cauchy–Schwarz 便有

$$
|G_{0,(j,z)}-G_{0,(j+1,z)}|\le g(j)-g(j+1).
$$

轴向 $g$ 凸且递减。于是 $j> n/2$ 时，$g(j)-g(j+1)\le C g(\lfloor n/4\rfloor)/n$。对 $x_1>n/2$ 设 $k=n-x_1\ge1$，望远镜得
$G_{0x}-G_{0,\vartheta x}\le C k g(\lfloor n/4\rfloor)/n$。$k=1$ 时 $G_{y,\vartheta y}\le1$，$k\ge2$ 时至多为 $g(k)$。每层格点数为 $O(n^2)$。代回 (1) 得

$$
1\le C g(\lfloor n/4\rfloor)
\left(\chi_n+n\sum_{k=1}^n k g(k)\right).
\tag{10}
$$

这里 $k=1$ 的常数由 $g(1)$ 的单边正下界吸收。将 $n$ 换为 $4n$，并用 $k>n$ 的壳上 $n k\le k^2$ 及 $\sum_{k\le4n}k^2g(k)\le C\chi_{4n}$，得到

$$
\boxed{ g(n)\ge
\frac{c}{\chi_{4n}+n\sum_{k=1}^n k g(k)}. }
\tag{11}
$$

上述壳比较可把每个 $k$ 对应到 $|x|_\infty=\lfloor k/3\rfloor$。又有 $\chi_{4n}\le C\chi_n$，因外壳单点值至多 $g(n)$，而 $Q_{\lfloor n/3\rfloor}$ 上每个单点值至少 $g(n)$。

三个直接推论如下。

* $\sum_{k\le n}k g(k)\le C\sqrt{\chi_n}$。在 $\sqrt{\chi_n}$ 以下用红外上界，其余用上面的壳比较。以 $g(n)\le C\chi_n/n^3$ 代入 (11)，得 $\chi_n\ge c n^{4/3}$。
* 若 $g(n)=n^{-1-\eta+o(1)}$，则 $\eta\le 1/2$。否则可取 $0<\delta<1/2$ 使 $g(n)\le C n^{-3/2-\delta}$，与 (11) 矛盾。
* **$B_n\ge c\log n$**。对 $R_j=2^j$，置 $d_j=\chi_{R_j}/R_j^{3/2}$。对 (11) 中的一阶加权和按二进壳分组，使用 $\sum_{R_{l-1}<k\le R_l} k g(k)\le C R_l^{-1}\chi_{R_l}$，得到所有充分大的 $j$ 上

$$
1\le C d_j \sum_{0\le l\le j}2^{-(j-l)/2}d_l .
\tag{12}
$$

将 (12) 求和到 $J$，用 $2d_jd_l\le d_j^2+d_l^2$ 及几何级数，得 $J\le C\sum_{j=0}^J d_j^2$。再令 $b_l^2$ 为第 $l$ 个二进壳上的平方和，第零壳含 $Q_1$。对每壳用 Cauchy–Schwarz，

$$
d_j\le C\sum_{l\le j}2^{-3(j-l)/2} b_l,\qquad
\sum_{j\le J}d_j^2\le C\sum_{l\le J}b_l^2=C B_{R_J}.
$$

最后一步是可求和卷积的 $\ell^2$ 界。取 $J=\lfloor\log_2 n\rfloor$ 即得对数下界。这个求和也可直接用于满足相同反射下界的三维 Ising。它并不给出全部尺度的 $B_n\le C\chi_n^2/n^3$。
