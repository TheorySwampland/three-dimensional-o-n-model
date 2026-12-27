# 稀网内侧大条件协方差的严格幂

**研究推导，待复核。** 三维自由 XY 在 $\beta_\chi$，固定任一[伸缩不动场](rigid.md)，$\Delta$ 是磁维数。用[面外绕行](../operator/escape.md)、[两道壳的条件信息](../operator/twin.md)、[给定真角后的条件秩](row.md)和[原格分段分隔](../twoleg/ramp.md)。没有 W。下文取 $1<b<2\Delta$。核心是只估计有固定正幅度的后验例外集，避免对整个测度先作开方。

## 命题

在时间零面 $\Pi$ 上以 $C$ 为半边长一的开方片，$o$ 取同心的 $C/8$ 内任一点，$E=\Pi\setminus\overline{C/2}$。按[一母格一窗 (7)](../operator/cantor.md#每母格只留一枚互离小窗)，取 $\Delta_2<d<2$，母格宽 $\ell=t^{d/2}$，在紧含于 $C$ 的完整母格中各选一枚宽 $t$ 的窗。$S_t$ 是这些开窗之并，允许各窗只留同心正比例开片，比例有固定正下界。记 $P_r(o)=\Pi\cap Q_r(o)$，$Q_r$ 为最大范数立方体。

原格取物理格距 $1/n$，$n\to\infty$ 沿所给场列，$Z=s_{S_t}$ 是格点上给出的真角。取 $0<r<1/200$，写 $X=s_{P_r(o)}$、$Y=s_E$。给定网及 $Z=z$，令
$$
          V_z=\sup_{|f|,|g|\le1}
              |\operatorname{Cov}(f(X),g(Y)\mid z)|.
$$
可以对可数个分箱取上确界。则每个固定 $\delta>0$ 有
$$
     \boxed{\quad
       \limsup_{t\downarrow0}\limsup_{n\to\infty}
              E_{\rm 网}\Pr\{V_Z>\delta\}
                       \le C_{b,\delta} r^b .
       \quad}                                                       \tag{1}
$$
常数与 $o,r$ 无关。可将 $Y$ 扩为距 $o$ 至少 $8r$ 的三维真角。两端私有处理可依赖网及 $Z$。

在连续场中，记 $\mathcal J$ 为[开区的磁角记录](../fixed/footprint.md)。任取 $0\le f\le1$，$f\in\mathcal J(P_r(o)^\circ)$，其中内点按平面取。若
$$
          E_{\rm 网}\,\big\|f-
             E[f\mid\mathcal J(S_t)\vee\mathcal J(E)]\big\|_2^2
                         \longrightarrow0,                         \tag{2}
$$
则
$$
       \boxed{\quad
          \limsup_{t\downarrow0}
          E_{\rm 网}\Pr\{\operatorname{Var}(f\mid\mathcal J(S_t))>\delta\}
                         \le C_{b,\delta} r^b .
          \quad}                                                    \tag{3}
$$
取 $S_t$ 为所有完整母格中的原窗时，(2) 由[有限外环的恢复 (1)](../clock/fence.md#结论)自动成立。证明不用先验确定 $f$ 的条件值域大小。

## 两道壳的代价

取 $R=2\lceil rn\rceil$，将中心移到最近面点。$X$ 在 $Q_R$ 内，$Y$ 在 $Q_{(7/2)R}$ 以外，$n$ 充分大即可。先定 $L$ 大，$D>0$ 任意固定。在以 $R$ 为单位的两道壳 $[1,3/2]$ 和 $[3,7/2]$ 里分别选高斯表 $B_1,B_2$，各自用新噪声，点精度至多 $2L/X_R$，这里 $X_R$ 是[普通盒和](../twoleg/design.md#单步的原格输入)。可以使
$$
       I(X:B_2\mid Z,B_1)+I(X:Y\mid Z,B_2)\le C_D L^{-D}.          \tag{4}
$$
事实上[分段分隔 (1)](../twoleg/ramp.md#结论)对每道壳单独给出参数平均。取每段中整壳点精度 $(1+u_j)L/X_R$，$0\le u_j\le1$，壳外未读，分别选择合格参数即可。该参数可以在揭示网的几何后选择。第一步的 $B_2$ 总由相应外端私有生成。这里整片 $S_t$ 只占一张平面，[已测真角的几何](../guard/square.md#先测任意面片后的经典费用)不付窗数。具体地，在[一步分隔 (4)](../twoleg/ramp.md#辅助报告与一次分隔)和[每一段 (9)–(10)](../twoleg/ramp.md#每道壳按剩余的信息计费)里，候选的禁止区可扩大至整面邻域，对走不出该邻域的桥用薄层费用，贴边距离矩则按整面上盖。其余的导数预算和参数选择原样不变。$D$ 只影响用几段、常数和所需的格距，不增加点精度上限的幂。可按 $L$ 再取 $n$ 充分大。

将 $B_i$ 拆成上、下两表 $(A_i,D_i)$，零层归上。下标 $D_i$ 表报告，与误差次数 $D$ 区分。补上各表的镜像，噪声另取，得到上下镜像的联合表 $A^*,D^*$，两者给定整面后独立同律。记
$$
        m_z=I(A^*:D^*\mid Z=z),\qquad
        e_z=I(X:B_2\mid B_1,Z=z)+I(X:Y\mid B_2,Z=z).
$$
各信息都用自然对数。对任一 $b<b_0<2\Delta$，由[绕行估计 (1)](../operator/escape.md)有
$$
       \limsup_{t\downarrow0}\limsup_{n\to\infty}
         E_{\rm 网} E m_Z\le C_{b_0}(1+L)^{C_0} r^{b_0}.           \tag{5}
$$
$C_0$ 不依赖 $D$。报告至中心的距离上限 $7r+O(1/n)$ 只改固定倍数，可统一把该处的小半径改成 $2r$。

## 在同一给定值下作秩逼近

在 $Z=z$ 下用 $P_z$ 表全部报告的实际律。记 $\epsilon_z$ 为 $A^*,D^*$ 的联合律离两边缘积的总变差，用模至多一的测试，$\epsilon_z\le\sqrt{2m_z}$。在 $A_1,A_2$ 的联合律上用[条件秩 (1)](row.md#条件联合律)，半径为 $3R/2$ 和 $3R$，得秩至多 $k$ 的逼近，条件误差为 $d_z$，有 $E d_Z\le C_D k^{-D}$。则
$$
               V_z\le C\big[\sqrt{e_z}
                             + k(m_z^{1/4}+d_z)\big] .              \tag{6}
$$

为证 (6)，任取定义中的 $f,g$，写 $f_0=f-E[f\mid z]$、
$H(B_1)=E[f_0\mid z,B_1]$ 及 $G(B_2)=E[g\mid z,B_2]$。对 $e_z$ 两项逐个作条件 Pinsker，再对 $B_i$ 取平均，得
$$
       |E[f_0 g\mid z]-E[H(B_1)G(B_2)\mid z]|
                                    \le C\sqrt{e_z}.
$$
对模至多一的乘积测试 $a(A_1)b(D_1)$，在整面上预测两因子，记为 $\widehat a,\widehat b$。每个预测在 $z$ 下的方差都是该因子与新增镜像之间的条件协方差，至多 $\epsilon_z$。给定整面后两侧独立，$X$ 也在面内，故
$$
      |E[H(B_1)a(A_1)b(D_1)\mid z]|
         =|E[f_0\widehat a\,\widehat b\mid z]|
         \le C\sqrt{\epsilon_z}.
$$
以上两步仍在同一个 $z$ 下。

把 $P_z$ 在 $B_1,B_2$ 的投影换成
$\mathcal L_z(A_1,A_2)\otimes\mathcal L_z(D_1,D_2)$，总变差至多 $\epsilon_z$。将新律乘以 $H(B_1)$ 后投至 $B_2$，所得有号测度 $M$ 对每一模至多一的乘积测试，积分至多 $C\sqrt{\epsilon_z}$，因为两因子可沿两侧通道分别推回 $B_1$。将上侧联合律再换为秩 $k$ 逼近时，所得 $M'$ 误差至多 $2d_z$，且秩至多 $k$。确实每个上侧简单张量的 $A_2$ 因子不动，将 $A_1$ 因子和全部下侧一同对 $H$ 积分，给出一个 $D_2$ 因子。由[秩与乘积测试 (7)](../operator/twin.md#从乘积测试到任意测试)，
$$
            \|M\|_{\rm TV}\le 2d_z+
                              k(C\sqrt{\epsilon_z}+2d_z).
$$
用 $G$ 测试，再换回真实律，误差至多 $2\epsilon_z$，便得 (6)。

由 (6) 的逐值阈值和 Markov 不等式，
$$
       \Pr\{V_Z>\delta\}\le C_\delta
          \big(C_D L^{-D}+k^4 E m_Z+C_D k^{1-D}\big).             \tag{7}
$$
取 $k=\lceil r^{-\tau}\rceil,\ L=r^{-\tau}$，先使
$\tau(C_0+4)<b_0-b$，再取 $(D-1)\tau>b$。联用 (5) 即为 (1)。有界倍率和未到 $L$ 门槛的小半径区间可按概率一计。尤其 (7) 付的是 $E m_Z$ 的一次幂。

## 传到一批固定小窗

先固定 $t$ 和网。各窗紧支在 $\Pi$ 上，位置有限。取各窗同时按因子 $v\uparrow1$ 同心收缩的内逼近 $S_{t,v}$，$1/2<v<1$。由[角投影 (1)](../fixed/footprint.md#一份坐标无关的事件域)可选趋一的正则 $v$，使真角条件投影在磁空间上就是 $P_{\mathcal J(S_{t,v})}$。对于固定网，角域的定义给
$$
            \bigvee_{v<1}\mathcal J(S_{t,v})=\mathcal J(S_t).
$$
因 $f$ 是有界磁角读数，可由 $P_{r}(o)$ 内有界原格角读数在二阶实现，截在 $[0,1]$，见同文[两侧夹住](../fixed/footprint.md#两侧夹住)。实现时也可先用紧内小片及简单函数逼近。取任一 $[0,1]$ 值 $g\in\mathcal J(S_{t,v})\vee\mathcal J(E)$。对 $g$ 用有限和积逼近，得到依赖 $S_{t,v}$ 及 $E$ 的原格读数，仍可截在 $[0,1]$。真空二阶中有界角读数的乘积保持收敛，故 $f^2,fg$ 同时实现。由上述投影，条件方差和条件协方差在二阶中传递。特别地，(1) 证明中 (4)、(5)、(7) 的上盖也控制每份正则网的 $|\operatorname{Cov}(f,g\mid\mathcal J(S_{t,v}))|$ 超过 $\delta$ 的概率，阈值可先换成 $\delta/2$。这一步可固定自由超滤，对应的网形在每个 $t$ 只有有限种，按同一超滤求和。

现在取 $g=E[f\mid\mathcal J(S_{t,v})\vee\mathcal J(E)]$。由
$$
 E\left|\operatorname{Var}(f\mid\mathcal J(S_{t,v}))-
         \operatorname{Cov}(f,g\mid\mathcal J(S_{t,v}))\right|
                      \le E|f-g|
$$
再付 $2 E|f-g|/\delta$。每个 $t$ 取一个充分接近一的共同正则 $v(t)$，对所有网形使条件方差和 $g$ 同对应的 $v=1$ 版本的一阶误差都小于 $t$，由鞅收敛及网形有限可行。所有报告估计对这一比例的内缩一致。最后送 $t\downarrow0$ 并用 (2)，得到 (3)。

## 任一磁聚点

以上 (1)–(3) 同样适用于任一方差单位磁聚点。此时用[原格面时间与互离网 (7)](../operator/cantor.md#每母格只留一枚互离小窗)的共同参数 $d_*$，取
$$
                   2-d_*<d<2,\qquad 1<b<1+\alpha,
$$
$\alpha>0$ 来自[普通尺度比 (1)](../twoleg/design.md#单步的原格输入)。事实上只有 (5) 用了伸缩不动场，改取 $b<b_0<1+\alpha$，直接引用[一般原格的镜像估计 (1)](../operator/escape.md#结论)，即得 (7) 以及正则几何下的传递。[外环恢复](../clock/fence.md)也在这一参数下成立。另由[框外回返 (3)](return.md#镜像报告与后验阈值)，$b$ 还可取到 $1+2\alpha$ 以下。
