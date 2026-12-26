# 完整闭合外部对单点无迹分量的预测是严格小量

**条件定理，研究推导待复核。** 三维自由 XY，$\beta_\chi$，假定[标准柱曲率](../../os/vector/twist.md)一致有界。$Q_r$ 为格立方，$r$ 固定，$E_R$ 是 $Q_R$ 外的全部真角。以下 $F$ 是 $Q_r$ 内的有界实函数，在内部共同 $O(2)$ 下不变，空间上属于[类别二](../../ward/parity.md#三类块)。即允许轴、面对角两种无迹二阶张量对称子空间的和。对每个 $1\le p<\infty$，
$$
  \boxed{\quad
     \left\|\sup_{F,\ |F|\le1}|\mathbb E[F\mid E_R]|\right\|_p
                              =o_r(R^{-3/2}) .
    \quad}                                                          \tag{1}
$$
上确界可在看到外面以后取。这里的严格小量优于已有[任意立方群平均为零的三半幂](../entropy/tower.md)，但仍没有给出三次幂。

## 所有二范数权的消失

先固定一个 $F$。由[应变型的白噪声极限](../../ward/white.md#结论)，普通和有白噪声强度 $\Sigma$，允许为零。由[消去盒壁部分](stress.md)，重采强度 $\Gamma$ 正好等于 $\Sigma$。写 $F_x=\tau_xF$，$A_R=Q_{\lfloor R/8\rfloor}$，则
$$
   \sup_{\substack{\operatorname{supp} h\subset A_R\\\|h\|_2\le1}}
       \left\|E\left[\sum_x h_x F_x\ \middle|\ E_R\right]\right\|_2
                           \longrightarrow0 .                       \tag{2}
$$
这里 $h$ 可随 $R$ 任意改变。

先把权平滑。在[完整闭合外部的平滑 (2)–(3)](closed.md#结论)中将半径换成 $\lfloor R/4\rfloor$。可对每个 $x\in A_R$ 以其为中心用相同位移核 $P$，再将所得外部记录缩到 $E_R$。取 $L=C_0\log(2R)$，$C_0$ 足够大，即得
$$
         \left\|E\left[F_x-\sum_y P(y)F_{x+y}\mid E_R\right]\right\|_2
                                \le C_F R^{-4}.
$$
由有界性，一阶指数小量可直接开方。$\sum|h_x|\le C R^{3/2}$，故只须考虑 $u=P*h$，支在 $Q_{R/4}$，$\|u\|_2\le C$，且
$$
                \max_j\|\Delta_j u\|_2\le C\log^B(2R)/R=o(1) .
$$
对任一固定 $z$，$\sum_x u_x u_{x+z}=\sum_x u_x^2+o(1)$。由[五次幂的绝对可和性](../../ward/parity.md#三类块)，
$$
                      E|\sum u_x F_x|^2=\Sigma\sum u_x^2+o(1).         \tag{3}
$$

固定整数 $n$，以步长 $n+c$ 铺[局部重采](resample.md#凡相隔的局部更新都能相加)用的 $C_n$，$c=2r+4$。只铺到支撑周围，所有小盒在 $Q_R$ 内。给定小盒以外的真角，$S=\sum u_x F_x$ 的条件方差是各块所触及项的条件方差之和。每个小盒以同一网格胞中的一个确定系数 $a_i$ 代替碰到该盒的所有权。对固定 $n$，
$$
    \sum_i\sum_{x:\,(x+Q_r)\cap(C_n+x_i)\ne\varnothing}|u_x-a_i|^2=o(1),
                  \qquad
    (n+c)^3\sum_i a_i^2=\sum_x u_x^2+o(1).
$$
两式都由有界格步的二阶移动差趋零得到，可先将所有胞延拓到全格、原系数补零。给定小盒外后，余项减去条件均值的二阶范数至多为其原范数，后者按权二阶界为 $o(1)$。所以
$$
     E\operatorname{Var}(S\mid E_R)
        \ge \frac{\mathcal V(C_n)}{(n+c)^3}\sum u_x^2+o_n(1).
$$
由 (3) 相减，先送 $R$ 再送 $n$，用 $\Gamma=\Sigma$ 即得 (2)。这一论证也适用于其它满足 $\Gamma=\Sigma$ 且有绝对可和二点的固定模板。

## 从任意一组权回到每个点

令 $m_x=E[F_x\mid E_R]$，视 $\mathcal M:h\mapsto\sum_{x\in A_R}h_xm_x$ 为 $\ell^2\to L^2$ 算子。(2) 给 $\|\mathcal M\|\to0$。另一方面，由[任意权的亚高斯提升](../smoothing/weight.md#结论)及二点五次幂，
$\|\sum h_xF_x\|_8\le C_F\|h\|_2$。故[同一份远端划分 (7)](vector.md#远端有限字母同时逼近整张预测向量)给出对每个 $\epsilon>0$ 的有限字母 $D_R$，字母数一致有界，且
$$
              \sum_{x\in A_R}\|m_x-E[m_x\mid D_R]\|_2^2\le\epsilon .
$$
这里把全部 $F_x$ 支撑放在 $Q_{R/4}$ 即可。条件到 $D_R$ 后的算子范数仍趋零，秩有界，其 Hilbert–Schmidt 范数也趋零。因而
$$
                           \sum_{x\in A_R} E m_x^2=o(1) .           \tag{4}
$$
每个 $x+Q_{2R}^c$ 都在 $Q_R^c$ 内。故由平移及投影单调性，左侧至少为 $|A_R|\,\|E[F\mid E_{2R}]\|_2^2$，得到每个固定读数的 (1) 二阶版本，非偶数半径只须取近旁的偶数半径。

## 读数可以在给定后选择

将 $Q_r$ 中的自旋作一次 Gibbs 更新。故凡上述 $|F|\le1$，其远端预测等于只读 $Q_{r+1}$ 的
$$
                       G=E[F\mid s_{Q_r^c}]
$$
的远端预测。$G$ 在有限外邻角表上等度连续，因为改变这些角度时，每条穿壁键的对数权变化由角差乘 $\beta_\chi$ 控制，键数固定。更新与空间立方群及内部 $O(2)$ 对易，故 $G$ 仍属同一类别。固定 $\eta>0$，可在 $G$ 的集合中取一致范数的有限 $\eta$ 网 $G_1,\ldots,G_k$。网点各自按 (4) 的结论使用。误差 $G-G_j$ 的立方平均为零，即使依赖外部选择，也由
$$
       \eta\,\|\mu_{E_R}^{r+1}-\mathcal A\mu_{E_R}^{r+1}\|_{\rm TV}
$$
控制，$\mu_{E_R}^{r+1}$ 为给定 $E_R$ 后本盒 $Q_{r+1}$ 的真角律，$\mathcal A$ 为立方群平均。由[完整外部的总变差界 (1)](../entropy/entire.md#结论)，此误差的二阶范数至多 $C_r\eta R^{-3/2}$。先固定网送 $R$，再送 $\eta$ 到零，证明 (1) 的二阶版本。对 $p>2$，以[所有固定阶的总变差](../entropy/tower.md#固定阶下的相对逼近)在 $2p$ 阶的有界性插值即可。这里的有限网还使逐个选择的上确界可取可测版本。
