# 有限磁化率、非均匀易轴和全部方向的复场

研究推导，待复核。取有限整数 $N\ge2$，在偶环面上分出一根轴 $s_i=(X_i,V_i)$。考察实边作用加单点项

$$
 \sum_{ij}\big(J_{ij} X_i X_j+V_i^{\mathsf T}L_{ij}V_j\big)
           -\sum_i V_i^{\mathsf T}A_iV_i,\qquad
 J_{ij}\ge\|L_{ij}\|_{\rm op},\qquad A_i\succeq0.                   \tag{1}
$$

边只取原来的近邻，每边一次。允许再加任意的逐点复向量场 $h_i\cdot s_i$。记 $Z$ 为配分，距离 $d$ 用环面图距离。

**定理。** 若 $\beta\notin\mathcal D_N$，存在 $\epsilon,c,C>0$，对所有偶边长以及所有满足

$$
    |J_{ij}-\beta|+\|L_{ij}-\beta I\|_{\rm op}\le\epsilon,\qquad
            \|A_i\|_{\rm op}\le\epsilon,\qquad |h_i|\le\epsilon
$$

的上述模型，均有

$$
 \boxed{\qquad
       Z\ne0,\qquad
       |\langle s_i^a\rangle|\le C,\qquad
       |\operatorname{Cov}(s_i^a,s_j^b)|\le C e^{-c d(i,j)} .
 \qquad}                                                         \tag{2}
$$

复场下协方差按双线性计算。任意两个固定次数的自旋单项式的协方差也有两支撑间距的指数上界。常数可在 $\mathcal D_N$ 补集的紧子集上一致选取。反之，仅要求原模型在同一第一轴的齐次复场 $|h|<\epsilon$ 无零点，一致于偶体积，已足以推出 $\beta\notin\mathcal D_N$。

**易轴结论。** 取 [易轴模型](axis.md)，其单点项 $uX_i^2$ 对应 $A_i=uI$。任意 $N\ge2$ 的有限磁化率点在所有充分小的非负 $u$ 及单轴增键下仍无磁化。因而 $N=2,3$ 时，

$$
 \boxed{\begin{aligned}
  \beta\in\mathcal D_N
    &\iff\liminf_{t\downarrow0}m_X(\beta,\beta,t)/t>0\\
    &\iff\liminf_{t\downarrow0}m_X(\beta+t,\beta,0)/t>0.
 \end{aligned}}                                                   \tag{3}
$$

若把右侧任一条件换成存在趋零的正参数列使磁化严格正，等价仍成立。单轴扰动反推原图不可和的方向不要求[横向格条件 (2)](axis.md)，亦不要求 $N\le3$。

## 实稳定多项式的两个局部界

使用[任意分量的锥定理及其多项式逼近](../../../ising-to-o-n/work/continuity/cone-source.md#实铁磁图)。令 $h_i=(-\mathrm i x_{i0},x_i')$，把 $Z$ 看作 $x$ 的函数。记单点闭锥方向为 $a=(1,v)$，$|v|\le1$，其余点的速度均为零。在任一实 $x$ 且 $Z(x)\ne0$ 处记

$$
 B_{ab}=-D_a D_b\log Z,\qquad R_{ab}=\sqrt{B_{ab}} .
$$

这里 $a,b$ 各自带位置，允许方向或位置重合。则

$$
 \begin{aligned}
 B_{ab}&\ge0,\\
 |D_aD_bD_c\log Z|&\le2R_{ab}R_{ac}R_{bc},                            \tag{4}\\
 |D_aD_bD_cD_d\log Z|&\le C\sum_{\text{四边圈}}R_{ij}R_{jk}R_{kl}R_{li}. \tag{5}
 \end{aligned}
$$

求和按四个标号的三种无向圈。以下推导只需锥稳定性，特别不要求实基点本身定义正概率。

对任意有限列方向 $a_j$，

$$
        \left[\prod_j(1+t_j D_{a_j})Z\right](x)
$$

是 $t$ 的实稳定多重仿射多项式。事实上在逼近多项式上，每次乘入 $1+t_j D_{a_j}$ 都保持原开管及新变量上半平面中的无零性。沿 $a_j$ 方向的一元根均在闭下半平面，所以对数导数虚部非正，不能等于 $-1/t_j$。最后把 $x$ 特化为实值并传极限，常数项非零。二变量实稳定给出对数混合偏导非正，亦即 $B_{ab}\ge0$。

给第四个标号临时加入 $1+tD_d$，写 $q=t/(1+tD_d\log Z)$。此时的 $B_{ab}$ 变为

$$
 B_{ab}(q)=B_{ab}-qD_aD_bD_d\log Z+q^2 B_{ad}B_{bd}.               \tag{6}
$$

这个二次式对所有实 $q$ 非负，至多遗漏一点按连续性补上。判别式给出 (4)。同理 (4) 可用于加过这一因子的配分，由 (6) 得 $\sqrt{B_{ab}(q)}\le R_{ab}+|q| R_{ad}R_{bd}$。三阶读数在这次变换后是 $q$ 的至多三次多项式，线性项系数恰为 (5) 左边取绝对值前的读数。确实是对 $\log(1+tD_d\log Z)$ 求三次空间微分，取恰好一个 $q$ 的项。其绝对值对实 $q$ 至多为

$$
         2\prod_{ij\in\{ab,bc,ca\}}(R_{ij}+|q| R_{id}R_{jd}).
$$

先把三个 $R_{ij}$ 在上界中加 $\eta>0$，取 $T^{-1}=\max_{ij} R_{id}R_{jd}/(R_{ij}+\eta)$。在 $[-T,T]$ 用固定三次多项式的一阶导数估计，再令 $\eta\downarrow0$，得到 (5)。当最大值为零时可直接取任意大的 $T$。

## 改动实边和单点二次项

这一步保持 $h=0$，写 $G_{ij}=\langle X_iX_j\rangle$，$P_{ij}=\sqrt{G_{ij}}$。给定所有 $V$ 后第一轴的符号为铁磁 Ising，故 $G_{ij}\ge0$。由[最后一轴的协方差界](../../../ising-to-o-n/work/continuity/last-axis.md#两个比较)，任意单分量二点绝对值至多 $G_{ij}$，所以 $R_{ab}\le C P_{ij}$，位置分别为 $i,j$。实分量的微分都可用两个闭锥方向的复线性组合实现。

以 $D$ 表示一个单点或一条边的两端，记 $P_{iD}=\sum_{x\in D}P_{ix}$。以 $U_D$ 表示 (1) 内相应作用的一项单位系数微分，包括任一横向矩阵元。则

$$
    |\operatorname{Cov}(X_iX_j,U_D)|
       \le C\big(P_{ij} P_{iD}P_{jD}+(P_{iD}P_{jD})^2\big).
$$

确实四阶累积量用 (5)。圈包含 $ij$ 边时，$D$ 内的另一边至多一。其余圈和两种跨组配对均由后一项控制。另有

$$
          |\operatorname{Cov}(X_iX_j,U_D)|\le C_\beta G_{ij}.
$$

对横向插入先给定 $V$，由有界性与条件二点非负即得。对 $U_D=X_xX_y$，给定 $V$ 后由 Griffiths，

$$
  \langle\sigma_i\sigma_j\sigma_x\sigma_y\rangle
                   \langle\sigma_x\sigma_y\rangle
                      \le\langle\sigma_i\sigma_j\rangle,
 \qquad \langle\sigma_x\sigma_y\rangle\ge\tanh(J_{xy}|X_xX_y|).
$$

$J_{xy}\ge\beta/2$ 时足够吸收振幅 $|X_xX_y|$。两个上界取小，区分 $P_{iD}P_{jD}\le P_{ij}$ 与相反情形，得到

$$
     |\operatorname{Cov}(X_iX_j,U_D)|
                \le C_\beta P_{ij} P_{iD}P_{jD}.                    \tag{7}
$$

从原图沿直线插到目标作用，参数 $s\in[0,1]$，(1) 的约束始终保持。有限环面的 $G_{ij}$ 严格正，故

$$
     |\dot P|\le C\epsilon P (I+\mathsf A)P
$$

逐项成立，$\mathsf A$ 是通常的邻接矩阵。对非负矩阵用范数 $\|P\|_a=\max_i\sum_j e^{a d(i,j)}P_{ij}$，它对矩阵乘法次乘。由[有限磁化率下的一致指数尾](../../../ising-to-o-n/work/phase-diagram/susceptibility.md)，原图在某个 $a>0$ 上有 $\|P(0)\|_a\le C_0$。亦可直接从原图选定一张[切面](../../../ising-to-o-n/work/continuity/cut.md)系数严格小于一，再用局部收敛与紧性。积分给

$$
      \|P(s)\|_a\le C_0+C_1\epsilon\int_0^s\|P(r)\|_a^2\,dr .
$$

缩小 $\epsilon$ 后全段至多 $2C_0$。这一步对 $N=2$ 也成立，无须横向有两根轴。

## 全部实锥坐标的邻域

令 $\mathcal A$ 在每点包含 $(1,0)$ 及 $(1,\pm e_j)$，$1\le j\le N-1$。用这些方向从 $x=0$ 出发沿直线走向任一充分小的实 $x$，系数均为 $O_N(\|x\|_\infty)$。在尚未遇到零点时，由 (4) 沿途有

$$
  |\dot R_{ab}|\le C_N\|x\|_\infty
                         \sum_{d\in\mathcal A} R_{ad}R_{db}
                 \qquad(a,b\in\mathcal A).
$$

若某个 $R_{ab}$ 为零，先在左边根号内加任意小的正数，再积后送零。取上一节同样的范数，按方向标号取行和，距离只看位置。起点由上一节控制，故在一致小实盒内 $R$ 的带权范数一致有界。现在 $D_a\log Z$ 的变动也一致有界，因为沿途只求和 $B$ 的一行。在每个固定体积，$\log|Z|$ 的导数绝对值至多为常数乘体积，故不能在此盒中首次遇到零点。

## 实盒到复盒

给出所用的二维事实。实稳定二元多项式 $p(s,t)$ 若满足 $p(r,r)\ne0$ 于 $-2\le r\le2$，则 $p(\mathrm i,-\mathrm i)\ne0$。事实上最高次齐次项 $p_d$ 仍实稳定，由缩放和 Hurwitz 可知，故 $p_d(1,1)\ne0$。齐次化为三元式后，关于方向 $(1,1,0)$ 双曲。第三坐标非零时用实稳定，零时用最高次项。按 [Helton–Vinnikov 定理](https://arxiv.org/pdf/1411.1661#page=1)，适当归一化后有

$$
               p(s,t)=c\det(H+s A+t B),\qquad A+B=I,
                         \qquad A,B\succeq0 .
$$

确实 $H,A,B$ 实对称，正象限内 $\det(sA+tB)=p_d(s,t)/c\ne0$，从 $(1,1)$ 出发保持正定，取边界即得两个半正定性。由实对角线的假设，$H$ 的每个特征值绝对值大于二，$\|A-B\|\le1$，故上述复点可逆。常数多项式显然也满足断言。

现在考虑 $Z$ 以及任一方向 $a\in\mathcal A$ 所对应的

$$
             Z_a(x,w)=(1+wD_a)Z(x).
$$

后者也有实系数稳定多项式逼近，开管加上 $\Im w>0$。由上一节的实盒非零与一阶导数界，缩小半径后，两类函数在一致的实盒均不为零。对充分小复点 $x+\mathrm i y$（可包含 $w$），把 $y=b-c$ 写成两个逐点闭锥方向之差，二者范数至多 $C_N\|y\|_\infty$。例如取空间部分分别为 $y'/2,-y'/2$，两个时间分量分别取 $|y'|/2+(y_0)_+,|y'|/2+(-y_0)_+$。若有 $w$，对它用正负部分。

对每个稳定多项式逼近代入 $x+s b+t c$，得到实稳定二元式或恒零，由开方向逼近即可。在固定体积上，取足够靠后的逼近，实线段 $x+r(b+c)$ 全在上述非零实盒内且逼近非零。故二维事实排除该复点为逼近的零点。这个推理在任一更小的复盒上同时成立，因为固定体积的实闭盒紧。再由 Hurwitz，$Z,Z_a$ 在一致的复盒中都非零。于是 $D_a\log Z$ 在较小复盒内一致有界，否则选 $w=-1/(D_a\log Z)$ 即与 $Z_a\ne0$ 矛盾。Cauchy 估计给 $B_{ab}$ 一致有界。

要保留空间指数，对 $x+\mathrm i y$ 再缩小半径，使 $z\mapsto B_{ab}(x+zy)$ 在 $|z|\le2$ 上一致有界。在实直径上已有 $C e^{-c d(i,j)}$ 的上界，$i,j$ 为标号位置。对其绝对值取对数，在上半圆盘内用次调和性，$z=\mathrm i$ 处实直径的调和测度是固定正数，故仍有指数衰减。线性组合给出 (2)。对固定高阶累积量，保留最远一对标号再用 Cauchy 估计。两个单项式的协方差展开中每项至少有一组累积量跨越两窗，即得所述推广。

最后，原图在统一齐次复圆盘无零点时，取在零处为零的每点对数增压。其实部在半径 $r$ 上至多 $r$，由 Borel–Carathéodory 和 Cauchy 得二阶导数一致有界，等于 $\chi_L/N$。反向已证。对保持平移不变的实图，(2) 使每个齐次实方向的体压强在零点可微，反号对称给零导数。由 Gibbs 变分原理或有限盒割线比较，平移不变态的均值全为零。这证明了 (3) 所需的另一方向。
