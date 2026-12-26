# 任意相位下同时报告连续削弱比例

**研究推导，待复核。** 推广[空边报告](../solid/vacancy.md#真空格条件与物理有源流的同时耦合)。可在每条键报告任意实比例 $s\in[0,1]$。有相位真空、普通真空和普通有源流的全体报告可依次嵌套，每项共同报告的比例完全相同。结合[沿线平均](price.md#沿一条线平均热导数)与[两条开迹的访问](../neutrality/crossing.md#在真实盒上的应用)，可控制独立开迹所见的整张报告表在远端的总变差。没有将此结论用作稀有事件的相对误差。

## 三份报告的耦合

有限无自环 XY 图，$0\le J_e\le B$。沿用[真空代价](price.md)的 $Z_J(A),H_J(A),\Delta_e(J,A)$。$A$ 是任意实相位，$G_J(q)$ 是无相位时的归一整数荷矩，取 $G_J(q)>0$。给每条边选任意非负测度 $\lambda_e$ 支于 $[0,1]$，满足
$$
       \int \exp(\sqrt2(1-s)B)\,d\lambda_e(s)\le 1/4 .
$$
每条边的记录为一个比例 $s$ 或无记录符号 $*$。以下三种抽样都在给定底层样本后各边独立，其余概率给 $*$。

* 带相位角律中，以 $e^{-(1-s)J_e\cos(\nabla_e\theta+A_e)}\,d\lambda_e(s)$ 报告 $s$，得 $\omega^A$。
* 普通角律中，按上式取 $A=0$，得 $\omega^0$。
* 有源普通有向 Taylor 流中，以 $s^{n_e}\,d\lambda_e(s)$ 报告 $s$，$n_e$ 为两向合计次数，约定 $0^0=1$，得 $\omega^q$。真空流照此抽样与第二种同律。

记 $\omega\subset\omega'$ 表示 $\omega$ 中每个有记录的键在 $\omega'$ 中也有相同比例，不比较不同的比例。则存在耦合使
$$
 \boxed{\begin{aligned}
   &\omega^q\subset\omega^0\subset\omega^A,\\
   &\Pr(\omega^A_e\ne\omega^0_e)
       \le C_B d_e J_e\Delta_e(J,A),\\
   &\Pr(\omega^q_e\ne\omega^0_e)
       \le C_B d_e J_e\partial_{J_e}\log G_J(q),
   \qquad d_e=\int(1-s)\,d\lambda_e(s).
 \end{aligned}}                                                       \tag{1}
$$
下标 $q$ 与上标 $A$ 可各自单独使用。

## 条件核

普通角差记为 $t$，报告 $s$ 后该键核为 $e^{sJ\cos t}$，未报告时为
$$
        W_J(t)=e^{J\cos t}-\int e^{sJ\cos t}\,d\lambda(s).
$$
有相位时将 $t$ 换为 $t+A_e$。$W_J$ 严格正且余弦幂级数系数非负。在两份角差为 $a+b,a-b$，$x=\cos a,y=\cos b$ 时，$W_J(a+b)W_J(a-b)$ 作为 $x,y$ 的核正半定。

确实令 $D=e^{2Jxy}$，交叉项为
$$
     H_s=e^{(1+s)Jxy}
        \cosh((1-s)J\sqrt{1-x^2}\sqrt{1-y^2}) .
$$
有 $0\preceq H_s\preceq e^{\sqrt2(1-s)J}D$。写 $v_n(x)=(2J)^{n/2}x^n/\sqrt{n!}$。按指数和双曲余弦展开，$H_s$ 为下列函数的外积和
$$
 w_{m,k}(x)=
 \frac{((1+s)J)^{m/2}((1-s)J)^k}{\sqrt{m!(2k)!}}x^m(1-x^2)^k
       =\sum_{i=0}^k(-1)^i b_{m,i}r_{i,k-i}v_{m+2i}(x),
$$
$$
 b_{m,i}=\left(\frac{1+s}{2}\right)^{m/2}
                \left(\frac{1-s}{2}\right)^i\sqrt{\binom{m+2i}{2i}},
 \qquad
 r_{i,l}=((1-s)J)^l\binom{i+l}{l}
          \sqrt{\frac{(2i)!}{(2i+2l)!}}
       \le \frac{((1-s)J/\sqrt2)^l}{l!}.
$$
最后一步逐个用 $a/\sqrt{2a(2a-1)}\le1/\sqrt2$。固定 $n$ 时 $\sum_{m+2i=n} b_{m,i}^2\le1$，故从 $v$ 到 $w$ 的矩阵在 $\ell^2$ 上范数至多 $e^{(1-s)J/\sqrt2}$，得到核比较。两份都取积分项时的交叉核是 $e^{(s+t)Jxy}\cosh((s-t)J\sqrt{1-x^2}\sqrt{1-y^2})$ 的平均，同样正半定。因此 $D-2\int H_s\,d\lambda(s)\succeq D/2$ 即够。

在任意共同的部分报告下，由这个核比较与[两角平方展开](../../../ising-to-o-n/work/lee/phase/rayleigh.md#任意偏移的比较)，每条还用普通核的键都满足 $\partial_{J_e}H_J(A)\ge0$。确实一份带相位、一份普通时，两角经变换后正好取 $a=\nabla\alpha+A/2,\ b=\nabla\delta-A/2$，再将 $\delta$ 反号。无相位时，同一证明给任意两个余弦荷的 Ginibre 正相关。

普通图中将已报告的某条键从比例 $s$ 改成 $*$，任一余弦荷矩都不减。固定其余条件核，记该键为普通强度 $rJ$ 时的归一矩为 $g_r$、配分为 $Z_r$。则 $g_s\le g_1$，且未报告的归一矩为
$$
              \frac{Z_1g_1-\int Z_r g_r\,d\lambda(r)}
                   {Z_1-\int Z_r\,d\lambda(r)}\ \ge\ g_1 .
$$

## 逐键揭示

任选次序，给定先前记录，未读键仍用普通指数核。给当前键报告 $s$ 的条件概率测度正是 $d\lambda_e(s)$ 乘该键从 $J_e$ 降到 $sJ_e$ 的配分比。先前记录相同的条件下，相位单调性给带相位测度不小于普通真空测度，余弦矩单调性给普通有源测度不大于普通真空测度。

普通真空的上述测度随先前记录的**增加**而增加。事实上配分比的倒数是该键强度为 $sJ_e$ 时 $e^{(1-s)J_e\cos\nabla_e\theta}$ 的均值，其 Fourier 系数非负，按上节将先前记录改成 $*$ 时此均值只增不减。因此只要先前各表嵌套，三份当前报告的条件概率测度就依次嵌套。将最小测度用于三份共同报告，两次差测度用于相应的额外报告，即可迭代到全图。这里无需对不同的报告比例规定全序。

为估计改动概率，只看一条边，不给其它报告。记 $J^s$ 只改该键，下标 $e$ 暂省。额外报告的两份概率测度分别为
$$
 \frac{Z_{J^s}(0)}{Z_J(0)}
 \big(e^{H_J(A)-H_{J^s}(A)}-1\big)\,d\lambda_e(s),
 \qquad
 \frac{Z_{J^s}(0)}{Z_J(0)}
 \left(1-\frac{G_{J^s}(q)}{G_J(q)}\right)d\lambda_e(s).
$$
两角展开中，$Z_J(0)Z_J(A)\Delta_e(J,A)$ 与 $Z_J(0)^2\partial_{J_e}G_J(q)$ 都是关于该键强度的非负系数级数。前者见[偏移比较](../../../ising-to-o-n/work/lee/phase/rayleigh.md#任意偏移的比较)，后者见[单键积分](../solid/vacancy.md#单边的两个导数)。每个配分的变化倍数至多 $e^B$，故从 $sJ_e$ 到 $J_e$ 的积分至多为末端导数乘 $e^{2B}(1-s)J_e$。再用 $H_J-H_{J^s}\le 2B$ 即得 (1)。

## 两条开迹在远端看到的整组报告

取[沿线共同移动](price.md#在实际切面取整级共同移动)的一条整数级 $S$，固定相位 $A$ 与乘数 $u$，$J=\beta u$。也可用任意满足 $M\le CR$、局部线长条件的相位和锚集。自由盒 $Q_{aR}$ 取充分大固定 $a$。置 $x_h=h e_3,\ y_h=4R e_1+h e_3$，$|h|\le R$。要求每个 $e=vw\in S$ 到这两点都至少有 $R/2$ 的距离。

在**未削弱的普通盒**中对每个 $e,h$ 取[两条差向开迹](../neutrality/crossing.md#正权)的律 $\chi_{e,h}$，两组端点为 $\{v,w\}$ 与 $\{x_h,y_h\}$，访问集记作 $\mathcal R$。令 $G$ 表这张普通盒的点积，$b_R$ 为同温度普通全格上距离至少 $R/8$ 的点积上确界。与开迹独立，按 (1) 耦合两份真空报告。令 $D_l$ 为接触 $\mathcal R$ 且到四端点的距离加一至少 $l$ 的各键中，报告不同的键数。取[全格严格幂](../xy/endpoint.md#结论)中的 $p>1$。则
$$
 \boxed{\qquad
 \int_0^{\beta_c}\frac1{R^2}\sum_{e=vw\in S}\sum_{|h|\le R}
      \frac{G(v,y_h)G(w,x_h)}{b_R^2}
                     \mathbb E D_l\,d\beta\le C l^{1-p}
       \qquad(l\ge1).
 \qquad}                                                             \tag{2}
$$
积分只取 $\beta>0$。同式也控制给定开迹后所见两张报告表的总变差的平均，因耦合失败概率至多为差异键数的均值。

确实[开迹访问 (2)](../neutrality/crossing.md#正权)给每个点 $z$ 的加权访问概率至多
$$
    \frac{G(v,y_h)G(w,x_h)}{b_R^2}\Pr_{\chi_{e,h}}(z\in\mathcal R)
                \le C\sum_{i\in\{v,w,x_h,y_h\}}(1+|z-i|)^{-p}.
$$
两组端点相隔至少 $R/2$，故该文的 $m$ 与 $a_z,b_z$ 中较小者均至多 $C b_R$，较大者用严格幂。对距离限制下的 $z$，上式右端按 $e,h$ 求和至多 $CR l^{1-p}$。这里 $x_h,y_h$ 也沿一条线移动，才能处理靠近这两个端点的权。由独立性再乘 (1) 的差异上界，按所有真键求和，用 $\int_0^{\beta_c}\sum_f u_f\Delta_f(\beta u,A)\,d\beta=H_{\beta_c u}(A)\le CR$ 即得 (2)。

若指定一整个集合的键都必须报告，所得两份联合概率测度之比恰为 $\exp(H_J(A)-H_{J'}(A))$，其中 $J'$ 按所有指定的比例削弱。这一比值涉及交集事件的分母，可随集合大小指数增长。式 (2) 对未强制的整组报告成立，仍未控制[有符号四腿界 (1)](../neutrality/crossing.md#正权)中的指数改权。
