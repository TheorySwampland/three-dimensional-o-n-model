# 单侧薄层中由三阶响应选出的一个方向

**研究推导，待复核。** 用[逐面报告](plane.md)的无序对密度。在这页改回**确定精度**，评估每一枚新点时允许重新组合它以前的报告。以下在 $\rho<7/6$ 时把[同侧两端](front.md)的亏损下界推进到一个有正幂余量的充分条件。检验只取每个薄层上的一根实单位方向。它由已见报告选出，所需的是这一方向对**真实振幅**的矩。还没有把预先指定方向的界推到这根随记录变化的方向。

## 设置和结论

$N=3,4$，沿[同侧两端](front.md)的二荷纪录，
$$
      1<\rho<7/6,\qquad b=b_R,\quad Y=R^3 b^2,\quad
             \beta=3-2\rho,\qquad \gamma=3-18\rho/7>0.
$$
这里 $Y$ 专指二荷盒和的单位。取该文证明中的一侧磁窗 $f$ 与测量盒 $I$，$n=|I|\asymp R^3$。平移反射后，磁窗在第一坐标非正的过去，$I$ 严格在未来，直径及到磁窗的距离均为 $\asymp R$。沿用[逐面报告](plane.md)的 $F,G,D,h_i,c_i^P,C,\kappa^P$，特别 $P$ 是 $F,G$ 之一，$h_i\asymp b$ 于 $I$。上界用[远端壳平均](../twoplane/regular.md#结论)的同尺度上界。用确定时长 $0<\tau\le1$，每个位置最后都读到
$$
             O_i=\sqrt{\tau/Y}\,q_i+\xi_i ,
$$
各 $\xi_i$ 为独立标准正态。以下读部分精度时取各点独立的布朗观测，时长 $u$ 表精度 $u/Y$。

对每个 $i\in I$ 从远到近分解第 $i_1$ 面以前的点，取非空的
$$
      B=B_{i,l}=\{j\in I:l\le i_1-j_1<2l\},
                        \qquad l=1,2,4,\ldots .
$$
最后加上本面 $B_{i,0}$，记 $r_B=\max(1,l)$。当前薄层以往的都读到 $\tau$，本层各点只读到同一时长 $u\in[0,\tau]$，更晚的位置没有读。在该记录下取列向量
$$
        x_{i,B}^P(u)=\frac{\kappa^P_{i,B}}{\|\kappa^P_{i,B}\|_2}.
$$
分母为零时取零向量。对这根随机方向定义
$$
 \begin{aligned}
   L_{i,B}^P(u)
     &=\frac1{\sqrt{Y(r_B/R)^\beta}}\,
       \left(\mathbb E_s\left|
          \sum_{j\in B} x_{i,B;j}^P(u)(q_j-\widehat q_j)
                              \right|^4\right)^{1/4},\\
   A_i^P(\tau)&=\sum_B (r_B/R)^\gamma
         \frac1\tau\int_0^\tau \|L_{i,B}^P(u)\|_{28/3}^2\,du,\\
     A(\tau)&=\left(\frac1n\sum_{i\in I}
                  \sum_{P=F,G}(A_i^P(\tau))^{7/2}\right)^{2/7}.
 \end{aligned}                                                       \tag{1}
$$
内层 $\mathbb E_s$ 给定上述报告，外层范数对报告取。无须在每层、每点取历史上确界。

令 $\Delta=D(1+\log_+(8/D))$，在零处取零。有常数 $c,C>0$ 使
$$
 \boxed{\qquad
       \Delta<c\tau\quad\Longrightarrow\quad
          c\ \le\ C\tau\big(1+(\tau A(\tau))^{7/2}\big).
          \qquad}                                                    \tag{2}
$$
因此若 $D\to0$，在 $C\Delta\le\tau\le c'$ 上必有 $A(\tau)\gtrsim \tau^{-9/7}$，$C$ 充分大且 $c'$ 充分小。任意预定的单位方向，甚至仅依赖外加独立随机种子的单位方向，代替 (1) 的 $x$ 时，所得 $A(\tau)$ 一致有界。若能证明在一列趋零的固定 $\tau$ 上 $\limsup_R\tau^{9/7} A(\tau)\to0$，便得到严格正的四阶亏损下界。这里允许 $b_R/g_R\to0$ 和 $Rb_R\to0$。

## 一层的更新

对固定的 $i,P$，按上面的薄层顺序，顺次在每一层内同时测量各点。定义
$$
       M=\sup_s\left(\mathbb E(c_i^P(s))^2\right)^{1/2},
$$
上确界在从起时到最后一层结束的所有确定时刻取。每个时刻两份后验独立抽取。令 $Z_i$ 为[逐面式 (2)](plane.md#一枚新点的预测)中的非负无序对读数，当前层所有位置都计入。它满足
$$
 \begin{gathered}
     \mathbb E_s Z_i=c_i^P,\qquad
         \|Z_i\|_8\lesssim b (R/r_B)^\rho ,\\
     \sum_{j\in B} x_j\kappa_{ij}^P=
        \mathbb E_s\left[Z_i\sum_{j\in B} x_j
                     (q_j+q_j'-2\widehat q_j)\right].
 \end{gathered}                                                       \tag{3}
$$
第二个界的常数允许依赖 $\rho$。确实当 $l>0$ 时用[荷二预测 (3)](../../large-charge/tensorhardy.md#结论)的固定十六阶界，距离至少 $l$。由 $2\rho<3$，
$l^{-3}\sum_{Q_l}K\lesssim b^2(R/l)^{2\rho}$，超过 $R$ 的固定倍数部分用轴向比较。$l=0$ 时直接用 $b R^\rho\gtrsim1$。

取 (1) 的 $x$。在 (3) 作指数为 $4,4/3$ 的 Hölder，再在后验上用
$$
         \|Z_i\|_{4/3,s}\le
                 (c_i^P)^{5/7} \|Z_i\|_{8,s}^{2/7}.
$$
故对当前时刻的真实报告，
$$
 \begin{aligned}
   \mathbb E\sum_{j\in B}(\kappa_{ij}^P)^2
      &\lesssim Y (r_B/R)^\beta
                \|L_{i,B}^P(u)\|_{28/3}^2 M^{10/7}\|Z_i\|_8^{4/7}\\
      &\lesssim Y (r_B/R)^\gamma
                \|L_{i,B}^P(u)\|_{28/3}^2 M^{10/7} b^{4/7}.
 \end{aligned}                                                       \tag{4}
$$
第一行外层 Hölder 的三个倒指数是 $3/14,5/7,1/14$。这一步保留的是 $c_i^P$ 当前的二次矩。若对 $Z_i$ 先取全二次矩，所省的薄层幂次会丢掉。

[创新方程 (5)](plane.md#同时控制当前面的线性读数)对一批点原样适用，速率为 $1/Y$。因为 $c_i^P\ge0$ 且漂移非正，对它的平方用 Itô 公式，只须累计 (4) 除以 $Y$。所以
$$
          M^2\le h_i^2+
                  C\tau A_i^P(\tau) M^{10/7} b^{4/7},\qquad
          M^2\lesssim b^2\big(1+(\tau A_i^P(\tau))^{7/2}\big).
                                                                    \tag{5}
$$

## 合回同一个确定实验

现在按平面逐一向前，每面从零读到 $\tau$。当第一坐标为 $i_1$ 的面读到时长 $u$ 时，记录对自旋给出的似然与**以 $i$ 为目标重排时**的末层读到 $u$ 完全相同，分布也相同。只因所有精度确定，读完的往昔各点可只看各自的终值。因而此时可以对整面上每个点分别使用自己的 (5)。两个后验均值的鞅等距给
$$
      \sum_{P=F,G}\operatorname{Var}(\widehat P_{\rm end})
        \lesssim \frac{n b^2\tau}{Y}
                 \big(1+(\tau A(\tau))^{7/2}\big).                  \tag{6}
$$
另一方面在 $I$ 上取等权振幅和 $H$，归一到方差一。其归一化前方差 $\asymp n^2 b^2$，由[轴值和与盒内和 (6)](../../large-charge/tensorhardy.md#轴值和与盒内和)及纪录。故[确定轮廓的一次投影 (1)](../symmetric/projection.md#单次报告)的 $L\gtrsim1$，该处 $t\asymp\tau$。在 $\Delta<c\tau$ 时，$\operatorname{Cov}(\widehat J,\widehat H)\gtrsim1$，其中 $J=F/d+G/e$。由 Cauchy 得 (6) 左侧有正下界，证得 (2)。所引页使用的 $F,G$ 为物理读数的振幅条件均值，两种写法对所有报告均值一致。

还可在 $A$ 的相同定义下给出不用 $\Delta$ 内对数的较弱结论，
$$
                  D<c\tau\quad\Longrightarrow\quad A(\tau)\gtrsim1/\tau
                        \quad(0<\tau\le c').                       \tag{7}
$$
若 $\tau A(\tau)$ 充分小，将 (5) 后式代回前式，对各点求和，得逐面实验中
$$
   \sum_{i\in I}\sum_{P=F,G}\sup_{0\le u\le\tau}
       \mathbb E(c_i^P(i_1,u))^2
       \le 2\sum_i h_i^2+C n b^2
            \big(\tau A(\tau)+(\tau A(\tau))^{7/2}\big),
$$
此处 $c_i^P(i_1,u)$ 指在第 $i_1$ 面读到 $u$ 的值。各点协方差均值不增，且
$$
    \sum_i(h_i-\mathbb E c_i^P({\rm end}))
       =\operatorname{Cov}\left(\widehat P_{\rm end},
                                 \widehat{\sum_i q_i}_{\rm end}\right)
                                               \lesssim n b\sqrt\tau
$$
由 (6)。结合 $h_i\asymp b$ 得本面测量时两个 $c_i^P$ 相对 $h_i$ 的平方误差平均任意小。两后验均值的创新协变差积分因此至少为 $c \tau n b^2/Y$。最终后验上两磁读数正关联，故 $D\gtrsim\tau$，给出 (7)。

## 预定方向的费用

对宽度不超过 $2r$ 的任一薄层 $B\subset I$，$1\le r\lesssim R$，预先给定 $\|x\|_2\le1$ 及任一固定 $p\ge2$，有
$$
             \left\|\sum_{j\in B}x_j q_j\right\|_p
                          \lesssim_p \sqrt{Y(r/R)^\beta}.             \tag{8}
$$
确实用若干固定的两轴平方差表示 $q$，分别取偶次矩。对同一平面的每一份，按[分离多点 (1)](../twoplane/envelope.md#分离多点)给每个标号向最近的另一标号引一条边，边权取 $C b(R/(1+|i-j|))^\rho$，同点重复时距离用一。短距标签拆成普通腿的常数费用由 $b R^\rho\gtrsim1$ 保证。如此每一固定点的边权平方在 $B$ 上求和至多
$$
   C b^2 R^{2\rho}
       \sum_{a\ {\rm 二进},\ 1\le a\lesssim R}
                 a^{-2\rho} a^2\min(a,r)
                          \lesssim Y(r/R)^\beta .
$$
这里在 $a\ge r$ 用到了 $\rho>1$。接着用[最近邻二环与叶消去](../../large-charge/tensorhardy.md#求和与预测)，每条边由相应行和平方根和一份权的二范数支付，即得 (8)。

取 $p=28/3$，先按条件 Jensen 去掉后验中心化和内层四范数，费用至多乘二。故在任一固定记录进度下，预先给定方向的 (1) 范数有常数上界，这里的上界指外层积分以后。因 $\gamma>0$，每个目标的薄层权之和也一致有界。甚至允许实际方向在每层从任意预定的至多 $m$ 根方向中选择，所得外层范数至多增大 $m^{1/p'}$ 乘常数，对任意固定 $p'\ge28/3$ 成立，用 (8) 的 $p'$ 阶矩和最大值估计即可。所以在 $\tau\to0$ 及 $\Delta/\tau\to0$ 时，仅有 $1/\tau$ 的任意固定次幂个预备方向仍不足以解释 (2)。
