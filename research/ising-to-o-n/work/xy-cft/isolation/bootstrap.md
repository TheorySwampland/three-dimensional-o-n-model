# 只给起点的速度矩也能转动一组后验

**条件引理，研究推导待复核。** 接[联合转动](batch.md)与[局部势的路径估计](../entropy/sweep.md)。在联合转动的整个中间段要求局部速度有指数矩，会遇到整份白噪声的真信号迹。以下同时传递终端预测小量和速度的指数矩。只要求在起点验证这些矩，并容许按全部路径资料选择要检验的方向。

## 有限图引理

取不连通的有界度图，每个分支称为一层，$\ell(U)$ 为点集 $U$ 所遇层数。图上有一族隐藏变量 $W$。路径资料随机。给出这些资料后，隐藏变量的概率 $\mu_t$ 来自[局部势](../entropy/sweep.md#条件)，$0\le t\le1$。速度为 $\sum_v H_{v,t}$，$|H_{v,t}|\le h_v(W)$，非负的 $h_v$ 只读固定半径内的隐藏变量，还可无条件地依赖全部路径资料。它与 $t$ 无关，可以包括额外的读数。先取固定有限模型，允许相应的有界读数及指数矩微分和 Fubini。

给定 $d$ 及 $D_0$ 足够大。同层两两相距大于 $D_0$ 的组称为互离组。每层允许 $K_0$ 个例外胞，总变差上盖取一。其余胞称为规则胞。取随机的 $0\le R_v(W)\le1$，只读半径 $2d$ 内的隐藏变量，允许使用全部路径资料，对所有时刻和所有共同赋值满足[局部核 (1)](../entropy/sweep.md#条件)。令
$$
          m_I(t)=E\mu_t\prod_{v\in I}R_v,\qquad
          M_U(\lambda,t)=E\mu_t e^{\lambda\sum_{v\in U}h_v}.
$$
对任意固定 $\lambda_*>0,\varepsilon>0$，存在固定 $\lambda_0$，若有常数 $C_0$ 使
$$
       M_U(\lambda_0,0)\le e^{C_0|U|}\quad\text{对一切 }U,
           \qquad
       m_I(0)\le\delta^{|I|}\quad\text{对一切规则互离组 }I,            \tag{1}
$$
则 $\delta$ 充分小时有
$$
 \boxed{\begin{aligned}
        M_U(\lambda_*,1)&\le e^{C_1 |U|+C_2\ell(U)},\\
                 m_I(1)&\le \varepsilon^{|I|}e^{C_2\ell(I)} .
 \end{aligned}}                                                     \tag{2}
$$
$\lambda_0$ 可先于 $C_0$ 选取，$\delta,C_1$ 只依赖图的固定参数、$C_0,\lambda_*,\varepsilon$，$C_2$ 可以另依赖 $K_0$。选 $\varepsilon$ 可以在确定 $C_1$ 以后，只要求需要时进一步减小 $\delta$。

## 先估计任意局部乘积的速度

在一段时间内假设以下上界成立，$L\ge1$，$D\ge1$，$\rho>0$ 足够小，$\lambda\ge1$，
$$
         m_I(t)\le e^{D\ell(I)}\rho^{|I|},\qquad
            M_U(\lambda,t)\le e^{L|U|+D\ell(U)} .                   \tag{3}
$$
给非负局部读数 $F$，只读 $k$ 个中心固定邻域内的隐藏变量，所遇层数为 $l$。用[整组揭露](../entropy/sweep.md#一次从整组中心向外的耦合)，先把这些邻域视为初始分歧。两边边缘分别为 $\mu_t$ 乘 $F$ 与 $\mu_t$ 乘 $\mu_t F$，还需对资料平均。记所得耦合测度为 $\Pi$，总质量 $m=E\mu_t F$。设 $m>0$，
$$
                   B= E\mu_t[F\log(F/m)] .
$$
$\Pi/m$ 的每个边缘相对于实际的资料和隐藏变量联合律都有相对熵至多 $B/m$，第二个用条件 Jensen。以下带 $\Pi$ 仍按质量 $m$ 积分。

记揭露集为 $T$，如[树的估计 (5)](../entropy/sweep.md#一次从整组中心向外的耦合)，
$$
             \Pi |T|\le C k m+C\Pi\sum_{v\in T}(R_v(W)+R_v(W')).
$$
取小固定 $\epsilon_0$ 待吸收。对确定的可达集 $T'$，先只计规则胞。由同色乘积展开，每个固定 $a\ge1$ 有
$$
    E\mu_t\exp\left(a\sum_{v\in T'\ {\rm 规则}}R_v\right)
                                    \le e^{Dl}2^{|T'|}
$$
只要 $\rho$ 小于依赖 $a$ 的门槛。这里所有可达集都在原先的 $l$ 层内。按每种大小 $n$ 至多 $C^n$ 种的揭露集计数，$a$ 充分大时
$$
     E\mu_t\exp\left(a\max_{T'}
             \left[\sum_{v\in T'\ {\rm 规则}}R_v-\epsilon_0 |T'|\right]_+
                      \right)\le C e^{Dl}.
$$
该上盖只读单个边缘。用熵变分估计两边，另计 $K_0l$ 个例外胞，吸收 $2C\epsilon_0\Pi |T|$ 得
$$
             \Pi |T|\le C(k+K_0 l)m+
                               C a^{-1}(B+(1+Dl)m).                \tag{4}
$$
同一计数用 (3) 的第二式，取 $\lambda$ 为指数，把 $\sum_{v\in (T')^+}h_v$ 减去 $C L |T'|/\lambda$，其正部最大值也有 $C e^{Dl}$ 的指数矩。$(T')^+$ 为影响速度的固定扩大。故
$$
   \left|E\operatorname{Cov}_{\mu_t}
                 (F,\textstyle\sum_v H_{v,t})\right|
           \le (C L/\lambda)\Pi |T| + (C/\lambda)(B+(1+Dl)m).
$$
取 $a\ge\sup_t L$，联立得
$$
     \left|E\operatorname{Cov}_{\mu_t}
                 (F,\textstyle\sum_v H_{v,t})\right|
           \le \frac{C}{\lambda}
                 \big[B+\{L k+(L K_0+D)l\}m\big].                 \tag{5}
$$
结构常数 $C$ 不依赖 $a,L,D,\lambda,K_0$。尽管 $F$ 未必有界，两侧初始整体边缘仍可按 $F$ 所读的有限邻域揭露，归一以后的耦合在余下点上的条件律不变。

## 同时保持两种上界

固定比 (5) 中的 $C$ 大充分多的常数 $C'$。令 $\lambda_0=\max(1,\lambda_*)+C'$，$\lambda(t)=\lambda_0-C't$，$L(t)=(1+C_0)e^{C't}$，
$$
          D(t)=(1+K_0)(1+C_0)e^{3C't},
                \qquad \rho'= C''\rho\log(1/\rho).
$$
预取 $a$ 超过 $L(1)$ 及计数所需门槛，再取 $C''$ 大于 $C(2+L(1))$，这两项都与 $K_0$ 无关。令 $\rho(0)=2\delta$，选 $\delta$ 小到使 $\rho(1)$ 小于 $\varepsilon$、$e^{-1}$ 和上述 $a$ 对应门槛。

对 $F=e^{\lambda(t)\sum_U h_v}$，$m\ge1$，故 $B\le\lambda E\mu_t[F\sum_U h_v]$。求导时 $\lambda'$ 的负项吸收了 (5) 的 $B$ 项。其余除以 $m$ 后严格小于 $L' k+D' l$。对规则互离 $I$ 的 $F=\prod_I R_v$，$B\le m\log(1/m)$。在达到 (3) 第一式时 $\log(1/m)\le k\log(1/\rho)$，代回 (5) 也严格小于相应上盖的导数。由有限个不等式的首次接触即得 (3) 贯穿全程，证得 (2)。对零质量项只在上盖正的接触处使用微分。必要时按支撑集截去无穷大读数，有限模型中先假设有可积的微分上盖即可。
