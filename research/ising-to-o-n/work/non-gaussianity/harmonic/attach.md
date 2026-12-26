# 确定旧条数和新条数时的端点表

**研究推导，待复核。** 采用[实磁窗鞍点](saddle.md)的三维最近邻单位球面、偶周期磁化率端点的周期热力学极限、W 及可积二荷纪录。在任意确定 $m$ 满足 $2\tau m\to s\in(0,\infty)$ 时，按该文的两种读法记录全部实际端点 $I$。$k=1$ 只需 $N\ge3$，$k=2$ 需要 $N\ge4$ 并允许起点和终点两列分别打乱。共表桥按[指定桥律](../largefield/remainder.md#图与记号)，$\Lambda_{m;j}$ 记在 $\mathcal P_{m+j}$ 下读前 $m$ 条桥所得的表律。保留各位置，不保留配对。

## 端点密度

沿用该文的 $\sigma,L_m,\Psi_J,R_s$。在旧表上有
$$
  \boxed{\quad
      \lim_{J\to\infty}\lim_{b\to\infty}\limsup_R
          \mathbb E_\sigma|L_m-\Psi_J\wedge b|=0,
           \qquad L_m=d\Lambda_{m;0}/d\sigma.
         \quad}                                                     \tag{1}
$$
与[已按磁根加权的表](../largefield/list.md#只读有限个经验坐标)相比，这里确定一根实轴或一个平面的整数条数，去掉其它颜色的全部层间耦合。估计按一次均值，未把 (1) 提升到平方均值。给定此表以后，其余轴还有
$$
   \boxed{\quad
          \mathbb E_{\Lambda_{m;0}}
           \left\|F_{I,\beta}(y,w)-
               (1+\beta)^{-n/2} R_s(y)L_0(w)\right\|_{L^2(dy\,d\gamma)}
                                   \longrightarrow0 .
          \quad}                                                   \tag{2}
$$
$\beta\ge0$ 固定，$n=N-k$。任取 $0<c<C$，$L<\infty$，有
$$
      \boxed{\qquad
        \sup_{\substack{c\le\tau m\le C\\0\le j\le L/\tau}}
                 \|\Lambda_{m;j}-\Lambda_{m;0}\|_1\longrightarrow0 .
             \qquad}                                               \tag{3}
$$
这里 $\|\cdot\|_1$ 取绝对质量。因而在这两个单块情形可撤掉[追加同阶条数时](erase.md#读数与结论)的旧条数平均。

## 在原点附近去掉其余轴

对 $y\in\mathbb R^n$ 记 $x=|y|^2/(2\tau)$，取
$$
            g_I(x)=\int F_{I,0}(y,w)\,d\gamma(w).
$$
由未读轴的旋转对称性，只依赖 $x$。若 $a$ 为 $m$ 条完整桥后的实际余表，按[实场与追加 (4)](erase.md#从实场改回指定条数)，
$$
             g_I(x)=\mathbb E_{\mathcal P_m}\!
                 \left[e^{-x}\sum_{j\ge0}
                       \frac{x^j}{j!}p_j^a\ \middle|\ I\right] .
                                                                    \tag{4}
$$
于是
$$
     \lim_{\delta\downarrow0}\limsup_R\ 
           \sup_{|y|\le\delta}
                \mathbb E_{\Lambda_{m;0}}|g_I(x)-1|=0 .
                                                                    \tag{5}
$$
确实在任意 $y\to0$ 时，均值 $x$ 的 Poisson 数 $J_*$ 满足 $\tau J_*\to0$ 依概率。$j\tau\to0$ 时 $\mathbb E_{\mathcal P_m}|p_j^a-1|\to0$，由[典型余图 (2) 的推论](../largefield/remainder.md#结论)。余下用 $\mathbb E_{\mathcal P_m}p_j^a=p_{m+j}/p_m\le1$，即可在 (4) 中先作条件 Jensen 再合计。

另一方面，由[固定条数的平方逼近 (1)](saddle.md#表与噪声的共同密度)对 $w$ 积分，得
$$
     \lim_{J\to\infty}\lim_{b\to\infty}\limsup_R
           \mathbb E_\sigma\int_{\mathbb R^n}
              |L_m g_I(x)-(\Psi_J\wedge b)R_s(y)|^2\,dy=0 .         \tag{6}
$$
对固定 $\delta>0$，在 $|y|\le\delta$ 的均匀概率上，(6) 也给一次均值收敛。第一项按 (5) 在最后一步可以去掉 $g_I(x)$。第二项中 $R_s(0)=1$，$R_s$ 连续，且截断前缀的 $\sigma$ 均值在所用极限中趋于一。故送 $\delta\downarrow0$ 即得 (1)。

在 (2) 左侧，换回 $\sigma$ 并将 $L_m$ 乘进范数。实际项按鞍点的平方逼近可换成 $\Psi_J\wedge b$ 乘目标项，另一个 $L_m$ 也可由 (1) 作同样替换，因目标函数的 $L^2$ 范数有限。两项相消，得到 (2)。

## 任何确定数量的追加

取 $\beta=0$。对 $x\tau$ 有界，(4) 及[追加的短步比较 (5)](erase.md#从实场改回指定条数)给
$$
        \mathbb E_{\Lambda_{m;0}}
               \left|g_I(x)-\mathbb E_{\mathcal P_m}
                           [p_{\lfloor x\rfloor}^a\mid I]\right|\to0 ,
                                                                    \tag{7}
$$
因为 $\tau|J_*-\lfloor x\rfloor|\to0$ 依概率。该短步比较还给出，只要 $\tau|x-x'|\to0$，就有
$\mathbb E_{\Lambda_{m;0}}|g_I(x)-g_I(x')|\to0$。故 (2) 积掉 $w$ 后可取单个确定 $y$，
$$
           \mathbb E_{\Lambda_{m;0}}
                   |g_I(|y|^2/(2\tau))-R_s(y)|\to0 .               \tag{8}
$$
事实上对紧集内任意变动的 $y$，取收敛子列。若有固定上冲，由上述连续性和 $R_s$ 的连续性，在极限点附近一个固定小球内的平均仍有正下界，与 (2) 及 Cauchy 矛盾。

选择 $|y|^2=2\tau j$，(7)–(8) 给 $\mathbb E[p_j^a\mid I]$ 与确定值的一次误差趋零。该确定值再换成它的均值 $p_{m+j}/p_m$ 至多将误差增加一倍。此均值有[固定正底](../largefield/remainder.md#停在第-m-条桥)。而
$$
        \frac{d\Lambda_{m;j}}{d\Lambda_{m;0}}
             =\frac{p_m}{p_{m+j}}\mathbb E_{\mathcal P_m}[p_j^a\mid I].
$$
这证明 (3)，因为所取的旧、新整数列任意。这里始终没有让 $I$ 保留旧端点之间的实际配对。
