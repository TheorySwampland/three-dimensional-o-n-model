# 纯接触列上偏离无质量色散面的低能磁谱

**研究稿，待复核。** 采用[任意阶差分 (1)](order.md)的同一列 $R$，即在三维最近邻临界自由 XY 上假设 W 且 $p_+>3/2$。取 $\nu=7/4$，写
$$
       M_R=A_R^{(7/4)}/g_R,\qquad
       \lambda(E,p)=2(\cosh E-1)-2\sum_{j=1}^2(1-\cos p_j).
$$
由[差分列的选择](defect.md#纯磁必要条件)，$M_R\to\infty$，$\log M_R=O(\log R)$。记 $\sigma$ 为[格点联合转移谱](../../ward/flux/cone.md#联合谱的下界)在单个磁标签上的正测度，取第一轴为时间。

## 低能部分的下界

任给固定 $\epsilon>0$，有 $C_\epsilon<\infty$ 和一个固定二进倍率 $c_\epsilon>0$ 使
$$
 \begin{gathered}
   \mathcal E_R=
   \left\{(E,p):\ RE\le C_\epsilon\log M_R,\quad
                              R^2|\lambda(E,p)|\ge M_R^{-\epsilon}\right\},\\
    \boxed{\qquad
       \int_{\mathcal E_R} e^{-c_\epsilon RE}\,d\sigma(E,p)
                         \gtrsim_\epsilon g_R\,M_R^{-2-\epsilon}.
    \qquad}                                                        \tag{1}
 \end{gathered}
$$
此处保留绝对值，未用格点联合谱满足 $\lambda\ge0$。同一列还可要求 $R^{3/2}g_R\ge R^c$，而 $X_{\lfloor vR\rfloor}/X_R\to1$ 对每个固定 $v>0$ 成立。

由转移表示，$n>2k$ 时
$$
            L_k(n)=\int e^{-nE}\lambda(E,p)^{2k}\,d\sigma(E,p).
$$
零转移谱在正间距展开中无贡献。取固定整数 $k>1/\epsilon$，$c_\epsilon=c_k$ 用[任意阶差分 (1)](order.md)。于是
$$
         \int e^{-c_k RE}(R^2|\lambda|)^{2k}\,d\sigma
                                  \gtrsim_k g_R M_R^{-2}.           \tag{2}
$$
由联合锥 $|p|_\infty\lesssim E$，有 $|\lambda|\lesssim E^2 e^E$。故 $RE>T$ 的部分至多
$$
             C_k e^{-c_k T/4} \int e^{-(c_k/2)RE}\,d\sigma
                                  \lesssim_k e^{-c_k T/4}g_R
$$
对充分大 $R$ 成立。取 $T=C_\epsilon\log M_R$ 使该项 $o(g_R M_R^{-2})$。在 $R^2|\lambda|<M_R^{-\epsilon}$ 的部分则用 $M_R^{-2k\epsilon} g_{c_k R}$。余部 $R^2|\lambda|\lesssim_\epsilon(\log M_R)^2$，代回 (2) 即得 (1)，多出的固定对数幂用 $M_R^\epsilon$ 吸收。

## 在正质量混合上定位必须出现的长度

若格点普通二点满足[精确的基本解混合 (1)](resolvent.md)，不要求该文的节点下增长，则
$$
  \boxed{\quad
       \mu\left(\left[\frac{c'_\epsilon R}{\log M_R},
                                     R M_R^{\epsilon/2}\right]\right)
                       \gtrsim_\epsilon Rg_R\, M_R^{-2-\epsilon}.
  \quad}                                                             \tag{3}
$$
确实对 $J_L$ 先固定横向 Fourier 变量 $p$，时间方向的有界 Green 核为 $e^{-|n|E}/(2\sinh E)$，其中 $2(\cosh E-1)=L^{-2}+2\sum_j(1-\cos p_j)$，直接检验二阶差分即可。对 $p$ 积分再用正测度 $\mu$ 求和，得到转移表示。它和上述 $\sigma$ 在有限能量上一致，这是以 $e^{-E}$ 及空间字符为变量的紧空间矩唯一性。于是 $\lambda=L^{-2}$，且 $E\gtrsim1/L$。故 $\mathcal E_R$ 中的长度都在 (3) 给出的区间。每个长度对 (1) 的贡献至多为 $J_L(c_k Re_1)\lesssim_k1/R$，得到 (3)。

设 $D$ 是 $R$ 之后首个 $X_s/s^{3/2}$ 的上纪录。由[磁差分 (3)](defect.md#纯磁必要条件)的证明，$M_R\lesssim\sqrt{D/R}$。故任给 $\eta>0$，同一列上还满足
$$
       \mu\left(\left[\frac{c_\eta R}{\log(D/R)},
                                  R(D/R)^\eta\right]\right)
                          \gtrsim_\eta Rg_R(R/D)^{1+\eta}.
$$
这里先取 $\epsilon<2\eta$ 即可。该不等式允许很小的谱权落入区间。没有推出这些长度中的某个在自身方差尺度就可见，也没有假设实际格点磁谱一定有正质量混合形式。
