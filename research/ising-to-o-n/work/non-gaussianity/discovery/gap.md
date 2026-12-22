# 无序对及一次重叠给出的磁四阶亏损

**研究推导，待复核。** 采用[两块投影](../symmetric/projection.md)的有限图记号，$N=3,4$，$d,e\le2$，第一块平方振幅 $a_i$，$q_i=a_i-d/N$。磁窗非负，单实色磁窗方差归一为一，$F=d\,\mathbb E[X_f^2\mid a]$，$G=-e\,\mathbb E[Y_f^2\mid a]$，两者递增，记
$$
    D=\operatorname{Cov}(F,G)=de(1-\langle X_f^4\rangle/3),
                    \qquad h_i=\operatorname{Cov}(F,q_i)
                               =\operatorname{Cov}(G,q_i).
$$
在三维周期磁化率端点全格极限，若 $I\subset Q_{C_0R}$，则
$$
          \boxed{\qquad
             \sum_{i\in I} h_i^2
               \le C R^{3/2}D\sqrt{1+\log_+(1/D)}+O(R^{-10}).
                 \qquad}                                           \tag{1}
$$
$D=0$ 时约定乘积为零。特别在[有正投影的可积纪录](../symmetric/initial.md#初始能量有界)上，若 $I$ 为固定大小比例的实心盒，$L\ge\ell>0$，则
$$
                 D\ \gtrsim_\ell\
                    \frac{Y_R}{R^{3/2}\sqrt{\log R}},
                       \qquad Y_R=R^3 b_R^2 .                        \tag{2}
$$
在 $m_R=R^{2+o(1)}$ 的这类纪录上为 $R^{-1/2+o(1)}$。这里没有得到常数下界。

## 一张非负密度

先在有限图。对两份独立振幅 $a,a'$ 给定每点的无序对，记所得资料为 $\mathcal U$。令
$$
     Z=\tfrac12(F(a)-F(a'))(G(a)-G(a')),\qquad
                              Z_0=\mathbb E[Z\mid\mathcal U].
$$
则 $Z_0\ge0$。给定无序对时，选择每点两份的次序作为符号，正号表示第一份取较大值。符号律在全反号下不变且有 FKG 格条件，同[有序耦合](../insert/order.md#双副本内的有序耦合)。两个差都是奇的递增函数，故条件乘积均值非负。又 $\mathbb E Z_0=D$，且 $\|Z_0\|_2\le C$，用条件 Jensen 和磁八阶矩界即可。

取完全由无序对可见的
$$
                         W_I=\sum_{i\in I}q_iq_i' .
$$
有
$$
                \boxed{\quad -\mathbb E Z_0 W_I
                                  =\sum_{i\in I}h_i^2 .\quad}        \tag{3}
$$
因为 $\mathbb E q_i=0$，同份的 $FG$ 两项消失，分属两份的两项恰好给两个 $h_i^2$。因此在 $L$ 有正下界时，按一份非负密度 $Z_0/D$ 倾斜，必须使这个重叠向负侧移动至少 $cY_R/D$。此恒等式也允许 $I$ 内任意确定实权。

## 取小阶高矩

令 $k\ge2$，对 $Z_0$ 用一次和二次范数插值，得
$$
         \sum_{i\in I}h_i^2\le
               D^{1-2/k} C^{2/k}\|W_I\|_k .                          \tag{4}
$$
先按固定盒取热力学极限，式内 $D,h_i$ 都由原自旋矩给出，因而不必指定全格中的条件角状态。由[二荷重叠 (1)](overlap.md)，$k\le R^{1/2000}$ 时最后因子至多 $C\sqrt{k}R^{3/2}$。若 $D\ge R^{-20}$，可取 $k=4+2\log_+(1/D)$。若更小，取 $k=10$ 即得 (1) 的余项。前者在足够大的 $R$ 满足次数要求。

在 (2) 的情形，$H=\sum_I w_i q_i$ 为方差一的窗，$\sum w_i^2\asymp Y_R^{-1}$。由 $\sum w_i h_i\ge\ell$ 和 Cauchy 得 $\sum h_i^2\gtrsim_\ell Y_R$。用 (1) 排除 $D<R^{-20}$ 后代入即得 (2)。这一估计只使用一次重叠的点乘，不对给定报告以后的图作增边假设。
