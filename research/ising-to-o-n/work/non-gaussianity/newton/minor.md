# 三、四分量的两点行列式只损一次

**研究推导，待复核。** 有限无场铁磁球面图，$N=3,4$，允许不等的预定半径。记 $z=X+\mathrm iY$，$X,Y$ 是两根正交坐标，$G_{ab}=\langle z_a\bar z_b\rangle$。四枚标签允许重合。有
$$
   \boxed{\qquad
   |G_{ac}G_{bd}-G_{ad}G_{bc}|\le
                  H_{ab|cd}:=\langle z_a z_b\bar z_c\bar z_d\rangle .
            \qquad}                                                 \tag{1}
$$
任意四枚非负窗同样成立，取格点版加权求和并用三角不等式即可。与[一般分量的平方根三角式](../../large-charge/labelexchange.md#三角不等式)相比，两个相近乘积的差可以直接留下。

## 三个分组的真腿 Gram 阵

设 $p=(+,+,-,-),\ q=(+,-,+,-),\ r=(+,-,-,+)$，按 $a,b,c,d$ 排列。对荷数为 $0,\pm1$ 的标号列 $u$，记 $F(u)$ 为正标签取 $z$、负标签取 $\bar z$、零标签略去的矩。先在标号上做和差，最后才把标签放回各自格点。则
$$
       M_{ij}=F((i+j)/2)F((i-j)/2),\qquad i,j\in\{p,q,r\},
       \qquad M\succeq0.                                          \tag{2}
$$

说明[排序符号与真矩版](../../xy-cft/endpoint/angle.md#不损失外腿的真矩版)在这里的用法。对两份独立样本，在每点先给定两份平面半径的无序对。两份的有序半径写作 $c_x(1+u_x\tau_x),c_x(1-u_x\tau_x)$，$0\le u_x\le1$，$\tau_x$ 是先验独立的等概符号。两角按半径次序取 $\alpha-\delta,\alpha+\delta$，指数展开后，每项的平面角因子是 $R(\alpha)R(\delta)$，其中 $R$ 为实函数。交换两份余块次序，积分掉余块后的系数都是符号单项式的非负组合，详见[两份振幅的计算](../../xy-cft/endpoint/angle.md#将两份振幅排序)。这里只在余块维数为一或二时用该符号。

给标号 $l$ 记其位置为 $x_l$，取 $v_l=(p_l,q_l,r_l)^{\mathsf T}$。取相位
$\exp(\mathrm i\sum_l i_l\alpha_{x_l}-\mathrm i\sum_l j_l\delta_{x_l})$，则第一份带 $(i+j)/2$，第二份带 $(i-j)/2$。每枚标号还须逐元乘入
$$
               c_{x_l}\big(\mathbf1\mathbf1^{\mathsf T}
                         +u_{x_l}\tau_{x_l}v_lv_l^{\mathsf T}\big).
$$
各系数矩阵的逐元积仍半正定。角积分给一个向量乘其共轭转置，再平均全部符号只留下偶幂项，得到 (2)。同点出现多枚标签时它们各自乘入一份矩阵，符号共用。

## 两条正交桥

用实轴 $X'=\sqrt2 X, Y'=\sqrt2 Y$，定义
$$
        P_{ab;cd}=\langle X'_aX'_b Y'_cY'_d\rangle .
$$
按内部正交不变性展开四阶矩，或用实配对，可得
$$
    H_{ab|cd}=P_{ac;bd}+P_{ad;bc},\qquad
                       P_{ab;cd}\le G_{ab}G_{cd}.                   \tag{3}
$$
为证不等号，把两根实轴分别置于二维块与余下的 $N-2$ 维块。给定各点的二维块半径后，两份读数条件独立，条件均值分别逐点不减和不增。半径律有格条件，由[两个平面比较](../../../../phase-diagram/work/disorder/charge.md#两个平面比较)，故协方差非正。零半径可取极限。

用 $e_p,e_q,e_r$ 实现 (2)。因 $M_{qr}=G_{ab}G_{cd}$，有
$$
       \|e_q-e_r\|^2
        =H_{ac|bd}+H_{ad|bc}-2G_{ab}G_{cd}
        =H_{ab|cd}+2(P_{ab;cd}-G_{ab}G_{cd})
        \le \|e_p\|^2 .
$$
于是 $|(e_p,e_q-e_r)|\le H_{ab|cd}$，即 (1)。这里用的是互换分组的差，只在同一份二次型内相减。对更高分量，(2) 的证明及 (3) 的协方差符号均未在这里取得。

保留差向量的准确范数还有一项真实键的推论。记 $A=G_{ab}G_{cd}-P_{ab;cd}$，$H=H_{ab|cd}$，$D=G_{ac}G_{bd}-G_{ad}G_{bc}$。则
$$
                 0\le 2A\le H,\qquad D^2\le H(H-2A).
$$
对不同的 $a,b$，令 $J_{ab}$ 为指数中实际自旋点积 $s_a\cdot s_b$ 的系数。在 $G_{cd}$ 用 $X'_cX'_d$ 读数，点积拆成一根同轴、$N-1$ 根正交轴，即有 $2\partial_{J_{ab}}G_{cd}=H-NA$。因此
$$
  \frac{N D^2}{4H}-\frac{N-2}{4}H
                         \le\partial_{J_{ab}}G_{cd}\le H/2 .
$$
当 $H=0$ 时把商取零。特别 $|D|>\sqrt{1-2/N}\,H$ 的边上导数严格为正。零耦合处取右导数。此处不需要同一图上的其余边也有这个严格符号。

对 $N>4$，给定前四轴以外的所有分量，令 $T_{ac}$ 为此时有实际半径的条件 $G_{ac}$。条件四分量图仍为零场铁磁，故有
$$
 \begin{aligned}
   \mathbb E|T_{ac}T_{bd}-T_{ad}T_{bc}|&\le H_{ab|cd},\\
   |G_{ac}G_{bd}-G_{ad}G_{bc}|
     &\le H_{ab|cd}+
        |\operatorname{Cov}(T_{ac},T_{bd})-
                     \operatorname{Cov}(T_{ad},T_{bc})| .
 \end{aligned}
$$
第二行只对第一行去掉绝对值再拆均值。因而若要推广，足以把两份振幅协方差的**差**控到 $O(H_{ab|cd})$，不需各自有符号。固定半径时的行列式界本身没有控制这个差。

## 跨距

在[固定远腿的有向传递](directed.md#同一张表上的传递)上，对 $0,i,W,j$ 用 (1)，得
$$
      A(i,j)\ge
        \left| G(i,j)-G(0,j)G(i,W)/G(0,W)\right|.
$$
因此该文长步 (1) 的 $2^{-2m}$ 可换成 $2^{-m}$。对[厚壳起步](relay.md#厚壳起步也可走长步)中任意方向的 $i$，同样只需把极限
$-v\cdot\nabla G_*-\omega_* G_*$
的绝对值在末壳至少半数点上平均。解析性给正的统一下界，用引文中的同一约分即得一次损失。

沿用[跨距估计](relay.md#结论)的三维最近邻、零场、周期磁化率端点、该温度的偶周期热力学极限和两端假设。若自身方差定标的所有子列极限有磁四点 Wick 式，记为 W，则
$$
    \boxed{\qquad
         q_s/q_r\gtrsim_\epsilon (r/s)^\epsilon(k_s/k_r)^{1/2},
         \quad b_s/b_r\gtrsim_\epsilon
                    (s/r)^{1/2-\epsilon}(g_s/g_r)^{3/2}.
           \qquad}                                                 \tag{4}
$$
确实引文 (5) 中 $2T$ 换成 $T$，继续用该文 W 下的步长和预算即可。对[普通磁纪录](magnetic.md#纪录转换) $X_h/X_R\lesssim(h/R)^\alpha$，只需 $2/3<\alpha\le2$，二荷纪录可以取任意
$$
                    4-3\alpha/2<\nu<3 .
$$
只在最大化 $r^\nu b_r$ 处代 (4)，用 $g_r/g_R\lesssim(R/r)^{3-\alpha}$ 即得。因此 $p\ge3x/2-1$，$x>5/3$ 即保证有可积二荷纪录。这里允许中间出现纯接触尺度。
