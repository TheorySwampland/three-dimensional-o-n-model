# 有噪未来和真过去的平方根纯态熵

固定三维 XY 的零外场自由态 $\beta_\chi$。采用[高频余项](frequency.md)中的 $31/20$ 二点上界和隔开一张格面的几何。在任何固定有限精度区间 $0\le t\le T$，令 $\lambda_i$ 为联合密度平方根 $\sqrt{f_t}$ 的降序 Schmidt 系数平方。则

$$
 \boxed{\qquad
   \sup_{a,t,X}\sum_i -\lambda_i\log\lambda_i<\infty,\qquad
   \lim_{n\to\infty}\sup_{a,t,X}\sum_{i>n}-\lambda_i\log\lambda_i=0 .
 \qquad} \tag{1}
$$

这里 $X$ 可为格面及后侧的全部真自旋或其任意独立随机化。允许在有噪侧只读固定有界盒中任意一组格胞。结论不需要热迹、无噪屏蔽或 $\Delta<3/4$。二点上界在[全格距归一化唯一](../normalization.md)时适用，也可取[相应的纪录尺度](../pressure/matched.md)。

## 不用密度下界的高频 Fisher 估计

沿用[高频余项 (2)](frequency.md)的 $f=f_t=P_{z_*}^{\rm OU}h$，令 $\lambda=e^{-z_*}$，$P=P_j$，$P^\perp=1-P$，$g=\Gamma(P)h$。所有高斯运算都保留条件变量 $X$。有

$$
 \int \|P^\perp\nabla\sqrt f\|^2\,d\mu d\gamma
   \le \frac{\lambda^2}{2(1-\lambda^2)}
          D(h\mu\gamma\Vert g\mu\gamma).\tag{2}
$$

证明时固定旧记录 $x$ 及报告坐标 $z$，写 $w=\lambda z+\sqrt{1-\lambda^2}\,\xi$，$\xi$ 标准高斯。用 $h(x,w)$ 和 $g(x,w)$ 分别重加权 $\xi$ 并归一，得概率 $p,q$。$q$ 在 $P^\perp$ 上仍为标准高斯。于是

$$
 P^\perp\nabla\log f(x,z)
  =\frac{\lambda}{\sqrt{1-\lambda^2}}\,\mathbb E_p P^\perp\xi,
 \qquad \|\mathbb E_p P^\perp\xi\|^2\le2D(p\Vert q).
$$

第一式为高斯积分分部，第二式用线性测试作熵变分。按 $f\mu\gamma$ 积分，右侧的相对熵依链式公式为 $D(h\mu\gamma\Vert g\mu\gamma)$ 减去输出相对熵。得 (2)。$P=0$ 时 $g=1$，也得到不分频率的估计。

因 $g$ 为条件平均，(2) 右侧的相对熵就是 $\int(h\log h-g\log g)$。由[空间高频投影](frequency.md)，$h,g$ 有一致 $L^p$ 界，$p>1$，差的 $L^p$ 范数至多 $C\exp(-c j^{1/5})$。对足够小的 $\epsilon>0$ 有

$$
 |x\log x-y\log y|\le
 C_\epsilon |x-y|^{1-\epsilon}(1+x^{2\epsilon}+y^{2\epsilon})
 \qquad(x,y\ge0).
$$

取 $1+\epsilon<p$，用 Hölder 得

$$
 \int \|(1-P_j)\nabla\sqrt{f_t}\|^2d\mu d\gamma
        \le C\exp(-c' j^{1/5}). \tag{3}
$$

对有噪侧任意格胞子集，上述高频投影的证明在子集的格胞测度上不变。各非空粗格只对保留的格胞平均，其直径仍有同样上界。幂矩界可先做整个报告再用高斯参考下的数据处理。

## Hermite 基及谱尾

在 $P_j-P_{j-1}$ 的像内选正交基，$P_{-1}=0$。第 $j$ 级的基数至多 $C 2^{3j}$。将全部坐标各自的归一化 Hermite 多项式相乘，得基 $H_\alpha$。令 $j(i)$ 表示第 $i$ 个坐标的级别，定义对角算子

$$
 E H_\alpha=E_\alpha H_\alpha,\qquad
 E_\alpha=\sum_i(1+j(i))^2\alpha_i .
$$

令 $\rho$ 为 $\sqrt f$ 在有噪侧的约化密度矩阵。其对角元素为 $\int|\langle H_\alpha,\sqrt{f(x,\cdot)}\rangle|^2\,d\mu(x)$。利用 Hermite 导数降阶，(3) 及总梯度界给出

$$
 \operatorname{Tr}(\rho E)
 =\sum_{j\ge0}(1+j)^2\int
        \|(P_j-P_{j-1})\nabla\sqrt f\|^2\,d\mu d\gamma\le C .
 \tag{4}
$$

每个固定格距都只有有限个高斯坐标，公式由多项式逼近或分部积分逐项相加。对任何 $\beta>0$ 都有

$$
 \log\operatorname{Tr}e^{-\beta E}
    \le C\sum_{j\ge0}2^{3j}
          [-\log(1-e^{-\beta(1+j)^2})]=:L_\beta<\infty.
$$

把 $\rho$ 的特征值递减排在 $E$ 的递增本征值 $E_i^*$ 上，平均能量只减不增。这由前 $n$ 个能级投影的概率至多 $\sum_{i\le n}\lambda_i$ 后逐层相减得到。故熵至多 $\beta C+L_\beta$。又 $E_{n+1}^*\ge\log(n+1)-L_1$，从而 $\epsilon_n=\sum_{i>n}\lambda_i$ 一致趋零。用同一个 Gibbs 参考概率估计归一化的尾项，

$$
 \sum_{i>n}-\lambda_i\log\lambda_i
 \le \beta C+\epsilon_n (L_\beta+\log(1/\epsilon_n)).
$$

先令 $n\to\infty$，再令 $\beta\downarrow0$，得 (1)。这里 $E$ 只用于计数，不是时间转移哈密顿量。

## 两边都取有噪报告

在两边各选一个有正间隙的长方体，分别作固定精度报告，噪声独立。若磁场律和矩收敛，则两份报告的平方根纯态熵收敛至对应连续报告的值。事实上，[两侧独立白化和联合白化](../pressure/risk.md#二风险与试验密度)的证明适用于此处。两盒分离使两种匹配高斯之间的非对角协方差块按 Hilbert–Schmidt 范数收敛；[固定精度报告紧性](../pressure/matched.md)给两份报告的联合密度在两侧独立白化后相对于固定白噪声乘积的 $L^1$ 收敛。故密度平方根在 Hilbert–Schmidt 范数收敛，非零 Schmidt 系数按 $\ell^2$ 收敛。由 (1) 即得熵收敛。对只在一侧加噪、另一侧保留完整真格点的情形，这里没有声称无噪侧的全部预测均能传给连续磁窗。
