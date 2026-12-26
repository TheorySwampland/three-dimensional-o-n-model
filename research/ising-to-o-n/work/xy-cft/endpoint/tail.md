# 远二荷对任意有限中性磁词的读数

**研究推导，待复核。** 沿用[中性词的收缩](insert.md)的三维最近邻零场自由 XY、$\beta_\chi$、非零磁场全格距收敛、$Y,Z,P=2\cdot0$ 和分离核。$H$ 是任意有限的普通中性磁词，暂取形状紧集，全部位置互异且避开原点。记
$$
            D_y(H)=|y|^{2D_2} C(P+H-2y).
$$

## 结论

有非负函数 $D_\infty(H)$ 使
$$
              D_{Re_1}(H)\longrightarrow D_\infty(H)                \tag{1}
$$
在每个形状紧集的任意有限 $L^p$ 中成立。它按所有普通腿的维数齐次，$D_\infty(\varnothing)=1$。若 $H=E_s+F$ 是两份中性词，$E$ 有 $m$ 正、$m$ 负，$E_s$ 表位置乘 $s$，$F$ 全在开半空间 $z_1>0$，则
$$
 \boxed{\quad
      s^{m q}D_\infty(E_s+F)
                \ \longrightarrow\ D_\infty(E)D_\infty(F)
                              \qquad(s\downarrow0).
       \quad}                                                       \tag{2}
$$
同样在 $E,F$ 的形状紧集上取任意有限 $L^p$。若只需一对插入，另有[原格的点态结果](../pole/bridge.md)。这里允许两份完全不同的中性词，且不要求 $E$ 的各位置在同一半空间。

## 一个远处真二荷偶极

以下允许 $H=E_s+F$ 而 $s$ 任意小，$F$ 可空，先不要求它在半空间中。所有常数对 $s$ 一致。记 $y=Re_1$，$z$ 在 $T e_3$ 的小固定倍 $T$ 邻域，$T$ 充分大，$R\ge 32T$。由[带背景的费用 (2)–(4)](insert.md#带背景的费用)缩放有
$$
       D_y(\pm H)+D_z(\pm H)\lesssim s^{-m q},\qquad
                     C(\pm H)\asymp s^{-m q}.                       \tag{3}
$$
最后的下界把格点[乘积不等式](../../infrared/charged.md#证明)用于 $E_s,F$，另一方向按普通 Wick 放大。这里各词自己的矩在分离紧集有正下界，见[消去内读数](insert.md#消掉与外词无关的内读数)。

另有
$$
       \left| |y-z|^{2D_2} C(2y-2z-H)-C(-H)\right|
                                \lesssim T^{-q}s^{-m q}.             \tag{4}
$$
先在[四端交换](../../switch/identity.md#四个外腿)的多标签版本中，把 $2y-2z-H$ 和 $y-z$ 比较，从 $y$ 出发，反向在 $2y-2z$ 和 $y-z-H$ 中由 $z$ 倒读。两方向的余项相同，
$$
 \begin{aligned}
 &|G(y,z) C(2y-2z-H)-C(2y-2z)C(y-z-H)|\\
 &\qquad\le
     \sum_{u\in H_+} C(2y-z-u)\,C(y-2z-H+u).
 \end{aligned}
$$
第一因子至多 $C R^{-2D_2}T^\alpha$，由[原格裂腿 (3)](../pole/history.md#结论)的两端宽度上界。第二因子至多 $C R^{-q} T^{-D_2}s^{-m q}$。事实上按 $2z$ 的两个实际伙伴分组，包含 $y$ 时该三点至多 $C R^{-q}T^{-D_2}$，否则三点至多 $C T^{-q-D_2}$ 且余下的 $y$ 必付一条 $O(R^{-q})$ 的边。其余至多 $m$ 条普通近边各收 $C s^{-q}$。在 $C(y-z-H)$ 和 $G(y,z)C(-H)$ 间的同一交换只需普通 Wick，跨配中 $y,z$ 分别付 $C R^{-q}, C T^{-q}$。相除得到 (4)。所有含真二荷的交换均先在格点上用，两侧的真实单位逐项相同。

## 一致地更换远端

用[带中性中介的内积 (6)](insert.md#同一个有限图内积)，取 $Q=2y$，内积统一乘 $R^{2D_2}$，故 $[e,e]=1$。以 $H$ 代 $E$，取
$$
    V_s=s^{2m q}\int u_H f(E,F)\,dE\,dF,\qquad
    W_T=T^{2D_2}\int v_{2z}\,d\nu(z/T).
$$
$f$ 支于足够小的形状块，$|f|\le1$，$\nu$ 为 $e_3$ 小邻域内的光滑概率。真中介 $v_{2z}$ 的附加除数是 $b_N^2$，$N$ 为每单位长度的格点数。$V_s$ 的平方范数里一因子 $C(H-H')$ 由普通 Wick 平均至多 $C s^{-2m q}$，另一因子 $D_y(H+H')$ 用 (3) 至多 $C s^{-2m q}$，故 $\|V_s\|\lesssim1$。这允许 $F$ 的位置取一个固定的分离紧集，但两份 $F$ 同样要在各自标签小窗中积分。

由[真中介的同壳界与远隔内积](../pole/interval.md#两种平均向量)，
$$
      \|W_T\|\lesssim1,\qquad [e,W_T]=h_\nu+O(T/R),\qquad
            h_\nu=\int |w|^{-2D_2}\,d\nu(w)>0 .
$$
在 $T\ll U\ll R$ 时 $[W_T,W_U]=h_\nu^2+o(1)$，当 $T/U,U/R\to0$ 一致。这里先在原格用该文 (1)、(4)，再按[真二荷正规变化](../pole/harmonic.md#结论)取各固定距离的极限。于是对任意 $n$ 和 $\epsilon>0$ 可取 $n$ 个足够大又相互远隔的固定尺度 $T_i$，在所有充分大的 $R$ 上有
$$
           \left\| n^{-1}\sum_i W_{T_i}-h_\nu e\right\|^2
                                          \le C/n+\epsilon .
$$

另一方面，(3)–(4) 代入两个交叉内积给
$$
 \begin{aligned}
   [V_s,e]&=s^{2m q}\int f C(-H) D_y(H)\,dE\,dF,\\
   [V_s,W_T]&=s^{2m q}\iint f C(-H) |z/T|^{-2D_2}D_z(H)
                       \,dE\,dF\,d\nu(z/T)+O(T^{-q}+T/R).
 \end{aligned}
$$
第二行中原第二因子为 $C(2y-2z-H)$，把 $R^{2D_2}|y-z|^{-2D_2}$ 换成一付 $O(T/R)$。所以 $[V_s,e]$ 可按任意精度由不依赖 $R$ 的同一批积分逼近，对 $s,f$ 一致。由 (3) 的下界选取符号测试，有限块覆盖，即知 $s^{m q}D_y(E_s+F)$ 在 $L^1$ 中一致 Cauchy，且由 (3) 一致有界。只取 $F$，$E$ 为空，即得 (1)，此处 $F$ 的位置不受半空间限制。缩放 $H$ 全部位置后以 $R$ 换元给齐次性。对每个固定 $s$，刚求得的极限仍是 $s^{m q}D_\infty(E_s+F)$，故
$$
   \lim_{R\to\infty}\sup_{0<s<s_0}
       \big\|s^{m q}\big(D_{Re_1}(E_s+F)-D_\infty(E_s+F)\big)\big\|_p
                    =0\qquad (1\le p<\infty).                      \tag{5}
$$
$s_0$ 只需够小使两词分离。

## 两次极限

现在要求 $F$ 的位置在 $z_1>0$。固定充分大的 $R$，对 $Q=2Re_1-F$ 用[外部比较 (1)](insert.md#外部读数的比较)。由伸缩律，
$$
          s^{m q}C(P+E_s-2e_1)=D_{e_1/s}(E).
$$
结合 (1) 得 $s^{m q}D_{Re_1}(E_s+F)\to D_\infty(E) D_{Re_1}(F)$。对 $F$ 的形状变量可用 (3) 支配后积分。最后借 (5) 送 $R\to\infty$ 即得 (2)。
