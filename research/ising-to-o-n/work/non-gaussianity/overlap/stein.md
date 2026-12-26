# 任意多处软衰减及首达系数的单轴分部积分

**研究推导，待复核。** 在[互补振幅](predict.md)中让第二块只有一根实轴。第一块的普通桥可以同时在任意多点衰减。条件于这根实轴的全表之后，衰减桥核对于一份相应改变的单轴密度给出精确的 Stein 恒等式。硬删除时剩下的漂移正是裸首达系数。以下不假设衰减核逐表半正定。

## 有限图

零场铁磁单位球面，固定整数 $N\ge3$。本页用**未乘 $\sqrt2$** 的实轴 $x_i=s_i^N$，记 $G=\mathbb E xx^\top$。令 $d=N-1,\ q_i=1-x_i^2$，条件于 $x$ 时剩下 $d$ 维是带实际平方半径 $q$ 的球面图。用
$$
             \mathcal H(q)=Z_d(q)\prod_i q_i^{d/2-1},\qquad
             \rho(x)=c\,e^{x^\top Jx/2}\mathcal H(q)
$$
记径向配分及单轴 Lebesgue 密度。给出点集 $D$，补集为 $S$，并取非负对角阵 $T$ 支在 $D$。定义对称核
$$
      K_{ij}(x)=\frac12\int_{\{\gamma\subset D\}}
         \exp\left(-\tfrac12\sum_{k\in D} T_{kk}T_k^\gamma\right)
                         d\mu^{d,q}_{ij}(\gamma),
$$
桥取[实际时间密度 (4)](../traceaxis/active.md#普通链的绝对时间)，$T_k^\gamma$ 为路径在 $k$ 的时间。令 $K$ 在 $D$ 外各行列为零。分母和真空用整张条件图。给出支在 $D$ 的实权 $f$，令
$$
                u(x)=J_{SD} K f,\qquad X_f=f^\top x .
$$
只取 $Kf$ 在 $D$ 上的行。$T=0$ 时 $u$ 正是[裸首达系数](predict.md#一张无场图和两个系数)，其中 $1/2$ 已计进 $K$。

对闭立方体上的一阶连续函数 $P$，有
$$
   \boxed{\quad
       \mathbb E[(X_f-x_S^\top u-x^\top T K f)P(x)]
                    =\mathbb E[(Kf)^\top\nabla P(x)] .
       \quad}                                                        \tag{1}
$$
更一般地，在以 $\exp(h^\top x-x^\top Tx/2)$ 倾斜归一的单轴律下，
$$
       \mathbb E_{T,h}[(X_f-x_S^\top u)P]
                    =\mathbb E_{T,h}[(Kf)^\top(\nabla P+h P)] .
                                                                    \tag{2}
$$
允许实列 $h$ 有符号，$S$ 可为空。特别 $S=\varnothing$ 时在零场有
$$
     \mathbb E_{T,0} K=\mathbb E_{T,0}xx^\top,\qquad
     \mathbb E_{T,h} x=(\mathbb E_{T,h}K)h .
$$
欲比较的[软衰减图](../fock/leaf.md#两种全图命题等价)的左端在本页单位却是 $\mathbb E_{0,0}K$，不能直接用前式代换。

## 首次停留的微分式

在 $q$ 坐标上处理分子。记 $R_i=\mathcal H(Kf)_i$，$i\in D$，$t_i=T_{ii}/2$。在起点只读第一份停留，随后终止或者走一步到另一个未删点，得
$$
 R_i(q)=\frac12\int_0^{q_i}e^{-t_i v}
      \bigg[f_i\mathcal H(q-v\mathbf e_i)
                +\sum_{j\in D}J_{ij}R_j(q-v\mathbf e_i)\bigg]dv.
$$
因此
$$
     2\partial_{q_i}R_i=f_i\mathcal H+\sum_{j\in D}J_{ij}R_j-T_{ii}R_i.
$$
$K$ 在开立方体连续，可由正配对级数或逐条路径积分得到。确实 $\mathcal H$ 在有界域有界，固定步数时把各处时间和限制在单纯形，长步列尾有阶乘控制。且 $|K_{ij}|\le\sqrt{q_iq_j}/d$，由放开限制后的物理二点即得。故 $R_i$ 在 $q_i\downarrow0$ 时趋零。用 $\partial_{x_i}q_i=-2x_i$ 和 $J$ 的对称性求和，得到
$$
          -\sum_{i\in D}\partial_{x_i}\big(\rho(Kf)_i\big)
                      =\rho(X_f-x_S^\top u-x^\top T Kf).
$$
边界项为零，分部积分即为 (1)。乘入密度得 (2)。

若从原图先抽未指定的桥真空并保留一条带相同衰减的普通桥，由[两块卷积](../traceaxis/color.md#一份公共的底层测度)，$\mathbb E K$ 恰是原图该桥的核除以二。这里真空仍是无场、无衰减的。

## 对一对预测的含义

取 $T=0$，$S$ 非空，$U=x_S^\top u$，令 $m=\mathbb E[X_f\mid x_S]$。则
$$
 \begin{aligned}
    \mathbb E[U\mid x_S]&=m,\\
    \mathbb E[(X_f-U)X_f]&=\mathbb E f^\top Kf,\\
    \mathbb E[(X_f-U)U]&=\mathbb E (Kf)^\top\nabla U .
 \end{aligned}                                                       \tag{3}
$$
首式用仅依赖 $x_S$ 的测试。末式 $U$ 允许直接代入。事实上在 $T=0$ 时将剩余配分作无场展开并积分停留，$\prod q_i^{d/2-1}$ 消去后分子是关于平方半径的非负幂级数的线性组合，每个非负源上的绝对值受放开路径的二点分子控制。把所有平方半径同时放大固定倍率即可控制全部固定次数的导数。分母 $Z_d(q)$ 在闭正立方体有正底。

令 $b=G_{SS}^{-1}G_{Sf}$。将三式代入并配方，得
$$
  \boxed{\quad
    \mathbb E(X_f-b^\top x_S)^2-\mathbb E f^\top Kf
       =\mathbb E(U-b^\top x_S)^2+
                           \mathbb E (Kf)^\top\nabla U .
    \quad}                                                           \tag{4}
$$
因此[整组硬删除](../fock/leaf.md#两种全图命题等价)需要负的导数项至少支付右侧第一项。对反射面的两份同窗之和，这正好是[一对磁窗的充分条件](../onset/gap.md#有限图上需要哪一项)。只用 (1) 和 Cauchy 不能推出这条方差比较。

还可以全用两张有重叠的条件图表示 (3) 中的非线性差额。设 $M=\mathbb E[X_f\mid s_S]$ 是给定完整自旋截面的预测。对任意 $D$ 端窗 $f$ 和相同的条件核 $K$，
$$
          \mathbb E[K_{ff}\mid x_S]-\operatorname{Var}(X_f\mid x_S)
                         =-\operatorname{Cov}(X_f,U\mid x_S).
$$
这由 (1) 再乘仅看 $x_S$ 的测试得到。若 $f\ge0$，由[真实自旋条件下的实场比较](../../continuity/real-wick.md#被标记的一条路)，还得到
$$
        -\operatorname{Cov}(X_f,U\mid x_S)
                   \ge -\operatorname{Var}(M\mid x_S).
$$
确实在完整自旋截面下避开核上控条件方差。先给定 $x_S$ 对该核再平均，等于左端所用的条件核平均，因为两块卷积转移避开路径时在 $S$ 上没有扣量，$x_S$ 的边缘保持不变。减去全方差分解即可。这里没有确定只给出 $x_S$ 后协方差的符号。
