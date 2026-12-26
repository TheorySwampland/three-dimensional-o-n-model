# 光面边缘上一枚磁窗和分居两侧的两枚磁窗

**研究推导，待复核。** 用[外楔交的二次矩](moment.md)、[内截锥相对一次的谱序](../coboundary/hardy.md)及[局部磁窗](../modular/local.md)。单窗只假设二点是无接触项的纯幂，$1/2<\Delta<1$。两窗还假设高阶有同一伸缩律。在三维自由 XY 的 $\beta_\chi$ 上，后一条可取自全格距磁场极限的尺度协变性。这里的光面仍指 $u=0$，坐标为 $u=t+x,\ v=t-x,\ y=x_2$。

## 向光面缩窗

对实紧支 Gevrey 窗 $F$ 和 $\eta\in\mathbb R$，令 $X_\epsilon$ 为一个实磁分量对 $F$ 的积分，将点移到
$$
               (u,v,y)\longmapsto(\epsilon u,v,\eta+\sqrt\epsilon\, y).
$$
即使用测试密度的推出，$0<\epsilon\le1$。令 $h$ 为一阶导数 Lipschitz 的实函数，$l$ 为其在 $\eta$ 处的切线，$U_h=e^{-iP_h}$ 如[光面测度](moment.md)。则
$$
 \boxed{\quad
     \|(U_h-U_l)X_\epsilon\Omega\|
       \le C_F\operatorname{Lip}(h')\,\epsilon^{1-\Delta/2},
       \qquad
     \|X_\epsilon\Omega\|=\epsilon^{-\Delta/2}\|X_1\Omega\|.
       \quad}                                                      \tag{1}
$$
不等式把一阶切线完全扣除，其常数不随切线变化。

确实，先取 $\eta=0$。写内截锥、外楔交的生成元为 $Q,\widehat Q$，一次的为 $Q_1$。在[共同谱坐标](../coboundary/order.md)中它们都是 $p(Y^2+Z_*)$，$p=P_v$，$Y=-i\partial_k$，相应 $Z_*$ 各只作用于重数坐标。由[外与内的谱区间包含 (3)](moment.md#两个二次矩的谱序)与[内与一次的谱区间包含 (2)](../coboundary/hardy.md#正性逐谱点成立)，在每个 $p,Y$ 纤维比较下区间。故在一次向量 $\xi$ 上对每个 $b>0$ 有
$$
        \|\widehat Q^b\xi\|\le\|Q^b\xi\|\le\|Q_1^b\xi\| .             \tag{2}
$$
这是分别比较谱尾积分，不要求三份投影交换。

在[一次质量坐标](../coboundary/parabola.md#一次生成元)中，$q=(m^2+k^2)/(4p)$，$\alpha=2\Delta-1$。一次生成元
$$
           Q_1=-p\big(\partial_k^2+\partial_m^2+
                                     (\alpha-1)m^{-1}\partial_m\big)
$$
在光滑时空窗的正频限制上等于
$$
        -p\partial_k^2-k\partial_k\partial_q
                     -q\partial_q^2-\tfrac{1+\alpha}2\partial_q
$$
作用于未限制的 Fourier 变换后再限制。后一表达保持这类测试向量，特别 $m=0$ 处没有奇异余项。对 $X_\epsilon\Omega$，正频函数取在 $(\epsilon q,p,\sqrt\epsilon\,k)$。换元 $m'=\sqrt\epsilon\,m,\ k'=\sqrt\epsilon\,k$，谱测度 $dp\,dk\,m^{\alpha-1}dm/p$ 给平方范数的因子 $\epsilon^{-\Delta}$，而每次 $Q_1$ 另给一份 $\epsilon$。由此对正整数 $n$ 有
$$
   \|\widehat Q^n X_\epsilon\Omega\|
     \le\epsilon^{n-\Delta/2}\|Q_1^n X_1\Omega\| .                     \tag{3}
$$
任意 $\eta$ 用横向平移将二次项换成 $P_{(y-\eta)^2}$。由于 $|P_{h-l}|\le\operatorname{Lip}(h')P_{(y-\eta)^2}/2$ 在共同测度表示中逐点成立，(3) 的 $n=1$ 给出 (1)。

如果 $h\ge l$，且 $F$ 支在 $W=\{u>0,v<0\}$ 中，记 $\alpha_h=\operatorname{Ad}U_h$。对任意 $D\in\mathcal A_l'$ 有
$$
 \|(\alpha_h(X_\epsilon)-\alpha_l(X_\epsilon))D\Omega\|
             \le C_F\|D\|\operatorname{Lip}(h')\,\epsilon^{1-\Delta/2}.          \tag{4}
$$
两枚场都隶属于 $\mathcal A_l$，因为 $\mathcal A_h\subset\mathcal A_l$。可在两项上分别将 $D$ 移至左侧。这说明 (1) 能在共同的反楔制备上使用。

## 一枚在内，一枚在外

再取 $G$ 支在 $W'=\{u<0,v>0\}$ 中，以同样缩窗方式在横坐标 $\zeta$ 取得 $Y_\epsilon$。仍令 $F$ 支在 $W$。$h$ 在两点的切线分别为 $l_1,l_2$。取任意 $0<\gamma<1-\Delta$。当 $\epsilon$ 充分小时，有
$$
 \boxed{\quad
   \|U_h X_\epsilon Y_\epsilon\Omega
        -\alpha_{l_1}(X_\epsilon)\alpha_{l_2}(Y_\epsilon)\Omega\|
         \le C_\gamma\epsilon^{1-\Delta-\gamma}.
       \quad}                                                       \tag{5}
$$
这里是未作单位向量归一的误差。两切线上的变换均为真实 Poincaré 变换，即 $l_j=c_j+b_jy$ 时
$$
       (u,v,y)\longmapsto(u,v-l_j(y)+b_j^2 u/4,y-b_j u/2).
$$
当 $\eta\ne\zeta$，两枚变换后的支撑有严格类空间隔，因为 $u=O(\epsilon)$，$v$ 有界，横向间隔不趋零。若 $\eta=\zeta$，两者用了同一变换，也类空。

先让 $h$ 凸。将 $X_\epsilon,Y_\epsilon$ 在实谱上分别截在 $[-B,B]$，其中 $B=\epsilon^{-\Delta/2-\gamma}$，记截断后为 $X,Y$。对任意固定 $N$，可将单窗真空向量的截断误差做到 $O_N(\epsilon^N)$。事实上对任意正整数 $j$ 有
$$
      \|X_\epsilon^j\Omega\|
                  =\epsilon^{-j\Delta/2}\|X_1^j\Omega\|
$$
及相应的 $Y_\epsilon$ 等式。这是因为缩窗是一份整体伸缩和一份 Lorentz 推进再加平移，且各阶真空矩存在。故在 $|X_\epsilon|>B$ 的尾部使用足够高阶矩即可。对每一对类空交换的场，乘积向量的截断误差也能做到任意幂。用两场的共同谱测度作 Cauchy 即得，例如控制第四矩的尾部再乘另一边的第四矩。真空不变使相同估计适用于各自的仿射变换。

因为 $h\ge l_2$，$\alpha_h(X)$ 与 $\alpha_{l_2}(Y)$ 交换。由前述类空性，$\alpha_{l_1}(X)$ 与 $\alpha_{l_2}(Y)$ 也交换。于是有
$$
 \begin{aligned}
     U_hXY\Omega-\alpha_{l_1}(X)\alpha_{l_2}(Y)\Omega
       ={}&\alpha_h(X)(U_h-U_{l_2})Y\Omega\\
           &+\alpha_{l_2}(Y)(U_h-U_{l_1})X\Omega .
 \end{aligned}
$$
分别使用 (1)、截断误差及两份算子的范数上界 $B$ 即得 (5)。此处不需要断言两种变换在整个楔内点态相同。

## 撤去凸性

写 $h=a-g$，其中 $g(y)=\operatorname{Lip}(h')y^2/2$，所以 $a,g$ 均凸。用 $a_j,g_j$ 记它们在两点的切线。选一条仿射线 $b$ 在 $\eta,\zeta$ 两点都与 $h$ 等高，两点相同时直接取共同切线。置
$$
        X'_\epsilon=\alpha_{l_1-b}(X_\epsilon),\qquad
        Y'_\epsilon=\alpha_{l_2-b}(Y_\epsilon).
$$
当 $\epsilon$ 足够小时，其支撑仍分别在 $W,W'$ 内。事实上两份平移在各自中心消失，$v$ 的改变量为 $O(\sqrt\epsilon)$，$u$ 不变。在缩窗前的原坐标中，这两个仿射变换只是参数趋零的零向旋转。所以上一节估计及 (1) 在这些窗上一致成立，可直接用各阶矩的协变性及一次微分表达核对。

对 $X'_\epsilon,Y'_\epsilon$ 用凸剖面 $g$ 的 (5)，再左乘 $U_b$。因全部光面群交换，得
$$
 \begin{aligned}
       &\|U_g\alpha_{l_1}(X_\epsilon)\alpha_{l_2}(Y_\epsilon)\Omega
             -\alpha_{a_1}(X_\epsilon)\alpha_{a_2}(Y_\epsilon)\Omega\|
                  \le C_\gamma\epsilon^{1-\Delta-\gamma}.
 \end{aligned}
$$
与原窗及 $a$ 的 (5) 相减，撤去共同的 $U_g$ 即证。取 $\eta\ne\zeta$ 时，常数在两中心位于固定紧集且互距有正下界、剖面的一阶 Lipschitz 范数及原点的值与斜率有界时可统一。

(5) 给出真实光面群在两个相反楔的缩窗乘积上的一阶切线作用。它没有构造光面上无涂抹的场，也未给固定正 $u$ 上的几何作用。
