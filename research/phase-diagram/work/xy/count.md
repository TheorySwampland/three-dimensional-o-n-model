# 给定全部无向次数时两条普通链的合并

研究推导，待复核。有限连通零场铁磁 XY，$Z(J)$ 表示按乘积概率 Haar 先验计算的配分。每条无向边的耦合 $J_e>0$ 可以不同。对总荷为零的整数表 $P$，令 $Z_P$ 为未归一的带荷积分。对 $J$ 的各次幂用 Taylor 展开，$[m]$ 表示取 $\prod_e J_e^{m_e}$ 的系数，$m$ 就是全部无向次数。对给定的 $m$，用 $N_P(m)$ 表示给每个副本编号后散度为 $P$ 的定向数。

## 真空配分的逐系数比较

对任意两组逐边因子 $0\le a_e,b_e\le1$，有
$$
  \boxed{\quad
        [m]\ Z(aJ)Z(bJ)\ \le\ [m]\ Z(abJ)Z(J).
  \quad}                                                            \tag{1}
$$
这是[真空乘积下界](../../../ising-to-o-n/work/large-charge/twotrail.md#真空比的乘性下界)在给定合计次数时所需的版本。确实将第一层角和第二层角写成 $\alpha-\delta,\alpha+\delta$。左侧一条边在指数中贡献
$$
       J_e\big[(a_e+b_e)\cos\nabla_e\alpha\cos\nabla_e\delta
                       +(a_e-b_e)\sin\nabla_e\alpha\sin\nabla_e\delta\big].
$$
当该边选 $m_e$ 份时，展开正弦与余弦的次数。所有边选定后角积分是同一实积分的平方。在右侧按两层系数 $1,a_e b_e$ 排列，余弦和正弦的两个系数分别是 $1+a_e b_e\ge a_e+b_e$ 及 $1-a_e b_e\ge |a_e-b_e|$，所以逐项支配。

## 条件概率

给定两组带标号的起终点 $u\to v$ 与 $x\to y$，记
$$
  P=u-v,\quad Q=x-y,\quad A=N_{P+Q}(m),\quad B=N_{P-Q}(m).
$$
假设 $AB>0$。在两份独立物理流上分别给源 $P,Q$，各自作均匀入出配对，条件于两份的合计无向次数 $m$。两条开链在 $z$ 的访问次数（含起终点）记为 $h_z,k_z$。则
$$
 \boxed{\quad
   \mathbb E_{P,Q}\left[\left.\prod_z\binom{h_z+k_z}{h_z}^{-1}
                                 \right|m\right]
                 \le \min\{A/B,B/A\}.
 \quad}                                                             \tag{2}
$$
若 $u=x$ 或 $v=y$，右边的 $A/B$ 项可乘 $1/2$。若 $u=y$ 或 $v=x$，则 $B/A$ 项可乘 $1/2$。

事实上固定一条步列 $\gamma$，按[单份配对的积分 (3)](../../../ising-to-o-n/work/large-charge/twotrail.md#一条和两条开迹的权)将真空配分乘回去，其权为
$$
        \prod_{e\text{ 沿 }\gamma}(J_e/2)
            \prod_z \frac1{h_z!}\;\mathbb E Z(J(t)),
        \qquad J(t)_{ij}=J_{ij}\sqrt{t_i t_j},
$$
其中各点独立，$\Pr(t_z>s)=(1-s)^{h_z}$，$0\le s<1$。两条路径分别取独立 $t,t'$，则 $t\wedge t'$ 对应合并后次数 $h+k$。在 (1) 取 $a_{ij}=\sqrt{t_it_j}, b_{ij}=\sqrt{t'_i t'_j}$，有 $a_{ij} b_{ij}\le\sqrt{(t_i\wedge t'_i)(t_j\wedge t'_j)}$。由真空系数非负，(1) 的右边可以换成 $Z(J(t\wedge t'))Z(J)$ 的对应系数。乘回两条步列的单项式和阶乘后，就把左边费用转入一份 $P+Q$ 图中的两条指定配对链和一份独立真空，合计无向次数不变。开链可能使用同一条底边，其各次使用仍有各自编号。

对步列求和，若两个同号端点重合，在 $P+Q$ 图中只用了两种终端指派中一种，故至多付 $1/2$。由[双角定向](../../../ising-to-o-n/work/switch/identity.md#定向数)，$[m]Z_P Z_Q$ 和 $[m]Z_{P+Q}Z$ 分别为同一正系数乘 $AB,A^2$，得 $A/B$ 一侧。反转第二条链不改变访问次数及合计无向次数，给 $B/A$ 一侧。

## 一个通行点的小值

取 $P=u-z,Q=v-z$。按[通行点表示](../../../ising-to-o-n/work/infrared/sharpness/flow.md#通行点及其矩)，有
$$
          p_z(m)=\frac{N_{u+v-2z}(m)}{N_{u-v}(m)}\in[0,1].
$$
在第一份流源 $u-v$、第二份真空的实验中，给定 $m$ 后，重新取向配对的开迹访问 $z$ 的概率正是 $p_z$。按 $p_z$ 乘权归一后，$m$ 的边缘就是给 $P,Q$ 两份独立源的实验。由 (2)，在后一个实验上有
$$
 \begin{aligned}
     \mathbb E_{P,Q}[-\log p_z]
         &\le (\log 2)\sum_i \mathbb E_P h_i\;\mathbb E_Q k_i-\log 2,\\
     \Pr_{P,Q}\{p_z\le 2^{-l-1}\}
         &\le 2\Pr_{P,Q}\left\{\sum_i h_i k_i>l\right\}
                       \qquad(l\ge0).
 \end{aligned}                                                       \tag{3}
$$
确实 $p_z\ge 2\mathbb E[2^{-\sum_i h_i k_i}\mid m]$，第一式由 Jensen，第二式在 $p_z\le2^{-l-1}$ 上用条件概率即可。第一式右边各单份均值至多为对应的[普通访问概率的固定倍数](../../../ising-to-o-n/work/large-charge/twotrail.md#单点次数与访问概率)，常数只需度与耦合上界。

(3) 保留了给定合计次数时的通行点小值，也允许先限制任意合计次数事件再使用条件式。它没有把小值换成一次相遇的概率。即使[普通桥的交点聚集](encounter.md)可用，多次相交时仍可能支付较大的条件对数费用。尚未得到带 $G$ 分母的定向能量比较。
