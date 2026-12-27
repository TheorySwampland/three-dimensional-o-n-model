# 同时在两端加一根或两根近腿

**研究推导，待复核。** 三维最近邻零场单位球面，固定有限 $N\ge3$，取偶周期磁化率端点先热力学极限的周期态 $\pi$。沿用[反射转向](turn.md)中的 $g_r,b_r,k_r$，不假设 W。本页不要求两块振幅 FKG。

## 两尺度上界

设 $r$ 是固定常数、$3/2<\rho<3$ 的二荷纪录。对任意整数 $s\ge r$，
$$
       \boxed{\qquad
             k_s \lesssim k_{1\vee\lfloor c r\rfloor}
                      \frac rs \left(\frac{b_s}{b_r}\right)^{4/3}.
                \qquad}                                           \tag{1}
$$
$c>0$ 充分小。特别若 $k_l\lesssim(s/l)^\sigma k_s$ 在 $1\le l\le s$ 成立，且 $1<\sigma<5$，则 $s$ 自动满足指数小于三的二荷纪录条件，允许增大常数。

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

用[一枚标签的交换](../../xy-cft/endpoint/groups.md#只指定一枚时)于 $D_\varnothing$ 和 $F_I$，$I$ 非空。冻结 $X^2Y^2$，指定把额外的 $X$ 从前者移到后者。若同时移交 $Y$，两表乘积变为 $H D_I$。否则从第二表返回一枚 $V_i$。此时两表的乘积是
$$
      \pi[X^2Y^3 V_i]\,
      \pi\left[X^3Y^2 U_i
                    \prod_{l\in I\setminus\{i\}}U_l V_l\right]
             \le \sqrt{H D_{\{i\}}}
                         \sqrt{D_I F_{I\setminus\{i\}}}.
$$
最后两个因子都用同一张中面的反射 Cauchy。故依次取一枚和两枚，
$$
          k_s L\lesssim H P,\qquad
          k_s b_r^2\lesssim k_s F_J\lesssim (H+\sqrt{H L}) P .
$$
若 $L\le H$，因 $H\le b_r^2$ 已比 (1) 更强。否则消去 $L$ 得 $(k_s/P)^{3/2}\lesssim H/b_r^2$，即 (1)。

最后取 $\max\{3/2,3(\sigma-1)/4\}<\rho<3$，$r$ 为使 $l^\rho b_l$ 在 $l\le s$ 的二进半径中最大的一个。因此 $r$ 是这份纪录。在 (1) 代入 $k_l$ 的假设得
$$
               b_r/b_s\lesssim (s/r)^{3(\sigma-1)/4}.
$$
按 $r$ 的选取和轴向单调，$b_l/b_s\lesssim (s/l)^\rho$ 对全部 $1\le l\le s$ 成立。
