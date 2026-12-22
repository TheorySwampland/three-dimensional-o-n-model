# 弱化学势下无限路径的速度与零场扩散常数

在[速度变分式](velocity.md)中，先取真正的无限图，再让化学势趋零。在固定有序点，轴向净流除以化学势趋于刚度 $\rho$。本页进一步把净流拆成活跃路径条数所占的访问密度和每次访问的行进速度。以下为研究证明，待复核。

## 结论

三维最近邻单位球面模型，$N\ge2$ 为固定有限整数，取 $s=\log\beta$ 使 $m_*>0$。用[零场路径的布朗极限](wiener.md#定理)中的
$$
        d=d_s=i(\Pi_s)>0,\qquad
        D=\frac{\rho}{2d}>0 .
$$
其中 $D\Delta$ 为每步时间按空间缩放平方计算时的布朗生成元。令 $a\downarrow0$，取平移不变的无色图律 $\nu_a$ 满足
$$
        a J(\nu_a)-\mathcal D_s(\nu_a)
                          \ge g_s(a)-o(a^2).
$$
无限路径定向使 $v_1(P)\ge0$，平局取公平定向。则
$$
 \boxed{\quad
        \nu_a\Longrightarrow\Pi_s,\qquad
        J(\nu_a)/a\longrightarrow\rho,\qquad
        \mathcal D_s(\nu_a)/a^2\longrightarrow\rho/2 .
       \quad}                                                        \tag{1}
$$
在 $N\ge3$ 时还有
$$
 \boxed{\quad
       i(\nu_a)\longrightarrow d,\qquad
       \mathbb E_{\nu_a}\sum_{P:\,v_1(P)>0}n_0(P)\longrightarrow d .
       \quad}                                                        \tag{2}
$$
特别取平移遍历的**真正极大律**，由[所有线同速 (5)](velocity.md#四所有无限线同速)记公共速度为 $v(a)$。在 $N\ge3$ 有
$$
                \boxed{\quad v(a)/a\longrightarrow 2D\,\mathbf e_1 .\quad}
                                                                        \tag{3}
$$
在 $N\ge4$ 时，即使是前述任意近极大律，也有
$$
         \mathbb E_{\nu_a}\sum_{P\ {\rm 无限}}
                   n_0(P)\left|v(P)/a-2D\,\mathbf e_1\right|
                                   \longrightarrow0 .                \tag{4}
$$
(2) 还说明无限访问标记与无色图联合局部收敛。这里的速度先沿路径走到无穷求得，(3) 将它的线性响应与**未倾斜**的扩散常数对应。不含固定 $\beta$ 下 $\rho$ 的热导数。在 $N=2$ 下文只推出 (1) 和总流方向，未由此识别近极大律的路径密度。

**(1) 的证明。** 用[体压强二次项](../../continuity/pressure-stiffness.md#结论) $g_s(b)=\rho b^2/2+o(b^2)$。将同一试验放在 $b=(1\pm\epsilon)a$ 两处，先令 $a\to0$ 再送 $\epsilon\downarrow0$ 得净流结论，代回即得亏损。于是[熵紧性](moment.md#上极限及紧性)和[平衡律唯一性](equilibrium.md#平衡律唯一)给出局部收敛。用有限步没有闭合来放大无限访问指标，再送步数趋于无穷，有 $\limsup i(\nu_a)\le d$。若 (2) 第一项成立，这一截断的平均误差也就可任意小，证明标记收敛。

## 同一方向上的两项费用

以下比较适用于任何一列 $\nu_a$，只要求 $\mathcal D_s(\nu_a)=O(a^2)$。把无限线平稳地分配到 $b$ 个正交平面，$2b\le N$，每条在所分平面选一个定向。若有余轴，也可将一部分线留给中性轴，不给这部分定向。设
$$
        z_j=\mathbb E\sum_{P\to j}n_0(P),\qquad
        w_j=\mathbb E\sum_{P\to j}n_0(P)v(P)\in\mathbb R^3 .
$$
各量均可随 $a$ 变化。给定任意固定向量 $c_j\in\mathbb R^3$，有
$$
 \boxed{\quad
     \sum_{j=1}^b c_j\cdot\frac{w_j}a-\frac{\mathcal D_s(\nu_a)}{a^2}
       \ \le\ \frac{\rho}{2d}\sum_{j=1}^b|c_j|^2
               \left(z_j+\frac2N[d-i(\nu_a)]\right)+o(1).
       \quad}                                                        \tag{5}
$$
对未定向部分不取速度。右端只对 $d-i$ 这一差额分配各平面的维数比例。

为证 (5)，令 $P_j$ 为内部平面投影，$T_j$ 为相应单位转角生成元，记
$$
        A_k=\sum_j c_{j,k}T_j,\qquad
        B=-\frac{\rho}{2d}\sum_j |c_j|^2 P_j
                      +\frac{\rho}{Nd}\sum_j |c_j|^2 I .
$$
$B$ 实对称无迹，与每个 $A_k$ 对易。在每条正向第 $k$ 格轴的边上以
$$
                      \beta\exp(\mathrm i a A_k+a^2 B)
$$
为耦合矩阵，选择 $T_j$ 正向，使正向副本的权含 $e^{a c_{j,k}}$。另在每个平面的第一根轴及所有余轴上各加 $a^3$ 的齐次实场。在边长满足[五轮反射](fold.md#结论)整除条件的偶周期立方体取对数配分每点的上极限，记为 $P(a)$。这份配分为正，每个平面各用一对复坐标，场腿系数均正，可以按非负标签展开。则
$$
           \limsup_{a\downarrow0}
                \frac{P(a)-p(s)}{a^2}\le\frac{\rho}N\sum_j|c_j|^2 .
                                                                        \tag{6}
$$

给出 (6) 所需的[复键方差扣除](gauge.md#继续折叠与条件方差)的用法。这里各矩阵在空间上恒定，直接从整个周期盒开始，无须该文的单元铺满。沿任一 $a\downarrow0$ 取边长充分大且满足[五轮反射](fold.md#结论)整除条件的环面。对数配分和原压强的误差、改接周期的表面误差均可做到每点 $o(a^2)$。对三根格轴各自的常值单位表用同一批反射，折后每条边的第一阶矩阵是其中某一 $A_k$ 的带号像或零，实二阶项为 $-A_k^2/2+B$。切面上第一阶变为零的边，其二阶项中的额外部分按[折痕比例](gauge.md#以谱估计扣除后的代价)计，最后趋零。场项一致为 $O(a^3)$，在每个固定条件小盒及剩余点上取模多出的对数上界均为体积乘 $O(a^3)$。

因此沿用该文 (4)–(6) 的条件方差、谱估计和折痕计数，依次送 $a\downarrow0$、条件盒边长趋于无穷、反射误差趋零。结果为
$$
     \max_{|n|=1}\left\{\frac\rho2\sum_{k=1}^3 |A_k n|^2
          +\beta\sum_{k=1}^3\nu_n(s_0^{\mathsf T} B s_{\mathbf e_k})\right\}.
$$
这里 $s_x$ 指自旋，$\nu_n$ 是磁化沿 $n$ 的纯态。关键是两项须使用同一个 $n$，因为第二项从二阶开始，只在方差扣除的实接触项上增加一个局部读数，见[方向扰动 (5)](../../continuity/charge-length-limit.md#二正磁化时同时选择方向)。$B$ 无迹使第二项为 $d\,n^{\mathsf T} B n$，而 $\sum_k |A_k n|^2=\sum_j |c_j|^2 |P_j n|^2$。非常数项正好抵消，得到 (6)。

反向用[场腿处理悬腿](velocity.md#二热力学极限)。有限环独立均匀加标签，无限线按给定平面及定向加标签，未分配到平面的用中性实轴。由于在所有余轴都加了场，在盒面被割断的中性段仍保留原标签，从而完整保留它的 $B$ 项。截断的有限环也从原来的均匀标签继承。固定 $a>0$ 时悬腿换场腿的损失仍只按表面积计。每条有限环的 $B$ 项平均为零。无限访问的 $B$ 项按每步所属平面或余轴的本征值计算，得
$$
 \frac{P(a)-p(s)}{a^2}
  \ge -\frac{\mathcal D_s(\nu_a)}{a^2}+\sum_j c_j\cdot w_j/a
         -\frac{\rho}{2d}\sum_j |c_j|^2 z_j
         +\frac{\rho}{Nd}\sum_j|c_j|^2\,i(\nu_a).
$$
合并两式即证 (5)。

## 取等迫使密度与方向

在 (1) 的前提下，先只用第一平面，把所有线按第一坐标非负定向。由 (5) 对任意固定 $c$ 得
$$
           \limsup_{a\to0} c\cdot w_1/a
                              \le\rho(1+|c|^2)/2 ,
$$
因为 $i(\nu_a)\le d+o(1)$。所以 $w_1/a$ 的任一聚点模至多 $\rho$，而第一坐标趋于 $\rho$，必有 $w_1/a\to\rho\mathbf e_1$。若 $N\ge3$，将全部 $v_1=0$ 的线给余轴，取 $c=\mathbf e_1$，(5) 迫使
$$
       d\le z_1+\tfrac2N(d-i(\nu_a))+o(1)
                   \le (1-2/N)i(\nu_a)+2d/N+o(1) .
$$
这就得到 (2)。结合真正极大律同速，$w_1=i(\nu_a)v(a)$，即得 (3)。

最后令 $N\ge4$，任取一个随 $a$ 变化的平稳二分，将两类无限线都按第一坐标非负定向。已得 $z_1+z_2\to d$，$(w_1+w_2)/a\to\rho\mathbf e_1$。在 (5) 取 $c_2=\mathbf e_1,\ c_1=\mathbf e_1+t h$，$h$ 为任一固定单位向量，$t$ 为任意实数。消去常数项，
$$
       t h\cdot(w_1/a-\rho z_1\mathbf e_1/d)\le \rho t^2/2+o(1).
$$
先取正负两种 $t$，最后送 $|t|\downarrow0$，得括号内向量趋于零。对每根空间坐标，按 $v(P)/a-\rho\mathbf e_1/d$ 的该坐标符号二分，合计即得 (4)。
