# 固定截锥检验的正时间格点公式

**研究推导，待复核。** 沿用[固定向量](template.md)的 $\beta_\chi$ 自由 XY 复返样本。这里把 (3) 直接变成每个固定词的一列有号磁矩。所有系数可只按给定的数 $\alpha=2\Delta-1\in(0,1)$ 和所选磁词决定，无需从格点反演任何谱测度。还没有证明下文原格有号和消失。

## 测试向量只用正高度的点

用[固定测试 (1)](template.md#一个固定向量)给出的实变换反演 $\eta_\alpha$。在普通动量坐标 $E=q+p,\ \kappa=q-p,\ k$ 中，记
$$
            p=(E-\kappa)/2,\qquad m^2=E^2-\kappa^2-k^2 .
$$
存在仅依赖 $\alpha$ 的一列有限表
$$
           R_n(E,\kappa,k)=\sum_{j=1}^{J_n} c_{nj}
                   e^{-b_{nj}E}e^{i(\kappa x_{nj}+k y_{nj})},
            \qquad b_{nj}\in\mathbb Z_{>0},
                   \quad x_{nj},y_{nj}\in\mathbb Q,                    \tag{1}
$$
使 $R_n$ 在每个允许的实际一次空间中都趋于 $\eta_\alpha$。

事实上，固定 $m$ 的点腿 $\xi$ 在 $L^2(dp\,dk/p)$ 中的范数平方为 $\pi e^{-2m}$，由先积 $k$ 再积 $p$ 得出。结合[逐质量界 (6)](template.md#回到横移点)和实等距，$\eta_\alpha$ 是 $m>0$ 上取值于该 Hilbert 空间的连续函数，范数至多 $C_\alpha(1+m)^{-(1+\alpha)/2}$。先将 $m$ 截到 $[1/n,n]$，用在 $[1/(2n),2n]$ 内的光滑截断。再在该紧段按 Hilbert 范数一致逼近，取有限个光滑紧支于 $p>0,k\in\mathbb R$ 的向量，乘 $m$ 的光滑紧支系数，误差小于 $n^{-3}$。可用紧段的有限区间单位分解。所得普通动量函数 $U_n$ 连续紧支在开正锥内。[质量谱的两端上界](bessel.md#共同谱)和前述范数界给 $U_n\to\eta_\alpha$，逼近时只用已知的 $m$ 变量函数，不使用 $\rho$。

最后在闭正锥上一致逼近 $e^E U_n$，误差小于 $1/n$，仍用 (1) 的函数。它们的复线性包为自伴代数，在该局部紧空间上逐点不共同为零、分离点且在无穷远消失，故用 Stone–Weierstrass 即可。乘回 $e^{-E}$，绝对误差有可平方积分的上盖 $e^{-E}/n$。这给 (1)，表的选取允许任意满足上述精度的有理逼近。系数的绝对和可以增长。

## 有号和

按[位置与时间分开的字母](../modular/lattice.md#所需的一个实数)取
$$
               A_i=\int f_i(t)\phi^{d_i}(t,z_i)\,dt,
$$
其中 $f_i$ 实光滑紧支，$z_i\in\mathbb R^2$ 固定，整条涂抹线段紧含在 $F$。取词 $P=A_1\cdots A_l$ 的自伴部及反自伴部除以 $i$ 分别检验。利用时间涂抹的逐能带界及空间 Riemann 逼近，这些实组合张成所需的实闭包，见[两端热因子及点场](../modular/local.md#两端留白)。偶词由内部旋转已为零。

格距为 $a$，按原来的[磁场单位](../normalization.md)记格点分量为 $S_a^d$，所有物理空间点都取最近格点。固定表 $n$、固定整数 $m\ge2$，令 $\epsilon=(1+\log m)^{-1}$，$N_a=\lfloor\epsilon/a\rfloor$。这里 $m$ 只作逼近阶数。取[二项式 (2)](../modular/lattice.md#有限原格公式)中的 $b_{m,\tau}$，对给定词写 $t_{l+1}=0$，展开
$$
       \prod_{i=1}^l u_i b_{m,t_{i+1}-t_i}(u_i)
                           =\sum_{\mathbf r} C_\mathbf r(\mathbf t)
                                                       \mathbf u^\mathbf r .
$$
所有 $r_i\ge1$。令 $k_1=0,\ k_{i+1}=k_i+r_iN_a$。在每条单项词上取
$$
 \begin{aligned}
   V_{a,m,n}(P)
   &=\sum_{\mathbf r,j} c_{nj}
        \left(\int C_\mathbf r(\mathbf t)
                      \prod_{i=1}^l f_i(t_i)\,d\mathbf t\right)\\
   &\hspace{4mm}\cdot
     \mathbb E\!\left[
       \left(\prod_{i=1}^l S_a^{d_i}(a k_i,z_i)\right)
       S_a^1\!\left(a k_{l+1}+a\lfloor b_{nj}/a\rfloor,
                                           (x_{nj},y_{nj})\right)\right] .
 \end{aligned}                                                       \tag{2}
$$
再按所需的自伴组合复线性相加，记该组合为 $P_{\rm sa}$。特别地，其中含反向词时要将字母按反次序展开。只要对每个这样的固定读数有
$$
           \boxed{\quad \lim_{n\to\infty}\lim_{m\to\infty}
                  \lim_{a\downarrow0}\Re V_{a,m,n}(P_{\rm sa})=0 ,
                     \quad}                                          \tag{3}
$$
就得到本样本的二点精确纯幂及全部磁矩共形。只需奇阶词与一根固定颜色的末腿，(2) 的每项为普通偶阶磁矩。

## 三次极限

固定外层两参数，先沿所给磁场列取格距极限。各项有严格正欧氏间隔，用[分离核的收敛](../../ward/flux/chart.md)得到将 $u_i=e^{-\epsilon H}$ 代入多项式的期望，末端再乘额外热幂 $e^{-b_{nj}H}$。与[正时间链的二项误差](../modular/lattice.md#为什么外层极限存在)相同，每个间隙留下 $u_i^{1/4}$ 给左右字母，用 $u_i^{1/2}$ 控制振荡替换误差。只需热因子的固定次幂上界，此处由[严格两端指数](../modular/axis.md#时间轴谱)和[点场图界](../modular/local.md#两端留白)得到，任意稍大于 $\Delta$ 而小于一的短距指数即可。固定词长及 $n$ 下，$m^{-1/2}$ 胜过所有 $\epsilon^{-1}$ 的固定次幂。涂抹后再去掉热留白，得到 $\langle\Omega,P_{\rm sa} R_n\rangle$，$R_n$ 按点场热制备向量理解。

由自伴性这等于 $\langle P_{\rm sa}\Omega,R_n\rangle$，最后用 (1) 的范数收敛即得[固定向量检验 (3)](template.md#一个固定向量)。这里的有限表不含逆转移和模对数。不同逼近阶数的格距无需同速收敛，(3) 没有主张对系数取绝对值后仍能估计。
