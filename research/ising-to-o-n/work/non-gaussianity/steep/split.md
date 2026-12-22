# 保留切口前全部硬势的换端与真实分段命中

**研究推导，待复核。** 三维临界球面模型，$N\ge3$ 固定，假设 W。在[牛顿平台](capacity.md)工作，要求共同列满足某个 $1<\rho<3/2$ 的[可积二荷条件](../polar/moment.md)。记 $G(x)=1/|x|$、$p_f=G*f$，固定非负光滑紧支 $f$，$G(f,f)=1$。取纵场 $tX_f$，实色 $X,Y,Z$ 已含 $\sqrt2$，磁窗、二次窗及实际时间用[纵横预测](../longitudinal/erasure.md)的单位。$\mu^t_{gf}$ 是真实普通桥的未归一测度，$g$ 也为非负光滑紧支。$s$ 为原时间除以 $m_R=R^3 b_R$，$I_s$ 为位置除以 $R$，全时长为 $T$。以下先取偶周期图穷竭，再送格距趋零，最后送 $t\to\infty$。写 $\simeq$ 表绝对误差按此顺序趋零。

## 在最后一段借纵色

让 $v$ 是**任意**非负格点势，包括任意点集上的无穷势。它可随格距、图和场强变化。令
$$
           W_s(v)=\exp\left\{-\sum_i v_i T_{<s}(i)\right\},
$$
$T_{<s}(i)$ 是切口以前在 $i$ 的原始停留时间。固定非负光滑紧支测试 $\phi,\psi$。则
$$
 \boxed{\begin{aligned}
   &\int d\mu^t_{gf}\int_{0<s<u<T}
                   W_s(v)\phi(I_s)\psi(I_u)\,ds\,du\\
   &\hspace{15mm}\simeq
      \alpha\int d\mu^t_{g,\,p_f\psi}\int_0^T
                              W_s(v)\phi(I_s)\,ds .
 \end{aligned}}                                                     \tag{1}
$$
误差对 $v$ 一致。特别无需先在格点上把真命中换成一次时间量级的访问。

为证，只给 $Y$ 一轴按[单轴删圈 (2)–(5)](../twoplane/tilt.md#历史的正核)施加 $v$，再在所得图中取物理自旋，联合期望记为 $\mathcal E_v$。此时纵场仍在 $X$，因为可先给定所有非 $Y$ 分量再作这份删圈。$X,Z$ 的联合律完全保留。因此用[线性预测](../longitudinal/learn.md)得
$$
          H_Z=D_{XZ}(\psi)/t-\alpha Z_{p_f\psi},
       \qquad \mathcal E_v H_Z^2\simeq0,
       \qquad D_{XZ}(\psi)=m_R^{-1}\sum_i \psi(i/R)X_i Z_i.
$$
这里的无势线性预测只需三色。也可由[磁链 (2)](../tensor/apply.md#结论)直接核对，二枚 $D_{XZ}$ 在同一个平面，带 $tX_f$ 的两根场腿各落一个张量才给 $t^2$ 首项，纯张量项在除以 $t^2$ 后消失。

另有
$$
     \mathcal E_v[Y_g^2D_{YZ}(\phi)^2]
                  \le\mathcal E_0[Y_g^2D_{YZ}(\phi)^2]=O(1).
$$
确实将所有 $Y,Z$ 标签按实色配对，纵源可以留在余图。各项非负。删圈恰只给其中全部 $Y$ 路乘不超过一的时间因子，不改其余路。右端的无势矩只涉及横向磁标签和横向二次标签，格距极限与 $t$ 无关，由[混合标签积分](../polar/all.md#恢复全部含磁腿的词)及[加纵源](../polar/matrix.md)取得。固定格距之前各个 $t$ 都只需原磁窗的指数矩及张量有限阶矩。

于是 $\mathcal E_v[Y_gD_{YZ}(\phi)H_Z]\simeq0$。第一项的 $Y$ 腿只能从 $g$ 到 $\phi$，$Z$ 腿只能由 $\phi$ 到 $\psi$，该处 $X$ 腿必须接到一枚纵源，给 $t$ 抵消分母。三段的裸路径拼回同一条从 $g$ 至 $f$ 的桥，按切口拆合停留，只第一段受势。第二项同样只有 $Y,Z$ 两段，正是 (1)。同点切口仍按两份真实时刻拆分，如[矩阵源的时间读数](../polar/batch.md)。先证有限势后逐图放大到无穷即可。给首切口以前的因子用有限个 $W_s$ 的固定线性组合，或将 $\phi(x)\psi(y)$ 换成有限个这类乘积之和，仍然成立。

## 切口以前的实走集合

现在取 $g=f$。固定有内部的闭长方体 $B$，边平行坐标轴。$v$ 改记光滑非负定标窗，在 $B^\circ$ 严格正，盒外为零。令
$$
      U_s(v)=\int_0^s v(I_r)\,dr,\qquad
      J_s(B)=\mathbf1_{\{\text{切口以前格步碰 }B_R\}},\qquad
      B_R=\{i:i/R\in B\}.
$$
对任意紧集 $D$ 与 $B$ 有正距，有
$$
 \boxed{\quad
   \lim_{\lambda\to\infty}\limsup_{t\to\infty}\limsup_R
      \int d\mu^t_{ff}\int_0^T
            \mathbf1_D(I_s) J_s(B)e^{-\lambda U_s(v)}\,ds=0 .
       \quad}                                                       \tag{2}
$$
同一结论对切口以后也成立，反读即可。若仅要求 $I_s\in B^\circ$，则由可见轨迹的连续性已经不能有 $U_s(v)=0$。下面给出盒外的证明。

在 (1) 中取两势之差，先取原单位 $\lambda v(i/R)/m_R$，再在 $B_R$ 上另加无穷势。差恰为
$$
                            J_s(B)e^{-\lambda U_s(v)} .
$$
取 $0<\delta<\operatorname{dist}(D,B)/20$。用网格上的有限个非负光滑窗 $\phi_j,\psi_j\le1$，直径 $O(\delta)$，离 $B$ 有共同正距，各族重叠度有界，使
$$
    \mathbf1_D(x)\mathbf1_{\{|x-y|\le\delta\}}
          \le\sum_j\phi_j(x)\psi_j(y)
          \le C\mathbf1_{\{x\in D',\ |x-y|\le C'\delta\}} .           \tag{3}
$$
$D'$ 固定紧且离 $B$ 有正距。先固定 $\delta,\lambda$。对 (1) 右边用新桥的[全程硬命中等式与低尾 (3)–(4)](../polar/range.md#大场下的下界)。新桥一端为 $f$，虽是首端，反读即满足那里的要求。切口前已碰 $B_R$，故除去全程 $v$ 时间小于 $\epsilon$ 的事件后，要么 $U_s(v)\ge\epsilon/2$，要么后段 $V_s(v)=\int_s^T v(I_r)dr\ge\epsilon/2$。除去的代价在 $\epsilon\downarrow0$ 时趋零，因首切口在紧集内的时间有一致二阶矩。首项再付 $e^{-\lambda\epsilon/2}$，后者由[一枚切口的前后占用](../driven/free.md#结论)上控。具体地先用闭集上界，再取 $\lambda\to\infty$、$\epsilon\downarrow0$，只需参考桥在切口以后确实碰到 $B$ 的积分。这里用到了固定 $\delta$ 时只换有限个端窗。

参考桥每枚时间切口在 $x$ 的前段质量给 $\alpha p_f(x)$，从 $x$ 到新端 $p_f\psi_j$、必须再碰 $B$ 的质量至多
$$
        \sup_{z\in B} G*(p_f\psi_j)(z) \lesssim_D \delta^3 ,
$$
由布朗运动首次到达 $B$ 时的强 Markov 性，因为新端的支撑离 $B$ 有正距。故将 (3) 中各项求和后，由 (1)，
$$
 \lim_{\lambda\to\infty}\limsup_{t\to\infty}\limsup_R
   \int d\mu^t_{ff}\int_0^T
       \mathbf1_D(I_s) J_s(B)e^{-\lambda U_s(v)}
                  \int_s^T\mathbf1_{\{|I_u-I_s|\le\delta\}}\,du\,ds
                                   \lesssim_D\delta^3 .              \tag{4}
$$
实际上其中近点指示可保留为上述光滑上包络。

## 近处的正时间

若 (2) 不成立，取 $\lambda\to\infty$ 及场强、格距的对角列，保留一份质量不趋零的加权切口。可按可数列 $\delta\downarrow0$ 选取，使 (4) 的上界同时有效。具体地先为所有已选的有限个 $\delta$ 取充分大的 $\lambda$，再按其余极限取足够大参数。原始无权桥的实走集合、两端、时空占用及全时长可按[可见轨迹](../polar/range.md#可见的时间轨迹)一起收敛。取切口后的有限测度时，其边缘由原桥的紧集时间控制，用二阶矩截尾，故仍可同时取聚点。此处及以下只在格点值的停留区间内抽切口。

写无权时空极限为 $ds\,\delta_{X_s}$，$X$ 有任意小于 $1/2$ 的 Hölder 指数。加权切口极限受无权的时空测度支配，所以其位置为 $X_s$，且 $s<T$ 几乎处处。为严格传递 (4)，在其左边的近点指示下放入在 $|x-y|\le\delta/2$ 等于一、$|x-y|\ge\delta$ 等于零的连续截断。对固定切口，后段时间积分随时空测度及切口收敛，因为时间边缘无原子；可先截断时间和积分值，再以非负性放开。于是对加权聚点 $\mathcal Q$，
$$
            \int\!\mathcal Q(dX,ds)\int_s^T
                      \mathbf1_{\{|X_u-X_s|\le\delta/2\}}du
                                                   \lesssim_D\delta^3.
$$
取任意 $1/3<\theta<1/2$。若 $\mathcal Q$ 非零，在其某个正质量集合上 $T-s$ 有正下界且 $\theta$ 阶 Hölder 常数有固定上界，内积分至少 $c\delta^{1/\theta}$。因 $1/\theta<3$ 矛盾，故得 (2)。

以上先证同窗 $f,f$，在同一纵场下对两端各受 $C f$ 控制的桥，全部非负零测结论可直接按端窗放大得到。没有对削弱图中的弱腿比值作下界；(1) 只因**换端的位置严格晚于受势段的末点**，另有一根未动的横轴可用。
