# Q1　实际变温的振幅损失与两轴二点函数

固定正紧逆温区间 $J$。本页只用零场偶环面。取边长 $R$ 的盒内均匀权 $f$，环面边长 $n\ge2R$。仍用[两轴分解](balance.md)的 $p_i=Y_i^2,\ q_i=X_i^2,\ F(p),\ G(q),\ b=\mathbb E F$。在每个 $\beta$ 上只对该温度的真实振幅分布计算。写 $D_i=\partial_{p_i} F$，并固定一个常数 $C\ge1$，使
$$
          d_i(p_{\ne i})\le D_i\le C d_i(p_{\ne i}),\qquad
             d_i=\min_{0\le p_i\le1}D_i .
$$
这个不依赖 $R,n,\beta$ 的常数由[双向响应式 (5)](balance.md)给出。$\lambda$ 是单轴 $p$ 的联合律。

## 一　条件于一张平面半径表的估计

令 $\mathcal R$ 记录整个平面的逐点半径 $\sqrt{p_i+q_i}$。给定 $\mathcal R$，平面角是耦合 $\beta\sqrt{p_i+q_i}\sqrt{p_j+q_j}$ 的零场圆周模型。定义
$$
   k_x=\mathbb E[X_x X_f\mid\mathcal R],\qquad
                b_0=\mathbb E[F\mid\mathcal R]=\sum_x f_x k_x .
$$
连通性和各点振幅非退化使所有 $k_x>0$ 几乎处处。下列 $A_{xy}=A_{xy}(\mathcal R)$ 为非负数，允许依赖整张平面半径表，要求
$$
                \mathbb E\sum_{x,y} A_{xy} k_x k_y\le b .
                                                                    \tag{1}
$$
于是
$$
  B_i=\sum_{x,y} A_{xy}K^q_{xi}K^p_{yi}
      \quad\Longrightarrow\quad
           \sum_i\mathbb E[B_iD_i]\le b .                           \tag{2}
$$

确实[两根恒等式 (6)](balance.md)的等号可在 $\mathcal R$ 下计算，因为全局平面旋转保持这张记录。两个符号层的条件协方差项仍然非负。上界直接由
$$
  \mathbb E[X_x X_f Y_y Y_f\mid\mathcal R]\le k_x k_y
$$
得到。给定 $\mathcal R$ 后再固定 $p$，$X$ 与 $Y$ 符号独立。前一对的条件均值随 $p$ 非增，后一对非降，因符号耦合与显式振幅同向变化。$p$ 在给定 $\mathcal R$ 后满足格条件，因其密度为两套一分量方向配分乘单点因子，见[半径格条件](../continuity/permanent.md#对较高维度的推论)。故两函数协方差非正。逐对乘 $A_{xy}$ 即得 (2)。

例如可以取
$$
      A_{xy}=f_x f_y/b_0,\qquad B_i=L_i^q L_i^p/b_0 ,
$$
也可按半径表任选一对根 $x,y$，只在该对取 $A_{xy}=b_0/(k_x k_y)$。这把原来确定根的选择扩大到了可按平面半径调整的根，每张表的归一化也可不同。若担心某些 $B_i$ 不可积，可以先截断系数。(2) 本身对非负系数用单调收敛即可。以下作为测度使用时选取可积的 $B_i$，例如第一种选择可积，因 $L_i^q L_i^p\le(F+G)/2$。

也可不条件于平面，直接用[原式 (6)](balance.md)取确定系数 $A_{xy}\ge0$ 满足
$\sum A_{xy}\langle X_x X_f\rangle\langle X_y X_f\rangle\le b$。

## 二　直接作用于真实温度导数

记 $U=\sum_{xy\ {\rm 近邻}}s_x\cdot s_y$，每边一次。称一组有限带号测度 $J_i$ 表示振幅的温度导数，如果对所有光滑 $A(p)$，
$$
          \operatorname{Cov}(U,A(p))
                      =\sum_i\int\partial_{p_i}A(p)\,dJ_i(p).        \tag{3}
$$
这是只在一个温度上的线性约束。它总有解。取独立同分布的 $(p,U),(\widetilde p,\widetilde U)$，令
$$
 J_i=\tfrac12\mathbb E\left[(U-\widetilde U)(p_i-\widetilde p_i)
            \int_0^1\delta_{\widetilde p+s(p-\widetilde p)}\,ds\right].
$$
直接积分即得 (3)。还可任选逐点替换两张记录的次序，把整条直线换为逐坐标线段。这里不要求特定解能达到下文的界。

将符号耦合中的显式升温并入，定义
$$
          T_i=J_i+\frac{p_i}{\beta}\lambda,\qquad
                  T_i=T_i^+-T_i^- .
$$
最后取 Jordan 分解。令 $P_i$ 表示忘掉本点 $p_i$ 的投影，$(P_i)_\#$ 表示推前，$\mu_i$ 是把完整自旋律乘 $B_i$ 后推前到 $p$ 的测度。假设某个 $\ell\ge0$ 满足逐点测度不等式
$$
 \boxed{\qquad
   (P_i)_\#(C T_i^- - T_i^+)
                        \ \le\ \ell\,(P_i)_\#\mu_i\qquad(\forall i).
 \qquad}                                                           \tag{4}
$$
特别当 $T_i=v_i\lambda$ 时，左侧只读给定 $p_{\ne i}$ 后 $C(v_i)_--(v_i)_+$ 的条件均值。式 (4) 允许出现负向位移，某些位置甚至可以有很大的损失。

**定理。** 凡满足 (1)–(4) 的表示均有
$$
          -\frac d{d\beta}\log(\beta b)\le\ell .                   \tag{5}
$$
证明只需利用 $F_\beta(p)=\beta^{-1}F_1(\beta p)$。右边的振幅平方允许大于一，符号模型仍然有定义。因此
$$
       b'+b/\beta=\sum_i\int D_i\,dT_i
          \ge\sum_i\int d_i\,d(T_i^+-C T_i^-)
          \ge-\ell\sum_i\mathbb E[B_i d_i]\ge-\ell b .
$$
首个等号中 $b'$ 包含真实边缘变化和给定振幅后的变化，第二个不等号中用到 $d_i$ 不含本点。(2) 给出最后一步。

## 三　若有重入，损失必须增长到什么程度

若 $\alpha<\theta$ 且 $m_\alpha>0=m_\theta$，则对每个充分大的 $R$，再取任意充分大的偶数 $n\ge n_0(R)$，每个几乎处处成立的可测上界 $\ell(\beta)$ 均须满足
$$
          \boxed{\quad
               \int_\alpha^\theta\ell(\beta)\,d\beta
                                    \ge\log R-O(1).
                 \quad}                                             \tag{6}
$$
确实，先对固定盒取环面极限，在起点用遍历分量磁化平方有 $b_\alpha\ge m_\alpha^2/N$，在终点用[遍历态高斯支配](../continuity/ergodic.md)有 $b_\theta\le C'/R$。故固定足够大盒后，足够大环面仍保留这些界至多常数倍的误差。积分 (5) 即得 (6)。终点磁化率可以无穷大。

进一步令 $y=\log(C_0/(\beta b))$，取 $C_0$ 使 $y\ge1$。对每个 $\beta$ 可根据该处的真实模型选择 (3) 的表示及 (1) 的根权，不需在不同温度间保持同一表示。若 (4) 可以取
$$
              \ell(\beta)\le L(\beta)y(\beta),
$$
那么 $y'\le L y$。重入要求 $\int_\alpha^\theta L\ge\log\log R-O(1)$。因此只需沿一列盒与环面得到积分一致有界的 $L$，甚至允许 $o(\log\log R)$。这给出允许相对损失随磁化变小而增长的判据。

在这个判据中，不需要先猜出目标温度的典型记录如何匹配原记录。困难转为对真实的协方差泛函 (3) 找到代价较低的表示。独立双份的直线公式只证明表示存在，尚未证明它或其它表示满足所需的 (4)。
