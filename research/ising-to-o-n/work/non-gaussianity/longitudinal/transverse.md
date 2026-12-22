# 给定平面振幅后的横向磁场与两种平方误差

**研究推导，待复核。** 采用[平面张量的条件律](plane.md)的 W、可积纪录、牛顿核、$N\ge3$ 及其记号。$X,Y$ 为受场平面内两轴，整图只在 $X$ 上给 $tX_f$。帽表示给定初始平面平方振幅 $a$，$\widehat D(v)=b(v;a)$，$S_k=t(X_k-\widehat X_k)$。所有测试都可为任意光滑实紧支窗。先热力学、格距，再送 $t\to\infty$。

## 条件配对

写 $J(v)=D(v)^\circ-\alpha t X_{pv}^\circ$，$p=G*f$。在形式变量 $z$ 下记
$$
      M=J(v)+S_k,\qquad
      H(z)=G\big(I+z(\alpha v+k/p)G\big)^{-1} .
$$
对 $Y$ 任意有限个磁窗的多项式 $P$ 及任意固定 $n$，
$$
 \boxed{\quad
     [z^n]\left(\widehat{e^{zM}P(Y)}
                   -\widehat{e^{zM}}\operatorname{Wick}_{H(z)}P\right)
                  \longrightarrow0
                       \quad\text{于全部固定有限次范数}.
       \quad}                                                       \tag{1}
$$
可同时保留任意有界的振幅读数，允许变化格距。这里 $H$ 只按有限多窗上的算子级数读取。

取 $P$ 为 $2j$ 枚 $Y$ 磁腿的单项式。在给定 $a$ 的角图先按其中一份配对读出 $j$ 条普通桥，未归一测度记为 $\nu_a$，终表为 $a'=a-T$。$L$ 指这些桥的总时间，$m(k;r)$ 是纵向磁化。则这一份配对对首项的贡献**逐阶精确等于**
$$
    \int e^{-z L(v)-zt[m(k;a)-m(k;a')]}
                          \widehat{e^{zM}}(a')\,d\nu_a .             \tag{2}
$$
因为每枚 $D$ 在 $Y$ 线上给负一次时间，其余 $D$ 和所有 $X$ 留在末图；中心化常数中只有 $S_k$ 需补磁化差。可逐张表使用[同点时间切口](../polar/batch.md#逐项恒等式)。奇数个横向磁端由反号对称给零。

由[单场磁化下降](../itinerary/loss.md)和[平面保持 (1)](plane.md#结论)，(2) 在给定 $a$ 以后取各系数的绝对误差再积分，可换成
$$
                \widehat{e^{zM}}(a)
                     \int e^{-z L(v+k/(\alpha p))}\,d\nu_a .
$$
一次换一条，所有普通端放大至共同非负窗。先前已有桥用同一批实际步列及剩余表，后续桥可先投掉。所涉各次幂有更高阶矩，故截尾后可用[任意两端的条件路径](../itinerary/amplitude.md#结论)逐条计算积分，得到 $H(z)$ 的相应配对项。带符号窗按线性拆分。一阶误差插值用原图各场的固定高矩及条件 Jensen。给定每个窗先把 $Y$ 窗支撑限制在一个共同紧集，不需 $|h|\le C f$。对所有配对求和即得 (1)。

## 从纵误差、横向平方各剥去同一份高斯平方

任一联合聚点上 $Y$ 为协方差 $G$ 的中心高斯场。定义
$$
          Q(v)=\tfrac12\int v{: Y^2:},\qquad
          B_Y(v)=\frac1{m_R}\sum_i v(i/R)
                        (Y_i^2-\widehat{Y_i^2}) .
$$
用有限磁二次型逼近 $Q$，在先格距、大场后撤销逼近，和[高斯平方投影](conditional.md#剩余误差与高斯平移)相同。则任意共同聚点中，下列全部读数及任意一致有界的振幅读数合起来与整个 $Y$ 磁场独立：
$$
 \boxed{\qquad
        S_k+Q(k/p),\qquad
        J(v)+\alpha Q(v),\qquad
        B_Y(v)-2\alpha Q(v).
       \qquad}                                                       \tag{3}
$$
第三项的系数为 $2\alpha$，因为 $D(v)-b(v;a)=-B_Y(v)$，且
$D(v)-b(v;a)=J(v)-\widehat J(v)+\alpha S_{pv}$。

为证前两项，在极限对 (1) 的 $e^{zM}$ 求和。按[原点阶乘界](plane.md#一份同时带张量和纵窗的读数)，$M$ 在零点邻域有两向指数矩。给任意有界振幅权 $A$，在该邻域内
$$
        \mathbb E[A e^{zM}P(Y)]
                         =\mathbb E[A e^{zM}]\operatorname{Wick}_{H(z)}P .
$$
再写 $W=\alpha Q(v)+Q(k/p)$，则
$\mathbb E[e^{-zW}P(Y)]=\mathbb E[e^{-zW}]\operatorname{Wick}_{H(z)}P$
是同一核的高斯积分。可直接令 $z$ 为充分小的纯虚数，按高斯律下多项式的二阶稠密性用 $e^{zW}P(Y)$ 作测试，得
$$
         \mathbb E[A e^{z(M+W)}P(Y)]
                       =\mathbb E[A e^{z(M+W)}]\mathbb E P(Y).
$$
因为 $Q$ 也有小实指数矩，解析延拓给出全部纯虚参数，极化及特征函数唯一性得 (3)。用 $\widehat J$ 作额外读数时先截断再用高矩。整个论证只在极限律求张量指数。

## 未给平面表时的一个必要限制

在任一共同聚点，
$$
     \lim\mathbb E_t\operatorname{Var}_t(D(v)\mid a)
                            \ge 2\alpha^2(v,v)_{G^2}.
$$
这是第三项与 $Q(v)$ 的正交性及 $\mathbb E Q(v)^2=(v,v)_{G^2}/2$。另一方面设 $U(v)$ 为读完平面场源后的两轴平方差，$L_A(v)$ 为全部场源的总时间。则有限图
$$
    \operatorname{Var}_t(D(v)\mid a)
       =\operatorname{Var}(L_A(v)\mid a)+\widehat{U(v)^2}.
$$
给定场源和终表后 $Y$ 轴保持，$D$ 于是按 $L_A+U$ 分布，而 $U$ 条件均值为零。合并余图为球面模型及横色旋转给 $\lim\mathbb E\widehat{U(v)^2}=(v,v)_K/2$，见[开链时间的余项](latent.md#余图的无迹平方)。因此除去磁平方以后的条件方差恰为
$$
     \mathbb E\big(B_Y(v)-2\alpha Q(v)\big)^2
        = \lim\mathbb E\operatorname{Var}(L_A(v)\mid a)
                          -\alpha^2(v,v)_{G^2}
                          +\tfrac12(v,v)_{K-2\alpha^2G^2}.
$$
前两项之和由[两份余图磁平方下界](latent.md#结论)非负。该页原先对 $v$ 的支撑有限制，这里在牛顿核上用[任意两端](../itinerary/amplitude.md#结论)代替该页的受控窗抽取，余图的磁二次型逼近也就可以在 $v$ 的整份支撑上作。这里有一个可见的纯二荷余项，不能仅由横向磁场为高斯就丢掉它。
