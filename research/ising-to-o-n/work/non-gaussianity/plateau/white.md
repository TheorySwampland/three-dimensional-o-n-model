# 单轴白噪声下横纵协方差差的负谱

**研究推导，待复核。** 先取三维最近邻零场铁磁单位球面模型，固定有限 $N\ge3$，在[偶周期磁化率端点](../../continuity/endpoint.md) $\beta_*$ 先送热力学极限。取[整盒报告](../replica/noise.md#结论)的 W 与[可积二荷纪录](../polar/moment.md)子列。再要求
$$
          b_R/g_R\longrightarrow0,\qquad
          G(\lfloor R x\rfloor)/g_R\longrightarrow |x|^{-1}
$$
于穿孔空间紧集一致，$G(x)=\langle z_0\bar z_x\rangle,\ z=s^1+\mathrm i s^2$，$g_R=G(R e_1)$。以下先给该分支的必然后果，再给两个有限铁磁图的反例。作为比较，[非负外场下的二次型](current.md#带场的二次型界)有相反的半正定性质。

## 结论

在固定有界非退化长方盒 $Q$ 的格点表 $D_R=RQ\cap\mathbb Z^3$ 中，令
$$
              U_i=\frac{\sqrt2\,s_i^1}{\sqrt{R^3g_R}},\qquad
              V_i=\frac{\sqrt2\,s_i^2}{\sqrt{R^3g_R}},\qquad
              A=\langle U U^{\mathsf T}\rangle .
$$
给定一列实数 $y=(y_i)$ 与固定 $t>0$，对原图乘以下列密度并归一，
$$
             \exp\{\sqrt t\,y\cdot U-t\|U\|^2/2\}.
$$
密度的原图期望记为 $L_t(y)$。横、纵协方差的差记为
$$
             D(y)=\langle V V^{\mathsf T}\rangle_y
                             -\operatorname{Cov}_y(U,U).
$$
$\gamma$ 为独立标准实高斯，$\nu_p$ 为相对 $\gamma$ 密度正比于 $L_t^p$ 的律，$p\le1$ 为任意固定实数。$p=0$ 时只喂独立白噪声，$p=1$ 时为真信号报告。

记 $\mathcal G$ 为 $L^2(Q)$ 上核 $|x-y|^{-1}$ 的积分算子，正、Hilbert–Schmidt，令 $D_-$ 为实对称矩阵的负部，按非负矩阵计。则
$$
   \boxed{\qquad
   \liminf_R\operatorname{tr}\big(\mathbb E_{\nu_p}D\big)_-
       \ \ge\ (1-p)t^2\operatorname{tr}
          \frac{\mathcal G^3}{(I+t\mathcal G)(I+(1-p)t\mathcal G)} .
          \qquad}                                                     \tag{1}
$$
对每个 $p<1$ 此下界严格正，但 $\mathbb E_{\nu_p}D$ 的负部算子范数、Hilbert–Schmidt 范数都必须趋零。特别是 $p=0$ 时，若要由该试验排除假设分支，只需压住大量小负特征值的总和。这里保留了后验中的对角二次惩罚。没有把去掉惩罚后的纯高斯外场当作同一问题。

## 负次密度矩

对任意固定 $a>0$ 有
$$
                     \sup_R\int L_t^{-a}\,d\gamma<\infty .           \tag{2}
$$
写 $P_s$ 为保标准高斯的 Ornstein–Uhlenbeck 半群，噪声相关系数为 $e^{-s}$。取 $\tau=2(1+a)t$，则 $L_t=P_s L_\tau$，$s=\tfrac12\log(\tau/t)$。这是对真信号报告再缩放加噪的密度公式。用
$$
              \|P_s f\|_{1-e^{2s}/2}\ge\|f\|_{1/2},\qquad
              \|f\|_r=\left(\int f^r\,d\gamma\right)^{1/r}
$$
于 $f=L_\tau$，零次按对数平均。该不等式可直接求导。对光滑正 $g$，将 $\int P_s g\log P_s g\,d\gamma$ 的导数从零积到无穷，利用 $\nabla P_s g=e^{-s}P_s(\nabla g)$ 及 Cauchy 得
$$
      \operatorname{Ent}_\gamma(g)
                    \le\tfrac12\int |\nabla g|^2/g\,d\gamma .
$$
取 $u=P_s f$，$r=1-e^{2s}/2$。对数范数的导数乘上 $\int u^r\,d\gamma$ 等于
$$
       (1-r)\int u^{r-2}|\nabla u|^2\,d\gamma
                         +\frac{2(r-1)}{r^2}\operatorname{Ent}_\gamma(u^r)
                         \ \ge\ 0 .
$$
每个固定有限表上信号有界，$L_\tau$ 有正下界及至多指数增长，故求导、分部及零次极限合法。由[整盒对数似然矩](../replica/noise.md#结论)和相对熵的数据处理，单轴真报告相对 $\gamma$ 的熵 $\int L_\tau\log L_\tau\,d\gamma$ 一致有界。因此 $\int L_\tau^{1/2}d\gamma$ 有正下界，在真报告律下对 $L_\tau^{-1/2}$ 用 Jensen 即得。这证明 (2)。

同样的负次密度界对匹配高斯报告 $\mathcal N(0,I+tA)$ 的密度 $L_t^{\rm G}$ 成立。其相对标准噪声熵至多 $C_\tau \|A\|_{\rm HS}^2$。按[普通磁腿的可积上界](../twoplane/regular.md#结论)，该处取辅助指数 $\rho'>3/2$，使用 $q_R g_r\lesssim B_{\rho'}(r)$ 的第一项，右边按二荷纪录至多 $C(R/r)^\rho b_R$。故在空间单位下 $G(i-j)/g_R\lesssim (R/(1+|i-j|))^\rho$，可取 $1<\rho<3/2$。因而用边长 $1/R$ 的格元正交归一指示函数嵌入 $L^2$，在固定稍大盒内延零，$A$ 以 Hilbert–Schmidt 范数趋于 $\mathcal G$。这里近距小于 $\epsilon$ 部分的核平方积分至多 $C\epsilon^{3-2\rho}$，余下用穿孔收敛。

## 有限秩与全迹

由 (2) 及单轴真报告熵界，$L_t^{p-1}$ 在真报告律下的所有固定正次矩有界，其期望也有正下界。于是[任意阶后验张量 (2)](../replica/noise.md#结论)可按 Hölder 移到 $\nu_p$，仍有任意固定有限次的矩收敛。特别写
$$
        H_t=A(I+t A)^{-1},\qquad M(y)=\langle U\rangle_y .
$$
则
$$
        M(y)=\sqrt t\,H_t y+o(1)\quad\text{于欧氏范数},\qquad
        D(y)=tA H_t+o(1)\quad\text{于 Hilbert–Schmidt 范数}.         \tag{3}
$$
用 $tA H_t\succeq0$ 即得结论中的负部小范数。

另一方面，
$$
      \operatorname{tr}D(y)
              =\|M(y)\|^2+
                         \left\langle\sum_i(V_i^2-U_i^2)\right\rangle_y .
$$
末项在真报告律下趋零于每个固定阶。确实按[二荷矩界](../../large-charge/tensorhardy.md#结论)，原图的二荷和除以 $R^3 b_R$ 后有一致的各阶矩，故此处原图读数每阶范数皆为 $O(b_R/g_R)$。对真报告用条件 Jensen，再用 (2) 即转到 $\nu_p$。

真报告密度 $L_t$ 与匹配高斯密度 $L_t^{\rm G}$ 在 $L^1(\gamma)$ 中相差趋零，由[整盒报告](../replica/noise.md#结论)和单轴投影。故 $L_t^p$ 和 $(L_t^{\rm G})^p$ 同样如此，$0<p\le1$ 可直接用幂次，$p<0$ 用 (2) 和截断。这两种归一律下 $\|H_t y\|^2$ 有一致高矩，真报告用 (3) 与[后验张量界](../replica/noise.md#结论)或下文补充的线性预测估计，匹配高斯则直接计算。故求其均值时可用归一的 $(L_t^{\rm G})^p d\gamma$，该律高斯，协方差为 $(I+tA)(I+(1-p)tA)^{-1}$。从而
$$
        \lim_R\mathbb E_{\nu_p}\operatorname{tr}D
             =t\operatorname{tr}
                   \frac{\mathcal G^2}{(I+t\mathcal G)(I+(1-p)t\mathcal G)} .
$$
而 $\operatorname{tr}tA H_t$ 趋向 $t\operatorname{tr}[\mathcal G^2/(I+t\mathcal G)]$。两个极限均只用平方可和。按 (3) 在 $\mathcal G$ 的前 $k$ 个特征方向上取迹，再送 $k\to\infty$，两份迹的差即给 (1)。

补充线性预测的高矩。真报告下 $y=\sqrt t\,U+Z$，$Z$ 标准高斯。$H_t Z$ 的范数各阶由 $\|A\|_{\rm HS}$ 控制。$\|H_t U\|\le\|AU\|$，$A$ 逐项非负，按单色正窗的 Lee–Yang 高斯矩界，每个 $(AU)_i$ 的 $2k$ 阶矩至多 $C_k((A^3)_{ii})^k$。用三角不等式对各坐标平方求和，$\operatorname{tr} A^3$ 一致有界即可。

## 有限图不能要求平均半正定

下面改用有限图的原始单位 $X_i=s_i^1,\ Y_i=s_i^2$，$N\ge2$。写 $h_i$ 为相互独立的方差 $t>0$ 的中心实高斯。在图上施加
$$
               \sum_i (h_i X_i-\tfrac12\delta t X_i^2),
                         \qquad \delta=0\ \text{或}\ 1 ,
$$
并在每份场下归一。写 $\mathscr D=\mathbb E_h[\langle YY^{\mathsf T}\rangle_h-\operatorname{Cov}_h(X,X)]$。对这两种选择，都存在 $\mathscr D$ 不半正定的铁磁球面图。以下选择的负方向为 $q=(e_1-e_2)/\sqrt2$，其中 $e_i$ 表示点位单位列。

取点 $1,2$ 间耦合 $J\to\infty$，点 $2$ 除这条边无其它邻边。其余图及场的方差先固定。记 $n$ 是融合两点后的共同自旋，承受两处场项之和。则
$$
      \lim_{J\to\infty} 2J\,q^{\mathsf T}\mathscr D q
           =\mathbb E_h\langle n_1^2-n_2^2\rangle_{\rm fused} .       \tag{3}
$$
右侧下标 $1,2$ 改指两个实色方向。事实上给定点 $1$ 的自旋 $s$，第二点乘 $e^{J s\cdot s_2}$ 后，$\sqrt J(s_2-s)$ 弱收敛到切面上的标准高斯。固定额外场不改变此极限。可沿 $s$ 的角坐标积分，令 $v=J(1-s\cdot s_2)$，未乘场的密度正比于
$$
        e^{-v}v^{(N-3)/2}(2-v/J)^{(N-3)/2},\qquad 0<v<2J .
$$
在 $v\le J$ 直接支配，另一半区间的固定阶矩由指数衰减趋零。给定角度，切向方向均匀，故有上述高斯极限及各阶矩收敛。额外场引入的密度比至多 $e^{2|h_2|+t}$，可再积外部高斯。第二点对第一点的附加权除以无场单边配分后趋于 $e^{h_2s^1-\delta t(s^1)^2/2}$，给融合律。场下的反对称坐标均值乘 $\sqrt J$ 趋零，切向二阶矩给 (3)。

### 后验二次惩罚

$\delta=1$ 时只取上述两点。融合后的 $n$ 受 $(h_1+h_2)n_1-t n_1^2$。令 $z=(h_1+h_2)/\sqrt{2t}$，$L(z)$ 为此权对单球均匀测度的积分。$L(z)$ 随 $|z|$ 严格增加；归一后 $n_1^2$ 的均值也随 $|z|$ 严格增加。后者因对非负 $u=|n_1|$，当 $b>a\ge0$ 时 $\cosh(bu)/\cosh(au)$ 严格增加。按 $L(z)d\gamma(z)$ 取平均时恰得 $1/N$，因为对 $z$ 积后每个 $n$ 的权为一。故按未植入的 $d\gamma(z)$ 取平均时严格小于 $1/N$。其它各轴对称，(3) 右侧严格负。

### 纯高斯外场

$\delta=0$ 时再取 $l$ 枚叶点，各仅以强度 $\epsilon=l^{-2/5}$ 接到点 $1$。按 (3) 先送 $J\to\infty$。记单球配分 $Z(h)=\int e^{h\cdot s}d\sigma(s)$，外场为 $a e_1$ 时的纵向均值、纵向方差和任一横向方差分别为 $m(a),C(a),K(a)$。对 $a\ne0$，
$$
                         K(a)-C(a)=m(a)/a-m'(a)>0 .
$$
例如由单球的[实根分解](../summable/average.md#六阶)，$m(a)/a$ 是 $\sum_\nu 2\lambda_\nu/(1+\lambda_\nu a^2)$，单球四阶不为高斯，故确有正 $\lambda_\nu$。每枚叶点给融合自旋的对数权为
$$
 \begin{aligned}
      \log Z(a e_1+\epsilon n)
        &=\log Z(a e_1)+\epsilon m(a)n_1
             +\tfrac{\epsilon^2}2
                    [K(a)-(K(a)-C(a))n_1^2]+O(\epsilon^3).
 \end{aligned}
$$
余项由单位长度一致控制。叶点的 $a$ 独立同律，$m$ 奇且有界，$K-C$ 均值严格正。因此总对数权扣除与 $n$ 无关的常数，再除以 $l\epsilon^2$，依概率在整球一致趋于 $-\tfrac12 \mathbb E(K-C)n_1^2$。两中心原有的高斯场也在此尺度趋零。由于 $l\epsilon^2\to\infty$，融合律中 $n_1^2$ 依概率集中到零，均值同样趋零。因此 (3) 在再送 $l\to\infty$ 后趋于 $-1/(N-1)$。取充分大的固定 $l$ 和其后充分大的有限 $J$ 即得反例。

两例只排除有限铁磁图上不加条件的算子比较。它们没有给出三维最近邻临界格点上 (1) 所需的负谱上界。
