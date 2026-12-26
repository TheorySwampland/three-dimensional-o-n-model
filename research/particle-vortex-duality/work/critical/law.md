# 单一质量的磁通二点决定完整弱律

**研究推导，待复核。** 在[变质量与长度的真磁通列](escape.md#结论)上，假设每个紧支光滑向量窗有
$$
 \lim_j E Z_j(h)^2=C(h,h)
       =a\int\frac{|p|^2}{|p|^2+m^2}
                      |\Pi_T(p)\widehat h(p)|^2\frac{d^3p}{(2\pi)^3},
                 \qquad 0\le a,m<\infty .                          \tag{1}
$$
则任意有限组读数在二阶 Wasserstein 距离下趋于协方差 $C$ 的中心高斯律。$m=0$ 给 Maxwell，$m>0$ 给 Proca。允许单位磁通的 $R_j^{-1}$ 重标，未给高于二阶的矩收敛。[固定次高斯常数的 Maxwell 判据](../current/boost.md)在相应前提下另有全部矩和整函数。

## 法向读数有确定的条件二阶矩

只须处理 $a>0$。取任意有限维弱聚点 $X$。由[有限总谱的方差传递](escape.md#结论)有 $E X\otimes X=C$，从而在 $L^2$ 测试上有连续延拓。它仍有平移混合，因为[统一分离界 (2)](escape.md#结论)可先对有界连续柱函数传极限，再作均方逼近。只需对每个固定紧支的可积函数与有界柱函数作远移混合，用一阶截断即可。

用 $L=-\Delta+m^2$。$X$ 满足[法向回归的 (1)](regression.md#外部的法向二次型)，取 $Q=\varnothing$。事实上 $L C$ 是局部算子，一枚 $Z_j(Lu)$ 与一切支持在某张分隔面另一侧的有界读数配对趋零。要得到一般互离的 $u,f$，将 $u$ 分到小网胞内，将 $f$ 去网格缝并分胞，余下按[两侧移动](escape.md#单一质量的情形)将 $u$ 单独分出。此时仅有一枚无界槽，其余因子是每胞模一的字符，故直接使用该处证明。移回后在极限律按 $L^2$ 撤去薄缝。

固定单位方向 $n$，写 $Z(v)=X(nv)$，$\partial_n=\partial_s$，$B=-\Delta_y$ 为二维横向算子，$A=\sqrt{B+m^2}$。由于[外部二次型 (2)](regression.md#外部的法向二次型)的系数是常数，将两槽一起移到远处并用混合，得
$$
     E[Z(Lu)Z(v)e^{iX(f)}]
           =a E[e^{iX(f)}]\int u B v
       \quad (\operatorname{supp}u\subset D_f).                    \tag{2}
$$
此处 $v$ 可任意紧支，先对 $u,v$ 同在局部小盒内使用平移即可识别微分算子。右边由 (1) 中法向分量的乘子 $a|p_y|^2/(p_s^2+|p_y|^2+m^2)$ 给出。

令 $\mathcal U$ 是开半空间 $s>0$，或开板 $0<s<2r$。令 $\mathscr E$ 是 $X$ 在外部开区域全部读数生成的完备代数。任意有限组外部紧支标号的共同补集无界分量含 $\mathcal U$。故由 (2)、一次回归和 Fourier 唯一性，对于内区光滑紧支 $u,v$ 有
$$
 E[Z(Lu)\mid\mathscr E]=0,\qquad
 E[Z(Lu)Z(Lv)\mid\mathscr E]=a\int u B L v .                      \tag{3}
$$
右端在零边界完成空间使用能量
$\|B^{1/2}\partial_s u\|_2^2+\|B^{1/2} A u\|_2^2$。因此可按此能量取闭包，$L$ 在全空间用零延拓取，包含边界分布。

## 法向时间片

对实横向 Schwartz 窗 $h$，置 $Y_s(h)=Z(\delta_s\otimes h)$。由[切片投影界](regression.md#逃逸场的外部零方差)和 (1) 可得
$$
     E Y_s(h)Y_u(k)
                = a\left(h,\frac{B e^{-|s-u|A}}{2A}k\right).        \tag{4}
$$
以下先取横向 Fourier 支撑在离原点的有界环带，故 $B,A$ 在该带有界且有界可逆。外部代数包含从外部逼近的边界片。给定 $s\le0$，在 (3) 取半空间 Dirichlet 核在时间 $r>0$ 的列乘 $h$，得到
$$
 \begin{aligned}
 E[Y_r(h)\mid\mathscr E]&=Y_0(e^{-rA}h),\\
 \operatorname{Var}(Y_r(h)\mid\mathscr E)
       &=V_r(h)=a\left(h,\frac{B(1-e^{-2rA})}{2A}h\right).
 \end{aligned}                                                      \tag{5}
$$
对板 $0<s<2r$ 的中点，给定两侧外部时有
$$
 \begin{aligned}
 E[Y_r(h)\mid\mathscr E]
    &=(Y_0+Y_{2r})((2\cosh(rA))^{-1}h),\\
 \operatorname{Var}(Y_r(h)\mid\mathscr E)
    &=a\left(h,\frac{B\tanh(rA)}{2A}h\right).
 \end{aligned}                                                      \tag{6}
$$
确实每个横向动量处令 $\omega=\sqrt{|p_y|^2+m^2}$，两核分别为
$$
 \frac{e^{-\omega|s-r|}-e^{-\omega(s+r)}}{2\omega},\qquad
 \frac{\sinh(\omega\min(s,2r-s))}{2\omega\cosh(\omega r)}
$$
于各自内部，$L$ 作用后边界项由核的内法向导数给出。对角值乘 $a B$ 给 (3) 的能量。使用横向 Schwartz 环带窗时，可在时间以零边界一阶范数逼近，再在横向以二阶范数截断，得到所需的光滑紧支内部逼近。

## 完整高斯律

现可直接使用[两次分割与条件特征函数](../diagonal/normal.md#短增量不能包含跳跃方差)的证明，说明其中的能量变化。令 $\Delta_1=Y_r(h)-Y_0(h)$、$\Delta_2=Y_{2r}(h)-Y_r(h)$、$D=\Delta_1+\Delta_2$。在固定频带有界窗集上，由 (4) 三者的方差均为 $O(r)$。由 (6) 条件化得
$$
       E[(\Delta_1-D/2)^2\mathbf1_{\{|D|>\eta\}}]=O_\eta(r^2),
$$
因为条件方差 $O(r)$，条件均值的二次范数为 $O(r^2)$。由 (5) 的反向时间式，
$E[\Delta_1^2\mathbf1_{\{|\Delta_2|>\eta/4\}}]=O_\eta(r^2)$。
故 $E[D^2\mathbf1_{\{|D|>\eta\}}]=O_\eta(r^2)$。普通增量与 $I=Y_r(h)-Y_0(e^{-rA}h)$ 只差二次范数 $O(r)$ 的项，对 $I$ 的相同尾界也成立。

以 $\mathscr F_s$ 表截至时间 $s$ 的过去代数。按 (5) 和上述尾估计，将 $e^{iI}$ 展开至二阶有
$$
        \big\|E[e^{iI}\mid\mathscr F_0]-e^{-V_r(h)/2}\big\|_1=o(r).
$$
在小增量上余项至多 $C\eta E I^2$，在大增量上用 $O_\eta(r^2)$，依次送 $r,\eta$。对固定 $t>0$ 将时间分成 $k$ 段，逐步以 $e^{-jtA/k}h$ 为窗，从后往前条件化，总误差 $k\,o(t/k)\to0$。得到
$$
 E[e^{iY_{s+t}(h)}\mid\mathscr F_s]
     =\exp\{iY_s(e^{-tA}h)-V_t(h)/2\} .
$$
送起始点至过去无穷给单片高斯性，再逐片回代得联合高斯性。用 (4) 去掉频带限制，时间 Riemann 和恢复每一固定方向的全部时空窗。

最后由[双副本不等式 (4)](../gauge/duplicate.md#扇区与源)，
$$
             D_j(h)=\log E e^{i Z_j(h)}+\tfrac12 E Z_j(h)^2
$$
非负凸。按 (1) 及特征函数下界，极限 $D$ 也非负凸，对单分量窗已为零。任一三分量测试按三枚单分量测试各乘三的平均分解，得 $D=0$。故整份协方差 (1) 已经唯一决定完整高斯弱律。
