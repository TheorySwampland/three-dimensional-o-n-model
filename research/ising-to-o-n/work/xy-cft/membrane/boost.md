# 旋转与对称型的交换

**条件定理，研究推导待复核。** 取[反射空间的对称型](reflection.md)的三维自由 XY、$\beta_\chi$、W、U，使用[单差的交错式](crossing.md)。用法向和切向之间的欧氏旋转与 $Q$ 作一次交换，可以读出切向特殊共形的等时作用。余项精确为同一枚单差一次泛函乘坐标。

## 平移和旋转都可微的测试

用 $x=(x_1,x_2)$ 表切向坐标，$z$ 为法向。取有正时间余量的光滑紧支**体窗**磁词，各腿支撑所在的高度区间严格互离，加上常数，记其反射向量的实线性包为 $\mathscr S$。每枚体窗可水平切片，这批向量由正侧磁词的平移连续性和体窗逼近在反射空间中稠密。本文只用这批体窗和常数。

令 $L_i$ 表 $(x,z)\mapsto(z e_i,-x_i)$ 所示向量场的欧氏旋转导数，$\partial_i$ 表切向第 $i$ 轴的平移导数。各导数按主动移动场读取位置定义，转移到窗上时取负散度。$L_i$ 在反射内积下对称，$\partial_i,\mathsf D$ 反对称，且
$$
                    [L_i,H]=-\partial_i .
$$
确实旋转反射后角度变号，同时旋转保持场律。将正侧多移 $s$ 后再作旋转，速度比先旋转再平移多 $s e_i$，故 $L_iP_s=P_s L_i+sP_s\partial_i$。这里 $H,L_i,\mathsf D$ 作用在体窗上都只产生同类测试。

记 $M_a$ 为零面磁迹乘法，$a$ 为双色切向窗，令
$$
               h=|x|^2,\qquad b=x_i a,\qquad c=h a .
$$
由切向平移、伸缩及上述旋转的几何不变性，
$$
 \begin{aligned}
        [\partial_i,M_a]&=-M_{\partial_i a},\\
        [\mathsf D,M_a]&=M_{(\Delta-2)a-x\cdot\nabla a},\\
        [L_i,M_a]&=[H,M_b].
 \end{aligned}                                                       \tag{1}
$$
都在两个体窗测试间作型配对。对称型的交换记号为
$\langle [L_i,M_a] f,g\rangle=\langle M_a f,L_i g\rangle-\langle L_i f,M_a g\rangle$，$H$ 同理。末式按[等时磁乘子 (2)](reflection.md#等时磁乘子)的几何计算，在中央腿上用 $-x_i$ 作为法向速度，由于总旋转导数为零即得。

## 共同正时间截断

对两个体窗测试定义反对称型
$$
                  T_i(f,g)=Q(f,L_i g)-Q(L_i f,g).
$$
要读 $T_i(M_a f,g)-T_i(f,M_a g)$ 时，式中有两项含 $L_i M_a$。其中的法向速度只在**两个出现处之和**取极限。明确令
$$
   J_s(b,f)=\frac{P_s M_b P_{-s}f-M_b f}{s}.
$$
$P_{-s}$ 只用在仍有正时间余量的测试上。$J_s$ 即把磁腿移高 $s$ 而保持其余腿原位的差商。用 $M_a L_i f-J_s(b,f)$ 代替 $L_i M_a f$，得到下式定义的交换差
$$
 \begin{aligned}
   \mathcal T_{i,s}(a;f,g)
      ={}& Q(M_a f,L_i g)-Q(f,M_a L_i g)\\
          &+Q(L_i f,M_a g)-Q(M_a L_i f,g)\\
          &+Q(J_s(b,f),g)+Q(f,J_s(b,g)).
 \end{aligned}
$$
则
$$
 \boxed{\quad
  \lim_{s\downarrow0}\mathcal T_{i,s}(a;f,g)
       =\langle M_{k_i a} f,g\rangle-\ell(fg,x_i a),\qquad
  k_i a=(2\Delta-4)x_i a
                  -2x_i\,x\cdot\nabla a+|x|^2\partial_i a .
       \quad}                                                       \tag{2}
$$
$k_i$ 正是切向特殊共形速度 $2x_i x-|x|^2 e_i$ 及磁权 $2\Delta x_i$ 在二维窗上的微分。$\ell$ 是[单差跨越 (2)](crossing.md#结论)中的一次泛函。所有 $Q$ 的使用都有至少一个正时距的槽。并未把 $T_i$ 预设为闭算子，亦没有逐一要求 $Q(J_s(b,f),g)$ 等收敛。

## 两个时间二次项抵消

用 $Q$ 的[乘子公式](reflection.md#等时磁乘子)，$\mathcal T_{i,s}$ 的前两行恰为
$$
           \langle [L_i,[H,M_c]] f,g\rangle
                    =\langle M_{\partial_i c} f,g\rangle+\mathcal R,
$$
其中
$$
       \mathcal R=\langle M_{h b} H^2 f,g\rangle
                     -2\langle M_{h b} Hf,Hg\rangle
                     +\langle M_{h b} f,H^2g\rangle .
$$
右式直接把 $L_i,H$ 在体窗槽内交换一次，再用 (1) 中的旋转关系。因为 $x_i c=hb$，两次 $H$ 交换所得系数正是 $h b$。写成嵌套交换只用于表示这四项型配对。

对最后一行用[时间端点 (5)](endpoint.md#对称型向量的分数正则)。对任一体窗 $g$，$q_{P_s g}=q_g-s q_{Hg}+O_{L^{1+\beta}}(s^2)$，由各腿光滑核和[实际向量表示](vector.md#结论)可在支撑保持互离时逐核积分。故
$$
 \begin{aligned}
 Q(J_s(b,f),g)
    ={}&s^{-1} B_s(M_b f,g)
        +Q(M_b Hf,g)-Q(M_b f,Hg)\\
       &-2\langle M_b f,\mathsf Dg\rangle+o(1).
 \end{aligned}                                                       \tag{3}
$$
核实符号。由对称性把 $P_s$ 移到 $q_g$ 上，此时
$$
          P_s q_g = k_s(g)+q_{P_s g}
                                -2sP_s\mathsf Dg+s^2 H P_sg .
$$
$P_{-s} f=f+sHf+O(s^2)$ 在所有固定高阶成立，因其代表由体窗平移，投影为收缩。$k_s(g)$ 的 $1+\beta$ 阶范数由[单侧界 (1)](endpoint.md#一个整面端点)趋零，故它乘 $M_b(P_{-s} f-f)$ 再除以 $s$ 仍趋零。其余项展开即为 (3)。

将 (3) 与交换 $f,g$ 后的式子相加。两项 $B_s$ 之和除以 $s$ 正为 $-C_s^{(1)}(f,g;M_b)/s$，趋于 $-\ell(fg,b)$。四项 $Q$ 由乘子公式合并为 $-\mathcal R$。两项伸缩由 (1) 合为 $2\langle M_{(\Delta-2)b-x\cdot\nabla b}f,g\rangle$。最后用
$$
          \partial_i c+2(\Delta-2)b-2x\cdot\nabla b=k_i a
$$
得 (2)。依所用误差界，极限的差至多 $C_\epsilon s^{1/2-\epsilon}$。

## 由法向型读单迹交换

将同一截断用于[法向无穷小型 (4)](reflection.md#正时间传播)，可直接定义
$$
        \mathcal D_s(a;f,g)
           =s^{-1}\{B_s(f,M_a g)-B_s(M_a f,g)\}.
$$
由 (2) 及单差跨越，得到
$$
       \lim_{s\downarrow0}
          \big(\mathcal T_{i,s}(a;f,g)+\mathcal D_s(x_i a;f,g)\big)
                                  =\langle M_{k_i a} f,g\rangle .
$$
这是带坐标系数的两种形式交换之间的精确约束。要由此断言切向特殊共形协变，仍须处置 $\ell$ 及传播过程中的反对称型。公式本身没有对未平移的磁迹作 $H$ 的强微分。
