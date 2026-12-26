# 一次平均的能量收缩

**条件定理，研究推导待复核。** 采用[平均谱紧性](mean.md)的 W、二进压强前缀均值有界、一次项自伴核心及记号 $H=P_u,\ H_t=Z_t H Z_{-t}$。设 $\sigma$ 是实轴上的概率测度，其支撑生成的闭加法群为实轴。若
$$
 \boxed{\quad
              \int H_t[v]\,d\sigma(t)\le H[v]
                              \qquad(v\in\operatorname{Dom}\sqrt H),
         \quad}                                                     \tag{1}
$$
则全部磁矩共形。左端对不在某份形式域的向量按 $+\infty$ 理解。这里允许每个单独的角向位移都不满足收缩，只要同一份平均对所有测试满足。例如可取任意两个比值无理的非零时刻及任意严格正权。此处没有从 W 证明这样的平均存在。

## 三个输入的推导

以 $P$ 记 $Z$ 的不变向量投影。设 $R=(1+H)^{-1}$。由 (1)，
$$
                     R\ \le\ \int Z_t R Z_{-t}\,d\sigma(t).
$$
事实上对 $\langle\xi,R\xi\rangle$ 的变分式，每个 $v\in\operatorname{Dom}\sqrt H$ 的
$2\Re\langle\xi,v\rangle-\|v\|^2-H[v]$
不超过相应的平均，再在各项分别取上确界。若 $P\xi=\xi$，上式两端在 $\xi$ 上的差为零，故 $R\xi=\int Z_t R\xi\,d\sigma(t)$。范数平方的严格凸性给 $Z_t R\xi=R\xi$ 对 $\sigma$ 几乎处处成立，强连续性和支撑条件使所有实 $t$ 成立。因而 $P$ 约化 $R$，即[固定向量条件](mean.md#三个输入)。

取
$$
                      \nu_j=\frac1j\sum_{m=0}^{j-1}\sigma^{*m},
$$
其中零次卷积为零点单位质量。支撑条件恰使 $\widehat\sigma(\lambda)\ne1$ 于 $\lambda\ne0$，故 $\widehat\nu_j(\lambda)\to0$。对 $v\in\operatorname{Dom}\sqrt H$，迭代 (1) 得 $\int H_t[v]d\nu_j\le H[v]$，每步先以非负可测函数作积分，前一步以后几乎处处仍属形式域。因此[平均紧性 (2)](mean.md#三个输入)中的积分至多为 $u H[v]$。由于积分算子范数至多一，放到任意固定向量。最后取 $\operatorname{Dom}\sqrt H$ 的一份可数范数稠密向量表，(1) 给几乎处处的 $t$ 使这一整份表都在 $\operatorname{Dom}\sqrt{H_t}$，其中有非零时刻。这给共同稠密域条件，三项俱全。

## 单个预解式也足够

还可把 (1) 换成任一 $\lambda>0$ 的
$$
       (1+\lambda H)^{-1}\le
               \int (1+\lambda H_t)^{-1}\,d\sigma(t).
$$
因为 $Z_t$ 与右楔推进交换，$H,H_t$ 都在同一推进下乘相同倍率，故有全部 $\lambda>0$ 的不等式。各端由一减去再除 $\lambda$，送 $\lambda\downarrow0$ 用单调收敛即得 (1)。
