# 任意分量只可能漏掉一个首根

**研究推导，待复核。** 固定任意有限整数 $N\ge2$，用[换场比较](change.md)的初态方差一、末态方差上冲和亏损。假设 $\epsilon\to0$，不要求所有前缀的上冲满足先验界。以下 $\tau$ 取遍全部前缀。令 $a_\tau$ 是当前 $P_{q_\tau}(s)$ 在 $s=t^2/2$ 下首个负根的绝对值倒数，不存在根时取零。则依概率
$$
 \begin{aligned}
 \sup_\tau\big(&|V_{q_\tau}-1-a_\tau|
                 +|d_{q_\tau}-a_\tau^2|\big)\ \longrightarrow\ 0,\\
                  &\sup_\tau a_\tau\le 2/N+o_{\mathbb P}(1).
 \end{aligned}                                                       \tag{1}
$$
在复平面每个紧集上，当前单实轴配分与 $e^s(1+a_\tau s)$ 的差，对全部前缀一致趋零。这里用 $s$ 作配分的自变量，区别于[实场桥](../amplitude/transverse.md)中的 $t$。当 $N\le4$，[同轴场的单调性](lock.md#第一枚根不能单独消失)已经排除了 $a_\tau$ 不小的可能。

## 证明

未读完时分别以 $\lambda_i,\mu_i$ 表示[单腿交错](../traceaxis/tilt.md#与普通源相同的交错)中 $P,Q$ 的负根绝对值倒数，已读完令两张表都等于末态表。沿用[条件期望计算](lock.md#条件期望)，只用无需 (3) 的部分，得
$$
 \sum_i\mu_i^2\le\mathbb E_0[d_{q_*}\mid\mathcal H_\tau],\qquad
 Q'(0)=\mathbb E_0[V_{q_*}\mid\mathcal H_\tau].
$$
由[末态估计 (1)](change.md)及极大不等式，前者与 $|Q'(0)-1|$ 一致趋零。$\lambda_i\ge\mu_i\ge\lambda_{i+1}$ 给
$$
          0\le Q'(0)-(V_{q_\tau}-\lambda_1)\le\mu_1,\qquad
          0\le d_{q_\tau}-\lambda_1^2\le\sum_i\mu_i^2.
$$
两张表可能转入指数前因子的线性参数相同。故除去 $1+\lambda_1 s$ 后，$P$ 在紧集上一致趋于 $e^s$，这是对剩余因子取对数再用平方和界。

有一项确定性的限制，
$$
                   d_q\le \frac{2}{N+2}V_q^2 .
$$
确实写 $R$ 为整组磁窗向量的长度，转动不变性给
$\langle X_f^4\rangle=3\langle R^4\rangle/(N(N+2))$ 和 $\langle R^2\rangle=NV_q$。这与 $V_{q_\tau}-a_\tau=1+o_{\mathbb P}(1)$ 一起保证所有 $a_\tau$ 以概率趋一有统一上界。因而得到未除因子的紧集比较。

取任意满足以上误差趋零的确定性样本及步号序列，沿 $a_\tau\to a$ 的子列。当前球面模型的整组磁窗向量特征函数必趋于
$$
                       e^{-|k|^2/2}(1-a|k|^2/2).
$$
它必须是概率律的特征函数。但其逆 Fourier 变换就是标准 $N$ 维高斯密度乘
$1+a(|x|^2-N)/2$，故 $a\le 2/N$。若 (1) 的一致概率结论不成立，可在误差趋零事件上逐次选出违反的样本和步号，造成矛盾。

另有一个检验。若某些未读完的前缀出现 $a_\tau\ge c>0$，则当前活动点的同轴实场磁化除以 $\langle X_u X_f\rangle$，在每个固定的非负实 $t$ 紧区间上一致近似
$$
                     \frac{t}{1+a_\tau t^2/2}.
$$
这是因为插入的 $Q(s)$ 一致趋于 $e^s$。特别是在固定的 $t_2>t_1>\sqrt{2/c}$ 两点，必须有严格的反向变化。这里不主张在五分量及以上的一般图已排除此情形。
