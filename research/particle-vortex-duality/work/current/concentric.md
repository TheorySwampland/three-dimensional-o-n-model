# 同心球面点阵读出整条磁密度代价

**研究定理，推导待复核。** 原齐次 GG 真实磁通，单位 $2\pi$。取[点阵散度定理](transport.md#结论)的周期、格距、长波次序和 $D_t$。写
$$
           a_t(s)=A(t,s e_0),\qquad c_e=e/(2\pi).
$$
$a_t$ 偶、有限、凸，$a_t(s)\ge s^2/(2c_e^2)$。[物理压强的旋转性](large.md#恒源压强的旋转)给 $A(t,v)=a_t(|v|)$。不需要取极限前的格模型在球面反射下为正。

## 径向散度

给任意旋转不变的紧支中性符号测度 $f$，总变差有面积增长。记 $q(r)=f(B(0,r))$，$n(x)=x/|x|$。则
$$
 \boxed{\qquad
      D_t(f)=4\pi\int_0^\infty r^2
                      a_t\left(\frac{q(r)}{4\pi r^2}\right)\,dr .
   \qquad}                                                        \tag{1}
$$
唯一极小场为真实的 Coulomb 场
$$
            u_f(x)=\frac{q(|x|)}{4\pi|x|^2}n(x).
$$
这包括 $a_t$ 在零点有尖点或在某段可能线性的情形。故在归一带荷律中，$Y$ 偏离 $u_f$ 的任一强分布邻域均有严格正的体积阶代价，所有有限光滑窗的联合矩趋于该场的读数乘积。

确实 $u_f$ 有界、紧支，由径向分部积分可验 $\operatorname{div}u_f=f$，且它是梯度场。记 $w=v-u_f$。若 $v\in L^2$ 有同一散度，则散度零给出
$$
                 r^2\int_{\mathbb S^2} w(r\omega)\cdot\omega\,d\omega=0
$$
对几乎处处的 $r>0$，因为在开半轴上该式左端为常数，非零常数违反原点附近的平方可积性。$a_t$ 在正半轴严格递增，由凸性、$a_t(0)=0$ 和正二次下界即可。故
$$
     \fint_{\mathbb S^2}a_t(|v|)\,d\omega
       \ge \fint_{\mathbb S^2}a_t(v\cdot\omega)\,d\omega
       \ge a_t(q(r)/(4\pi r^2)).
$$
总费用取等要求第一步取等，于是 $w(r\omega)$ 平行于 $\omega$。以分离变量径向和角向测试再用一次 $\operatorname{div}w=0$，即 $r^2 w(r\omega)\cdot\omega$ 与 $r$ 无关，仍由球心的平方可积性必为零。这证明 (1) 与唯一性。指数集中由好率及唯一性，联合矩传递由[未归一高斯尾](array.md#闭集上界)与已知的 $D_t(f)<\infty$。

## 同一张内表，只改变外半径

令 $\sigma_r$ 为半径 $r$ 球面上的均匀**概率**测度。取 $b>0$，$0<r<R$，$f=b(\sigma_r-\sigma_R)$。物理半径约为 $Lr$ 的薄层放 $\lfloor bL^2\rfloor$ 枚正单位荷，半径约为 $LR$ 的薄层放同数负单位荷。
由[单位荷分配](transport.md#只用单位荷实现任意面积增长极限)，各薄层物理厚度可为固定常数。确实最小立方若不碰对应球面，累加质量不增，就无须放置该符号的点。两张表分开舍入，可对所有待比较的外半径保持相同内表。用 $Z_{r,R}^{(b,L)}$ 记原始的带荷配分，不含逐点乘子。则对 $R_2>R_1>r$，
$$
 \boxed{\quad
   \lim -L^{-3}\log\frac{Z_{r,R_2}^{(b,L)}}{Z_{r,R_1}^{(b,L)}}
     =4\pi\int_{R_1}^{R_2} s^2
                      a_t\left(\frac{b}{4\pi s^2}\right)\,ds .
 \quad}                                                            \tag{2}
$$
严格地说，有限周期中两份分子用同一真空，先送体积。若先去格距，取同一列的定标后两份正极限再相除，亦即原比值的极限。此处不要求带荷点表的联合核唯一。对 $R_2$ 的普通导数除以 $4\pi R_2^2$，给 $a_t(b/(4\pi R_2^2))$。这是先取长波后的导数，没有微分原格点位置。甚至只需一张固定 $b$ 和全体半径，按 $r<R_1<R_2$ 选择即可。

因此，(2) 的全部数值决定三向 $A,G$、恒源平台和[任意面积增长点阵](transport.md#结论)的费用与磁通大偏差。反向由 $G$ 唯一决定 (2)。这一决定关系也可用固定一个开圆环域及其上全体平滑切向轮廓的真空长波压强作入口，将轮廓依次逼近一片环上的常数即可，见[圆环公式](large.md#恒源压强的旋转)。

## 远壳的两种读数

固定 $b$，用 $K_b(R,\lambda)$ 表 (2) 取 $R_1=R,\ R_2=\lambda R$ 的值，$\lambda>1$。由[零密度的两个比值](dilution.md#结论)中所用的 $a_t$ 渐近，
$$
   \lim_{R\to\infty}\frac{K_b(R,\lambda)}{R}
       =b h_*(t)(\lambda-1),\qquad
   \lim_{R\to\infty} R K_b(R,\lambda)
       =\frac{b^2(1-\lambda^{-1})}{8\pi c_e^2 w_{t+}} .              \tag{3}
$$
后一式允许正无穷。

以下给一个检验中间幂的充要条件，尤其适合比较临界三次压强。固定两个倍率 $\lambda_1,\lambda_2>1$，对数之比为无理数。对任意 $0<a<\infty$，以下等价。

1. $a_t(s)\sim a\,s^{3/2}$，$s\downarrow0$。
2. $G(t,H)\sim 4|H|^3/(27a^2)$，$|H|\downarrow0$。
3. 对单个 $b>0$，两份 $K_b(R,\lambda_i)$ 在 $R\to\infty$ 时均有有限极限，且第一份极限为 $a b^{3/2}\log\lambda_1/\sqrt{4\pi}$。

满足时对每个正 $b$ 和 $\lambda>1$ 均有
$$
              \lim_{R\to\infty} K_b(R,\lambda)
                    =\frac{a b^{3/2}}{\sqrt{4\pi}}\log\lambda .      \tag{4}
$$
此时 $h_*=w_{t+}=0$。尚未证明存在满足这些条件的质量。

前两项由一维凸共轭互推。两种假设都使另一边在零点附近的最优变量趋零，由有限性、凸性以及严格正的小正数值，下限外不可能取到最优。用两份常数稍改的幂函数夹住，在小区间求共轭即可。第一项代入 (2) 得 (4)。

反过来，记 $\Lambda_i=\log\lambda_i$。用定向积分定义 $K_b(R,e^s)$ 于所有实 $s$。区间相加说明极限在整数生成群 $\mathbb Z\Lambda_1+\mathbb Z\Lambda_2$ 上存在、可加，而且不减。稠密群上的不减可加函数必为线性，系数由 $\Lambda_1$ 定出，再用单调性夹逼到全部实 $s$。令 $z=b/(4\pi R^2)$。在 $[R,\lambda R]$ 上被积的 $a_t$ 至多为 $a_t(z)$，在 $[R/\lambda,R]$ 上至少为 $a_t(z)$。故
$$
 \frac{3 K_b(R,\lambda)}{4\pi R^3(\lambda^3-1)}
            \le a_t(z)
            \le\frac{3 K_b(R/\lambda,\lambda)}{4\pi R^3(1-\lambda^{-3})}.
$$
除以 $z^{3/2}$，先送 $R\to\infty$，再送 $\lambda\downarrow1$，得第一项。
