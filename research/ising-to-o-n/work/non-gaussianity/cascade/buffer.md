# 切向异常的浅端也必须提前一个幂次宽度出现

**研究推导，待复核。** 用[两个开关](switch.md)的 $N=3,4$ 周期磁化率端点全格态及该页 (2) 的 $p=8$。不改时钟，不假设 W。上一页从每个目标的平方变差中删去了[极短的末段](envelope.md#结论)。本页对剩下的任意一对，限制在接近较早一枚点的最后一段中协方差还能上冲多少。两种限制可在同一份历史上使用。

## 结论

记 $\kappa=2/125$。取
$$
         0<a<\frac{\kappa}{1+\kappa},\quad L=\lfloor R^a\rfloor,
                \qquad t=(1+L)/R .
$$
$s_k$ 表第 $k_1-L$ 面的结束时刻，未开始时取零。存在充分小的 $\varepsilon>0$，再取充分小的 $0<\eta<\varepsilon/100$。沿 $1+\eta$ 的二荷纪录，取 $\tau\le1$。对 $j_1\ge k_1$ 用 $v$ 为 $(1\vee(j_1-k_1))/R$ 的二进下取整，置
$$
                  H_v=b^2 v^{-1+\varepsilon}.
$$
存在 $c>0$ 及由报告决定的例外集 $E\subset I$，$\mathbb E_\nu |E|\lesssim n R^{-c}$，使得对每个 $k\notin E$，**同时对所有** $j_1\ge k_1$，
$$
     \boxed{\qquad
        \sup_{s_k\le s\le e_k} C_{jk}(s)
           \le (1+R^{-c})C_{jk}(s_k)+R^{-c}H_v .
           \qquad}                                                   \tag{1}
$$
特别是[开关检验 (3)](switch.md#一份时钟)可取其中的阈值参数为 $\varepsilon$，还同时要求
$$
         j_1-k_1>R^a,\qquad
            C_{jk}(s_k)\ge C_{jk}(s)/2.
                                                                    \tag{2}
$$
这里 $s$ 是已经启用 $k$ 的时刻。例外集是对 $k$ 而言，故推出 (2) 还要估计这些 $k$ 加到所有 $j$ 的总费用，见末节。

## 允许逐格点的阈值

用[两份倾斜](envelope.md#两份倾斜的后验均值)的 $\Delta_l(s)$ 和测度 $\mu,\nu$。取 $0<\zeta<1$ 使
$$
              a<\zeta,\qquad a<\kappa(1-\zeta).
$$
再取 $\theta_0<1$ 充分接近一，令 $d=\kappa(1-\zeta)\theta_0>a$。用附加场 $h=R^{-1+\zeta}$，则对每点每时刻
$$
                      \mathbb E_\nu\Delta_l(s)\lesssim R^{-d} .
$$
确实 $\Delta_l$ 在 $\mu$ 下为有界非负超鞅，初值至多 $Ch^\kappa$。向 $\nu$ 换律时用任意高固定阶密度界和 Hölder。

给定 $j,k$，当前时刻所有活跃 $l$ 取 $K_l=\operatorname{cum}_s(q_j,q_k,q_l)$，$C=C_{jk}(s)$。在[大三次量 (3)](envelope.md#在一份历史上限制所有大三次量)中，把开关与一枚振幅之间的非负无序对密度换为两枚振幅之间的
$$
       Z_{jk}=\tfrac12\mathbb E_s[\Delta q_j\,\Delta q_k\mid\mathcal U]
                          \in[0,1],\qquad \mathbb E_s Z_{jk}=C .
$$
此处 $\Delta q_j$ 指两份振幅之差。对任意活跃点子集 $J$，保留该页证明中 $\sum_{l\in J}\Delta_l(s)$，不换成统一上界，得
$$
          \sum_{l\in J}|K_l|
             \le C_0 C
                 \left[\sum_{l\in J}\Delta_l(s)
                      +h^{-1}\log(C_0 B_s/C)\right] .               \tag{3}
$$
$B_s$ 沿用该页的密度矩。若 $C=0$，所有 $K_l$ 都为零。故对 $|K_l|>2C_0 C\Delta_l(s)$ 的活跃点，合计绝对值至多 $2C_0 C h^{-1}\log(C_0 B_s/C)$。且始终 $|K_l|\le2C$。

## 截去更深一枚点的大值

设 $0<\varepsilon<1/100$，取 $\eta<\varepsilon/100$。除概率 $O(R^{-10})$ 的一件共同例外外，所有 $j,k$、所有 $s\le e_k$ 和活跃 $l$ 均有
$$
                |K_l|\le C_\varepsilon b v^{-\rho}R^\varepsilon
                                                C_{kl}+R^{-20}.
                                                                    \tag{4}
$$
也可将其中一槽换成开关 $T$，即
$$
      |\operatorname{cum}_s(T,q_j,q_k)|
            \le C_\varepsilon b v^{-\rho}R^\varepsilon c_{Tk}
                                                    +R^{-20}
                       \qquad(s\le e_k).                            \tag{5}
$$

给出统一于格点的理由。将深点 $q_j$ 换成消矩平均 $A_j$，半径取 $c v R^{1-\varepsilon/4}$，不足常数用点质量。由[浅点平滑 (5)、(8)](response.md#两个不同半径的平滑误差)的单点论证，可在真实自旋过去截至第 $k_1$ 面时做到
$$
    \left\|\mathbb E_\mu[q_j-A_j\mid\mathcal P_{k_1}]\right\|_p
              \lesssim R^{-100},\qquad
           \|A_j\|_p\lesssim_p b v^{-\rho}R^{\varepsilon/2}.
$$
前一式只须任一预定高固定阶，消矩阶可依赖 $\varepsilon$ 及此阶数。具体由二阶反射误差中的半径比 $R^{-\varepsilon/4}$ 取足够大幂，再和高阶矩插值。后一式由小立方体二荷矩界，若取点质量则 $b R^\rho\gtrsim1$ 足够。倾斜和两枚开关只读过去一侧，故给定真实过去及开关以后第一式仍用零场预测。至 $e_k$ 的报告信息可在该过去及独立噪声中生成。另两槽均已在这份扩大的资料内，且模至多一。因此各项后验平均的误差以第一式中的预测绝对值再作条件期望上控。对 $A_j$ 超过 $b v^{-\rho}R^\varepsilon$ 的尾部同样以固定高阶 Markov 和 Doob 处理，误差在对 $O(R^6)$ 个点对取并以后仍可取 $R^{-21}$。两个副本中 $A_j+A_j^*$ 在给定所用有限振幅无序对后已知，故在无序对公式中其有界部分付 $C_{kl}$ 或 $c_{Tk}$。这就证明了 (4)、(5)。

## 在末段控制相对二次变差

定义可从报告读取的累计量
$$
       A_k=\int_{s_k}^{e_k}\sum_{l\in J_s}
                         \lambda_l C_{kl}\Delta_l(s)\,ds .
$$
由[开关时钟 (2)](switch.md#一份时钟)有
$$
             \frac1n\sum_k\mathbb E_\nu A_k
                           \lesssim \tau t^\gamma R^{-d}.            \tag{6}
$$
确实先对给定活跃的 $l$ 把 $k$ 求和，法向距离至多 $L$，在时钟分母中取 $t$ 同量级的二进档即可。交换积分与求和后每个 $l$ 恰好活跃一个单位时段。

记 $F=C+H_v$。由[协方差漂移](../discovery/column.md#证明)，$\log F$ 只有非正漂移，其鞅部分在末段的二次变差为
$$
             V_{jk}=\int_{s_k}^{e_k}
                       \sum_l\lambda_l |K_l|^2/F^2\,ds .
$$
在 (4) 的好事件和 $\sup_s B_s\le R$ 上，
$$
     V_{jk}\lesssim_\varepsilon
           \frac{b v^{-\rho}R^\varepsilon}{H_v}\, A_k
                    +\frac{\tau (L+1)\log(2R)}{Y h}+R^{-10} .
                                                                    \tag{7}
$$
小三次量用 $|K_l|\le2 C_0 C\Delta_l$ 和 (4) 各付一次，再用 $F\ge H_v$。误差用 $\lambda_l\le\tau/Y$、全程累计格点数 $O(n)$ 和 $H_v\ge b^2$。大三次量用 (3) 与 $|K_l|\le 2C$，注意
$(C/F)^2\log(C_0 B_s/C)\lesssim\log(2R)$，因 $H_v\ge b^2\gtrsim R^{-2\rho}$。按每一时刻先把活跃点求和，故第二项要乘上时段长度。

在 (7) 中，第一项的系数至多 $C R^{1+2\varepsilon+2\eta}$。按 (6) 及 $t^\gamma\lesssim R^{-1+a+3\eta}$，取 $2\varepsilon+5\eta<d-a$，再要求 $2\eta<\zeta-a$。因此有 $c_1>0$ 及一组坏的 $k$，期望比例 $O(R^{-c_1})$，使其它 $k$ 同时对全部 $j$ 有 $V_{jk}\le R^{-c_1}$。这里先可取 $c_1<\min(d-a,\zeta-a)/8$，再将 $\varepsilon,\eta$ 取得足够小。密度矩 $B_s$ 的共同例外用[包络页](envelope.md#在一份历史上限制所有大三次量)中的任意固定阶极大值界。

在二次变差不超过 $R^{-c_1}$ 的事件上，连续鞅上冲超过 $R^{-c_1/4}$ 的概率至多 $\exp(-R^{c_1/2}/2)$，由指数鞅在二次变差边界停止。可对所有点对取并。$\log F$ 的漂移只会减少上冲，取 $c$ 再小一些，得到 (1)。

## 回到开关检验

要删去坏的 $k$，用 (5)、$\lambda_k c_{Tk}\le(\tau b/Y)\omega_k^{7/8}$ 和 $|K_{Tq_jk}|\le2 C_{jk}$。在 (5) 的共同好事件上，固定 $k$、固定 $s$ 及一档 $v$ 有
$$
 \begin{aligned}
     \lambda_k\sum_{j:\ v(j,k)=v}|K_{Tq_jk}|^2
       &\lesssim_\varepsilon
          \frac{\tau b^2}{Y} R^\varepsilon v^{-\rho}
                     \omega_k^{7/8}\sum_{j:\ v(j,k)=v} C_{jk}
                 +O(R^{-12})\\
       &\lesssim_\varepsilon \tau b^2 R^{\varepsilon+4\eta}
                 +O(R^{-12}) .
 \end{aligned}
$$
末步再用时钟中的薄层行和。按时间积分、两枚开关和各档求和，乘以坏的 $k$ 的期望数，除以 $Y=n b^2$，仍为 $o(1)$，只须预先令 $\varepsilon+4\eta<c_1/8$。共同坏事件本身概率趋零，在估计丢掉的目标比例时可整个删去。故除去期望比例趋零的目标，坏的 $k$ 没有贡献固定正倍的 $b^2$。取 (1) 中的 $R^{-c}$ 足够小，对好 $k$ 且 $C_{jk}(s)\ge H_v$ 就有 (2) 第二项。第一项由[极短末段 (1)](envelope.md#结论)给出。这就证明了加强的检验。
