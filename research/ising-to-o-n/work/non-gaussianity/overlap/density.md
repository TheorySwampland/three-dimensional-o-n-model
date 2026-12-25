# 余图端点对的相对密度由一访控制

**研究推导，待复核。** 在[余图一访行](../continuation/link/response.md)的三维临界假设下，下面证明[两组打乱 (1)](../continuation/link/shuffle.md)所需的密度紧性。要点是把选出的整个点对事件用作二次磁测试。先以真实时间加权，使点对密度有一致的二阶矩，再用无筛选桥的短时间尾去掉权重。事件的选择可使用全部旧场路。

## 结论及压力推论

固定 $N=3,4$。三维最近邻零场铁磁单位球面，取[偶周期磁化率端点](../../continuity/endpoint.md) $\beta_*$ 处的偶周期热力学极限。使用 W，即全部方差单位磁场子列极限四点为 Wick，并沿一列可积二荷纪录
$$
       b_l\le C_0 b_R(R/l)^\rho,\qquad 1\le l\le R,\quad 1<\rho<3/2
$$
取[共同极限](../continuation/report/recover.md#所用的联合极限)。沿用[主窗](../continuation/weight/apply.md#主窗的收敛)、[有限体积对角列](../continuation/trace/posterior.md#单层实验)和[读完全部场路的律](../continuation/hidden/flow.md#结论) $\mathcal B_s$。更具体地，$U=F_R$ 是固定宏观立方体 $D$ 上的正主磁窗，在 $X=\sqrt2\,s^1$ 单位下 $V_0(U,U)=1$。记
$$
      d=1-\langle X_U^4\rangle_0/3,\qquad \tau=\sqrt d,\qquad t=\sqrt{s/\tau}.
$$
$\mathcal B_s$ 从 $e^{tX_U}$ 的指数展开抽取全部场桥，并扣除实际时间得到剩余平方半径表 $a$。下标 $0$ 是初图，下标 $a$ 是带实际半径的零场余图。用 $V_a(i,j)$ 记此图的磁二点。另在余图上抽一条 $U\to U$ 普通桥，其端点的联合概率、边缘和相对密度记作
$$
 \gamma(i,j)=U_i U_j V_a(i,j)/V_a(U,U),\qquad
 r_i=\sum_j\gamma(i,j),\qquad
 \kappa(i,j)=\frac{\gamma(i,j)}{r_i r_j}.
$$
只在 $r$ 的支撑上计算。对 $s$ 属于任意固定正紧区间 $J$，有
$$
 \boxed{\quad
   \limsup_{R\to\infty}\sup_{s\in J}
          \mathbb E_{\mathcal B_s}\gamma\{\kappa>M\}
                \le C_J M^{-1/3}\qquad(M\ge1).
       \quad}                                                       \tag{1}
$$
分母中用的是**该份余图自己的边缘**。常数允许依赖所取共同极限和立方体。

因此[三块排除](../continuation/link/boxes.md#极限顺序)与[三阶子式](../continuation/link/minor.md#压力推论)合用，不再需要另加密度紧性。按[双层极点](../continuation/planes/pressure.md#矩阵极限)的记号，重叠矩阵极限 $T$ 的秩至多二。

* 三分量有精确压力 $\mu=\mu_*$。四分量只接三轴时也有[精确压力](../continuation/link/three.md)。
* 四分量全耦合时，额外正测度只能在秩二。若还有一枚小窗满足[局部二荷比](../continuation/link/boxes.md) $c_\phi<2$，则全耦合也有精确压力。

这些结论只限制 W 下的双层极点，尚未由此排除 W。特别没有假定可积二荷纪录对每个 $N$ 必然无穷多。

## 任意有限图的一访问法

先在任意有限零场球面铁磁图上工作，允许任意确定半径，所有标签均含实际半径。此节允许固定任意 $N\ge2$。取非负端窗 $U$，按上式定义 $\gamma,r$，只需 $V=V_a(U,U)>0$。记 $Z_i=s_i^1+\mathrm i s_i^2$。对任意非负速率 $v_i$，取
$$
   Q=\sum_i v_i Z_i^2,\qquad K_a(v)=\langle |Q|^2\rangle_a,\qquad
   L=\sum_i v_i T_i .
$$
$T_i$ 是普通桥在 $i$ 的实际时间。$m$ 是以 $V$ 归一的桥按 $L$ 加权后的端点测度。由[时间切口 (5)](../traceaxis/active.md#普通链的绝对时间)，
$$
        m_{ij}=\frac{U_iU_j}{2V}
                     \langle Q\bar Z_i\bar Z_j\rangle_a.
$$
那么
$$
 \boxed{\quad \sum_{ij}\frac{m_{ij}^2}{r_i r_j}\le K_a(v).\quad}        \tag{2}
$$
这一界对给定图上的全体点对测试同时成立。这里 $K_a(v)$ 只使用一个预先给定的速度表。

事实上对任意非负矩阵 $H$ 写 $Y_H=\sum_{ij} U_iU_j H_{ij}Z_i Z_j$。由[空背景荷交换 (1)](../../large-charge/labelexchange.md#三角不等式)及 $(x+y)^2\le2(x^2+y^2)$，
$$
     \langle Z_iZ_j\bar Z_k\bar Z_l\rangle_a
         \le 2\,[V_a(i,k)V_a(j,l)+V_a(i,l)V_a(j,k)] .
$$
对 $N=3,4$ 可由[逐位置上界 (1)](../continuation/hidden/append.md#一个块内的逐位置上界)去掉二。展开 $\langle|Y_H|^2\rangle_a$ 时，第一种配对给
$$
      V^2\sum_{ijkl}\gamma(i,k)\gamma(j,l)H_{ij}H_{kl}
                   \le V^2\sum_{ij}r_i r_j H_{ij}^2 .
$$
这是两条独立端点对上的 Cauchy，另一种配对的上界相同。因此
$$
        \sum_{ij}m_{ij} H_{ij}
             \le \frac{\sqrt{K_a(v)}\,\|Y_H\|_2}{2V}
             \le\sqrt{K_a(v)}
                      \left(\sum_{ij}r_i r_j H_{ij}^2\right)^{1/2}.
$$
取 $H_{ij}=m_{ij}/(r_i r_j)$ 即得 (2)。给定任何已读资料后只要新桥按同窗 $U\to U$ 抽取，点对测试就能依赖这些资料。没有在测试的二次型中把两端误当作独立。

## 未筛选桥的短时间

现在取三维设定。选非负光滑紧支 $w$，在 $\overline D$ 上等于一，允许支撑稍大于 $\overline D$。取 $v_i=w(i/R)/(R^3 b_R)$，以下写 $K_a(w)=K_a(v)$。令 $\widehat\mu_a=\mu^a_{UU}/V_a(U,U)$ 为余图新桥概率。下面两项在 $s\in J$ 上一致，
$$
 \begin{aligned}
    \limsup_R \mathbb E_{\mathcal B_s} K_a(w)&\le C_w,\\
    \limsup_R \mathbb E_{\mathcal B_s}
                    \widehat\mu_a\{L\le1/\lambda\}
                         &\le C_w/\lambda\qquad (\lambda\ge1).
 \end{aligned}                                                       \tag{3}
$$
第一项用[与场正交的两根轴 (2)](../continuation/weight/pole.md#与纵向场正交的两根轴)。把 $Q$ 移到两根空轴上，余图上旋转不改 $K_a$，平均全部场路得到原图加场下的这份矩，至多是初图零场矩。该矩有界用[可积纪录上的二荷](../continuation/weight/apply.md#系数及实际观测)。符号比较只用于三、四分量。即便只知道非负权单窗的高斯矩上界，也没有自动得到这个横向二荷的带场界。

对第二项，先由[余图估计 (1)](../continuation/hidden/flow.md#结论)知 $\mathbb E|V_a(U,U)-1|=O_J(\sqrt\tau)$，故可用未归一的 $\mu^a_{UU}$。由[读一条新桥的平均值](../continuation/link/response.md#读一条新桥的平均值)，交换新桥及场路的读序，再用两场亲和度，
$$
       \left\|\mathbb E_{\mathcal B_s}\mu^a_{UU}-\mu^0_{UU}\right\|_1
                                                =O_J(\sqrt\tau).
$$
这一步没有保留依赖 $a$ 的事件，只在不带端点筛选的短时间尾上使用。按 $\mathbf1_{\{L\le1/\lambda\}}\le e\,e^{-\lambda L}$ 和[零场衰减公式 (1)](../saturation/zero.md#宽纪录)，上极限至多是
$$
                     e\,\langle F,G_{\lambda w}F\rangle .
$$
这里 $F$ 为[主窗的连续极限](../continuation/weight/apply.md#主窗的收敛)。衰减公式由光滑窗传给主窗时，取非负光滑窗在固定紧集内作 $L^2$ 逼近，两条端腿各自的误差由不衰减的桥上用端差绝对值再作二点 Cauchy 控制。分片磁核的算子范数有界，故这项误差可任意小。有限偶周期对角列可先包含每个固定正整数 $\lambda$ 的这些零场读数，再用单调性处理任意实 $\lambda\ge1$。

在 $w$ 的支撑上令 $A=\sqrt w G\sqrt w$，它是有界非负自伴算子。预解式给
$$
       \sqrt w G_{\lambda w}\sqrt w
             =A(I+\alpha\lambda A)^{-1}\preceq(\alpha\lambda)^{-1} I .
$$
因为 $\sqrt w F=F$，这证明 (3)。不需要先识别整条轨迹的极限。

## 恢复未加权的端点对

在各份余图上选 $E=\{\kappa>M\}$，则 $(r\otimes r)(E)\le\gamma(E)/M$。在 $L>1/\lambda$ 时把事件质量用 $\lambda m(E)$ 上控，并用 (2)。所以
$$
 \gamma(E)\le\widehat\mu_a\{L\le1/\lambda\}
            +\lambda \sqrt{K_a(w)\gamma(E)/M}.
$$
用 $xy\le(x^2+y^2)/2$ 吸收一半 $\gamma(E)$，再取期望及上极限。由 (3)，所得上界是 $C(\lambda^{-1}+\lambda^2/M)$。先固定 $M$ 取 $\lambda=M^{1/3}$，即为 (1)。

同样地，对任意由余表选择的事件 $E$，只要 $(r\otimes r)(E)$ 依概率趋零，便有 $\mathbb E\gamma(E)\to0$。该结论允许保留任意已经完成的旧场路，不能直接将新桥上读到的一段前缀也归入旧场路。对新桥上的前缀，后段的两根端腿一般不再相同。
