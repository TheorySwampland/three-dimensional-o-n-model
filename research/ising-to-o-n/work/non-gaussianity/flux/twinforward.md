# 同一份双本和报告接上前方实验

**研究推导，待复核。** 用[后方的线性分色](twinpast.md)。这里把[磁开关的上下界](twincap.md)搬回原零场，代价是 W、$K_0=0$ 和一次远端截断。既不在前方试验以前固定真实的 $P,Q$，也不对追加报告后再选出的系数使用初值估计。

## 接口和交叉费用

给定后方实验的记录 $\mathcal Y_0$，固定 $P=H_S,Q=H_{S^c}$ 的**系数**，$S^c$ 取在后方盒 $I_0$ 内。对 $T=P,Q$ 置
$$
       a_i^T=\widehat{T^-V_i},\qquad v_i^T=\operatorname{Cov}_s(T^+,U_i),
     \qquad K^T_{ij}=\operatorname{Cov}_s(T^- V_i,U_j).
$$
$R_{ij}=\widehat{V_i V_j}$ 如前。取 $\tau\downarrow0$ 使 $\tau_0\le\tau,\ D_0/\tau\to0$。在前方盒 $I$ 用[开关时钟 (1)](twincap.md#模型和时钟)，只是把 $P,Q$ 换成上述线性读数。后验仍是两份独立原图乘所有已给出报告的和似然，故有两个非负鞅 $a_i^T$ 和 $|v_i^T|\le a_i^T$。固定后方系数以后，前方时钟在每个子段的平方积分界照常成立。

在前方时段内有
$$
     \mathbb E\int\sum_j\lambda_j a_j^P a_j^Q\,ds
                                                \le 2D_0+C\tau^2 .  \tag{1}
$$
确实，对初末两份条件协方差都有
$|\operatorname{Cov}_s(P^+,Q^+)|\le\widehat{P^-Q^-}$，
因为系数非负且 $|\operatorname{Cov}_s(U_i,U_j)|\le R_{ij}$。给定后方记录以后使用创新等距，再去条件，先对 $v_j^P v_j^Q$ 得上界 $2D_0$。另有
$$
   0\le a_j^T-v_j^T\le a_j^H-v_j^H,
                       \qquad H=P+Q=H_{I_0}.
$$
右边对应的是确定读数。按[不同时刻的交叉费用 (4)](twinscan.md#不同时刻的一份交叉费用)，在前方各点自己的单位时段合计，右边期望积分至多 $C\tau n b$。这里还须支付后方记录已经产生的交叉费用。它对所有前方点的和为
$$
      2\operatorname{Cov}\left(\mathbb E[H\mid\mathcal Y_0],
                          \mathbb E[\sum_{i\in I}q_i'\mid\mathcal Y_0]\right)
                                \lesssim \tau_0\sqrt{nY}=\tau_0 n b\cdot O(1),
$$
由后方最大相关界。前方新产生的费用按原计算，确定的 $H$ 只用二阶矩。以 $\lambda_j a_j^T\le\tau b/Y$ 换回 $a$，得 (1)。

于是[总能量 (3)](twincap.md#上下界)仍成立。因为[前方初值 (1)](twinpast.md#结论)给均匀的 $L^1$ 下界逼近，活跃点抽样下首值同时至少 $cb$ 的概率趋一，且 $\mathbb Ea_i^T\lesssim b$。这正是该下界所需的两项。所有能量积分只对前方时段取，期望则包含后方实验。

## 两份截断

用 $D_{i,t}$ 表[法向档](twincap.md#上下界)。在前方实验中，对每份 $i,t,T$ 有
$$
 \boxed{\begin{aligned}
  &\mathbb E\int\sum_{j\in J_s\cap D_{i,t}}\lambda_j
       \big(|K^T_{ij}|-C_\eta b t^{-1-4\eta}a_j^T\big)_+^2\,ds
                         \lesssim_\eta\tau b^2 t^{10},\\
  &\mathbb E\int\sum_{j\in J_s\cap D_{i,t}}\lambda_j
       \big(|K^T_{ij}|-C_\eta t^{-\eta}R_{ij}\big)_+^2\,ds
                         \lesssim_\eta\tau b^2 t^{10}.
 \end{aligned}}                                                      \tag{2}
$$
第一行只将[原截断 (5)](twincap.md#无序对和单点截断)证明中的开关 $T^-$ 换成后方定下系数的递增线性量 $T^-$。所用后验无序对必须包括后方窗的坐标。该证明中每个作用于 $T^-$ 的高阶界只需先条件于后方记录用时钟，再对后方记录求平均，所有固定阶先验矩由[线性分色 (1)](twinpast.md#结论)得到。例如用未来点平滑平均替换 $V_i$ 时，将误差投到段末以前两份真实过去后与 $T^-$ 相乘，二阶范数按两份四阶矩计，仍是 $O_\eta(b t^{20})$。后方选点不是未来自旋的函数。

为证第二行，给定当前记录，再取两份独立双本后验，沿用星号与 $\Delta$ 记法。因 $T^-$ 是具有已知系数的线性量，
$$
       K_{ij}^T=\tfrac12\mathbb E_s[
             \Delta V_i\Delta U_j(T^-+T^{-*})].
$$
在 $T^-+T^{-*}$ 上以 $M=t^{-\eta}$ 作同一份光滑截断。截断后的函数在所有序坐标的无序对上已知，故这一部分至多 $C M R_{ij}$。余项按[尾部的分离](twincap.md#无序对和单点截断)写成 $M$ 乘
$$
                \Delta V_i\Delta U_j g(T^-/M)h(T^{-*}/M)
$$
的有界总权叠加。$g,h$ 至少一个只在自变量模超过 $1/4$ 时非零，另一个至多线性增长。故对任一固定阶，尾因子的范数可取为任意给定的 $O(t^A)$。

这里不能只以 $V_i$ 有界来估计。对当前子段，把 $V_i$ 换成截至段末面的两份真实过去上的预测 $V_i^0$。因为 $T^-$、$U_j$ 的支撑和报告似然都在过去，分别取后验均值或协方差时此更换精确。由[一面预测](../../large-charge/tensorhardy.md#结论)有 $\|V_i^0\|_k\lesssim_k b t^{-\rho}$，同面时用 $b R^\rho\gtrsim1$。现在将 $\Delta U_j$ 两项各自中心化后展开，始终是一份原始读数与 $U_j$ 的协方差乘上另一原始读数的后验均值。两份读数中恰有一份带 $V_i^0$。按子段高阶时钟、Doob 和 Hölder，积分平方根至多
$$
                   C_A\sqrt\tau M\, b t^{-\rho}t^A.
$$
具体地可先条件后方记录对协方差用四阶时钟，对另一因子用四阶 Doob，两个界按后方记录平均后再用 Cauchy。所需更高阶的 $T^-$ 与 $V_i^0$ 矩均为联合律上的通常矩。取 $A$ 足够大，证明 (2) 第二行。这一步保留的 $b$ 使误差能对全部位置求和。
