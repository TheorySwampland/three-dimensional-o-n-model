# 一荷能隙平方根的耦合导数受荷二二点和控制

**研究稿，待复核。** 三维最近邻零场铁磁 XY，边权 $\exp[J_e\cos(\theta_x-\theta_y)]$。先在全格 $\beta_\chi$ 取自由穷竭，记 $z_x=e^{\mathrm i\theta_x}$，$K(x)=\langle z_x^2\bar z_0^2\rangle$，$\mathcal K_r=\sum_{|x|_\infty\le r}K(x)$。下文可取任一 $0<\tau<1/2$ 使
$$
                        \mathcal K_r\le C_0 r^{1-2\tau}.
$$
[荷二严格幂](chargedrop.md)给出一个固定的这样的数。常数可依赖 $C_0,\tau$ 和模型。

## 结论

横截面 $B_R=[-4R,4R]^2\cap\mathbb Z^2$，侧面自由。每步耦合表 $J$ 包括横边及通往下一层的时间边，按时间重复，各分量均在 $(0,\beta_\chi]$，横边在原传递核两层各计半权。$m(J)=E_1(J)$。对每个固定 $j_0>0$，在所有 $J_e\ge j_0$ 的坐标上有
$$
 \boxed{\quad
 \left(\sum_{e:J_e\ge j_0}|\partial_{J_e}\sqrt{m(J)}|^2\right)^{1/2}
       \le C_{j_0} R^{1/2-\tau}\log^C(2R).
 \quad}                                                               \tag{1}
$$
常数不依赖其余耦合的正下界。若所选坐标在运动中都保持 $J_e\ge j_0$，其余坐标固定，则 $\sqrt m$ 的变化也由右端乘耦合表的欧氏距离控制。若一开始 $m\le A/R$，因而允许改动欧氏距离 $c R^{-1+\tau}/\log^C(2R)$，仍有 $m\le C_A/R$。均匀减弱时这是逆温度幅度 $c R^{-2+\tau}/\log^C(2R)$。

还有全格推论。在 $\beta=\beta_\chi-t$ 取全格零场自由态，令
$$
 m_\infty(\beta)=\lim_{n\to\infty}-n^{-1}\log G_\beta(n e_1),
 \qquad G_\beta(x)=\langle z_x\bar z_0\rangle_{\beta,\mathrm{free}} .
$$
则充分小 $t>0$ 有
$$
 \boxed{\qquad
 m_\infty(\beta_\chi-t)\le C\,t^{1/(2-\tau)}\log^C(2/t).
 \qquad}                                                              \tag{2}
$$
无需预设指数存在。若规范方差下所有磁场子列的四点都满足 Wick 分解，则[荷二增长判据](chargecriterion.md)允许任意 $\tau<1/2$，所以对每个 $\delta>0$ 都有 $m_\infty(\beta_\chi-t)\lesssim_\delta t^{2/3-\delta}$。这里用的是荷二衰减，允许普通二点比荷二平方根大很多。

## 任意长度的细柱占用矩

在固定截面取 $u=(-N,o),v=(N,o)$，用[单份普通链](columnmoment.md)的步列律，从左端到右端，按柱中两点函数归一。$L_x$ 计所有访问，$\limsup_*$ 表示先令有限自由柱穷竭，再送 $N\to\infty$。固定 $n\ge1$，$h\ge0$ 支于 $[0,n-1]\times B_R$。有
$$
 \limsup_*
 \mathbb E_{uv}\left(\sum_x h_x L_x\right)^l
 \le (Cl)^{Cl}
       \left[D^l+e^{(n-1)m}\|h\|_1^2 D^{l-2}\right],\quad
 D=R^{1/2-\tau}\|h\|_2,\qquad l\ge2\text{ 整数}.                     \tag{3}
$$
先设 $D>0$。相较[长柱矩 (3)](columnmoment.md)只改两处。

第一，取出两枚普通端的配对后，若两腿配到标记 $x,y$，两个柱二点除以原柱二点的极限为
$a_{\bar x}a_{\bar y}\exp[m(t_y-t_x)]\le e^{(n-1)m}$，其中 $a_z=\langle\psi_1,z_z\psi_0\rangle$。首向量规范为单位范数，横向位置用上横线，时间用 $t$。抽配前后的柱耦合相同，所以不需要比较不同柱的指数衰减。异色切口、有源重数及普通配对均只需度数和耦合上界。

第二，余下的完整双荷各付 $(Cl)^C D$，不随柱段长度 $n$ 增大。事实上沿用[加权 Hardy 求和与任意阶矩](hardycharge.md)的最近邻图证明，记该文边权为 $W(x,y)$。同一全格权可用于此处的削弱图，且在所有半径 $s\ge1$，
$$
 \sum_{d=1}^{s} d^2 W(0,d e_1)^2\le C\mathcal K_s .
$$
权只依赖最大模距离。对 $d>16R$，从柱上一点看，距离恰为 $d$ 的柱内点至多 $C R^2$ 个。故即使在整根无限柱上也有
$$
 \sup_x\sum_y W(x,y)^2\lesssim
 \mathcal K_{16R}+\sum_{j\ge4}2^{-2j}\mathcal K_{2^{j+1}R}
 \lesssim R^{1-2\tau}.
$$
于是对最近邻图的入树逐叶作 Cauchy–Schwarz，圈用 Hilbert–Schmidt 范数，每个权 $h$ 的费用至多 $C D$。具体求和和带标号分组同所引证明。失去双荷的位置至多两处，各付 $\|h\|_1$，若只有一处用 $\|h\|_1D\le(\|h\|_1^2+D^2)/2$。这给出 (3)。

## 中性相减后的真正导数

在有限柱内单独改动边 $e=xy$ 的一个时间副本，$C_\Lambda$ 表归一化 Fourier 矩。由[能量比较 (1)、有界电荷移位 (3)](../embedding/energy.md)，
$$
 0\le \partial_{J_{xy}}\log G^\Lambda_{uv}
 \le \frac{C_\Lambda(x+y-u-v)}{2 G^\Lambda_{uv}}
 \le C_{j_0}\frac{C_\Lambda(2x-u-v)}{G^\Lambda_{uv}}
 \le C_{j_0}\mathbb E_{uv} L_x .
$$
中间一步只需所动边 $J_e\ge j_0$。最后用[单份流一访恒等式](../switch/visit/ordinary.md)。左边取上述两重极限恰为 $-\partial_{J_e}m$。为见此，把导数写成有源、无源的边余弦之差。固定边副本在两端之间，两侧长幂首投影后分别得到首态中的边插入。时间边即 $\lambda_i^{-1}\langle\psi_i,(\partial_{J_e} K_R)\psi_i\rangle$，横边在两相邻步的半权相加得到同一式，$i=1,0$。首值单重，这就是对沿时间重复的耦合求 $\partial_{J_e}\log\lambda_i$。这个相减在估计以前已经完成。

对所动边给任意非负权 $w_e$。在一层内每条横边选定一个端点，时间边取较早端，记 $b_y$ 为分配给横向点 $y$ 的权和。令 $h_{(j,y)}=b_y$，$0\le j<n$，其余为零。则 $\|h\|_2\le C\sqrt n\|w\|_2$。取
$$
              n=\lceil 1/m\rceil,\qquad l=\lceil 2+\log(2R)\rceil .
$$
按增边至原临界柱及[虚角平摊](landing.md)有 $m\ge c/R^2$。增边比较可由同点长柱二点的指数率直接得到。故 $n\le C R^2$，$(n-1)m\le1$ 且 $\|h\|_1^2/D^2\le C n R^2$。将上式对 $n$ 层副本累加，按 (3) 取 $l$ 次根，
$$
 n\sum_e w_e(-\partial_{J_e}m)
 \lesssim_{j_0} \limsup_*\mathbb E_{uv}\sum_x h_x L_x
 \le C\log^C(2R)\,R^{1/2-\tau}\sqrt n\|w\|_2.
$$
因为 $1/\sqrt n\le\sqrt m$，各负导数非负，取对偶即得 (1)。积分时用直线段即可。上式在将所有耦合共同变动时对任意 $j_0\le\beta\le\beta_\chi$ 成立。

## 高温侧全格质量

原临界柱有 $m(\beta_\chi)\le C\log(2R)/R$。直接取[自由盒反射下界 (1)](slide.md)的 $r=\lfloor R/C_0\rfloor$，所需立方盒置入自由柱。中央单层和至多 $C r^2$，故轴距 $r$ 的柱二点至少 $c r^{-3}$。又该二点至多 $e^{-rm}$，得到所言上界。由 (1) 和每层仅 $O(R^2)$ 类边，
$$
 m_R(\beta_\chi-t)\le C\left[
     \frac{\log(2R)}{R}+t^2 R^{3-2\tau}\log^{C}(2R)\right].
$$
全格 $m_\infty$ 的极限由二点超乘性存在。固定 $R$，增边再取轴向指数率得 $m_\infty(\beta)\le m_R(\beta)$。取 $R=\lceil t^{-1/(2-\tau)}\rceil$ 得 (2)。此处不交换柱极限与温度极限。临界性用于自由盒反射及荷二格点矩。一般有序相无此荷二和上界。

这给出只受荷二幂限制的温度窗口，未把一荷下界提高至 $c/R$。以 $E_q\le q^2 E_1$ 可传至每个固定荷的上界，但不能从一荷导数控制大荷共处的代价。
