# 温度导数与随机多重图上的单位流

## 问题与结果

对三维铁磁 XY 模型，$\beta_\chi=\beta_m$ 的疑问尚未解决。以下给出一条无符号抵消的有限图表示和一个锐性判据，便于把问题改写为随机多重图上的电阻估计。使用双副本的初衷是绕过 [Graham，第 3 节](https://hexagonmath.org/pdf/2612.03136v1) 中全格点平方泡图可和性这个高维输入。下文的温度微分推导由 Ginibre 的双副本展开给出。开链的解释可与 [van Engelenburg–Lis，附录 A](https://arxiv.org/abs/2110.09465) 的双色回路比较。

取有限连通无自环图 $(V,E)$，允许平行边，$J_e>0$，零外场，自由边界。固定不同顶点 $x,y$，记 $h=\delta_x-\delta_y$。每条边任取一个参考方向 $e=(u,v)$，记 $d_e=\delta_u-\delta_v$，$C_e=\cos(d_e\cdot\theta)$，$S_e=\sin(d_e\cdot\theta)$，$C_h,S_h$ 同理。记 Gibbs 权重为 $\exp(\sum_e J_e C_e)$，参考测度 $d\theta$ 是 Haar 概率测度之积，$Z$ 为配分函数，$G_{xy}=\langle C_h\rangle>0$。

对于重数 $k\in\mathbb N^E$ 与整数荷 $a$，置

$$
W(k)=\prod_e\frac{(2J_e)^{k_e}}{k_e!},\qquad
A_a(k)=\int e^{ia\cdot\theta}\prod_e C_e^{k_e}\,d\theta .
$$

$A_a(k)$ 实且非负。把每条边的 $k_e$ 个副本编号并独立均匀定向，$A_a(k)$ 恰为净出量为 $a$ 的概率。因为余弦展开的每项都是一种定向，积分挑出净出量 $-a$，全反向给同数目的 $a$。

置

$$
\mathbb P_{xy}(k)=\frac{W(k)A_h(k)^2}{Z^2G_{xy}} .
$$

条件于 $k$，从净出量为 $h$ 的定向中均匀抽取一种。令 $j_e(k)$ 为 $e$ 上沿参考方向的有符号净流的**条件均值**。则

$$
\operatorname{div}j=h,\qquad
J_e\,\partial_{J_e}\log G_{xy}=
\mathbb E_{xy}\frac{j_e(k)^2}{k_e} ,
\qquad \frac{0^2}{0}:=0.                                                      \tag{1}
$$

对 $J_e=\beta K_e$，同一图上 $K_e>0$ 固定，求和给

$$
\beta\partial_\beta\log G_{xy}
=\mathbb E_{xy}\sum_e\frac{j_e^2}{k_e}
\ge \mathbb E_{xy}\,\mathcal R_k(x,y).                                        \tag{2}
$$

其中 $\mathcal R_k$ 是以重数为电导的有效电阻。最后一步是单位流的变分原理。这里的 $j$ 一般无需是最小能量流。

## 平方恒等式

对实荷的用法只取整数，记 $C_a=\cos(a\cdot\theta)$。两个副本角度写成 $\alpha+\gamma,\alpha-\gamma$，Haar 推前保持。对任意整数荷 $a,b$，展开 $2J_e\cos(d_e\cdot\alpha)\cos(d_e\cdot\gamma)$ 的指数得

$$
\sum_k W(k)A_a(k)A_b(k)
= Z^2
  \left\langle e^{i(a+b)\cdot\theta/2}\right\rangle
  \left\langle e^{i(a-b)\cdot\theta/2}\right\rangle
\quad(a=b\bmod 2).
                                                                            \tag{3}
$$

取 $a=b=h$ 即证概率归一化。由复制差乘积的半个期望，记 $\mathbf e$ 为重数空间第 $e$ 个单位向量，有

$$
\begin{aligned}
Z^2\partial_{J_e}G_{xy}
 &= 2\sum_n W(n)D_e(n)^2 ,\\
D_e(n)&=\int S_h S_e\prod_f C_f^{n_f}\,d\theta
       =\tfrac12(A_{h-d_e}(n)-A_{h+d_e}(n)).
\end{aligned}
$$

若 $k=n+\mathbf e$，则 $A_h(k)=(A_{h-d_e}(n)+A_{h+d_e}(n))/2$。两个数分别对应指定副本朝正向与反向，故

$$
j_e(k)=k_e \frac{D_e(n)}{A_h(k)} .
$$

若分母为零则 $D_e(n)=0$，那一项没有质量。用 $W(n)=k_eW(k)/(2J_e)$ 即得 (1)。全程有限图绝对收敛。与直接计数开链中两种颜色出现之差相比，先固定无向总重数可把相减变成条件定向偏差的平方。

## 通行点及其矩

若 $A_h(k)>0$，定义

$$
r_z(k)=\frac{A_{\delta_x+\delta_y-2\delta_z}(k)}{A_h(k)}\qquad(z\in V).
$$

有 $0\le r_z\le1$ 且 $r_x=r_y=1$。在上述条件定向中，每个平衡顶点将进入与离开副本作均匀随机双射。在 $x$ 留出一个均匀的起始出边，在 $y$ 留出一个均匀的终止入边，其余均匀配对。各点独立。这样得到一条从 $x$ 到 $y$ 的开链以及若干闭回路，每个副本恰使用一次。$r_z(k)$ 就是条件于 $k$ 开链访问 $z$ 的概率。

证明时只需考虑 $z\notin\{x,y\}$。暂不在 $z$ 配对。开链访问 $z$ 等价于从 $x$ 出发的链段先结束于 $z$，而非终止在 $y$。把该段反向，保留其上无序的半边配对，所得净出量为 $2\delta_z-\delta_x-\delta_y$。反过来，未在 $z$ 配对的这种图中，结束于 $x$ 的链段必从 $z$ 出发，反向即复原。两边各顶点（除 $z$）的配对总数只由度与净出量的绝对值决定，相等。用定向计数与全反向对称即得所称比值。特别地，分子非零必有分母非零。

闭回路反向不改变权重，故 $j_e(k)$ 也是开链在 $e$ 的有符号通行次数的条件期望。尤其

$$
|j_e(k)|\le k_e\min(r_u(k),r_v(k))\qquad(e=(u,v)).
$$

用 (3) 直接得到

$$
\begin{aligned}
\mathbb E_{xy} r_z
 &= \frac{G_{xz}G_{yz}}{G_{xy}},\\
\mathbb E_{xy} r_zr_w
 &= \frac{G_{zw}}{G_{xy}}\,
    \langle e^{i(\theta_x+\theta_y-\theta_z-\theta_w)}\rangle\\
 &\le \frac{G_{zw}}{G_{xy}}
       \big(G_{xz}G_{yw}+G_{xw}G_{yz}\big).
\end{aligned}                                                               \tag{4}
$$

末行使用 XY 的带电配对上界，例如 [Graham，附录 A 的配对证明](https://hexagonmath.org/pdf/2612.03136v1)。同一条开链访问两个点的联合概率一般不等于 $r_zr_w$；后者是同一 $k$ 上两次独立抽取定向、配对后分别访问两点的条件概率。

一个容易误用的地方是把通行点替换成支撑连通。取 $x$ 到 $y$ 的单重边，另从 $x$ 沿 $L$ 条连续双重边接到 $z$。给定该重数，$z$ 确定与源连通，但 $r_z=2^{-L}$，且侧支不承载平均净流。故只控制通行点的一、二阶矩尚未给出有效电阻下界。

## 区间锐性判据

若 $\beta_\chi<a<b<\beta_m$，取 $y=Re_1,\ x=0$。对包住二者的有限自由盒 $\Lambda$，由 (2)

$$
\int_a^b\mathbb E_{xy,\beta,\Lambda}\sum_e j_e^2/k_e\,d\log\beta
=\log\frac{G_{b,\Lambda}(x,y)}{G_{a,\Lambda}(x,y)} .
$$

令盒增长，右端由 [自由态谱与磁化阈值](extension.md) 至多 $\log R+C_{a,b}$。这里无需先取多重图的无限体积极限。若能对每一候选开区间在某无界尺度列把左端证明为超对数增长，就排除了中间相。甚至仅需沿该列把 $\log R$ 的系数严格提高到 $1$ 以上。

以下是存在中间相时关于承载边的必要条件。以 $|u-x|_\infty=\ell$ 到 $\ell+1$ 为割，令

$$
N_\ell(k)=\sum_{e\text{ 跨割}} k_e\,\mathbf1_{\{j_e(k)\ne0\}} .
$$

因净流为一，$N_\ell\ge1$ 对 $0\le\ell<R$ 成立。各割边不交，逐割用 Cauchy–Schwarz 有

$$
\sum_e j_e^2/k_e\ \ge\ \sum_{\ell=0}^{R-1} N_\ell^{-1}.
$$

取 $R=2^n$，$T_j=\sum_{2^j\le\ell<2^{j+1}}N_\ell$。则

$$
\sum_e j_e^2/k_e\ge\sum_{j=0}^{n-1}4^j/T_j .
$$

记 $\overline{\mathbb E}$ 为先按 $(\log(b/a))^{-1} d\log\beta$ 平均温度，再按源图取期望。固定 $R$，盒充分大时

$$
\sum_{j=0}^{n-1} \frac{4^j}{\overline{\mathbb E}T_j}
 \le\frac{\log R+C_{a,b}+1}{\log(b/a)}.                                      \tag{5}
$$

特别有 $\overline{\mathbb E}T_{n-1}\gtrsim R^2/\log R$，且至少半数二进环带满足 $\overline{\mathbb E}T_j\gtrsim4^j$，常数只依赖候选温区。通行点总期望与此比较须谨慎。即使 $\sum_z\mathbb E r_z$ 在相应环带内明显小于 $4^j$，仍可能存在很多带极小通行概率的承载边。当前缺口是定量排除这种分散，或构造比按固定格点割更有效的随机割。
