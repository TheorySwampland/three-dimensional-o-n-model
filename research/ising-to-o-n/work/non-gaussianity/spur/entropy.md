# 判别换场只用一个频率

**研究推导，待复核。** 接[换场比较](change.md)，任意有限整数 $N\ge2$。取初态方差一、初态亏损 $d\to0$ 的任意列，允许外端响应趋零。写 $s=t^2/2$，末态记 $P_*(s)=\langle e^{t X_f}\rangle_{q_*}$，
$$
       R_s=\frac{d\mathbb P_t}{d\mathbb P_0}
                =\frac{P_*(s)}{\mathbb E_0 P_*(s)} .
$$
以下条件等价。

1. $\mathbb E_0(V_{q_*}-1)_+\to0$。
2. $\mathbb E_0 d_{q_*}\to0$。
3. 某一固定 $s>0$ 时 $\mathbb E_0(1-R_s)_+\to0$。
4. 存在确定的 $s\to\infty$，满足 $s\sqrt d\to0$，并且 $(-\log R_s)_+/s\to0$ 依无场概率成立。

第三项若成立就对每个固定 $s$ 成立。第四项只需亚指数的单侧密度下界。各项均只问**一条无场普通桥的末态**。当 $N\le4$ 时，由[首根缺口](lock.md)四项都等价于全部前缀的同窗二点恢复。

## 证明

由[末态矩 (1)](change.md#只用末态的证明)，$\mathbb E_0 V_{q_*}\to1$，
$\mathbb E_0(V_{q_*}^2-d_{q_*})\to1$，$V_{q_*}$ 有统一指数尾。故前两项等价，且推出每一固定频率的第三项。对第四项可在 (1) 中选择 $s$ 增长充分慢，使总变差趋零。反过来，同文的全阶系数界给
$$
 e^s\big(1-s\sqrt d-\tfrac12s^2d\big)
                  \le \mathbb E_0 P_*(s)\le e^s .
$$
因此第三项或第四项都使
$$
           V_{q_*}\ge s^{-1}\log P_*(s)\ge 1-o_{\mathbb P_0}(1).
$$
因负偏差不超过一且均值趋一，得到第一项。

## 密度费用的谱表示

若 $\lambda_j$ 是末态配分在 $s$ 变量的负根绝对值倒数，则
$$
 \operatorname{Ent}(\mathbb P_0\mid\mathbb P_t)
   =\mathbb E_0\sum_j[s\lambda_j-\log(1+s\lambda_j)]
                +\log\mathbb E_0 P_*(s)-s\mathbb E_0 V_{q_*} .
$$
这是零点乘积取对数。最后两个项之和的绝对值，当 $s\sqrt d\le1/4$ 时至多 $C s\sqrt d$。特别在 $s\to\infty$ 且 $s\sqrt d\to0$ 时，熵除以 $s$ 趋零等价于第四项中该列的密度下界，因为 $(-\log R_s)_+/s\le1$，且 $\mathbb E_0(\log R_s)_+\le1$。一般只由 $d\to0$ 还不能把末态谱和除以 $s$ 后去掉。
