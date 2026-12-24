# 有序纯态的局部变温微分

沿用[磁化的温度导数](derivative.md)和[能量谱](kernel.md)，在三维单位球面最近邻铁磁的有序集内固定紧区间 $J$，整数 $N\ge2$。用 $\nu_\beta$ 表示磁化 $m e_T$ 的零场纯态，$E_j(x)=s_x\cdot s_{x+\mathbf e_j}$。以下为研究推导，待复核。

## 结论

对任意固定有限窗 $D$，$\nu_\beta$ 在 $D$ 的边缘关于真实逆温度 $\beta$ 连续可微，微分可在全变差范数下进行。对于任一光滑实局部测试 $F$，先在固定 $e_T$ 的正交群上取平均 $F^\circ$。以 $D_a$ 表示共同转动 $D_a T=-z_a$、$D_a z_b=\delta_{ab}T$。取原点为参考点，令
$$
      c_F=-\frac{\nu_\beta D_1^2 F^\circ}{m},\qquad
      P=F^\circ-c_F T_0 .
$$
有
$$
      \boxed{\qquad
        \partial_\beta\nu_\beta F
             = c_F m'(\beta)
                +\sum_{j=1}^3\sum_x
                      \operatorname{Cov}_{\nu_\beta}(E_j(x),P).
              \qquad}                                              \tag{1}
$$
右边的空间和绝对收敛。这里只对扣去一份 $T_0$ 后的读数断言绝对收敛。

## 从正场撤回

先用 $h>0$ 的齐次场态 $\mu_h$，记 $M=\mu_h T_0$，$c_{F,h}=-\mu_h D_1^2 F^\circ/M$，$P_h=F^\circ-c_{F,h} T_0$。因绕 $e_T$ 的正交不变性及 $D_aD_b T_0=-\delta_{ab}T_0$，
$$
                      \mu_h D_a P_h=\mu_h D_aD_b P_h=0 .
$$
有限图先对 $F^\circ$ 的期望求温度导数，再在**所得协方差**中拆成 $P_h$ 和 $c_{F,h}T_0$ 两项，故没有 $c_{F,h}$ 的导数。由[固定正场的连接函数比较](cascade.md#体量与有限图)得到
$$
         \partial_\beta\mu_h F
             = c_{F,h}\partial_\beta M
                +\sum_{j,x}\operatorname{Cov}_{\mu_h}(E_j(x),P_h).
$$
因 $M$ 严格离开零，$P_h$ 在固定窗内的六阶范数由 $F$ 的同一范数控制。由[固定窗协方差 (4)](kernel.md#固定窗的协方差)，任取 $0<b<1$，上式每项绝对值至多
$$
             C_{J,D,b}\|F\|_{C^6}(1+|x|)^{-3-b/2}.
$$
于是右侧在 $J$ 上一致趋于 (1)，使用[磁化导数的撤场 (2)](derivative.md#结论)及[变温选态](../../../ising-to-o-n/work/continuity/thermal-limit.md#一两个上半连续量)。这证明 (1)。在 $\|F\|_{C^6}\le1$ 的测试族内，(1) 的右边对 $\beta$ 一致连续。确实先截去一致可和的尾，再在固定窗上对 $F$ 和它的前两阶导数用一致有界等度连续性即可。

## 任意有界窗读数

对 $D$ 内任意可测 $|F|\le1$，先用有限窗 Gibbs 更新，记
$$
                G_\beta(s_{\partial D})=\gamma_{D,\beta}F .
$$
$G_\beta$ 和其任意固定次温度导数对外邻点是光滑函数，各固定次范数一致有界，因有限积分的指数及其导数有界，分母一致离开零。由 Gibbs 性，$\nu_\beta F=\nu_\beta G_\beta$。对右端用 (1)，再加上显式项 $\nu_\beta\partial_\beta G_\beta$，所得导数在所有 $|F|\le1$ 上一致连续。这表明差商在全变差范数下为 Cauchy，故其极限是有限有符号测度，且连续依赖温度。

## 弱场开链

取 $b=\nu_\beta(T_0T_{\mathbf e_1}-X_0X_{\mathbf e_1})$，$X$ 为一根横轴。由[二阶球谐的均值导数](ratio.md#固定多点的推广)，
$$
    b'=\frac{2N b}{(N-1)m}m'
        +\sum_{j,x}\operatorname{Cov}_{\nu_\beta}\left(E_j(x),
         T_0T_{\mathbf e_1}-X_0X_{\mathbf e_1}
                           -\frac{2N b}{(N-1)m}T_0\right).
$$
由于其余一项 $E_j(x)$ 共同正交不变，可将横轴平方的固定轴替换为横轴平均，故本式仍按绝对值可和。对[弱场开链终止率](../../../ising-to-o-n/work/uniform-phase-diagram/ordering/confinement.md) $\alpha=m/(6\beta b)$，因此
$$
        (\log\alpha)'=-\frac1\beta-\frac{N+1}{N-1}\frac{m'}m
             -\frac1b\sum_{j,x}\operatorname{Cov}_{\nu_\beta}\left(
                   E_j(x),T_0T_{\mathbf e_1}-X_0X_{\mathbf e_1}
                                      -\frac{2N b}{(N-1)m}T_0\right).
$$
这里求得的是有序分支内的实际温度导数，未证明该导数在端点附近有固定符号。
