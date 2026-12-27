# 同一条真实访问的全纯表方程及横向估计

**研究推导，待复核。** 三维最近邻临界自由 XY，任意不动磁聚点 $P$。取[完整有限带的图表](network.md)，其中 $L_0\ge3$ 任意固定。保持[同一张原格表的速度](stress.md#结论)、[有限表函数](transverse.md)及[全部槽的一次插入](insertion.md)。不要求 $\mathcal H=\mathcal K$，不限制三次重数、非磁荷数或其底能。$S$ 为全部对称三次态，$v\in S$，$P_{\rm m},P_{\rm x}$ 分别取其磁与非磁部分。$\Pi$ 是表上的积荷中性投影。以下固定
$$
       0<\eta_0<\eta_1<\eta_2<\eta_3<\eta_* .
$$
可同时保留任意有限组这样的严格间距。$\nu$ 在间距及几何之后取充分小。任取一列整段趋于 $P$ 的晚期实际访问，或固定所需小量后取 $P$ 的足够小邻域。只在段的固定深处使用。记 $Z=Z_t^0$ 为同一时刻的截断实际表，离段端趋于无穷时其所用固定坐标没有截断。

## 结论

有局部绝对连续的修正表 $Y(t)$，同一份全纯向量场 $\mathcal U$ 在一列空间上只有一级损失，
$$
      \|\mathcal U(U)\|_{S_\mathbb C\to X_\beta}
                           \le C/(\beta-\alpha)
$$
对 $U$ 在 $Z_P$ 的 $X_\alpha$ 共同小球、$0\le\alpha<\beta\le\eta_*$ 成立。有
$$
 \boxed{\begin{aligned}
      \|Y-Z\|_{\eta_1}&\le C a,\\
      \|Y'-\mathcal U(Y)v\|_{\eta_2}&\le C a^2,\\
      |v'+\mathfrak B_3(Y)v|&\le C a^2,\qquad a\asymp|v|+\sigma .
 \end{aligned}}                                                       \tag{1}
$$
其中 $\mathfrak B_3$ 仅取在 $S$ 上的限制。还可在**未修正的同一实际表**上得到下式。对预定间距 $\eta_1<\eta_2$，有全纯线性行 $\mathcal V(Z):S_\mathbb C\to X_{\eta_2}$，定义在 $X_{\eta_1}$ 的固定小球中，满足
$$
 \boxed{\begin{aligned}
       \|Z'-\mathcal V(Z)v\|_{\eta_2}&\le C a^2,\\
       \|v-\mathfrak v(Z)\|+|v'+\mathfrak B_3(Z)v|
                                  &\le C\omega(t).
 \end{aligned}}                                                       \tag{2}
$$
$\omega(t)=\exp(-\lambda m_I(t))\le C\sigma(t)^4$。$\mathfrak v$ 只用固定二、三点。此处 $\mathcal V$ 的复球可依赖预取的间距，不把它当作 (1) 具有共同定义半径的向量场。

写 $\delta=\|(1-\Pi)Z\|_{\eta_1}$，$Z_\parallel=\Pi Z$。则
$$
 \boxed{\begin{aligned}
       |P_{\rm x}v|+\|\mathfrak B_3(Z)^{\rm off}\|
                                            &\le C(\delta+\omega),\\
       |P_{\rm x}v'+P_{\rm x}\mathfrak B_3(Z)P_{\rm x}v|
                                            &\le C(a\delta+\omega),\\
       \|(1-\Pi)Z'-\mathcal V(Z_\parallel)P_{\rm x}v\|_{\eta_2}
                                            &\le C(a\delta+a^2),\\
       \|\Pi Z'-\mathcal V(Z_\parallel)P_{\rm m}v\|_{\eta_2}
                                            &\le C(a\delta+a^2).
 \end{aligned}}                                                       \tag{3}
$$
特别，非磁表的一阶变化由当前的非磁速度给出，误差在所有能层和所有标记链上共同。第三、四行对 $Y$ 也成立，换用 $\mathcal U$，$\delta$ 可仍按真实表读。上述距离针对**基点的中性条件**，没有认定任意邻近场的荷群和基点相同。

## 同一张表上的时间位移

[全部槽的公式 (2)–(3)](insertion.md#结论)已经在同一份实际表取得线性行 $H_s$。写
$$
     P_t(\mathcal D)=\sum_s H_s(Z;\mathcal D)
                                      \int_t^{t+s}v(x)\,dx,\qquad
                 Y=Z-P_t .
$$
延拓速度时在最靠近的内端保持常数。对任意 $0<\zeta\le\zeta_0$ 且 $\nu<\zeta/4$，积分的模至多 $C|s|e^{\nu|s|}a(t)$。代入该页 (2)，取 $C\zeta<(\eta_1-\eta_0)/2$，得 $\|P_t\|_{\eta_1}\le C a(t)$。同样在 $X_{\eta_0}$ 小球取固定半径复直线上的 Cauchy 估计，给一切 $H_s$ 对表的导数在带权绝对和内的共同上盖。由[真实表的格长导数 (6)](identity.md#大图与各片的求和)得
$$
      \bigg\|P_t'-\sum_s H_s(Z)\big(v(t+s)-v(t)\big)\bigg\|_{\eta_1}
                                                          \le C a^2 .
$$
可先截断 $L,|s|$，时间位移只依赖图与所积的物理位置。在固定截断上，实际 $C^1$ 插值、局部绝对连续速度和标量截断给一致差商；余下部分用共同指数余量。故在标量截断可微处有范数导数，导数积分给上式。由此在[实际插入式 (3)](insertion.md#结论)中把 $v(t+s)$ 收到 $v(t)$，得 $Y'=\mathcal U(Z)v+O_{\eta_1}(a^2)$。在 $X_{\eta_1}\to X_{\eta_2}$ 的固定间距内用一次 Cauchy 估计，把 $Z$ 换成 $Y$，只再付 $O(a^2)$。速度的末式直接用[有限表 (1)](transverse.md#有限表中的全纯函数)及同一比较。$\mathfrak B_3$ 的有限测试一直在原图表中作为普通点的固定半径坐标，故不必为它设置第二份时钟。

## 不改原表的另一种时间读法

设 $\kappa>0$ 充分小，取 $\|\mathfrak B_3(U)\|\le\kappa$ 的共同小球。可行性由 $\mathfrak B_3(Z_P)=0$。对每个图直接定义
$$
      (\mathcal V(U)w)(\mathcal D)
                      =\sum_s H_s(U;\mathcal D)e^{-s\mathfrak B_3(U)}w .
$$
由插入的时间权上盖，取 $C\kappa<(\eta_2-\eta_1)/4$ 可得从 $X_{\eta_1}$ 到 $X_{\eta_2}$ 的全纯性及局部 Lipschitz 界。对实际表，
$$
      v(t+s)=e^{-s\mathfrak B_3(Z)}v(t)
                 +O\!\left((1+|s|)^2 e^{(\kappa+2\nu)|s|}a(t)^2\right)
                                                                    \tag{4}
$$
只要整段在所用内区内。确实在两端之间由 (2) 的第二行及[固定表单位的比较 (6)](identity.md#大图与各片的求和)使 $\mathfrak B_3$ 的变化至多 $C|s|e^{\nu|s|}a(t)$，速度本身至多 $C e^{\nu|s|}a(t)$。在误差项 $\omega$ 上也可直接用 $C a(t+x)^2$。用冻结的矩阵作常数变易即可。若时间偏移越过内区边界，按[实际截断](insertion.md#误差与解析性)的 $L\le\epsilon_3 M$ 和新增链总长 $\le\epsilon_2 M$ 规则，所有会越界的项早已在指数尾中。对这份尾，代入原来的延拓速度或冻结矩阵都能由 (2) 所用指数时间权支付 $O_{\eta_2}(a^2)$。此处可先取固定正时间权，再缩小 $\kappa,\nu$。将 (4) 于保留部分代入得 (2) 首行。

## 中性分解

$\Pi$ 在每个 $X_\eta$ 都是收缩，因为每张图只在开放的点标签上作正交投影。有限个固定测试的非中性差由 $C\delta$ 控制，故[横向真实速度 (3)](transverse.md#有限表中的全纯函数)给 (3) 前两行。在 $\Pi U=U$ 时，$\mathfrak B_3(U)$ 按物理荷分块对角，并保持 $S$，因此其指数保持 $P_{\rm m},P_{\rm x}$。由[插入的荷分解 (4)](insertion.md#结论)，$\mathcal U(U),\mathcal V(U)$ 均把磁方向送至中性表，把非磁方向送至其正交余部。按 (2) 首行及局部 Lipschitz 界，
$$
                   Z'=\mathcal V(Z_\parallel)v
                                   +O_{\eta_2}(a\delta+a^2).
$$
投影即得 (3)。对 $Y$，由 $\|Y-Z\|_{\eta_1}\le Ca$ 同样取得。这里 $\delta$ 可以是真实正速很小时的大一些的横向偏差；式 (3) 并未从单时刻的速度反向上盖它。

还可以比较两种横向表的差，
$$
      \|(1-\Pi)(Y-Z)\|_{\eta_2}
                       \le C(|P_{\rm x} v|+a\delta+a^2).             \tag{5}
$$
在 $P_t$ 的公式里按固定间距先将行换为 $H_s(Z_\parallel)$，用 $\delta$ 与一次 Cauchy 估计，误差为 $O(a\delta)$。然后把积分中的 $v(t+x)$ 按 (4) 换成 $e^{-x\mathfrak B_3(Z_\parallel)}v(t)$，换矩阵的代价至多 $C|x|e^{\kappa|x|}a(t)\delta$，原来的二阶误差仍在同一时间权内可和。最后只留 $P_{\rm x}v$ 即得 (5)。
