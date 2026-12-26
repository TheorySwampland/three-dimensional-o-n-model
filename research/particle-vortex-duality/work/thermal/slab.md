# 用远处的流移动一整个欧氏磁块的电荷

**原格推导，待复核。** 仍取[原格交换子](discrete.md)的自由 XY，$0<b\le\beta_\chi$，$H$ 为格步能量。本页左端压在固定格步能带，右端取真空。可以让内块有时间厚度，允许块的上确界非常大。这里不需要柱曲率界。

设 $F$ 为有界角函数，支于时间 $[0,W]$ 和空间 $[-W,W]^2$，$1\le W\le S^{1/3}$，整数 $S$ 足够大。整体角同时加 $s$ 时 $F$ 乘 $e^{iqs}$。记 $D_F$ 为在整层转移的 $W$ 步中读 $F$ 的核，$\|D_F\|\le\|F\|_\infty$，反射向量为 $D_F\Omega$。可把 $F$ 整体向后移动并把新的空白计入 $W$，也可在其末端补空白。取 $\chi$ 实光滑紧支，在半径二的空间方块中为一，令 $\chi_x=\chi(x/S)$，用[截断荷 (1)](discrete.md#结论与谱约定) $Q=Q_{\chi,S}$。选偶实 Gevrey 二阶的 $\phi$，支在 $(-1,1)$ 内且在零附近为一。存在固定 $\lambda,c,c'>0$，有
$$
 \boxed{\quad
   \big\|P_\lambda\big(
       \alpha_t(Q_\phi)D_F\Omega-q D_F\Omega
                      -D_F e^{WH}\alpha_t(Q_\phi)\Omega\big)\big\|
                   \le C e^{-c'\sqrt S}\|F\|_\infty ,
                           \qquad |t|\le c S .
       \quad}                                                       \tag{1}
$$
$\alpha_t$ 是格步实时间群。右端的 $e^{WH}$ 只在 $P_2$ 上取值。该因子不可省略，它补偿了欧氏磁块的真实时间厚度。用光滑时间平均后可同时控制这项和真空尾。

## 包含块内各层的 Ward 式

记 $B,C,D$ 如[当层恒等式 (4)–(6)](discrete.md#当层的精确恒等式)。$C_r$ 是 $C$ 平移到第 $r$ 层。对整个时间段从 $0$ 到 $W$ 积分分部，全部内时间键抵消；在每层保留空间梯度。故
$$
            iq D_F=T^{-1} B D_F-D_F B T^{-1}
                                          +\sum_{r=0}^{W}D_{F C_r}
$$
在两端有限能带成立。仍可先对角函数平滑后取强极限。代入 $D=T^{-1}B+C/2=B T^{-1}-C/2$，给出
$$
           (-iD)D_F-D_F(-iD)
                   =q D_F+i\sum_{r=0}^{W}\gamma_r D_{F C_r},
            \quad \gamma_0=\gamma_W=1/2,\quad
                          \gamma_r=1\ (0<r<W).                     \tag{2}
$$
特别 $D_{F C_0}=C D_F$、$D_{F C_W}=D_F C$。记
$$
         m_{t,w}(\omega)=\frac i2
                 (e^{(it+w)\omega}\phi(\omega)-1)\coth(\omega/2).
$$
按[单侧谱运算 (7)](discrete.md#只剩远处的梯度流)，(1) 左边范数内的向量等于
$$
   P_\lambda\left[
      (m_{t,0}(\operatorname{ad}_H)C) D_F
                 -D_F m_{t,W}(H) C
                 +i\sum_{r=0}^{W}\gamma_r D_{F C_r}\right]\Omega.   \tag{3}
$$
第二项只需真空输入，故能量差即为输出能量。将 (3) 第一项与第二项分别作为左端能量减中心能量 $z$ 的函数和中心能量本身的函数，令 $z$ 在零附近取值时用解析芽，恰有
$$
 \begin{aligned}
       m_{t,0}(z)-e^{-Wz}m_{t,W}(z)
           &=\tfrac i2(e^{-Wz}-1)\coth(z/2)\\
           &=-i\sum_{r=0}^{W}\gamma_r e^{-rz}.
 \end{aligned}                                                       \tag{4}
$$
此式是块内梯度项与两侧位移系数的精确相消。

## 带时间厚度的多项式逼近

取 $m=\lfloor\kappa S\rfloor$，$\kappa>0$ 为稍后固定的小数。按[两侧谱逼近](discrete.md#只剩远处的梯度流)，把 $m_{t,0}(\log x),m_{t,W}(-\log x)$ 分别在 $[0,e^{r_0}]$ 上换成次数 $\le3m$ 的多项式 $P(x),P'(x)$，这里上撇仅为区分两份多项式。取 $|t|\le cS$，$c$ 相对 $\kappa$ 足够小。系数绝对值和各至多 $C^m$，在一处精确匹配至 $l=\lfloor c_1m\rfloor$ 阶，函数及一阶导数误差均至多
$$
                          C\exp[C W-c_2\sqrt m].
$$
$W\le S^{1/3}$，因此可用 $C e^{-c_3\sqrt S}$ 支付。说明新误差。用[Gevrey 截断的非驻相估计](../../../ising-to-o-n/work/ising-iii/band.md)，在余弦参数上对 $m$ 以上频率积分分部 $O(\sqrt m)$ 次。额外振幅 $e^{W\omega}$ 只在 $|\omega|\le1$ 的紧带需要，在稍大复邻域有 $e^{C W}$ 上界，因而所有阶导数至多 $e^{C W}C^{j+1}j!$。零处的商仍用从零到一的指数积分，外付 $O(1+|t|+W)$。Gevrey 二阶的分部代价只多 $e^{C W}$ 和固定多项式。Taylor 拼接时的局部芽也只多同一因子。单侧谱误差由[一次参数积分](discrete.md#只剩远处的梯度流)控制，选 $\lambda<r_0$。在第二项直接用谱定理。

## 把所有移位放在同一张解析图

逐条展开 $C$，暂把其中一枚远处空间键的流写作 $J$，其支撑距 $F$ 至少 $S$。取整数 $L=S$，先在 (3) 左端放 $T^L$ 而不放 $P_\lambda$。这里只对已替换的**多项式部分**加留白，谱误差留在单侧估计中。以 $F$ 的时间起点为零，用 $u$ 指 $J$ 的插入时间，正负平移统一成如下向量，
$$
 \begin{array}{ll}
      T^{L-h} J T^h D_F\Omega,         & u=-h,\ h\ge0,\\
      T^L D_{F J_u}\Omega,              & 0\le u\le W,\\
      T^L D_F T^h J\Omega,              & u=W+h,\ h\ge0 .
 \end{array}
$$
第一排的系数为 $[x^h]P$，第三排为 $-[x^h]P'$，中间用 $i\gamma_u$，端点的多项相加。按 (4)，系数对 $e^{-uz}$ 的和在 $z=0$ 有 $l+1$ 阶零点，所以消去全部次数不超过 $l$ 的 $u$ 多项式。

取该线性组合的范数平方。固定反射侧的一项，另侧只移动 $J$。四件为 $F$ 及其反射、$J$ 及其反射，中心两两相隔固定倍的 $S$，允许支撑直径 $O(S^{1/3})$，故[分离块解析图 (1)](../../../ising-to-o-n/work/ward/flux/chart.md#结论)给 $|u|\le c_4 S$ 的一致有界复盘和格点 $O(e^{-c_5 S})$ 误差，上界另乘 $\|F\|_\infty^2$。这包含 $J$ 与 $F$ 正好在同一时间的全部项。由 Cauchy 余项和系数和，范数平方至多
$$
           C\|F\|_\infty^2 C_0^m
              \left[e^{-c_5 S}
                +\left(\frac{W+3m}{c_4 S}\right)^{l+1}\right].
$$
先取 $\kappa$ 足够小得 $C\|F\|_\infty^2 e^{-c_6 S}$。按空间梯度系数一范数 $O_\chi(S)$ 求和。用 $P_\lambda$ 撤去 $T^L$ 只付 $e^{\lambda L}$，对 $\lambda$ 充分小仍指数下降。补回已估计的单侧谱误差，证明 (1)。此步用真空输入的四块 Gram，因而无需对大厚度块假设张量积展开或算子核的秩界。
