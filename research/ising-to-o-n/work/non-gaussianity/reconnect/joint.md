# 两色真交点处两枚磁团簇都有五半次的质量

**研究推导，待复核。** 采用[两色真交](sign.md)和[内部磁预测](box.md)的 W、可积二荷牛顿纪录与三维最近邻周期磁化率端点 $\beta_*$，固定有限整数 $N\ge3$。先取偶周期图热力学极限，再取格距极限。$X,Y,Z$ 是三根正交实轴，均含 $\sqrt2$。对 $X,Y$ 按[独立块符号](sign.md#两轴的独立符号)选边，记 $x_i=|X_i|,\ y_i=|Y_i|$，全图块为 $C_i,D_i$。第三轴 $Z$ 保留真实坐标。

## 在一小盒内选交点

磁窗 $f,g\ge0$ 光滑非零紧支，取原尺度 $R$。小盒中心 $p$ 在固定紧区内，距两窗支撑有固定正距。取 $0<l\ll1$，小尺度 $s=lR$，小尺度窗以 $Rp$ 为原点，各中心和尺度均可取整。对两份格点权及一个交点位置权，记
$$
       F=l^{-1/2}[f]_R,\quad G'=l^{-1/2}[g]_R,\quad
       w_i=h((i-Rp)/s)/m_s,
       \qquad [f]_R(i)=\frac{f(i/R)}{R^3\sqrt{g_R}} .
$$
这里 $G'$ 是外端窗，$G$ 仍是牛顿核；$h$ 非负光滑非零，支在 $Q_1$ 内。用 $u_C(F)=\sum_{i\in C}x_i F_i$，$v_D$ 类同。对任意状态及位置测试 $\Psi_i$，定义正测度
$$
             \mathcal P(\Psi)
                 =\mathbb E\sum_i w_i x_i y_i\,
                                   u_{C_i}(F)v_{D_i}(G')\Psi_i .
$$
固定 $l$ 在格距极限后，$m_s/m_R\to l^2$，$g_s/g_R\to1/l$，所以这正是[真交速度](motion.md)按 $l^{-3}h((\cdot-p)/l)$ 取点的单位。以小尺度坐标看，两根磁腿的母窗为 $l^2 f(p+l x)$、$l^2 g(p+l x)$，极限势为 $p_f(p+l x),p_g(p+l x)$，其中 $p_f=G*f$ 等。$\mathcal P(1)$ 有正的上下界，由一访式或[磁链](../tensor/apply.md#结论)即知。

取 $h_0\ge0$ 光滑紧支，$Q_4$ 上不小于一。结论为
$$
 \boxed{\quad
       \lim_{\delta\downarrow0}\limsup_{l\downarrow0}\limsup_R
       \mathcal P\left\{
          u_{C_i}([h_0]_s)\ \wedge\ v_{D_i}([h_0]_s)
                                         \le\delta\right\}=0 .
     \quad}                                                         \tag{1}
$$
允许中心 $p$ 在上述紧区变化。$[h_0]_s$ 总以 $Rp$ 为原点。原尺度磁质量换回时要乘 $l^{5/2}$。本页只证全图选中块的下界，证明会用到局部开边。

## 一份局部误差平方

只证 $X$ 方向。取固定非负光滑 $v$，在 $Q_2$ 上等于一，支在 $Q_3$ 内。用[余图平方误差](spare.md)的 $D,Q_\epsilon$，以 $s$ 为尺度和 $v$ 为权，暂在原图，$\eta_{\epsilon,a}$ 支在 $Q_\epsilon(a)$，$0<\epsilon<1$。令
$$
            R_0=D-Q_\epsilon,\qquad
            Q_\epsilon=\frac\alpha2\int v(a)
                  [X_s(\eta_{\epsilon,a})^2-Z_s(\eta_{\epsilon,a})^2]\,da .
$$
固定充分大的 $K$，在 $Rp+s Q_K$ 内只看内部 $X$ 开边，$B_i$ 表含 $i$ 的局部块。记
$$
            E_i=\{u_{B_i}([h_0]_s)\le\delta\}.
$$
对每个 $i$，把 $R_0$ 中的 $X_s(\eta_{\epsilon,a})$ 换成同一磁窗在 $B_i$ 以外的部分，得到 $R_i$。则
$$
      \limsup_{l\downarrow0}\limsup_R
       \left|\left\langle X_F Y_{G'}\sum_i w_i X_iY_i
                            \mathbf1_{E_i} R_i^2\right\rangle\right|
          \le C_K e_\epsilon^2 + o_{\delta;K,\epsilon}(1),
                                                                    \tag{2}
$$
其中 $e_\epsilon\downarrow0$ 可取[余图页](spare.md)的均方根误差的上包络。右端最后一项先固定 $K,\epsilon$ 再送 $\delta\downarrow0$。

先将 $R_i$ 换成 $R_0$。由[内部双预测 (2)](box.md#双线性预测)，两根 $l^{-1/2}$ 的费用均已抵消，故只须局部测试的二阶范数。带号和 $\sum w_i X_iY_i\mathbf1_{E_i}$ 的全部固定偶次矩不超过去掉指示时的相应矩，按绝对值与开边后对独立符号展开即可。由无迹张量高矩及 Hölder，费用至多 $C_K\|R_0\|_8^2$。先固定 $l,\epsilon$，格距极限中这个范数就是高斯二次式范数，由[零余核](../plateau/selector.md)和固定高矩。按高斯二次式的矩比较得到第一项。

说明删去 $B_i$ 的误差。把 $R_i^2-R_0^2$ 展开，所多的每一项在局部带号和中至少含一枚
$$
       \sigma_{C_i} u_{B_i}([\eta_{\epsilon,a}]_s),
$$
其它不带 $i$ 的磁窗及 $R_0,D$ 先留在和外。对给定的各平滑中心，每枚块质量在 $E_i$ 上至多 $C_\epsilon\delta$。若多出的枚数为偶数，独立符号比较仍可用，得 $O_\epsilon(\delta^2)$ 的任意固定次范数费用。若为奇数，$\sigma_{C_i}$ 与 $X_i$ 的符号消去。定义
$$
       F_\delta=\sum_C \sigma_C
                      \sum_{B\subset C:\ u_B([h_0]_s)\le\delta}
                                              u_B([h_0]_s)
$$
其中 $B$ 只遍历本盒的局部块。消去符号后所余每个 $Y$ 块的系数，绝对值至多为
$$
       C_\epsilon\,
       \mathbb E_{\sigma}\left[
              \left(\sum_i w_i X_iY_i\right)F_\delta\right]
$$
中该 $Y$ 块符号的系数；$\mathbb E_\sigma$ 只平均 $X$ 符号。因此各固定次范数由条件 Jensen 和 Hölder 控制。[局部无尘 (1)](local.md)给出 $\|F_\delta\|_2\to0$，全部较高固定次范数由原磁窗支配，故插值即可。用 Minkowski 放回平滑积分，证明 (2)。所用小尺度极限在每个固定 $l$ 下取，若再送 $l$ 到零，用[小盒换单位的对角化](mass.md#在小盒内使用一枚远端)。

## 保留断开项的符号

给定状态及真实 $Z$，只对 $X$ 符号展开。写
$$
        U_{i,C}(a)=u_{C\setminus B_i}([\eta_{\epsilon,a}]_s),\qquad
        L_{i,CC'}=\int v(a)U_{i,C}(a)U_{i,C'}(a)\,da .
$$
有
$$
   R_i=S_i-\alpha\sum_{\{C,C'\}:\ C\ne C'}
                           L_{i,CC'}\sigma_C\sigma_{C'},\quad
   S_i=D+\frac{\alpha}2\int v(a)
               \left[Z_s(\eta_{\epsilon,a})^2-\sum_C U_{i,C}(a)^2\right]da .
$$
求和按无序对。$R_i^2$ 的常数项至少为 $S_i^2$。两枚不同符号 $\sigma_C\sigma_{C'}$ 的系数为
$$
          -2\alpha S_i L_{i,CC'}+
                2\alpha^2\sum_{A\ne C,C'} L_{i,CA}L_{i,C'A}
                         \ge -2\alpha (S_i)_+ L_{i,CC'} .
$$
先平均 $Y$ 符号，再在 $X_F$ 中区分其端点是否在 $C_i$。所以 (2) 左侧绝对值内的数至少为
$$
 \begin{aligned}
       &\mathcal P(\mathbf1_{E_i} S_i^2)-2\alpha B,\\
       B&=\mathbb E\sum_i w_i x_i y_i v_{D_i}(G')\mathbf1_{E_i}
            (S_i)_+ \sum_{C\ne C_i}u_C(F)L_{i,C_i C}.
 \end{aligned}                                                       \tag{3}
$$

## 断开项逼出一次迂回

展开 $B$ 中的 $L$，固定平滑中心 $a$。在 $X$ 轴保留四个标签，分别位于 $i$、外端 $F$ 和两个带编号的 $H=[\eta_{\epsilon,a}]_s$ 端。第一枚 $H$ 端在 $C_i\setminus B_i$，第二枚与 $F$ 同块，且两块不同。$Y$ 轴有 $i,G'$ 两端。因此在[开边与普通桥的共同构造](join.md#给定路径后仍有一份余图开边)中，$X$ 色的两条路必分别为 $H\to i$ 与 $H\to F$。第一条必须在到 $i$ 以前走出 $Rp+sQ_K$。这就是删去 $B_i$ 的用途。确实对四个同色标签，用边重数补开的计算给每块上标签数为偶的指示；在指定两个不同块后，两根开路的配法已被强制。

在 $i$ 接回 $H\to i$ 与 $i\to G'$，保留该处时间标记。这给两条指定普通桥 $\gamma:H\to G'$、$\gamma':H\to F$，未归一测度为 $\Pi_a$。记
$$
          A_K=\int_\gamma \mathbf1_{\{\text{此前已出 }Q_K\}}
                                    h(x_t)\,dt ,
$$
位置与时间都按小尺度定标，格点读数亦用同一记号。接回的[时间切口](../traceaxis/active.md#普通链的绝对时间)系数为一。保留开边时仍按前段属 $X$、后段属 $Y$ 的方式把已用量加回各自的实轴；另一条桥整条属 $X$。下文不把两色选边误作在接回以后仍沿同一色。

在此配对、出盒、局部小块等限制下，余图保留的 $Z$ 不变。记 $S_*$ 为余图中未删去任何局部块的 $R_0$ 对余图 $X$ 块符号的条件平均。由[同一均匀数开边](join.md#给定路径后仍有一份余图开边)，每一余图 $X$ 块包含在某一原块中，且原块的绝对值逐点只增。这一耦合对多条已编号配对的路相同，因为剩余重数和平方半径只扣除各色自己的路。于是
$$
    (S_i)_+\le |S_*|+L_\gamma(v)+L_{\gamma'}(v)
              +C_\epsilon\delta
                 \int v(a')\Big(\sum_{C_*}
                          u_{C_*}^*([\eta_{\epsilon,a'}]_s)^2\Big)^{1/2}da' .
                                                                    \tag{4}
$$
确实 $D$ 只因两条路的 $X$ 用量增加至多两份时间。磁平方和方面，先在余图删去落在 $B_i$ 的所有质量，余图被删质量总和不超过 $C_\epsilon\delta$。由 Cauchy 平方和减少至多被删质量两倍乘原平方和的平方根。再把余图块并到原图，平方和只增。因此 (4) 右边不再含原图的开边条件。

放开开边条件，仅保留指定配对和出盒，按 $\int v(a)\,da$ 积分。最后一项在每个固定 $K,\epsilon$ 下的总费用在格距及 $l$ 的极限后为 $O_\epsilon(\delta)$。给定余图后用符号 Jensen，所需二阶均值只剩新开一条普通磁桥的质量，按[余图的普通二点](../saturation/zero.md#宽纪录)及全部紧支时间高矩取极限。第一项由[余图投影 (2)](spare.md#余图中的二次投影)上控，故
$$
  B\ \le\int v(a)\,da
      \int A_K\,[e_\epsilon+L_\gamma(v)+L_{\gamma'}(v)]\,d\Pi_a
                +O_\epsilon(\delta)+o(1) .                          \tag{5}
$$
这里及以下，含 $a$ 的内积分在外积分内计算。$o(1)$ 先在固定 $l,K,\epsilon$ 时送格距到零。平滑中心在紧集内，格距极限时可用共同光滑端窗作上界。

## 两条参考桥上的费用

固定 $l,K,\epsilon$ 后，按[整条轨迹及实际越面](../saturation/zero.md#牛顿平台)，(5) 右边的两条桥可换成各自独立的布朗参考桥。确实紧支时间的高矩允许截断。对有界时长，首次出盒前后划分的时间积分在参考律下几乎处处连续，因为布朗运动触面后会立即越面。停留内部的切口位置依实际时间积分，改用格边线性插值引起的空间误差至多一格。

在小尺度下，$H$ 支于 $Q_4$，总质量为一。两份终端势在固定紧盒上随 $l\downarrow0$ 一致有界，整个空间也有共同上界。因此各桥的总质量及任意固定次 $L(h)+L(v)$ 的积分均一致有界。按时间先后积分即可，牛顿核在这两个固定支撑上有一致有限行和。并且
$$
                   \int A_K\,d\Pi_a^{\rm Br}\le C/K               \tag{6}
$$
对 $\epsilon,l$ 一致。事实上从 $H$ 起点到第一次出盒处使用强 Markov 性。出盒以后到 $h$ 中的时间标记处只剩一个从盒边出发的牛顿核，至多 $C/K$。标记以后的终端势及另一条桥的质量有界。由 Cauchy 及上述时间高矩，(5) 的上极限至多
$$
                        C K^{-1/2}+C_\epsilon\delta .
                                                                    \tag{7}
$$
这项先对每个固定 $\epsilon$ 取极限，**出盒代价不依赖 $\epsilon$**。

## 连通项的原末图比较

在 $\mathcal P$ 下，给定两端与开边前，可先读一条 $F\to G'$ 的指定普通桥，在 $i$ 以 $h$ 作时间标记。桥的 $F\to i$ 段归给 $X$，$i\to G'$ 段归给 $Y$，再按同样方法补开边。写 $L_-(v)$ 为前一段的定标时间。记
$$
                 E_i'=\{u_{C_i}([h_0]_s)\le\delta\}\subset E_i .
$$
在 $E_i'$ 上有
$$
                      S_i\ge L_-(v)-|S_*|-C_\epsilon\delta^2 .
                                                                    \tag{8}
$$
确实 $D$ 比余图的值恰好多 $L_-(v)$。所有改变了 $X$ 绝对值的点都在第一段上，所有新开的 $X$ 边也都碰到这一段，因为补开概率只看两端。故余图中未被合并到 $C_i$ 的 $X$ 块原样保留。原图来自 $C_i$ 的平方项在 $E_i'$ 上至多 $C_\epsilon\delta^2$，删去 $B_i$ 只会使上界变小。第三轴不动，得到 (8)。

由 (2)、(3)、(7)，在固定 $K,\epsilon$ 下令 $\delta\downarrow0$，有
$$
          \limsup_{\delta\downarrow0}\limsup_{l\downarrow0}\limsup_R
               \mathcal P(\mathbf1_{E_i} S_i^2)
                   \le C_K e_\epsilon^2+C K^{-1/2}.
$$
而 $\mathcal P(|S_*|)\le C e_\epsilon+o(1)$ 由[余图投影](spare.md)。在 (8) 取 $E_i'$ 的积分，用 Cauchy，依次送 $\delta,\epsilon$ 到零，再送 $K$ 到无穷，得到
$$
      \lim_{\delta\downarrow0}\limsup_{l\downarrow0}\limsup_R
                     \mathcal P(\mathbf1_{E_i'}L_-(v))=0.          \tag{9}
$$
$E_i'$ 依赖整图，故没有在 (2) 中直接以它代替局部标记。

最后，令 $\kappa\downarrow0$，$\mathcal P\{L_-(v)\le\kappa\}$ 在格距及 $l$ 的迭代极限中趋零。确实按路径收敛，先用连续上包络测试。参考路在切口反读，给定切口位置后是从 $h$ 的支撑出发、以 $F$ 作终点的参考桥。终端势在出 $Q_2$ 的位置一致有界；$l$ 充分小时，终点支撑在盒外。因 $v$ 在 $Q_2$ 内为一，短时间事件上必须在时间 $\kappa$ 内从 $Q_1$ 走出 $Q_2$，由布朗连续性概率一致趋零。结合 (9) 得 (1) 的 $X$ 结论。反读全桥并交换 $X,Y$ 即得另一半。
