# 类空锥外的交织已经足以约束真空流阈值

**条件定理，研究推导待复核。** 取[磁荷一粒子的质量单位表示](../radial/representation.md#结论)及[类空锥外的等价性](../radial/cone.md#结论)的共同极限。荷 $b\ne0$ 单腿质量为一，$j^\mu$ 为真实单位磁通的实时间流。**极限表示**不要求局部带荷点场，也不用割面形状因子。固定物理尺度的点场论证见[正质量的有限删除](flux.md#删除任意有限个正质量)。

## 结论

记 $\sigma$ 为共同极限的[真空单流质量测度](../radial/cone.md#真空低频读数不能消失)。对每个有限集 $D\subset(0,\infty)$，
$$
       \boxed{\qquad\inf(\operatorname{supp}\sigma\setminus D)\le2.\qquad} \tag{1}
$$
故每个 $[0,2+\epsilon]$ 内有无穷多个支撑点，后一句用了中性正隙。未证明绝对连续性。

## 在锥中取得矩阵元

记空间坐标 $(x,y)$，$0<a<1$ 后选。取
$$
   C_a=\bigcup_{s>0}\{\,|t|+|(x,y)-(s,0)|<as\,\},\qquad E_a=C_a'.
$$
用 $j_0,j_b$ 区分两份表示，上标 $0$ 表时间分量。令 $U_a:\mathcal H_b\to\mathcal H_0$ 在 $E_a$ 内交织局部流酉群。取非零光滑紧动量单腿波包 $\Psi$，动量支在零的小邻域。由局部循环性，可在 $C_a$ 内某有界双锥选有界真空流代数元素 $A$，使
$$
                  B=A^*U_a,\qquad(\Omega,B\Psi)\ne0 .
$$
确实局部酉群用有限差商及共同能量域给出所有局部多项式真空向量，由正能管域唯一性这些向量的复张成稠密。$B$ 仍在 $E_a$ 内交织。定义温和分布
$$
      T(f)=(j_0^0(\bar f)\Omega,B\Psi)-(B^*\Omega,j_b^0(f)\Psi).
$$
内积对第二个变量线性。在 $E_a$ 内对实测试的酉群交织式在 $\Omega,\Psi$ 两侧求导，得 $T$ 在该开集为零。未假设 $B\Psi$ 为光滑能量向量。

假设 (1) 失败，取 $2<d<\inf(\operatorname{supp}\sigma\setminus D)$。置
$$
       T_D=\prod_{m\in D}\big(1+
              (\partial_t^2-\partial_x^2-\partial_y^2)/m^2\big)T .
$$
第一项的 Fourier 支撑只剩 $\omega\ge d$，因任一局部频动量带的真空端是向量谱测度，壳上无横向导数。第二项的频动量是 $\Psi$ 的谱点减去带荷空间的谱点。选 $1<c<d/2$，取波包足够小使 $p^0+|p_y|\le c$，则按[两种排序](../thermal/commutator.md#把引理用于局部电流)，在 $e^{i\omega t-ik_x x-ik_y y}$ 约定下
$$
       \widehat{T_D}=0\quad\text{于}\quad c-|k_y|<\omega<d .        \tag{2}
$$
此空带**不限制 $k_x$**，波包和空带可在确定开度之前选择。

## 先在锥轴上作紧支平均

取任意 $\zeta\in C_c^\infty((-L,L))$，定义 $S(t,y)=\langle T_D(t,\cdot,y),\zeta\rangle$。由 (2) 有同一频率空带，轴动量的 Schwartz 因子可先作有限截止。另一方面，
$$
           \operatorname{supp}S\subset\{\,|y|\le v|t|+avL\,\},
                       \qquad v=(1-a)^{-1}.
$$
确实不在 $E_a$ 时可在闭包意义下找到 $s\ge0$ 使 $|(x,y)-(s,0)|\le|t|+as$。若 $|x|\le L$，则 $s\le v(|t|+L)$，代入即得。换坐标 $Y=y/v$，其 Fourier 变量记 $k$，支撑及空带变为
$$
                 |Y|\le |t|+aL,\qquad c-(1-a)|k|<\omega<d .        \tag{3}
$$
第一式是位置支撑，第二式是频谱消失区。

取 $c<c'<u<d'/2<d/2$ 及 $0<\delta<d'-2u$。取 $K$ 足够大使
$$
                    K^2+(u+\delta)^2<(K+u-c')^2 .
$$
**现在**取足够小的 $a$，使 $aK<c'-c$。动量空间中由 $(c'-K,\pm K)$ 至 $(d',0)$ 的两条线段均为类时线段，沿途 $\omega+|k|\ge c'$，故它们在 (3) 第二式中仍有正余量。

应用[扩维波方程及两条有限线段](../thermal/commutator.md#两条长线段)于 $(t,Y)$。先在二维频率中以该页 Gevrey 核作任意充分窄的卷积，位置上乘其 Fourier 逆和 $\cos(z\sqrt{t^2-Y^2})$。在 (3) 第一式上，后者至多有 $e^{C_{z,aL}\sqrt{1+|t|}}$ 的增长，故卷积后仍能在 $(\omega,k,z)$ 使用普通波方程。两线段上全部初值和导数为零，故两份开双锥内为零。在 $\omega=u$ 的截面，它们覆盖 $k^2+z^2\le(u+\delta)^2$，由上述 $K$ 不等式及 $u+\delta<d'-u$ 即得。有限传播使波在原点的一个开邻域为零。撤去卷积后，$\widehat S$ 在同一小邻域消失。邻域只依赖 $c,d$ 及固定开度，**不随 $L,\zeta$ 缩小**；$aL$ 只进入每次固定支撑的乘子增长常数。由 $\zeta$ 任意及张量积测试稠密性，$\widehat{T_D}$ 在 $(\omega,k_y)$ 近零、$k_x$ 任意时为零。特别含全动量原点的邻域。

## 读回单腿总荷

取实光滑紧支 $g,h$ 满足 $\int g=1$，$h$ 在原点邻域为一。置
$$
         f_l(t,\mathbf x)=l^{-\theta}g(t/l^\theta)h(\mathbf x/l),
                                \qquad 0<\theta<1 .
$$
其 Fourier 变换在任意固定零邻域外的光滑截断部分，所有固定 Schwartz 半范数按任意幂趋零，故 $T_D(f_l)\to0$。另一方面，微分多项式移到测试上，零频取值仍为一，得
$$
                  T_D(f_l)\longrightarrow -b(\Omega,B\Psi)\ne0 .
$$
为说明这个极限，在[单壳扩大荷的线性强极限 (3)](../radial/representation.md#扩大局部荷)证明中先只保留原点附近的固定光滑频率切口。其余部分即使乘固定多项式仍是快速下降的误差。主项从紧波包只打到同一质量面，其弹性核连续，空间动量差作 $l$ 倍换元后，时间及空间转移均趋零。故多项式可用有界支配换成一。真空端因有中性隙而趋零。这个推理没有把空间积分看成锥局域交换子的紧支积分。两种结论矛盾，证明 (1)。
