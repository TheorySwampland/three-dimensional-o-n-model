# 双矢量核在静止壳上的常数

**研究推导，待复核。** 接[阈值对数项](pair-log.md)的符号。$\mu=\sqrt{8\kappa}>1$，$m=m_J$，$\mathcal T$ 为带有序槽范数的对称二阶平面张量。写 $\mathcal T_0$ 为无迹部分，$s_*=I_2/\sqrt2$ 为单位迹方向。下文所有总平面动量均为零，$z$ 指总能量，$B_{ij}$ 为[已去掉相对权的真实基本块](pair-coordinate.md#真实偶探针的共同分母)，$p$ 指双键槽，$U_e,V_e$ 为[对数项两端 (2)](pair-log.md#阈值处的秩三项)。

## 结论

若 $\mu\ne 2$，则[有限三阶行列式 (4)](pair-log.md#在阈值附近消去站槽)中
$$
 \boxed{\quad
  C_e(0) S=\frac{e^2}{8\pi}
       \left(\frac{\operatorname{Tr}S}{\mu^2-4} I_2
                              +\frac{2}{\mu^2} S\right)
                             +O(e^4)\|S\| .
      \quad}                                                       \tag{1}
$$
若 $\mu=2$，在 $z=2m$，令 $\beta_d=b(2d)b(-2d)$，
$b(x)=(\exp x-1)/x$，$b(0)=1$。则
$$
 \begin{split}
 H_+(0,i d z)&=\frac{4d^2}{\beta_d}(2-z)+O((2-z)^2)
                                      \quad(z\text{ 近 }2),\\
 V_e^\mathsf T B_{p+}&=
              -\frac{e d}{\sqrt{4\pi}\,b(-2d)}s_*+O(e^3),\\
 B_{+p}U_e&=
              -\frac{e d}{\sqrt{4\pi}\,b(2d)}s_*^\mathsf T+O(e^3),\\
 \left.(V_e^\mathsf T B_{pp} U_e)\right|_{\mathcal T_0,\mathcal T_0}
                &=\frac{e^2}{4\pi\mu^2}I_{\mathcal T_0}+O(e^4).
 \end{split}                                                       \tag{2}
$$
$\mathcal T_0,\mathcal T_0$ 表两端都投影到无迹部分。以上 $e$ 为物理电荷。

## 双槽的二次项

先省略相对权，两端与 (2) 所用的 $U_e,V_e$ 收缩时，$w$ 与 $w^{-1}$ 恰好消去。按[辅助参数四阶展开](triple.md#取四阶的自能)与[双线消去的系数阶数](pair-kernel.md#系数阶数)，$B_{p+}$ 的一次项为 $-U_3/\sqrt2$，$B_{pp}$ 的二次项为
$$
 \frac12\big(V-U_3(\cdot,\cdot,\circ)\,
                             C_+\,U_3(\circ,\cdot,\cdot)\big).      \tag{3}
$$
第二项按**两个既定双槽之间**收缩，$V$ 为[三种配对的四次顶点](triple.md#要分开的系数)。确实三次均值导数只留 $-U_3$，四次的二阶系数按[高斯平移 (6)](cubic.md#在图估计内另取一个小参数阶数)为 $V$。奇腿的 $J-I$ 从二次开始。$B=A-A U A+\cdots$ 的第二项在双槽间只减去一份站线。改用[实际标签的线性变换](pair-coordinate.md#检查只出现一条慢线的差额)不改变该系数，因为低阶项只占高斯均值槽，$R_\pm$ 的均值至均值块为零。奇偶各自余项在 (1) 所需的长度价格下为 $O(e^3)$ 和 $O(e^4)$。这些界也可在固定较小带内取固定次总频率导数。式 (3) 在实动量先算，再把被减去的那一项直接在 $V$ 中消掉，故去掉相对权后按总能量延拓到二附近仍有效。

若 $\mu\ne2$，则在[消去站槽后的 $K$](pair-log.md#在阈值附近消去站槽)中，用 $H_+^{-1}=C_+$ 代 $h^{-1}$ 的误差为 $O(e^4)$。这正好把 (3) 所减的配对补回，在二附近的 $C_+$ 只须读其解析延拓值，即使 $\mu<2$ 也无妨。因此 (1) 只需把 $V/2$ 用[自由端值 (3)](pair-log.md#阈值处的秩三项)收缩。其它误差含 $K R K$ 或多一份 $O(e^2)$ 的留数与能量位移，均为 $O(e^4)$。对 $\mu=2$，(3) 保留原来减去一份的形式。

## 四个外腿同时上壳

令 $L=5^N,\ \epsilon=d/L$，$a_\epsilon=2\epsilon^{-1}\operatorname{arsinh}(\epsilon/2)$。令 $Z_i^\pm$ 为物理细方向中仅有第 $i$ 个空间键分量、值为 $\exp(\pm a_\epsilon s)$ 的波。用[物理到标签的线性映射](../gauge/label.md#局部坐标) $P$，令 $v_i^\pm=P Z_i^\pm$。则在每一粗层上，
$$
      v_i^\pm=\sqrt d\, b_\epsilon(\pm a_\epsilon)
                            e^{\pm a_\epsilon s}e_i,
 \qquad b_\epsilon(t)=L^{-1}\sum_{n=0}^{L-1} e^{t\epsilon n}.
$$
$s$ 在左式取所属粗层原点时间，$b_\epsilon(\pm a_\epsilon)\to b(\pm d)$。两正两负相乘时总频率为零，以下值都按**每个粗时空点**计。

[粗细四次式 (3)](cut.md#粗细四次式)可在这些增长波处按亚纯恒等式使用。给出理由。固定 $N$ 取热力学极限，先把四个时间频率取实且和为零，按平面波读标签端的 $v$，相应粗源为 $a=H_-v$，物理响应 $G P^\mathsf T H_-v$。这时恒等式可由环面网格动量取极限。固定粗周期下的细变量有每胞有限个分量；各项为有限维平移不变核的 Fourier 运算，物理逆为有限维矩阵的有理函数，标签块平均及所有 $N_j$ 为有限作用距离。故 (3) 的粗细两侧都可按频率亚纯延拓，$U_j$ 的相应形式由[粗细三阶式](../gauge/label.md#粗细三阶恒等式)和该四次式本身给出。这里说每胞有限是先固定 $N$，不要求界独立于细度。

在轴上把各频率移到 $\mp i d a_\epsilon$ 时，横向 $H_-$ 消失，$G P^\mathsf T H_-v_i^\pm$ 有可去极限 $Z_i^\pm$。确实 $G$ 只有零折回像的指定横向波有简单极点，其余像与针变量均消失，而再施 $P$ 恒等于 $v_i^\pm$，从而确定系数。裸站线在两正或两负总能量处也有有限延拓值，因为
$$
             4\epsilon^{-2}\sinh^2(\epsilon a_\epsilon)=4+\epsilon^2
$$
对充分细格不等于固定的 $\mu^2$，包括 $\mu=2$。于是全部外源乘 $N_j$ 的项都为零。在剩余物理式中，仅用[裸三阶系数](../gauge/label.md#物理高斯核)，一份收缩内的两键必须同方向，每个顶点每站给 $2e\epsilon^3$，纯时间波在空间键两个端点值相等。物理站线在总能量零时给 $1/\mu^2$，在 $2a_\epsilon$ 时给 $1/(\mu^2-4-\epsilon^2)$。纯四键来自余弦，按[四次细项](cut.md#三份矢量波的端值)为 $O_d(e^2\epsilon^2)$。于是
$$
 \begin{split}
 V(v_i^+,v_j^+,v_k^-,v_l^-)
       =4e^2d^3
           \left(\frac{\delta_{ij}\delta_{kl}}{\mu^2-4-\epsilon^2}
                    +\frac{\delta_{ik}\delta_{jl}+\delta_{il}\delta_{jk}}
                           {\mu^2}\right)+O_d(e^2\epsilon^2).
 \end{split}                                                       \tag{4}
$$
因 $L^3\epsilon^3=d^3$，右边正是每一粗点的值。强调整个 $V$ 的延拓在 $\mu=2$ 时不取普通极限。

## 端值和归一

在真实符号 $V_e^\mathsf T B_{pp} U_e$ 中以 $z=2$ 和自由端值计算二次系数。按[相对坐标的 Fourier 相位](pair-coordinate.md#真实偶探针的共同分母)，左边两槽是时间指数 $+1$，右边两槽是 $-1$。$z=2$ 处的连续系数可用有限层 $z=2a_\epsilon$ 的 (3) 取极限，因未补站线的核在更宽带有统一解析界。非共振的 $K$ 同理。由 (2) 对应的对数项归一，(4) 要乘
$$
                \frac{d}{4\pi}\cdot\frac1{4d^4}\cdot\frac12 .
$$
第一项为双线对数系数，第二项来自四个 $1/(\sqrt2 d)$，最后为双槽对称归一。$\mu\ne2$ 时直接得 (1)。

若 $\mu=2$，按[裸站块公式](neutral.md#偶源的图)，
$$
                    H_+(0,i d\,2a_\epsilon)=O_d(\epsilon^2).
$$
在该点令 $\zeta^\mp$ 为系数一、时间指数 $\mp 2a_\epsilon$ 的粗站波，源为 $H_+\zeta^\mp$。物理响应在每胞内只有相应的主像站波保留，振幅趋于 $1/(\sqrt d b(\mp2d))$。具体由 $P G P^\mathsf T H_+\zeta^\mp=\zeta^\mp$，主像以外的输出总和为 $O_d(\epsilon^2)$，因为所有非零折回项之和有共同界，见[裸核的解析带](coarse.md#键块的逆在更宽带中解析)。读取两份纯空间键波的径向顶点时，只需物理站主像，非零倒格频率在每胞的空间时间求和中精确为零。针变量不参加三次作用。

在[三阶式 (2)](../gauge/label.md#粗细三阶恒等式)中还须估计 $H_+\zeta^\mp$ 乘 $N_2(Z_i^\pm,Z_j^\pm)$ 的项。每粗点后者的站值为 $O_d(e)$，因为局部映射中的二阶实部最多为
$$
         C_d\sqrt L\,(\sqrt\epsilon/e)(e\epsilon)^2 L^2 .
$$
这里块内的线积分长度至多 $C L$，一阶相位均值为零。因而
$$
 U_3(v_i^\pm,v_j^\pm,\zeta^\mp)
       =\left(\frac{2e d^3}{\sqrt d\,b(\mp2d)}+o_N(e)\right)
                                   \delta_{ij}+O_d(e\epsilon^2).
$$
对无迹方向，(3) 减去的站线项在两端均有 $O_d(e\epsilon^2)$，中间 $C_+$ 至多 $O_d(\epsilon^{-2})$，故趋零。(4) 的第一项在此也精确消失，余下两项给 (2) 的最后一式。对一份双槽和一份站槽，用 $-U_3/\sqrt2$ 并乘 $\sqrt{d/(4\pi)}/(2d^2)$，得到 (2) 的两个非对角式。最后 $H_+$ 展开来自连续极限 $C_+(0,i d z)$ 的主项 $b(dz)b(-dz)/(d^2(4-z^2))$，其余项解析。由此完成 (2)。
