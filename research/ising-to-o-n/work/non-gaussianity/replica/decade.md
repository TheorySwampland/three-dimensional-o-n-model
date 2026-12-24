# 由磁盒和的上指数二选出正比例的可见三荷半径

**研究推导，待复核。** 取三维最近邻球面模型，$N=3,4$，[周期磁化率端点](../../continuity/endpoint.md)及 W，先送偶周期热力学极限。沿用[三荷可见性](visible.md)中的 $g_R,b_R,k_R$ 和磁窗 $h$。记 $X_R=\sum_{i\in Q_R}\langle z_0\bar z_i\rangle$，假设
$$
                    \limsup_{R\to\infty}\frac{\log X_R}{\log R}=2.
                                                                    \tag{1}
$$

## 结论

写 $R_j=2^j$。存在趋于无穷的 $J$、常数 $\kappa>0$ 及 $\mathcal I_J\subset[J/2,J]\cap\mathbb N$，使 $|\mathcal I_J|\ge\kappa J$。在其上统一有
$$
  \boxed{\quad
        R_jg_{R_j},\quad R_jb_{R_j},\quad R_j^3k_{R_j}
                          \ \ge 2^{-o(J)},\qquad
        \liminf_{J\to\infty}\inf_{j\in\mathcal I_J}
            \frac{\langle z_0^3\bar z_{[h]_{R_j}}^{\,3}\rangle}
                         {\sqrt{k_{R_j}}}>0 .
           \quad}                                                  \tag{2}
$$
所选下标都给共同常数的可积二荷纪录，具有牛顿磁极限。三荷还有
$$
                   k_d\lesssim k_{R_j}(R_j/d)^{3+1/8}
                                \qquad(1\le d\le R_j).              \tag{3}
$$
这里固定 $h$ 是在 $e_1$ 邻域有正底的任一非负光滑紧支磁窗。选出的下标可与 $h$ 无关。分量限制来自[二荷纪录计数](../summable/record.md#结论)和[固定荷数的响应](../summable/second.md#结论)，下面的反射估计没有此限制。

## 三种轴值的共同下界

用[递减磁振幅](../arrival/radial.md#结论) $M_j$。由 $X_{R_j}\lesssim R_j^2M_j$、$M_j\lesssim 1$ 及 (1)，可选 $J\to\infty$ 使
$$
           \log(M_0/M_J)=o(J).
$$
固定 $1<\rho<3/2$。由[例外计数 (1)](../summable/record.md#结论)，在 $[0,J]$ 内除 $o(J)$ 个下标外都有
$$
                    b_d\le C_\rho(R_j/d)^\rho b_{R_j}
                                      \qquad(1\le d\le R_j).
$$
再删去一个长度趋于无穷的 $o(J)$ 初段，以及 $\log(M_j/M_{j+1})$ 不小于一枚趋零门槛的下标。门槛趋零可取充分慢，使总共只删去 $o(J)$ 个下标。记留下者为 $G_J$，则每列 $j\in G_J$ 都有牛顿磁极限，且 $R_jg_{R_j}\asymp M_j\ge 2^{-o(J)}$、$X_{R_j}\lesssim R_j^3 g_{R_j}$。

事实上 $R_j b_{R_j}\ge2^{-o(J)}$ 在全部 $j\in G_J$ 上成立。任取固定 $\zeta>0$，用同一计数式把纪录指数改为 $1+\zeta$。其最后一个合格点 $j'$ 满足 $J-j'=o(J)$，在该点由 $d=1$ 得 $b_{R_{j'}}\gtrsim_\zeta 2^{-(1+\zeta)j'}$。对早于 $j'$ 的下标，不能只用单调性比较 $R_j b_{R_j}$，但每个这样的下标都能在向右 $o(J)$ 步内找到同一指数的合格点。因而在 $j\le j'$ 上有 $R_j b_{R_j}\gtrsim_\zeta2^{-\zeta J-o(J)}$。
若 $j\in G_J$ 且 $j>j'$，用 $j$ 的指数 $\rho$ 的纪录回看 $j'$，代价仍只有 $2^{o(J)}$。令 $\zeta\downarrow0$ 即得所需下界。

取一枚非负光滑磁窗 $h_*$，支在 $e_1$ 附近的一座小球内且非零，要求支撑的第一坐标大于 $3/4$。在 $j\in G_J$ 上，该窗的 $R_j$ 级磁单位给出中心位势 $\asymp\sqrt{g_{R_j}}$，且磁方差有共同上界。以该位势归一到一，满足[厚壳](../reconnect/polynomial.md#结论)的高度条件，允许在一开始把常数取得充分大。故由[固定阶响应 (2)](../summable/second.md#结论)及中面反射，
$$
    \sqrt{k_{R_j}}\gtrsim
        \langle z_0^3\bar z_{[h_*]_{R_j}}^{\,3}\rangle
                   \gtrsim g_{R_j}^{3/2}
                                (R_j b_{R_j})^{C_3}.
$$
由此得到三荷轴值的下界。另一方面，有全部半径的 $R^3 k_R\lesssim1$，由普通同号 Wick 上界 $k_R\le 6 g_R^3$ 及红外上界即可。

## 选出三荷纪录并限制坏段长度

取 $\delta=1/8$。$G_J$ 的末点至少为 $J-o(J)$。在该处 $2^{(3+\delta)j}k_{R_j}\ge2^{\delta J-o(J)}$，而在所有 $j\le J/2$ 此量至多 $C2^{\delta J/2}$。由 $k_R$ 的轴向单调，历史最大值每步至多增加 $2^{3+\delta}$ 倍。因此 $[J/2,J]$ 至少有 $c_\delta J$ 个刷新历史最大值的下标。每一个都满足 (3)，非二进半径只须用相邻下档。

对 $E_J=[0,J]\setminus G_J$，固定 $\lambda>0$ 充分小，使 $(1+\lambda)(3+\delta)<3+1/2$。在上述三荷纪录中只留 $j\in G_J$，并要求
$$
            \#(E_J\cap[i,j))\le\lambda(j-i)
                              \quad(0\le i<j).                      \tag{4}
$$
违反的下标数至多 $\lambda^{-1}|E_J|$，用[由右向左删除不交段](../summable/record.md#从普通磁振幅到宽纪录)即可。因此选出的 $\mathcal I_J$ 仍有正比例。剩下只须在这批三荷纪录上验证[可见性证明](vanishing.md)用到的两个三荷估计。对固定比例的分离位置，只需在当前半径 $R=R_j$ 使用[同平面逐点界](../reconnect/three.md#等距量级的多点)及 (3)，因为 $j\in G_J$，这是第一项。另一项是[短距二次界 (7)](vanishing.md#短距只在二阶出现)，它涉及所有较小尺度，须处理 $E_J$ 内的距离。

## 用两张面对角镜面缩小一个矩形

取点 $x,y$，令 $d$ 为不小于 $1\vee|x-y|_\infty$ 的最小二次幂。以
$$
                        P=z_x^3\bar z_y^3
$$
为例，考虑距 $x$ 为 $10d$ 的任一坐标镜面 $\Theta$ 上的反射范数。若 $p\le d/100$ 是 $G_J$ 中的一枚半径，则有
$$
                         \|P\|_\Theta\lesssim k_{\lfloor c p\rfloor}
                                                                    \tag{5}
$$
其中 $c>0$ 固定充分小，常数不依赖 $d/p$。这里在 $\Theta$ 上作几何反射并对复读数取共轭。

为证，取第一坐标为原法向，令 $\Theta$ 过原点，并平移横向使 $x$ 的两个横坐标为零。第二坐标取两横向中 $|x_j-y_j|$ 较大的那根。若 $|x_2-y_2|\ge d/8$，直接用 $n=e_1,m=e_2$。否则 $|x_1-y_1|>d/2$，取
$$
                  n=e_1+e_2,\qquad m=e_1-e_2 .
$$
$n\cdot z=0$ 仍把 $x,y$ 与 $\Theta x,\Theta y$ 严格分开，各点的法向距离都与 $d$ 可比。对此面用反射 Cauchy，原四点配对由两份新四点配对的几何平均上控。

每份新表由 $x',y'$ 及其 $n$ 镜像组成，其中 $x',y'$ 可以来自原镜面任一侧。在两种选择下，$|m\cdot(x'-y')|\ge d/8$。因为 $n\perp m$，这两点在 $n$ 镜像下各自的 $m$ 坐标保持不动。在它们的 $m$ 坐标中点附近取整再反射一次，仍留与 $d$ 可比的间隙。于是所得反射平方全是正交 $n,m$ 方向的矩形，两边都与 $d$ 可比。

每个矩形沿两轴都成共轭反射配对。固定一边长度，沿另一边缩短镜距只增加配对值。坐标面用正转移；面对角面用整数截距的反射 Cauchy 得到各同奇偶类的对数凸性，再由有界性得不增性，同[近镜反射](../reconnect/third.md#把接线读成中心化局部词)。短移时可保留原截距的奇偶类，逐次将两边都缩至与 $p$ 可比，此时四点全部在 $p$ 的固定倍数距离内且两两分离。于 $p$ 使用[同平面四点界](../reconnect/three.md#等距量级的多点)得每个矩形配对至多 $C k_{\lfloor c p\rfloor}^2$。逐次回代即得 (5)。

## 回到两访

对 $d=2^i$，取 $p=2^t$ 为不超过 $d/100$ 的最后一个好半径，若没有就用 $t=0,p=1$。后一情形把 (5) 右边改为常数即可。由 (4)，
$$
                       j-t\le(1+\lambda)(j-i)+C .
$$
因为从 $t$ 后一步到 $i-\lceil\log_2 100\rceil$ 都是坏点，哪怕缺少更小的好半径也用得上这个计数。因此由 (3)、(5)，
$$
         \|P\|_\Theta\le C k_R(R/d)^{(1+\lambda)(3+\delta)} .
$$
同样适用于[两访的中心化局部词](../reconnect/third.md#把接线读成中心化局部词)，只须用两个平面的三角不等式，局部词的均值恰为零。

现在对位于同一小盒的 $x,y$ 以及[前页的平面窗](vanishing.md#短距只在二阶出现) $U$，用[远反射](../../continuity/prediction.md#结论)将六个近镜面的上界传至与 $U$ 分开的镜面，增益为 $\sqrt{d/R}$。因普通窗的四阶矩有界，
$$
       \int T_xT_y V_q(x,y)\,d\mu_{UU}
          \le C k_R(R/d)^{(1+\lambda)(3+\delta)-1/2}.
$$
$d$ 有界时用同一公式，近镜范数只收常数。因所用指数严格小于三，这正好给[小胞平方和 (8)](vanishing.md#短距只在二阶出现)中的正幂增益。除此以外没有在坏点处用任何内层估计。故在 $\mathcal I_J$ 中任取半径列，若 (2) 的投影比趋零，照用[可见性](visible.md)和[余图的两色检验](vanishing.md)就得到矛盾，从而 (2) 成立。
