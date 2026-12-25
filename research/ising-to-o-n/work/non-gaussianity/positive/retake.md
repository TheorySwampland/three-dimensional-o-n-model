# 从一份短段的互异位置矩到额外报告的开关增益

**研究推导，待复核。** 将[线性读数](sample.md)的取样论证用于[额外标记的短段估计](response.md#只保留较高次数的试验)。这里在两处保留事件指示。一处只在真实观察尚未触发公用停止的历史上使用估计。另一处是每份窗口族自己的原图筛选事件，可以在所有候选子表上共用；其失败概率只需比给定的多项式小。

## 设定

采用三维最近邻球面 $N=3,4$、[周期磁化率端点](../../continuity/endpoint.md) $\beta_*$ 的[开关先验](../cascade/switch.md#两个相反方向的开关) $\nu$，先取热力学极限。取 $\rho=1+\eta$ 的二荷纪录，令 $X$ 为一份二进法向间距，$n=R/X$。以下考虑 $X>n^{1/1000}$，$0<\eta<10^{-6}$。同一目标面上有 $M\le C n^2$ 个中心，来自[一面窗口](../reconnect/array.md#平面与结论)，任意两个中心相距至少 $c X$。设
$$
      r=X n^{-\eta},\qquad B=b_R n^{(1+\eta)\rho},\qquad
        A_i=q_{p_i}/B,\qquad V=\sqrt t\,A+G_{\rm aux},
$$
每枚 $p_i$ 支在以中心为心、半径 $c' r$ 的格盒内，总绝对权至多一，高度至多 $C r^{-3}$，可带号；$G_{\rm aux}$ 为独立标准高斯。$c'>0$ 足够小。所有窗口及下面的平移均位于测量盒的固定加厚内。

令 $\mathcal Y$ 为实际报告至目标面以前至少 $X$ 处的历史。时钟不读取 $V$。以 $T=P$ 或 $Q$ 表预先选定的一枚开关，$\mathcal F=(\mathcal Y,T)$。在 $\mathcal Y$ 中取事件 $\mathcal C$，例如某个可观察停止尚未触发。选择 $0<\delta_0<1/100$，取
$$
     D_0\asymp X n^{\delta_0},\qquad
       l=\lfloor n^{\delta_0/2}\rfloor,\quad
       d'=2\lceil4X\rceil,\qquad
       U_i=\max(-n^{0.001\beta},\min(A_i,n^{0.001\beta})),\qquad
       W_i=\sum_{k=-l}^l \psi_l(k)\tau_{kd'e_z} U_i,
                        \quad T_i=U_i-W_i .
$$
分别考察两根切向轴 $z$，使用[一维消矩平均](overlap.md#确定方向)，固定阶数可充分大，总绝对系数有界，最大系数 $O(1/l)$。$T_i$ 是平移差，区别于不带下标的开关 $T$。对于给定 $z$，称中心在该坐标上的间距两两至少 $5D_0$ 的子表可用。

取 $0<\beta<1/100$，$m=2\lceil n^\beta/2\rceil$。假定每一根切向轴有一个事件 $\mathcal G$，可使用原图、直到实际算法结束的噪声及单独的辅助种子，均在不看 $G_{\rm aux}$ 时给出。要求 $\Pr_\nu(\mathcal G^c)\le C n^{-80}$，且在 $\mathcal C$ 上除去概率 $O(n^{-80})$ 的例外，同时对所有可用 $m$ 元表 $J$ 有

$$
                 \left|E_\nu\left[\mathbf1_{\mathcal G}
                             \prod_{i\in J}T_i\mid\mathcal F\right]\right|
                                 \le n^{-c_0 m}                    \tag{1}
$$
对某个固定 $c_0>0$。这里要求的例外概率均在原先验上计算，无须除以 $\Pr(\mathcal C)$。

取
$$
        0<s<\min\left(\beta/200,c_0/8,\delta_0/20\right),
                  \qquad 0<t\le n^{-1+s/4}.
$$
则
$$
     \boxed{\qquad
       \mathbb E_\nu\!\left[\mathbf1_{\mathcal C}
              \left(\mathbb E_\nu[T\mid\mathcal Y,V]
                            -\mathbb E_\nu[T\mid\mathcal Y]\right)^2\right]
                            \le C n^{-s/2}.
                  \qquad}                                          \tag{2}
$$

## 传递很少一批异常位置

记 $N_*=\lceil n^{0.15}\rceil$，$K=\lceil n^\beta\rceil$，$u=n^{-s}$，$L_0=\max_i|T_i|$。由[非负线性包络的高矩](distant.md#未投影的加权和)，再用开关密度的二阶界及三角不等式，有 $\|L_0\|_{L^m(\nu)}\le C m$。对 $\mathcal F$ 作条件期望，除 $O(e^{-m})$ 的概率以外，
$$
                   E_\nu[L_0^m\mid\mathcal F]\le(C'm)^m .
$$

对每份可用的 $N_*$ 元表 $B_*$，将[互异位置的幂估计 (3)](sample.md#互异位置给出的幂)乘上 $\mathbf1_{\mathcal G}$ 再取条件期望。因 $\mathcal G$ 对所有子表相同，基本对称函数中的各项仍是 (1)，故除上述共同例外外，在 $\mathcal C$ 上同时有
$$
      \left(E_\nu\left[\mathbf1_{\mathcal G}
                 \left|N_*^{-1}\sum_{i\in B_*}T_i\right|^m
                                       \mid\mathcal F\right]\right)^{1/m}
            \le 2n^{-c_0}+C m^2 N_*^{-1/2}\le n^{-4s} .
$$
此处没有把未筛选的条件概率当成 $\mathcal G$ 条件下的概率。由 Markov，带 $\mathcal G$ 指示的平均模超过 $u$ 的条件概率至多 $\exp(-3sm\log n)$。

考察所有可用的 $K$ 元表 $I$，定义
$$
       E_I=\mathcal G\cap\{L_0\le n^s\}
                   \cap\left\{\left|K^{-1}\sum_{i\in I}T_i\right|>2u\right\}.
$$
在固定 $B_*$ 内均匀不放回抽取 $I$。给定读数以后，若 $L_0\le n^s$ 且 $B_*$ 上的平均模不超过 $u$，抽得的平均模超过 $2u$ 的概率至多 $2\exp(-c K n^{-4s})$，由[有界鞅差估计](sample.md#只传递合格的小表)即可。记 $b_*=0.9\beta$。因 $\beta-4s>b_*$，对充分大的 $n$，

$$
       \Pr_I\{\Pr_\nu(E_I\mid\mathcal F)>e^{-n^{b_*}}\}
                              \le e^{-n^{b_*}}
$$
在所有 $B_*$ 上同时成立。这里 $\Pr_I$ 只对抽表平均。

给出实际资料和开关以后，只保留 $\Pr_\nu(E_I\mid\mathcal F)\le e^{-n^{b_*}}$ 的事件。可在 $\mathcal C$ 外取空表。这份族的大小至多 $2(C n^2)^K\le \exp(n^{1.22b_*})$。因为 $s/4<b_*/32$，[共同二次变差的稀有事件估计 (3)](../arrival/bracket.md#结论)给出，除 $O(n^{-40})$ 的概率外，所有保留事件在 $(\mathcal F,V)$ 下的条件概率同时至多 $n^{-10}$。该页的正关联条件针对**未筛选**的后验，给出开关和实际历史后由[逐点倾斜的格条件](../cascade/switch.md#两个相反方向的开关)成立。测量读数的固定阶矩和绝对权总量的界由[整面估计 (2)](../reconnect/array.md#窗口总量)给出。$E_I$ 还可以读取以后实际报告的噪声，因为这一批噪声与 $V$ 的辅助噪声独立。

在条件概率转移以后，再另行使用
$$
      E_\nu\left[L_0\mathbf1_{\mathcal G^c\ \cup\ \{L_0>n^s\}}
                              \mid\mathcal F,V\right]\le n^{-10}
$$
所需的例外至多 $O(n^{-20})$。确实前一项按 Cauchy 与 $O(n^{-80})$ 的失败率，后一项按任意预定的充分高固定矩，最后用 Markov。

重新在任一 $B_*$ 中抽 $I$，不合格的小表比例至多 $e^{-n^{b_*}}$，在 $\mathcal G\cap\{L_0\le n^s\}$ 上直接付 $n^s$。其余小表用已转移的界，因此
$$
              \left|N_*^{-1}\sum_{i\in B_*}
                         E_\nu[T_i\mid\mathcal F,V]\right|\le3u
$$
在 $\mathcal C$ 上除去同样例外后同时成立。

另一方面，把 $W_i$ 中的 $U_i$ 换回未截幅的 $A_i$，所得平移平均在每个固定 $L^p(\nu)$ 上至多为 $C_p l^{-1/2}$，由[正权包络 (2)](distant.md#未投影的加权和)可知。事实上各个平移的归一化绝对权方差有界，两个平移间的协方差至多 $C(1+|k-k'|)^{-2\rho}$，再用 $\max|\psi_l|\le C/l$。每个 $A_i-U_i$ 及其所需平移在任意固定 $L^p$ 上均比任何给定负幂小，由上述线性读数的高矩即得。所需的平移总绝对权有界。因 $s<\delta_0/20$，取充分高的矩及条件 Jensen，可使 $E_\nu[W_i+A_i-U_i\mid\mathcal F,V]$ 对全部 $i$ 和两方向的模都不超过 $u$，例外至多 $O(n^{-20})$。

若在 $\mathcal C$ 中超过 $n^{1/2}$ 个位置满足 $|E_\nu[A_i\mid\mathcal F,V]|>4u$，先取同号的一半。在某一切向坐标上必占据至少 $c n^{1/4}$ 个宽 $X$ 的区间，否则由中心间距达不到所需总数。每次选取一个中心，删除该坐标距离 $5D_0$ 以内的所有区间，至多损失 $O(n^{\delta_0})$ 个。因此可选到可用的 $N_*$ 元表，与上面的平均界矛盾。

## 回到开关

在[两端有序耦合 (1)](endpoint.md#一份端点估计)中先给出 $\mathcal Y$，再乘 $\mathbf1_{\mathcal C}$。两端都只需在各自真实的条件边缘上检验以上异常事件。沿该页 (2) 的证明，在右端的错误概率改用同时有 $\mathcal C$ 及异常的概率，至多 $O(n^{-20})$；其它两项仍用原来的无条件上界。设 $\bar A_i=q_{|p_i|}/B$，由[开关初值 (1)](../cascade/switch.md#两个相反方向的开关)及后验协方差的超鞅性，
$$
            \mathbb E_\nu\operatorname{Cov}
                  \left(T,\sum_i\bar A_i\mid\mathcal Y\right)
                              \le C n^2 b_R/B\le Cn .
$$
另有 $\|\max_i(|A_i|+|\bar A_i|)\|_{L^4(\nu)}\le C n^{s}$。所以 (2) 左侧至多
$$
        Ctu n+C t n^{2s}\big(n^{1/2}+n^2 O(n^{-10})\big)
                          \le C n^{-s/2}.
$$
特别，$\mathcal C$ 只须在实际报告下可见，不用它在开关两个条件边缘下有各自的先验密度下界。
