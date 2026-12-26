# 只要求半径超过观察长度的真实复相位

**研究推导，待复核。** 沿[一倍相关长度的参数与磁单位](magnetic.md)，允许所有重叠。以下无需事先假设流窗有界、存在临界柱曲率或已有电荷的连续律。比较的是整份真实磁通特征函数，作用量仍为标准齐次单点四次势。

## 结论

$M=M(c)$，$m_-\le R M\le m_+$，$c\ge c_0>0$。设 $v\ge C_0/M$，$C_0$ 足够大，$\lambda v^2\ge L_0$。令
$$
   Z_v(q;h)=[q;e^{i(h,X)}]_v ,\qquad
   Z_c^{\rm V}(q;h)=[q;e^{i(h,N)}]_c^{\rm V},
$$
$\phi$ 为相应真空特征函数。荷表和非负磁权 $w\le C_j(R^3 X_R)^{-j}$ 按[磁窗规定](magnetic.md#盒单位与热导数)，$h$ 是任一支在 $Q_{CR}$ 的实边表。每个热力学聚点有
$$
\boxed{\begin{aligned}
      0\le\phi_c^{\rm V}(h)-\phi_v(h)
         &\le C v^{-2}(M^{-2}+\|T^\mathsf T h\|_2^2),\\
      \sum w\,| Z_v(q;h)-Z_c^{\rm V}(q;h) |
         &\le C_j v^{-1}(M^{-1}+\|T^\mathsf T h\|_2).
\end{aligned}}                                                     \tag{1}
$$
求和中的 $h$ 可以对每份荷表单独选取，以最大旋度范数代入。线积分 $h_e=\int_{e/R} H$ 满足 $\|T^\mathsf T h\|_2^2=O_H(R^{-1})$，由小方圈 Stokes 公式。因此 $v/R\to\infty$ 即可比较实际净流的所有固定幅度相位及任意固定阶磁窗。外加任意大的梯度只改变确定的单位荷相位。

**证明。** 在[真流冻结夹逼 (1)](bracket.md#记号与结论)中取 $\delta=C_1/v^2$，$U\preceq uTT^\mathsf T/(2\pi^2)$，$D=I-U/c$。则
$$
 \begin{aligned}
   0\le\phi_c^{\rm V}(h)-\phi_v(h)
     &\le |\phi_c^{\rm V}(h)-\phi_{c+\delta}^{\rm V}(h)|
          +\sqrt{c+\delta}\,\|(I-D)h\|_2+\tfrac12(h,Uh).
 \end{aligned}
$$
右侧第二项用冻结高斯支配和 $|e^{is}-e^{it}|\le |s-t|$，第三项用 $0\le\phi\le1$。$\|(I-D)h\|_2\le C v^{-2}\|T^\mathsf T h\|_2$。第一项由[局部温度总变差](energy.md#结论)至多 $C\delta M^{-2}$，此项完全不付 $h$ 大小。极限的 $D h$ 可按 $\ell^2$ 一致逼近为有限支撑表后再取周期耗尽。

写 $z_v,z_c$ 为两份荷表总质量。由[混合正核的相位式 (4)](bracket.md#保留带荷实相位)，
$$
 |Z_v(q;h)-Z_c^{\rm V}(q;h)|^2
       \le2 z_v\big(z_v-z_c+z_c(\phi_c^{\rm V}(h)-\phi_v(h))\big).
$$
第一项求和用[磁窗上误差 (5)](magnetic.md#把矩阵夹逼用于带荷总质量)，$z_c\le1$，$\sum w z_v\le C_j$。再用 Cauchy–Schwarz 即得第二行。

## 单表读数与极限

任一单独荷表可直接使用
$$
   \frac{|Z_v(q;h)-Z_c^{\rm V}(q;h)|}{z_v}
       \le C\left(\sqrt{1-z_c/z_v}
                         +v^{-1}(M^{-1}+\|T^\mathsf T h\|_2)\right).
$$
这只要求该表的总质量相对误差另有控制。固定数目真点单极若相隔 $O(R)$，较强的[多项式半径与无倾斜比较](tilt.md#结论)可直接给这种相对精度。

对 $q=0$，若沿所选的 $c_R$ 和 $R$ 有任意一侧的有限组真实线积分弱极限，另一侧有相同的弱极限。对每个非负磁窗乘积按所给外荷积分得到有限正测度时也一样，允许各个磁窗与流窗重叠。用的是每个固定实系数向量的特征函数比较及零点总质量。带号磁窗先逐项分解。这里的联合读数是一表一表的磁通正测度，未定义自旋角与流的同一经典联合概率；(1) 本身也不把任意高阶流矩传入弱极限。
