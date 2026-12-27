# 同时在两端加一根或两根近腿

**研究推导，待复核。** 三维最近邻零场单位球面，固定有限 $N\ge3$，取偶周期磁化率端点先热力学极限的周期态 $\pi$。沿用[反射转向](turn.md)中的 $g_r,b_r,k_r$，不假设 W。本页不要求两块振幅 FKG。

## 两尺度上界

设 $r$ 是固定常数、$3/2<\rho<3$ 的二荷纪录。对任意整数 $s\ge r$，
$$
       \boxed{\qquad
             k_s \lesssim k_{1\vee\lfloor c r\rfloor}
                      \frac rs \left(\frac{b_s}{b_r}\right)^2.
                \qquad}                                           \tag{1}
$$
$c>0$ 充分小。特别若 $k_l\lesssim(s/l)^\sigma k_s$ 在 $1\le l\le s$ 成立，且 $1<\sigma<7$，则 $s$ 自动满足任意 $\max\{3/2,(\sigma-1)/2\}<\rho<3$ 的二荷纪录条件，允许增大常数。

## 反射平方

取 $x=0,\ y=s e_1$，$\theta$ 关于中面反射，$X=z_x,\ Y=\bar z_y$。在 $x$ 一侧取 $p_i=x+r e_i$，$i=2,3$，写 $U_i=\bar z_{p_i}/\sqrt{g_r},\ V_i=\overline U_i\circ\theta$。只须考虑 $s\ge C r$，$C$ 充分大，同距时由轴向单调和固定倍数比较即可。置
$$
 \begin{aligned}
       F_I&=\pi[X^2Y^2\prod_{i\in I}U_i V_i],&
       D_I&=\pi[X^3Y^3\prod_{i\in I}U_i V_i],\\
       H&=F_\varnothing=b_s^2,&
       L&=\max_{i=2,3} F_{\{i\}},\qquad J=\{2,3\}.
 \end{aligned}
$$
这些量都是配反射共轭的平方范数。有
$$
                 F_J\gtrsim b_r^2,\qquad
          D_{\{i\}}+D_J\lesssim P:=
                            k_{1\vee\lfloor c r\rfloor}\frac rs .    \tag{2}
$$

第一式直接在反射空间对常数作 Cauchy。由[两团下界 (1)](../onset/pin.md#结论)，$\pi[X^2 U_2 U_3]\gtrsim b_r$，并可按有限路径正性纳入有界 $r$。第二式的局部词 $X^3\prod_{i\in I} U_i$ 净荷非零，取实虚部，在各六面距中心 $10r$ 处的反射范数至多 $C\sqrt{k_{1\vee\lfloor c r\rfloor}}$。确实其平方只含一对镜像三荷和二枚或四枚普通腿，[三点转向 (4)](turn.md#一枚三荷一枚二荷和一枚普通腿)及该页末节的两枚镜像三荷加普通腿适用于全分量。这里只用一对镜像二荷作正分母，不需 (3) 的多对版。有界 $r$ 直接用通常二范数。在[六面传播 (1)](../../continuity/prediction.md#结论)中取远镜距 $s/2$，即得第二式。若为半整数面，可先用较近的整面，余下一步正转移是收缩。

## 两次移交同一根

取 $I\subset J$ 及 $i\in J\setminus I$，写 $I'=I\cup\{i\}$。用[一枚标签的交换](../../xy-cft/endpoint/groups.md#只指定一枚时)于 $D_I$ 和 $F_{I'}$。冻结共同背景
$$
                       H_I=X^2Y^2\prod_{l\in I}U_lV_l .
$$
指定把额外的 $X$ 从前者移到后者。若同时移交 $Y$，两表乘积变为 $F_I D_{I'}$。否则从第二表返回 $V_i$，两表乘积至多仍为同一个量，因为
$$
             \pi[H_I Y V_i]\,\pi[H_I X U_i]
                            \le F_I D_{I'}
$$
正是同一张中面的反射 Cauchy。故由[四标签三角 (1)](../../large-charge/labelexchange.md#三角不等式)得
$$
                       D_I F_{I'}\le 4 F_I D_{I'} .                \tag{3}
$$
第一步取空集添加编号二，第二步保留编号二再添加编号三。消去两步中严格正的 $F_{\{2\}}$，即
$$
                  k_s F_J\le 16 b_s^2 D_J .
$$
结合 (2) 得 (1)。关键是第二次仍在左边保留第一对近腿；直接把 $D_\varnothing$ 与 $F_J$ 交换只能得到较弱的 $4/3$ 次幂。

最后取 $\max\{3/2,(\sigma-1)/2\}<\rho<3$，$r$ 为使 $l^\rho b_l$ 在 $l\le s$ 的二进半径中最大的一个。因此 $r$ 是这份纪录。在 (1) 代入 $k_l$ 的假设得
$$
               b_r/b_s\lesssim (s/r)^{(\sigma-1)/2}.
$$
按 $r$ 的选取和轴向单调，$b_l/b_s\lesssim (s/l)^\rho$ 对全部 $1\le l\le s$ 成立。

## 一般的镜像背景

(3) 只用到 $H_I$ 是一侧平面纯荷标签词和它的反射共轭的乘积。允许一侧有正有负，允许同址，允许窗口。因而若 $n\ge1$，以 $\|P\|_\theta^2=\pi[P\cdot(\bar P\circ\theta)]$，有
$$
  \frac{\|X P\|_\theta^2}{\|P\|_\theta^2}
      \le 4^n\,\frac{\|X P U_1\cdots U_n\|_\theta^2}
                       {\|P U_1\cdots U_n\|_\theta^2},
$$
其中 $P$ 为一侧的标签词，$X$ 为同侧一枚正荷，所有 $U_i$ 为同侧负荷，分母非零。有限反射铁磁图上也成立。这一比较没有改动一侧的半径或把局部两枚异号标签消掉。
