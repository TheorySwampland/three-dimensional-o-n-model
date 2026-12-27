# 两动点在修正磁表与速度上的共同近二次割线

**研究推导，待复核。** 取[同时倍率的实际割线](parallel.md)和[真实磁表方程 (2)](drift.md#结论)。在无非磁三次正底的同一 $Q$ 附近，两个实际时刻 $t,s$ 按同一报告轴规则读取，不要求它们之间使用该规则。磁三次秩任意。$x_t,x_s$ 是指定字母柱，$W$ 为两端速度包络与时间尾之和。写
$$
          \Delta x=x_t-x_s,\qquad
                d_*=|\Delta x|+W,\qquad
                R_\epsilon=|\Delta x|^{2-\epsilon}+W^2 .
$$
$\epsilon>0$ 任意预选小数。所用表权取 $X_\eta$，为各解析运算预留固定正间距。$Y(t),v(t)$ 是[修正表与补偿速度](drift.md#把时间位移写成一份显式导数)，$D$ 和 $\mathcal U$ 始终取该页同一份全纯延拓。

## 结论

存在同一个 $z$，$|z|\asymp|\Delta x|$，使
$$
 \boxed{\begin{aligned}
       \|Y(t)-Y(s)-\mathcal U(Y(s))z\|_\eta&\le C_\epsilon R_\epsilon,\\
       |v(t)-v(s)+D(Y(s)) z|&\le C_\epsilon R_\epsilon .
 \end{aligned}}                                                       \tag{1}
$$
特别可用 $O(d_*^{2-\epsilon})$ 作两行的共同余项。设 $y=y(Y)$ 是任意一组固定的解析磁柱，$J(Y)=Dy(Y)\mathcal U(Y)$ 在 $Q$ 可逆，例如用[固定互离磁点](flow.md#由有限个磁读数的路径解析地恢复整张表)。写 $\Delta y=y(Y(t))-y(Y(s))$。则
$$
 \boxed{\begin{aligned}
    |\Delta x|&\le C(|\Delta y|+W^2),\\
    \|Y(t)-Y(s)-\mathcal U(Y(s))J(Y(s))^{-1}\Delta y\|_\eta
                                    &\le C_\epsilon(|\Delta y|^{2-\epsilon}+W^2),\\
    |v(t)-v(s)+D(Y(s))J(Y(s))^{-1}\Delta y|
                                    &\le C_\epsilon(|\Delta y|^{2-\epsilon}+W^2).
 \end{aligned}}                                                       \tag{2}
$$
常数在所选报告、基点和参数下共同，不随两次访问的间隔增长。对任意固定个表函数及固定个前后倍率亦可共用这些结论。没有规定整段访问上的速度长度。

## 用有界时间差读出速度

用[同一份位移行 (1)](parallel.md#两动点的整张磁表割线同时控制所有固定分数倍率) $\mathcal R_T$，定义
$$
     E_u(D)=\int_0^u e^{-lD}\,dl,\qquad
     \mathcal C_T(Z)=\sum_\sigma H_\sigma(Z) E_\sigma(D(Z)).
$$
由[绝对时间权 (3)](drift.md#先将所有时间位移留在速度上)，可使 $|\sigma| e^{|\sigma|\|D(Z)\|}$ 的损失也在参数间距以内。于是 $\mathcal C_T$ 有同样的全纯性，且
$$
                 \mathcal R_T(Z)+\mathcal C_T(Z)D(Z)=\mathcal U_T(Z).
                                                                    \tag{3}
$$
对真实时刻 $s$，有
$$
 \begin{aligned}
     T_{s+1}-T_s&=\mathcal R_T(Z_s) E_1(D(Z_s)) v(s)
                                          +O_\eta(W^2),\\
     T_s-Y_T(s)&=\mathcal C_T(Z_s)v(s)+O_\eta(W^2).
 \end{aligned}                                                       \tag{4}
$$
每式对 $t$ 同样成立。确实[分数步和整段的变常数公式](fraction.md#周期平均)与[实际矩阵比较 (5)](point.md#全纯读数)给
$$
        v(s+l)=e^{-lD(Z_s)}v(s)
                         +O((1+|l|)^2e^{C\nu|l|}W^2)
$$
于实际截断所需的固定小比例深度内。超出此范围的项由指数壳尾或图权间距给任意预定的 $W$ 幂，按[实际深度](../precision/depth.md)及参数次序。代入真实图导数的各 $H_\sigma$ 行，在 $[s,s+1]$ 积分；沿这段的 $Z$ 变化为 $O(W)$，外层系数可按 Cauchy 改用 $Z_s$。就得第一式。对修正表定义的各有向积分用同一公式即得第二式。

现在在[两动点的原表式 (2)](parallel.md#结论)取 $N_0=2$，用 $u=0,1$ 和同一个 $z$。于是 $\|Z_t-Z_s\|_{\eta'}\le C(|\Delta x|+W^2)$，可先在比本次所需强的固定层权 $\eta'<\eta$ 做。对 (4) 第一式在 $t,s$ 相减，解析系数的换位只付 $C W(|\Delta x|+W^2)$。代入原表式并用 $e^{-D}-1=-E_1(D)D$，得
$$
        \mathcal R_T(Z_s)E_1(D(Z_s))
                  \big(v(t)-v(s)+D(Z_s)z\big)=O_\eta(R_\epsilon).
$$
在 $Z(Q)$ 上，$\mathcal R_T=\mathcal U_T$，$E_1=1$，且 $\mathcal U_T$ 在中心有固定有限行单射。确实[真三次标记的检测](../modulus/detect.md)可用固定互离磁矩，而 $h$ 的变化本就由另一枚固定二点的导数读取。故取固定子矩阵在当前邻域仍有共同左逆。用 $\|Y(s)-Z_s\|_{\eta'}\le C W$ 换入 $D(Y(s))$，给 (1) 的第二行。

## 识别同一份修正

代入 (4) 第二行的两端差，得
$$
         Y_T(t)-Y_T(s)
               =\big(\mathcal R_T(Z_s)+\mathcal C_T(Z_s)D(Z_s)\big)z
                      +O_\eta(R_\epsilon)
               =\mathcal U_T(Y(s))z+O_\eta(R_\epsilon).
$$
末步用 (3) 和一次解析估计。$h$ 分量按两个修正表共同的 $h_0$ 作链式微分，这正是原 $\mathcal U$ 的定义，故得 (1)。因此取任何上节所说的固定满秩 $y$ 后，
$$
                       \Delta y=J(Y(s)) z+O(R_\epsilon).
$$
由 $|z|\asymp|\Delta x|$ 吸收 $|\Delta x|^{2-\epsilon}$，即得 (2)。相同推导可对同时前移有界 $u$ 的两时刻使用 $e^{-uD(Z_s)}z$，因 (4) 在固定时间范围上统一、实际割线已经共用该列。

本页保留 $W^2$。在两端柱差远小于速度时，从两份速度的单点方程分别相减还没有把这一项改成 $O(W|\Delta x|)$。未修正图的式子在[同时倍率的比较](parallel.md#结论)中可用更小的真实余量。
