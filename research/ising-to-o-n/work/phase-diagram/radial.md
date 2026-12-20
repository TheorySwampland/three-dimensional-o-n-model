# Q1　给定剩余磁化时的路径与能量

沿用[逐条删路](split.md)和[横向二次型](quadratic.md)的偶周期盒，边长至少四。$N\ge3$，$q\ge1$。以下等式均在有限体积成立，不用磁化非零。两边的概率空间分开定义。

* 左边用 $2q$ 枚全盒均匀实标签的图，抽出所有标签路径，保留各边在路径上的步数 $P_e$。给定路径后，在点 $i$ 用 $N+2v_i$ 维球面，只用前 $N$ 维作相互作用，抽剩余自旋 $s'_i$，也只记前 $N$ 维。期望为 $\mathbb E'$。
* 右边用原零场自旋 $s$，按 $R^q$ 倾斜，$R=|M|^2$，$M=V^{-1}\sum_i s_i$。独立另抽 $B\sim\operatorname{Beta}(N/2,q)$。联合期望为 $\mathbb E$。左边的 $R'=|M'|^2$ 与右边的 $BR$ 同分布。

取任一协变对称矩阵 $F=F(s)$，本文用固定系数的自旋二次型
$\sum_{ij} f_{ij}(s_i s_j^{\mathsf T}+s_j s_i^{\mathsf T})/2$，允许对角项。记
$$
 u=M/|M|,\quad S=\operatorname{tr}F,\quad
 L=u^{\mathsf T}Fu,\quad T=(S-L)/(N-1),\quad \Delta=L-T .
$$
撇号表示用剩余自旋计算同一读数。零均值事件概率为零，可任取方向。条件于一路径表，各点先验的前 $N$ 维投影均无原子，故此说法也适用于剩余自旋。

## 一　逐层的均值公式

任意有界 Borel 测试 $g$ 均有
$$
 \boxed{\begin{aligned}
  \mathbb E'[g(R')T']&=\mathbb E[g(BR)T],\\
  \mathbb E'[g(R')\Delta']&=\mathbb E[g(BR)B\Delta],\\
  \mathbb E'[g(R')S']&=\mathbb E[g(BR)(S-(1-B)\Delta)] .
 \end{aligned}}                                                     \tag{1}
$$
对任意实边权 $w_e$ 和实点权 $c_i$ 取
$$
 F=\frac1V\left[\sum_{e=ij}\beta_e w_e\,
          \frac{s_i s_j^{\mathsf T}+s_j s_i^{\mathsf T}}2
                         +\sum_i c_i s_i s_i^{\mathsf T}\right],\qquad
 W=\frac1V\left[\sum_e w_e P_e+
                         \sum_i c_i(1-|s'_i|^2)\right].
$$
这里允许各边耦合 $\beta_e\ge0$ 不同。则
$$
 \boxed{\qquad \mathbb E'[g(R')W]
              =\mathbb E[g(BR)(1-B)\Delta].\qquad}                  \tag{2}
$$
特别地，单条边的步数和单点半径平方损失对应的右侧分别为非负测度。$w_e=1,\ c_i=-\lambda_q$ 时得到路径长度减去半径补偿的条件均值。不能在有 $g(R')$ 时直接把半径损失替成配对图的 $2v_i/(N+2n_i)$。

**证明。** 用与标签轴 $X$ 正交的两个互相正交的轴 $Y,Z$。因删路保留全部仅用这两轴的观测，其在剩余自旋下的期望等于原自旋按 $M_X^{2q}$ 倾斜后的期望。先取 $g(x)=x^p$，$a_p$ 是 $N$ 维均匀球面单轴 $2p$ 阶矩。球面上按 $u_Y^{2p}$ 倾斜，方向平方的 $Y,Z$ 分量均值分别为 $(2p+1)/(N+2p)$ 和 $1/(N+2p)$。再按 $u_X^{2q}$ 倾斜，就把两个分母都加 $2q$。这是各方向平方的狄利克雷积分。

具体地，对 $D=Y,Z$ 取 $j_D=2p+1,1$。对绕均值轴的转动先平均 $F$，得到 $TI+\Delta uu^{\mathsf T}$。将 $M_Y^{2p} F_{DD}$ 的删路等式除以 $a_p$ 后得到
$$
 \mathbb E'\!\left[(R')^p\left(T'+\frac{j_D\Delta'}{N+2p}\right)\right]
 =
 \mathbb E\!\left[(BR)^p\left(T+\frac{j_D\Delta}{N+2p+2q}\right)\right].
$$
其中额外的矩因子为 $\mathbb E B^p=(N/2)^{\uparrow p}/(N/2+q)^{\uparrow p}$。对 $p\ge1$ 两式相减，再用
$\mathbb E B^{p+1}/\mathbb E B^p=(N+2p)/(N+2p+2q)$，即得前两行。正次矩确定除零点外的有限带号测度，两侧在零点均无原子。最后用 $S=NT+\Delta$ 得第三行。

对 (2) 先只取边项。把 $R'\overset d=BR$ 写成未归一化积分。两边公共归一化为原零场未归一化的 $M_X^{2q}$ 积分，等于 $a_q$ 乘 $R^q$ 的相应积分。令 $\beta_e(t)=\beta_e(1+t w_e)$，在零处求导并除以 $V$。左边路径权给 $V^{-1}\sum_e w_e P_e$，剩余自旋给 $S'$，右边给 $S$。可逐项求导，因为有限图有界自旋的绝对指数级数连同固定阶导数局部一致收敛，删路后的有界测试只需乘上其上界。用 (1) 第三行消去剩余读数。对点项，$S$ 就是常数 $V^{-1}\sum_i c_i$，直接用同一行。相加即证。

## 二　原自旋上的一族单侧估计

设 $\theta=N/2$，$\mu$ 是**未倾斜**零场自旋的概率律。用 $B$ 的密度换元 $x=BR$，右侧倾斜与雅可比相乘后，除去公共常数为
$$
               x^{\theta-1}(R-x)_+^{q-1} R^{1-\theta}\,dx\,d\mu,
$$
$q=1$ 时零次幂读作 $\mathbf1_{R>x}$。因此对 $w_e,c_i\ge0$，任意 $0<x<1$，
$$
      \int (R-x)_+^q R^{-\theta}\Delta\,d\mu\ \ge\ 0 .              \tag{3}
$$
这里在 $R\le x$ 时整体取零。先由 (2) 得几乎处处，再用连续性。所有 $q$ 的 (3) 也可由 $q=1$ 对下限再积分得到。对一般实权，将左边除以
$\int_{R>x}(R-x)^{q-1}R^{1-\theta}\,d\mu$，即为 (2) 中 $\mathbb E'[W\mid R'=x]$ 的一个版本。

若 $\Delta_{ij}$ 对应于对称化的 $s_i s_j^{\mathsf T}$，则 (3) 对非边的 $\Delta_{ij}$ 也成立，只需加一条正耦合边，除去耦合后令其趋零。更具体地，把 $R$ 的幂从权中消掉。对所有 $a>1$，将 $q=1$ 的 (3) 对 $x$ 乘 $x^{a-2}$ 后积分，得
$$
                \int R^{a-\theta}\Delta_{ij}\,d\mu\ge0 .            \tag{4}
$$
对原始单位球面模型，负次矩的可积性可如下看出。盒内至少四个点，在乘积先验下，两点之和具有紧支撑密度，在半径 $r\in(0,2)$ 处正比于 $r^{-1}(1-r^2/4)^{(N-3)/2}$，这是用两点夹角余弦换元的结果。因 $N\ge3$，密度平方可积，故两对卷积有界，再与其余点卷积仍有界。有限图 Gibbs 权有界，所以 $R$ 的密度在零附近为 $O(R^{\theta-1})$，上式绝对可积。令 $a\downarrow1$ 可包括端点。将 $a-\theta$ 记作 $s$，这就把均值方向上的纵横差非负性延伸到了所有实幂 $s\ge1-N/2$，包括抑制大磁化的负幂。

还可在 (3) 中用 $\sum_{ij}\Delta_{ij}=V^2R$。对平移不变盒，取 $\Delta$ 对应 $Q=V^{-1}\sum_i s_i s_i^{\mathsf T}$ 或任一固定平移的点对平均，在 (4) 的同一范围得到
$$
       0\le\int R^s\Delta\,d\mu\le V\int R^{s+1}\,d\mu .
$$
若是非零的最近邻平移，立方对称下上界可再除以六。这里只得到矩阵逐项非负，不能按半正定矩阵使用。

## 三　与实际热导数的关系

写 $A$ 为 $w_e=1,c_i=0$ 的矩阵，$Q$ 为 $w_e=0,c_i=1$ 的矩阵，均匀 $\beta$ 下令 $F=A-\lambda_q Q$。取 $g=1$，由[横向二次型式 (3)](quadratic.md)及 (1)–(2) 知 $\mathbb E\Delta=0$。这只消去了全部剩余磁化层加权后的总和。若把原律的条件纵横差记作 $\delta(r)=\mathbb E_\mu[\Delta\mid R=r]$，则 (2) 给出每一层的净偏差，并且
$$
  \mathbb E'\left[\mathbb E'[W\mid R']^2\right]
  \le\frac{q(q+1)}{(\theta+q)(\theta+q+1)}
                            \mathbb E[\delta(R)^2].                 \tag{5}
$$
这是在右侧先给定 $BR$ 再用条件 Jensen。即使每一层的这个偏差都为零，仍要比较按 $R^q$ 倾斜前后的能量迹。式 (3) 只控制纵横差，未给出能量迹与 $R$ 的协方差符号。
