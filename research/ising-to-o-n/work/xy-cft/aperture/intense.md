# 横向二点平方和的大阶尾

**原格推导，待复核。** 在[局部预测](posterior.md)中跟踪矩阶及稀疏增益，得到[横向重叠门槛](../column/stable.md)的一项小盒估计。令 $X_l=\sum_{u\in Q_l}G(0,u)\asymp l^3 g_l$，取该文的尺度幂 $1<q_-\le q_+<3/2$，写
$$
                  \gamma=q_+/(3-q_+)<1 .
$$
以下真实预测均在与先验匹配的高斯报告下取范数，记号 $\|\cdot\|_{p\mid\mathcal I}$ 表先给定全部几何和掩膜 $\mathcal I$。

## 两项局部上盖

采用[实测稀释](posterior.md#实测稀释后的占据)的 $R=br,\ M=g_r/g_R$ 和独立保留位。对固定 $\kappa<3-2q_+$ 设
$$
       \theta_i\lambda_i^2\le C_0 M/b^3,\qquad
       \lambda_i^2\le C_0/(MH),\qquad 1\le H\le b^\kappa .
$$
则在任一预定半径 $3R$ 盒 $P$ 内，按该文的点精度，存在 $T\ge1$ 只依赖几何使
$$
       K(z,l)\le C T\left(\frac{X_l}{X_R}+\frac{g_R}{H g_l}\right)
                       \quad(z\in P,\ 1\le l\le R).                 \tag{1}
$$
对每个固定 $A$，有 $C_A$ 使 $\Pr(T>C_A)\le C_A b^{-A}$。允许预先指定固定个保留点。另一种情形是确定性的逐点精度上盖 $C_0/X_R$，这时 (1) 中 $T=1,H=\infty$ 即可。

具体将[占据 (4)](posterior.md#实测稀释后的占据)中的 $Z_i$ 换成 $M H A_i\lambda_i^2/C_0$，$\mu$ 换成 $HM^2/b^3\lesssim b^{-(3-2q_+-\kappa)}$。原来的小半径并界为
$C b^3\log(2b)(C b^{-\epsilon}/t)^t$，大半径并界为
$C b^3\log(2b)e^{-ct b^\epsilon}$，这里 $\epsilon>0$ 可依赖 $\kappa$。故 $t$ 取足够大的常数就有任意给定的负幂。求和时均值项仍给 $C T X_l/X_R$，其余项只多一个 $1/H$，给 $C T g_R/(H g_l)$。若 $l<r$，直接上盖为
$C(l/r)^3g_l/(M H g_r)$，与第二项的比至多 $C(l/r)^3(g_l/g_r)^2\le C'$。确定性情形直接对二点平方求和即可。

## 选取目标的半径

取一只边长 $R$ 的单位盒，其一倍加厚仍在 $P$ 内。写 $\Gamma_{xy}$ 为给定几何及全部报告后的二点预测，可取任意两实分量，$x,y$ 在单位盒中。仍按[局部预测 (6)](posterior.md#无体积权的后验)记 $G_d=g_{1\vee |x-y|_\infty}$。对每个实数 $p\ge2$ 一致有
$$
       \|\Gamma_{xy}\|_{p\mid\mathcal I}
           \le C\left(G_d+g_R\left[(pT)^\gamma+pT/H\right]\right).
                                                                    \tag{2}
$$
此处 $C$ 不依赖 $p$。确实，[不均匀精度的证明](posterior.md#不均匀精度)中次数固定时可取 $\eta_{p,k}=c_k/p$，并令结论中的 $C_{p,k}=C_k$。起始的有界外权变换所用两份概率密度各在固定正界间，转移到任意 $p\ge2$ 只付固定倍。低次界最多用 $2p$，按 $k$ 逐次缩小 $c_k$；唯一增长是随机积分的 $\sqrt{p-1}$，正由上述门槛消去。这也适用于点白表的任何私有处理。

置 $U=C_2[(pT)^\gamma+pT/H]$，$C_2$ 足够大。若 $U g_R$ 已大于一个固定小常数，(2) 直接成立。其余情形选二进半径 $l_*\le R$ 使 $g_{l_*}/g_R$ 在 $U$ 和它的固定倍数之间，由相邻档的有界比即可选择。对 $l\le l_*$，
$$
     \frac{g_R}{g_l}\lesssim U^{-1},\qquad
     \frac{X_l}{X_R}\lesssim(l_*/R)^{3-q_+}
                     \lesssim U^{-1/\gamma}.
$$
第二项用 $g_{l_*}/g_R\lesssim(R/l_*)^{q_+}$。代回 (1)，$p K(z,l)$ 可压到任意预定小常数。故可让两目标半径取 $l_*$ 与两点距离四分之一的较小者，距离有界时直接处理。这就证明了 (2)。

## 小盒的平方门槛

取单位盒中一只边长 $l\le R/4$ 的盒 $J$，$\delta=l/R$。非负权 $w_x$ 亦满足 (1) 的同一上盖，用 $T$ 表两者的公共常数。例如两套掩膜可相关，几何仍须独立于样本及噪声。取
$$
           \mathcal S_J^2=\sum_{x,y\in J}w_xw_y\Gamma_{xy}^2 .
$$
有
$$
 \boxed{\begin{aligned}
 \|\mathcal S_J\|_{p\mid\mathcal I}
     \le C T \big[&
        \delta^{3-q_+}+\delta^{q_-}/H\\
      &+(\delta^3+\delta^{2q_-}/H)
                            ((pT)^\gamma+pT/H)\big].
 \end{aligned}}                                                      \tag{3}
$$
事实上令 $D=X_l/X_R+g_R/(H g_l)$，由 (1) 有
$$
        \sum_{y\in J}w_y G_d^2\lesssim T g_l D,\qquad
        \sum_{x\in J}w_x\lesssim T D/g_l .
$$
对指标 $(x,y)$ 的平方和用 Minkowski 及 (2)，给出
$C T D[1+(g_R/g_l)((pT)^\gamma+pT/H)]$。此处要先用
$(X_l/X_R)(g_R/g_l)\asymp\delta^3$
再取幂上界，得到 (3)。

给定任意固定门槛 $s_*>0$。对 $T\le C_A$ 的几何，(3) 加 Markov 给
$$
   \Pr(\mathcal S_J>s_*\mid\mathcal I)
         \le C_{A,s_*}\exp\!\left\{-c_{A,s_*}
                 \min\big(D_*^{-1/\gamma},\,H/D_*\big)\right\},
           \qquad D_*=\delta^3+\delta^{2q_-}/H .                    \tag{4}
$$
取 $p$ 为指数中最小值的充分小固定倍数。当 $\delta$ 足够小时，(3) 右端低于 $s_*/2$，并且 $p\ge2$。其余范围只放大常数。故一般有
$$
    \Pr(\mathcal S_J>s_*)\le C_{A,s_*}
           \left[b^{-A}+e^{-c_{A,s_*}\delta^{-2q_-}}\right].
$$
确定性点白表取 $H=\infty$，无第一项且第二项指数可用 $\delta^{-3/\gamma}$。例如在任意固定多项式数目 $O(b^d)$ 的预定小盒上，选
$\delta\le c_3(\log b)^{-1/(2q_-)}$，则可使同时通过的失败概率为任意预定负幂，先取 $A$ 再取 $c_3$ 即可。

当纵向只用逐点高斯且采用[横向重叠的充分条件](../column/stable.md)时，(4) 在给定几何后对纵向实际输出积分，允许取相应的小常数 $s_*$。这些估计逐盒成立。即使所有小盒都通过，也没有把小盒间的非对角项判为零，不能直接断言整个大盒有同一个 Hilbert–Schmidt 上界。
