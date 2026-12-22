# 把亏损的下界写成一次横向预测

**研究推导，待复核。** 采用[平方分解](flow.md)及其中 (2)。在所选点集上同步取 $A_i$ 为单位阵，只观测至确定的 $T<\infty$。以下将每个点的各个被读实坐标分开编号 $a,b$，$R_a,I_a$ 在同一点的各坐标上取相同值。置
$$
    r_a=\widehat R_a,\quad \iota_a=\widehat I_a,\quad
    y_b^a=\widehat{R_a Y_b}/r_a,\quad
    B_b^a(t)=O_b(t)-\int_0^t y_b^a(s)\,ds,\quad
    H_{ab}=\tfrac12\operatorname{Cov}(V,Y_aY_b).
$$
$y^a$ 是按一条从 $a$ 所在位置到 $f$ 的普通桥偏置后的预测。$\iota_a$ 用同窗桥的一枚实际时间偏置。这两份都是**原图零场**上的读数，至多用一条普通桥，且当前值只需 $O(t)$。$B^a$ 是第一种偏置下的创新。以下结论不再需要计算[适应方向](flow.md#使左边只有原图亏损)。

## 确定矩阵试验

任取确定的分段光滑实矩阵 $K(t),J(t)$，$0\le t\le T$，其中 $K$ 连续对称，$K(T)=0$，$J$ 反对称。写 $M=-K'$。用
$$
    U_a(t)=\sum_b\left[
              M_{ab}(t)O_b(t)+K_{ab}(t)y_b^a(t)+J_{ab}(t)B_b^a(t)
                         \right] .
$$
有
$$
    \boxed{\quad
      \left(\sum_{ab} H_{ab}K_{ab}(0)\right)^2
        \le \delta\,\mathcal E,\qquad
      \mathcal E=
         \int_0^T\sum_a
              \mathbb E\left[\frac{r_a^2}{\iota_a} U_a(t)^2\right]
                                                         \frac{dt}{t^2}.
         \quad}                                                     \tag{1}
$$
即使 $M$ 在有限个点跳跃也成立。时刻零可能有对数发散，可以为任意给定的 $K(0)$ 消掉。最后一节给出确定的选择。

## 有限图上的可积性

为处理下文随机积分，先说明对每个固定图有常数 $C<\infty$ 使
$$
       R_i^2\le C I_i,\qquad
           r_i^2/C\le\iota_i\le r_i^2.
                                                                    \tag{2}
$$
这里不要求 $C$ 在格距极限中一致。后两项由第一项、Jensen 和[仿射磁源 (1)](affine.md#后验的约束)取单点即得。对第一项，在给定 $Y$ 的圆周图记各点平方半径 $q_j=1-|Y_j|^2/2$。对每一条从 $i$ 到 $w$ 的简单路 $\pi$ 写 $d_\pi=f_w\prod_{j\in\pi} q_j$，包含两个端点，允许长度零。则 $R_i\le C_1\sum d_\pi$，$I_i\ge c_1\max d_\pi^2$。确实在圆周图对边的两个有向字符展开指数，一对普通端的每张非负图都含一条连接端点的有向简单路，连同实际端腿给出每个路点至少一份 $q_j$。其余因子可将半径放大到一并用绝对收敛。反过来，在同号二荷 $I_i$ 中仅沿一条 $\pi$ 放两份同向步就有正的 $d_\pi^2$ 倍，真空配分在固定图一致有界。只计正耦合边，共有有限条简单路。

记 $L_0(t)=L(t)-V_0$，则 $\widehat{L_0}=0$。由 (2) 和自旋的有界性，
$$
     \mathbb E[R_a^2 p_a^2]\le C\mathbb E[\iota_a p_a^2]
          \le C\mathbb E[(\widehat{L_0 Y_a})^2]
          \le C'\mathbb E L_0^2 .
$$
此处 $p_a=k_a$。对已局部化的方程只在未停时使用这条估计，右边可用停止过程的二阶矩。给定 $Y$ 后，$L_0$ 是初值 $V-V_0$ 减去 $\sum_a R_a\int p_a\,dW_a$。鞅等距和 Gronwall 给出有限时间上一致于局部化的二阶界。因此未停的这些加权随机积分都在二阶可积，有限时间内 $L_0$ 的上确界也在二阶可积。以下乘上创新或报告的计算可先局部化，再用二阶鞅极大界和 Cauchy。所有出现 $r_a$ 分母的动态公式也可始终乘回 $r_a$ 后再积分。

## 一个对称的导数

令 $v_a(t)=t^{-1}\int_0^t p_a(s)ds$，$\sigma_a=p_a-v_a$，用 $B=O-\int\widehat Y\,dt$ 表未偏置的创新。由[横坐标方程](flow.md#使左边只有原图亏损)同样的商法则，
$$
 \begin{aligned}
     D_{ab}&=\widehat{L_0Y_aY_b}
                   -p_a\widehat{R_aY_b}-p_b\widehat{R_bY_a}
                    =D_{ba},\\
    d(r_a p_a)&=\sum_b [D_{ab}+r_a p_a(y_b^a-\widehat Y_b)]\,dB_b,\\
    dr_a&=r_a\sum_b(y_b^a-\widehat Y_b)\,dB_b .
 \end{aligned}                                                       \tag{3}
$$
具体地，$r_a p_a=\widehat{L_0Y_a}$，微分时 $dL_0$ 给第 $b$ 个创新的系数 $-p_b\widehat{R_bY_a}$，其余系数是 $L_0Y_a$ 与 $Y_b$ 的后验协方差。故 $p_a$ 在第 $a$ 种偏置下为局部鞅，导数为 $D_{ab}/r_a$。还得到
$$
       \mathbb E[r_a(t)\sigma_a(t)B_b^a(t)]
                  =t^{-1}\int_0^t s\,\mathbb E D_{ab}(s)\,ds .
                                                                    \tag{4}
$$
事实上 $d(r_a\sigma_a)$ 的鞅系数是 $D_{ab}+r_a\sigma_a(y_b^a-\widehat Y_b)$，漂移是 $-r_a\sigma_a/t$。与 $tB_b^a$ 相乘时两项含 $y_b^a-\widehat Y_b$ 的漂移相消。由上一节的二阶估计及 $r_a^2\le C\iota_a$，$r_a v_a$ 在固定时间的二阶矩一致有界，因为
$\mathbb E[\iota_a(t) v_a(t)^2]\le t^{-1}\int_0^t\mathbb E[\iota_a(s)p_a(s)^2]ds$。
在远离零的区间以 (3) 的鞅系数和漂移可得上确界的二阶界。因此乘法公式能取均值，左端点送零的边界项消失。

## 两处报告的乘积

对任意实对称矩阵 $M$，先固定 $t>0$。由 $\widehat{L_0}=0$，用 $O(t)^\top M O(t)$ 作测试。给定 $Y$ 后应用布朗鞅等距，得
$$
  \sum_{ab}H_{ab}M_{ab}
        =t^{-1}\sum_a\mathbb E[R_a v_a(t)(M O(t))_a].
$$
左侧在未除 $2t^2$ 以前来自 $(V-V_0)$，右侧来自各 $\int p_a\,dW_a$，后者与该二次式的内积是
$2\mathbb E[\int_0^t p_a(s)ds\,(M O(t))_a\mid Y]$。
将刚得等式乘回 $t$ 再求导，用 $O(t)=tY+W(t)$。在右端写成 $\mathbb E[R_a\int_0^t p_a(s)ds\,(M O(t))_a]/t$，导数给
$$
    \sum_{ab} H_{ab} M_{ab}
       =\sum_{ab} M_{ab}\mathbb E\left[
               \frac{r_a\sigma_a O_b}t + r_a v_a y_b^a
                                      \right] .                     \tag{5}
$$
这对几乎所有 $t$ 同时适用于全部矩阵，由有限个基矩阵即可。

取 $M=-K'$，在时间上积分 (5)。用
$$
   \frac d{dt}\mathbb E[r_a v_a y_b^a]
                  =\mathbb E[r_a\sigma_a y_b^a]/t
$$
分部积分，因 $v_a'=\sigma_a/t$，期望内可换为 $R_a Y_b$。在零时 $p_a(0)=0$ 由同时反转 $Y$ 得出，且 $\mathbb E[r_a v_a y_b^a]\to0$，用 $y_b^a(0)=0$、有界性和上述二阶估计即可。再按 (4) 添加任意反对称矩阵项，得到
$$
        \sum_{ab}H_{ab}K_{ab}(0)
             = \int_0^T\sum_a\mathbb E[r_a\sigma_a U_a]\,\frac{dt}{t}.
$$
可先在 $[\epsilon,T]$ 上作上述运算，$\mathcal E$ 有限时右端收敛。由[适应费用 (4)](flow.md#在某段时间上加速或停读)知 $\int\sum_a\mathbb E\iota_a\sigma_a^2\,dt\le\delta$。Cauchy 即证 (1)。

## 去掉时间零点的奇性

记 $P_{ab}=\mathbb E[R_a Y_aY_b]/\mathbb E R_a$，更一般地给定 $K(0)$ 后置
$$
     L_{ab}=\sum_c K_{ac}(0)\frac{\mathbb E[R_aY_cY_b]}{\mathbb E R_a}.
$$
取 $M(0)=-(L+L^\top)/2$，$J(0)=-(L-L^\top)/2$，在零附近用光滑矩阵，再延拓到 $K(T)=0$。这些条件相容。各 $y_b^a(t)$ 是 $O(t)$ 和 $t$ 的函数，在零报告处为零，关于 $O(t)$ 的一阶系数是第 $a$ 种偏置下的协方差。每个有限图上这函数的任意固定阶导数有界，因为它们由有界变量的后验累积量给出。因此按该 Taylor 展开，$U_a(t)$ 的一次项完全消去，$B_b^a(t)-O_b(t)$ 的二阶范数为 $O(t^{3/2})$。有 $\mathbb E U_a(t)^2=O(t^2)$，由 (2) 可知 (1) 在零点可积。一般 $P$ 不对称，若取 $K(0)=I$ 而省略 (4)，无法这样逐行消掉 $P$。

该试验将适应方程的必要条件化成**普通的确定剂量横坐标报告**。例如只读一只盒子里的一个横色，$K(0)=I$，由球面旋转
$H_{aa}=-\mathbb E I_a/N$。这里仍可保留没有读到的其它横色，$R,I,Q$ 用先给定全部横色的定义再作条件平均，前述证明逐字适用。于是若 $\sum_a\mathbb E I_a\gtrsim m_R$，W 强制每种这样构造的 $\mathcal E/m_R^2$ 无界增长。单点公式的系数见[一次截断](window.md)。
