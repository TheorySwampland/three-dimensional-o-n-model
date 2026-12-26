# 贯通一荷过根时的严格星增益

研究推导，待复核。固定有限 $N\ge2$。先在一般零场有限铁磁图上允许两枚标签随一个反射交换；然后取三维最近邻的周期横截面、无限时间柱。只在一荷扇区使用这项新比较。它不对密度固定的大荷给同一结论。

## 两枚标签可以互换

固定相邻点 $i,j$，两根标签 $A,B$ 是不含 $i,j$ 的非负自旋加权和，要求有一个保图、保强度的对称交换 $i,j$，并分别保持或互换 $A,B$。写
$$
   x=s_i\cdot s_j,\qquad
   P_k=\frac{N(A\cdot s_k)(B\cdot s_k)-A\cdot B}{N-1},
   \quad
   P_{ij}=\frac{N[(A\cdot s_i)(B\cdot s_j)+(A\cdot s_j)(B\cdot s_i)]/2
                              -x A\cdot B}{N-1}.
$$
设 $C_k=\langle P_k\rangle,\ C_{ij}=\langle P_{ij}\rangle$。则 $C_i=C_j\ge0$，且
$$
  \boxed{\qquad
        N(C_{ij}-C_i)
               \ge C_{ij}-\langle x P_i\rangle+c C_i .
       \qquad}                                                      \tag{1}
$$
只需两点总入射强度有共同上界，常数 $c>0$ 还可依赖 $N$。这将[角平分线 (3)、(4)](../neutrality/bisector.md#固定一条边的两端)用在两枚不同的标签上。

给定 $s_i,s_j$，令 $U,V$ 为和、差的单位方向，$Z$ 为任一垂直轴。记 $a,b,d$ 分别为 $A,B$ 在这三根轴上投影乘积的条件均值。$N=2$ 时略去 $d$ 和带 $N-2$ 的项。所需性质是
$$
                    b\le d,\qquad a-b=(1+x)Q(x),\quad
                        Q\ge0,\quad Q\text{ 不增}.                 \tag{2}
$$
第一项用 $V+\mathrm i Z$ 平面里的[同号协方差](../neutrality/bisector.md#固定一条边的两端)。在该处可分别对 $A,B$ 各作一次正荷微分。两变量实稳定近似在实背景的混合对数导数非正，故 $b-d$ 至多为两枚 $V$ 均值的乘积。这些均值或都为零，或互为相反数。

对第二项，仍按上述引用的两荷源多项式在两端固定复角 $1,z$，$|z|=1$，$x=(z+z^{-1})/2$。沿用其中正荷方向的两次插入，紧接着分别插入 $A$ 和 $B$ 在这个平面的复坐标。记两次插入比分别为 $f(z),g(z)$。取连通图与有正系数的标签，退化情形可补对称小边和小标签再传极限。在每个充分好的逼近上，两次比均为 Pick 有理函数，在正半轴非负，即
$$
                 a_0+b_0 z+\sum_\rho c_\rho z/(z+\rho),
                             \qquad a_0,b_0,c_\rho\ge0,\quad\rho>0.
$$
这里仅为分式的系数，与条件量无关。第一步只在两端交换下将 $A$ 改成 $B$，故**乘积**满足 $fg(z)=z^2 fg(1/z)$。由两端对称及内轴转动，
$$
                  H(x)=z^{-1} f(z)g(z)
$$
为 $x$ 的实有理函数，极限为 $a-b$。确实和、差方向上的对称混合矩为零，$U,V$ 分别在平分线和垂线上，故乘积的复相位去掉以后正好是这两项之差。

给出互换时的零点计算。每个因子除常数外只有非正实零点、负实极点，且零点和极点交错，由上式的导数在每个无极点实区间严格为正即得。对每个 $r>1$，在 $[-r,-1/r]$ 内，两个因子合计的零点数减极点数至多二。取端点避开所有零极点即可。在 $z\mapsto1/z$ 下配为两枚，$z=-1$ 则以偶重数出现。因此 $H$ 在 $[-(r+1/r)/2,-1]$ 内的零点数减极点数至多一。$H$ 的所有有限零极点都在 $(-\infty,-1]$，包括互相抵消后留下的点，$z=0,\infty$ 只映到无穷。又 $H(1)>0$。在 $-1<x<1$ 上对倒差和按距 $-1$ 从近到远分部求和，便得
$$
                       \frac{H'(x)}{H(x)}\le\frac1{1+x}.
$$
故 $H(x)/(1+x)$ 不增。实际图的条件配分在这一区间严格正，传极限得 (2)。

写 $p,q$ 为 $P_i,P_{ij}$ 的条件均值。按 $a+b+(N-2)d=\mathbb E[A\cdot B\mid s_i,s_j]$ 展开，
$$
 \begin{aligned}
       q-xp &=\tfrac{N}{2(N-1)}(1-x^2)(a-b),\\
       q-p &=\tfrac{1-x}{N-1}[a-b+(N-2)(d-b)],\\
       p &\le\tfrac{N}{2(N-1)}(1+x)(a-b).
 \end{aligned}
$$
因此 $N(q-p)-(q-xp)\ge \frac{N}{2(N-1)}(1-x)^2(a-b)$。右端的均值至少是 $C_i$ 的固定正倍，因为相对于 $(1+x)^2 Q$，剩余因子 $(1-x)^2/(1+x)$ 不增，可用与 $Q$ 的同向比较去掉 $Q$。$x$ 边缘相对先验内积密度的上下界只需两端度数权有界。$C_i\ge0$ 也由[过根的配对式 (5)](../doubling/share.md#以开迹的不同访问点为权)给出。

## 柱上的恒等式

取偶周期横宽 $L\ge4$，面积 $D=L^2$。时间方向取自由长柱，$A,B$ 分别为首末层自旋的算术均值。令 $G=\langle A\cdot B\rangle$。在中间某点 $i$，只把根的六条边强同乘 $e^s$，记在 $s=0$ 的导数为 $\delta_i$。让首末层到 $i$ 的距离都趋于无穷，写
$$
       p_L=\lim C_i/G,\qquad
       \theta_L=\lim \delta_i\log C_i,\qquad
       b_L=-\lim\frac{\delta_i(G-C_i)}{C_i}.
$$
$p_L$ 正是[普通开迹命中该点](../doubling/share.md#以开迹的不同访问点为权)的概率极限，因为在 $i$ 固定为 $e_X$ 时 $C_i=\langle A_XB_X-A_YB_Y\mid s_i=e_X\rangle$。$G-C_i$ 只计绕开根的部分，两项都用无标签的真空归一。

记 $E_L=\log(\lambda_0/\lambda_1)$ 为零场一荷相对首能量，$g_{ij}$ 为零荷真空的最近邻点积。则
$$
 \boxed{\begin{aligned}
       D p_L&\ge1,\qquad
       -2\beta\,\partial_\beta E_L=D p_L(\theta_L-b_L),\\
       \theta_L&\ge
            6\beta-\sum_{j\sim i}\beta g_{ij}-(N-1)+c_\beta .
 \end{aligned}}                                                     \tag{3}
$$
$c_\beta>0$ 在任一正紧温区可统一选取。

事实上对每个固定局部插入，乘 $A_\ell B_m$ 后的期望除以 $G$ 具有极限。把两头送到局部窗，端向量乘一枚实坐标后是两种相反一荷的线性组合；[柱首向量的正性](../../../ising-to-o-n/work/continuity/charge-face.md#转移和接触直线)给单荷首投影非零。对固定 $L$，极限与两头离开的相对速度无关，局部测试还可包括有限条指定边。这同样给 $\delta_i C_i/G,\delta_i G/G$ 的极限。每条开迹在此层至少访问一个点，水平平移给 $D p_L\ge1$。由单荷及真空首值单重，在各自扇区对转移微分给出 Feynman–Hellmann 公式。具体地，$\beta\partial_\beta\log\lambda_1$ 是一荷首态上一整步的真实能量期望，层内边两侧各一半，$\lambda_0$ 用真空。$G$ 的点积插入给同一读数，因为能量在内部旋转下不变。因此 $\lim\delta_i\log G=-2\beta(\partial_\beta E_L)/D$，每条边被两处根计入。分成 $C_i$ 和 $G-C_i$ 即得首行。

根上球面分部用 $P_i$ 的二次调和性，有
$$
                \beta\sum_{j\sim i}
                   ( C_{ij}-\langle x_{ij}P_i\rangle)=N C_i ,
                           \qquad x_{ij}=s_i\cdot s_j .
$$
确实球面 Laplace 本征值为 $2N$，切向梯度与 $s_j$ 的内积是 $2(P_{ij}-x_{ij}P_i)$。在每个邻点的 (1) 先除以 $G$ 再传极限。水平边用水平反射，竖边把两个端面选成关于该键中垂面对称。这时两枚端标签正好交换；对另外一根竖边可另选一对端面，因为上述极限相同。因此
$$
             \lim\frac{\beta\sum_{j\sim i} C_{ij}}{C_i}
                       \ge 6\beta+1+c_\beta .
$$
再用 $\delta_i\log C_i=\beta\sum_j\langle x_{ij}P_i\rangle/C_i
-\beta\sum_j\langle x_{ij}\rangle$ 给出 (3)。

## 发散点附近

在正紧逆温区间和其中的 $\mathcal D_N$ 上，存在其相对邻域和 $c>0$，使充分大的 $L$ 在该邻域有
$$
                        c\le\theta_L\le 2-c.                       \tag{4}
$$
上界由[星伸缩的指定外腿](../doubling/upper.md#指定外腿的位置)对每份位置及其非负加权和得到，两枚正腿在两端。下界用[真实正场的角平分线 (1)](../neutrality/bisector.md#两阶读数的局部温导)的
$$
     6\beta(1-g_h)-(N-1)+h(1-M^2)/M\ \ge\ c_0 .
$$
在 $\mathcal D_N$ 上先周期再撤场，$M/h\to\infty$ 由[弱场下界](../disorder/average.md)成立。最近邻点积 $g_h$ 趋于同一普通零场值 $g$，由[平移不变态分类与能量的唯一性](../../input/README.md#哪些温度必须分清)。故 $6\beta(1-g)-(N-1)\ge c_0$。柱真空的 $\sum_j g_{ij}$ 在 $L\to\infty$ 及温度趋向任一固定点时也趋于该点的 $6g$，因为其局部极限平移不变。由紧性、连续性和发散集的闭性给出 (4)。这里没有对任意边界 Gibbs 态作平移不变的推断。

例如 $a\in\mathcal D_N$，取任一固定 $b>a$，只需 $[a,b]$ 落在上述邻域内。则
$$
    \int_a^b Dp_L(\theta_L-b_L)\,\frac{d\beta}{\beta}
                         =2(E_L(a)-E_L(b))\le 2E_L(a)\longrightarrow0
$$
表示上界趋零，末步用[一荷质量](../../../ising-to-o-n/work/continuity/charge-mass.md#定理)。因此总能找到温度使 $b_L\ge \theta_L-o(1)$，即使区间右端仍然有质量也一样。这一层的补偿在有序区也会出现。还需识别无磁化时的差异，未从一荷过根部分的严格正号推出真实温度导数有正号。
