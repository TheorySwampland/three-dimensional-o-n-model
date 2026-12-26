# 真端点的高斯报告与固定强度稀疏二值回答

三维最近邻自由 XY 在 $\beta_\chi$，假设非零全格距磁极限。沿用[后验四次和](infrared.md)，**无须标准柱曲率有界**。下面直接比较完整两端的平均条件总变差和互信息，允许保留每一份随机位置及问询方向。以下为研究推导，待复核。

## 实验

取报告区域 $H$ 为固定物理长方体或立方壳，$N=|H|\asymp L^3$，$a=1/L$，$c_a=b(a)^2L^3$。设 $E=(A,B)$ 是与私有报告噪声无关的任意资料，满足
$$
                     I(E:H)\le C L^{a_*},\qquad a_*<2-\Delta .     \tag{1}
$$
$H$ 在互信息中表示该区全部真自旋。**若两端分别是与壳各隔一段正比例距离的内盒与整个外部，(1) 已由[全对齐扭转及分片](layer.md#次线性熵)成立。** 这里不把 $\beta_\chi$ 等同于磁化阈值。

固定 $0<\alpha<1$，$0\le\lambda_i\le\lambda=t/c_a$，比较以下两个观测。

* $G$ 在每点读一次 $\sqrt{\lambda_i}s_i+N_i$，噪声独立标准二维高斯。
* $P$ 在每点以概率 $p_i=2\lambda_i/\alpha^2$ 独立激活。激活后独立均匀选 $k_i=1,2$ 之一，读一枚
  $$
                  \Pr(\sigma_i=\pm1\mid s_i,k_i)
                                =\tfrac12(1\pm\alpha s_i^{k_i}).
  $$
  计划 $M$ 给出位置及坐标，独立于自旋，足够大 $L$ 时 $p_i\le1$。

记 $d(A,B\mid G)$ 为平均条件总变差，$d_M(A,B\mid P)$ 在计划固定后对真实回答取平均。$I_M$ 同理。存在 $\xi,\eta>0$，使对 $1\le t\le L^\xi$，
$$
  \boxed{\begin{aligned}
      \mathbb E_M |d_M(A,B\mid P)-d(A,B\mid G)|^2
                                                     &\le C L^{-\eta},\\
      \mathbb E_M |I_M(E:P)-I(E:G)|^2
                                                     &\le C L^{-\eta}.
  \end{aligned}}                                                     \tag{2}
$$
若 $I(A:B)$ 有限，第二式也可改成
$$
       \mathbb E_M|I_M(A:B\mid P)-I(A:B\mid G)|^2\le C L^{-\eta}.
                                                                    \tag{3}
$$
用链式公式对 $E,A,B$ 分别应用第二式即可。

特别地，对 $\lambda_i=t/c_a$，[有号屏蔽 (S)](../pressure/kernel.md)等价于对所有有隙半径组，在先送格距再送 $t\to\infty$ 的次序下有 $d_M(A,B\mid P)\to0$ 于计划概率，见[双缓冲等价](../exit/buffer.md)。每个固定 $t$ 的回答总数期望为 $O(t/b(a)^2)=O(tL^{2\Delta+o(1)})$。由[严格指数](../endpoint/strict.md)，缩小 $\xi$ 后，在整个剂量范围内也可使回答数期望为 $o(L^{3/2})$。这是固定强度的一谐波回答，不是直接取号。[直接取号的后验模拟](interchange.md)使用了更强的信息上界。

## 随机次序的逐点替换

为在各点比较时使用同一个条件场，对 $0\le z\le1$ 令每点独立以概率 $z$ 使用 $P$，以概率 $1-z$ 使用 $G$。给出所用通道的选择，所有资料记为 $Y(z)$。给定某组选择时，平均损失和互信息均按该组的实验计算，随后才对选择取平均。关于 $z$ 求导，就是逐点取强制使用 $P$ 与强制使用 $G$ 的差，再对其它选择平均求和。

记 $Y_{-i}$ 为除当前点以外的报告和选择。对 $J=\varnothing,A,B,E$，令
$$
       m_{i,J}=\mathbb E[s_i\mid J,Y_{-i}],\qquad
            B_i=\sum_J\mathbb E|m_{i,J}|^4.
$$
条件 Jensen 及[后验四次和 (3)](infrared.md#结果)给
$$
       \lambda\sum_i B_i
          \le\lambda\sum_{i,J}\mathbb E
                   |\mathbb E[s_i\mid J,Y(z)]|^4\le C L^{-c} .       \tag{4}
$$
每个 $z$ 都用全表同一个 $Y(z)$ 作上界。两通道及附带选择的混合均满足所引单点参考熵条件。并且 $N\lambda^2\le C L^{-c}$，因为 $\Delta<3/4$。下文 $c>0$ 可缩小。

## 条件总变差的平滑

固定 $Y_{-i}$ 后，记 $P_0$ 为 $A,B$ 的条件联合律，$P_1$ 为条件边缘乘积。取 $\gamma=P_0+P_1$，$w=dP_0/d\gamma$。单点新报告的四个预测密度相对相应参考记为 $f_E,f_A,f_B,f_\varnothing$。它们由先前四份自旋预测混合相同单点似然得到。给出新报告后的条件总变差平均等于对 $\gamma$ 与新报告参考积分
$$
       \tfrac12|x-y|,\qquad
               x=w f_E,\qquad y=(1-w)f_A f_B/f_\varnothing .
$$
这是把两份后验分别乘回真实报告密度得到的。为保留对密度的齐次性，将绝对值换成
$$
         \phi_\epsilon(x,y)=
               \tfrac12\sqrt{(x-y)^2+\epsilon^2(x+y)^2},
              \qquad 0<\epsilon\le1.
$$
积分误差至多 $\epsilon$，且此式正是对最终条件联合律及边缘乘积作同一平滑，和选择何点最后揭露无关。

在零强度处比较两份平滑积分。视 $\phi_\epsilon(x,y)$ 为四个 $f$ 的函数。在 $f_J=1$ 的共同基点，两个实验的一阶似然系数都是某个参考向量与 $m_{i,J}$ 的点积。高斯用参数 $u=\sqrt{\lambda_i}$，向量为标准二维高斯。激活后的单问询用参数 $u=\alpha$，向量为均匀的 $\sigma e_k$。所有奇次项经参考平均为零，各 $f_J$ 的二阶导数单独平均也为零。两种参考向量的二阶矩为 $I$ 与 $I/2$，故由 $p_i\alpha^2/2=\lambda_i$，二次项完全匹配。

具体控制四阶余项如下。$\phi_\epsilon$ 的 $j\le4$ 阶偏导数绝对值至多 $C\epsilon^{-C}(x+y)^{1-j}$，由齐次性及在 $x+y=1$ 上根号内至少为 $\epsilon^2$ 即得。高斯的 $f_J$ 对 $0\le u\le1$ 在 $e^{\pm C(1+|z'|)}$ 之间，前四阶导数有相同类型上界，$z'$ 是新报告的标准高斯参考变量。故四阶余项积分至多 $C\epsilon^{-C}\lambda_i^2$。激活问询时 $f_J=1+u\sigma m_{i,J}^k$，各分母至少 $1-\alpha$。若 $M_0=|m_{i,A}|+|m_{i,B}|+|m_{i,\varnothing}|$，则
$$
      |x'|\le w|m_{i,E}|,\quad x''=0,\qquad
                |y^{(j)}|\le C_\alpha(1-w)M_0^j,quad 1\le j\le4 .
$$
复合的四阶导数于是由
$$
            C_\alpha\epsilon^{-C}
                       \big[w|m_{i,E}|^4+(1-w)M_0^4\big]
$$
控制，混合项按加权算术几何平均估计。保留这两个权使 $m_{i,E}$ 在真实联合律下积分，单端量则只需真实边缘。乘 $p_i\alpha^4$ 后，取 $Y_{-i}$ 的期望，得到每次替换误差
$$
                C_\alpha\epsilon^{-C}(\lambda_i^2+\lambda_i B_i).
$$
按 (4) 求和并积分 $z$，最后仅在两个终点撤销平滑。取 $\epsilon=L^{-c'}$、$c'$ 充分小，得 (2) 第一式中两份均值的幂次比较。

## 互信息

给定其余报告后，$I(E:\text{新报告}\mid Y_{-i})$ 是 $f_E\log f_E$ 与 $f_\varnothing\log f_\varnothing$ 的平均积分之差。高斯时每一项为
$\lambda_i\mathbb E|m_{i,J}|^2/2+O(\lambda_i^2)$，按同样的零点展开即得。问询时相应为
$$
           p_i\alpha^2\mathbb E|m_{i,J}|^2/4
                       +O_\alpha(p_i\alpha^4\mathbb E|m_{i,J}|^4).
$$
故由 (4) 同样得到 (2) 第二式中两份均值的幂次比较。

## 计划的方差

只取全问询表。令 $D(M)$ 为固定计划下平滑的平均条件总变差，或为固定计划下的互信息。将点 $i$ 强行从不问改为只问坐标 $k$，给出其余计划后，变化量的绝对值至多
$$
       C_\alpha\epsilon^{-C}\alpha^2
            \sum_J\mathbb E[|m_{i,J}|^2\mid M_{-i}] .
$$
互信息时可取 $\epsilon=1$。事实上这次只需在上面的单点计算中取到二阶，不使用匹配，只用公平参考使一次项消失。坐标可以固定。对 $M$ 作方差张量化，每点以不问时的值为比较常数，故只付 $p_i$ 乘变化量的平方。再用 Jensen 及 (4)，得到
$$
             \operatorname{Var} D(M)
                     \le C_\alpha\epsilon^{-C}\sum_i\lambda_i B_i
                     \le C_\alpha\epsilon^{-C} L^{-c}.
$$
仍取充分小的 $c'$，撤去平滑并合并均值比较，得 (2)。以上只控制两种实验之差，尚未证明它们本身在大剂量下使两端条件独立。
