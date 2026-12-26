# 一枚远磁点对任意局部向量的幂次定标

**条件推导，待复核。** 取[应力闭合定理](../stress/closure.md)中的三维 $\beta_\chi$ 自由 XY、全格距非零共形磁场、$1/2<\Delta<1$、$B>0$、标准柱曲率界和匹配单环。以
$$
   z(n)=\langle s_0^1 s_{n e_1}^1\rangle^{1/2},\qquad
   \lambda_n(F)=\frac{\langle F^1 s_{ne_1}^1\rangle}{z(n)^2}
$$
作单位，$F$ 是支于 $Q_r$、对内部 $O(2)$ 按标准向量变换的任意有界实读数。$m_t$ 表[四臂比较](fourth.md)的自由盒一阶预测，向量可取分量最大值。无需给 $F$ 任何空间对称性。

存在共同 $\eta>0,K,C$，对每个 $F$ 都有唯一标量 $\lambda(F)$，满足
$$
 \boxed{\begin{aligned}
 |\lambda(F)|&\le C\,m_r(F)/z(r),\\
 \frac{m_n(F-\lambda(F)s_0)}{z(n)}
                   +|\lambda_n(F)-\lambda(F)|
       &\le C(r/n)^\eta\,m_r(F)/z(r),\qquad n\ge Kr .
 \end{aligned}}                                                      \tag{1}
$$
特别允许 $r,F$ 随 $n$ 改变。$\lambda$ 线性，与用于估计的初始半径无关。这里支配全部局部读数，只付一次原格自由盒预测。若只取固定磁词，另有[多环配对证明](../stress/odd.md)。

## 只有单磁点的一层

由[最低磁层](../stress/fusion.md#只假定共形子列时)与[有限能带的维数](../stress/volume.md)，某个 $\epsilon>0$ 使能量至多 $\Delta+2\epsilon$ 的磁奇空间只有两枚基本磁点。可取 $\Delta+2\epsilon<2$。由[原格点插入的可见能量上界](../stress/energy.md#谱截断)，任何具有相同次数上界的原格向量插入都只能有这份可见像。由[四臂误差](fourth.md#一个幂次阈值)及[不可见二次以下的排除](../stress/closure.md#两次切口消去守恒向量)，在分离核及每个固定正比例的自由盒预测中无其它余项。与全部内部旋转、反射对易的二阶矩阵是实标量，故聚点必为 $\lambda\Phi$。

## 原格的倍增

以下沿用[同类型模板的倍增](../stress/ratio.md#倍增)，但基准 $s_0$ 的 $\lambda_n$ 恒为一。对 $n\ge r$ 置
$$
         N_n(F)=\max_{r\le k\le n}(k/n)^\epsilon\,m_k(F)/z(k).
$$
由[正边界一臂及两盒分离](../stress/fixed.md#用一阶预测控制全分离核)，$m_n(s_0)\le C z(n)$ 且 $|\lambda_n(F)|\le C N_n(F)$，后一式在 $n\ge32r$ 使用。若 $\lambda_n(F)=0$，则有
$$
        \sup_{n\le k\le2n}
        \big(m_k(F)/z(k)+|\lambda_k(F)|\big)
                         \le\omega(n/r) N_n(F),\qquad \omega(t)\to0 .
                                                                    \tag{2}
$$
否则取 $n/r\to\infty$ 的反例，在格距 $1/n$ 放入 $F/(z(n)N_n(F))$。对每个固定 $0<u<1$，其半径 $un$ 的 $m$ 上极限至多 $u^{-\Delta-\epsilon}$，因为 $z$ [正则变化](../normalization.md)。在 $u>1$ 有 $m_{\lfloor un\rfloor}\le C m_n$。若 $N_n=0$，先取半径 $r$ 的预测即可去掉该情形。按前段取共同子列，$\lambda_n(F)=0$ 使唯一可能的系数也为零。自由盒 $m_n$ 因而在归一后趋零，$k\in[n,2n]$ 的结论由同一比较及[分离核局部一致性](../stress/visitor.md#混合分离核)得到。

置 $F_n=F-\lambda_n(F)s_0$。由 (2) 及 $N_n(s_0)\le C$，
$$
 \begin{aligned}
     \sup_{n\le k\le2n}|\lambda_k(F)-\lambda_n(F)|
                &\le\omega(n/r)N_n(F_n),\\
     N_{2n}(F_{2n})&\le(2^{-\epsilon}+C\omega(n/r))N_n(F_n).
 \end{aligned}
$$
固定 $K$ 充分大，使后式的系数至多 $2^{-\eta}<1$。在 $Kr$ 起步，$N_{Kr}(F_{Kr})+|\lambda_{Kr}(F)|\le C_K m_r(F)/z(r)$，由 $m_k\le C m_r$ 和固定倍率的单位比较即得。按二进求和，区间内取第一行及 $N_k(F_n)\le N_n(F_n)$（增大 $K$ 使 $\omega(K)\le1$），得到 (1)。各固定坐标方向上都可取远磁点，因第一项预测误差已控制所有远方向。
