# 交替插入的最大奇异值与低能带求和

取有限连通自由截面 $B$，正时间边耦合、正边连通的铁磁横向耦合，均按时间重复。用[主文](proof.md)的真实传递核，写
$$
 P=K/\lambda_0,\qquad H=-\log P,\qquad
 A_f=\sum_{x\in B} f_x z_x,\qquad z_x=e^{i\omega_x}.
$$
$\psi_0$ 为单位真空首向量。记 $\mathcal H_j$ 为整体荷 $j$ 的空间，$\Pi_E$ 为 $H$ 在闭区间 $[0,E]$ 的**全部**谱投影。对于非零实权 $f_x\ge0$，设
$$
 g_f(t)=\langle A_f\psi_0,P^t A_f\psi_0\rangle,\quad
 D=P^{L/2}A_fP^{L/2},\quad
 h_j=\|D|_{\mathcal H_j}\| ,
$$
其中 $L$ 为正偶数。$D$ 从荷 $j$ 映到 $j+1$。下文证明
$$
 \boxed{\begin{gathered}
 h_j=h_{-1-j},\qquad h_j^2\ge h_{j-1}h_{j+1},\\
 g_f(L)\ \le\ \|D\|^2=h_0^2
        \ \le\ 2\sum_{k=0}^\infty g_f((2k+1)L).
 \end{gathered}}                                                         \tag{1}
$$
即使插入前后都不限于各荷首态，零荷和一荷之间仍可取得最大的奇异值。右端只读真空的非零时间差。

特别地，对任意单位向量 $v\in\operatorname{Ran}\Pi_E$ 和 $\operatorname{Ran}\Pi_F$ 内任意正交单位族 $(u_i)$，
$$
 \boxed{\displaystyle
 \sum_i|\langle u_i,A_f v\rangle|^2
 \le 2e^{L(E+F)}
       \sum_{k\ge0} g_{|f|}((2k+1)L).}                                   \tag{2}
$$
这里允许复权 $f$。估计不显含电荷数、能带中首态数或其他简并度。在 $\beta_\chi$ 的自由方柱令 $m=E_1(R)$，取 $E,F\le 1/L$，各点均有
$$
 \sum_i|\langle u_i,z_x v\rangle|^2
 \le \frac{C}{L}\big[1+\log_+(1/(mL))\big].                              \tag{3}
$$
因此，若按 $L\asymp R/p$ 一次包含 $E_j\le C_0p/R$ 的全部首态及同能标的激发态，右端为 $C(p/R)[1+\log_+(p/(Rm))]$。这里取 $1\le p\le R$，常数允许依赖 $C_0$。与[首态跨层比较](seam.md)相比，(2) 适用于任意低能输入态，且对所有可见输出同时作平方和。若 $mR$ 很小，(3) 中仍可能有随 $R$ 发散的对数。只估计个别首态时可与原界取优。

## 最大奇异值的位置

在层内 Fourier 基中，$P$ 在每荷上有严格正的矩阵元，由层内正边连通和纵向 Bessel 系数的严格正性得到。故 $D^*D$ 在每荷上也有严格正矩阵元。置 $e_j=z_o^j$，其中 $o$ 是固定横向位置。紧正算子 $D^*D$ 的范数在该扇区有 Fourier 系数严格正的本征向量，因而
$$
 b_j(n)=\langle e_j,(D^*D)^n e_j\rangle,\qquad
 \lim_{n\to\infty} b_j(n)^{1/(2n)}=h_j .
$$
复共轭把 $D$ 变成 $D^*$，同时把荷取反，故 $h_j=h_{-j-1}$。

对固定 $n$，$b_j(n)$ 是两端相反的 $j$ 单位荷和中间交替 $A_f,\bar A_f$ 共 $2n$ 次的柱积分，除以 $\lambda_0^{2nL}$。每个 $L/2$ 都是原格点时间的整数，端层横向边各计半权。此有限柱的 $b_j(n)$ 关于 $j$ 对数凹。为核实，按[落点实稳定证明](lorentz.md)将每个有向边因子以 $(1+J s_x/(2N s_y))^N$ 近似。中间插入为 $\sum_x f_xs_x$ 或 $\sum_x f_x/s_x$，在全部变量位于上半平面时前者虚部为正、后者虚部为负。乘足够高的单项式清除负幂，得到实稳定齐次多项式。除两端的 $o$ 变量外，对每个变量抽取消去清分母单项式后的零次 Laurent 系数，即在普通多项式上取偏导再把相应变量置零。保稳定性由 Gauss–Lucas 与 Hurwitz 闭性给出。

所得二元齐次多项式的系数非负。置一变量为一，另一变量的多项式全为非正实根，或恒零，故系数对数凹。总次数固定，系数序列恰为相反端荷的序列，至多有指标平移或反向。令 $N\to\infty$ 时各边展开在单位圆上一致收敛，故 $b_j(n)^2\ge b_{j-1}(n)b_{j+1}(n)$。取 $2n$ 次根后送 $n\to\infty$，结合关于 $-1/2$ 的对称性就得 $\|D\|=h_0$。

## 真空交替插入

$\|D\psi_0\|^2=g_f(L)$ 给下界。另一方面同一首投影论证允许以 $\psi_0$ 代替 $e_0$，
$$
 h_0^2=\lim_{n\to\infty}
   \langle\psi_0,(D^*D)^n\psi_0\rangle^{1/n}.
$$
括号是在无限时间自由柱中，依次相隔 $L$ 层插入 $A_f,\bar A_f,\ldots,A_f,\bar A_f$ 的真空矩。由[复 Wick 界](../loop/overlap.md)及 $f\ge0$，不超过矩阵
$$
 W_{ij}=g_f(|2(i-j)-1|L),\qquad 1\le i,j\le n
$$
的积和式 $\operatorname{per}W$。该界可先在有限柱中把插入点逐项相加，再令两端远离。去掉排列的互异约束，上界为各行和之积。每行和至多是 (1) 右端，取根即得结论。对固定截面，$g_f(t)\le e^{-tm}g_f(0)$，所用级数绝对收敛。

若 $f$ 有相位，Fourier 基下 $D$ 的矩阵元绝对值逐项不超过把 $f$ 换为 $|f|$ 的对应矩阵元，故范数亦如此。在左右低能带内分别用 $P^{-L/2}$ 的范数上界 $e^{LF/2},e^{LE/2}$ 后，Bessel 不等式给 (2)。在单点情形，先用[临界红外界](../infrared/scale.md)及增边至全格，再从中间时间段提取一荷扇区范数，得到
$$
 g_{\mathbf1_x}(t)\le C(1+t)^{-1}e^{-tm/2}
$$
（两端各留 $\lfloor t/4\rfloor$ 步）。求和得 (3)。设 $L$ 为不小于 $R/p$ 的最小正偶数，若 $E,F\le C_0p/R$，(2) 的指数仍由常数控制。全格红外界是这里实际用到临界性之处。

## 同一低能带的实场界

另可将[逐边密度研究稿 (1)](../lee/density.md)中两首态的测试向量换成整带内任意单位向量 $v$。若所有耦合至多为 $b$，$P_b(s)$ 为全格场 $s$ 的增压，$I_b$ 为其凸共轭，则
$$
 \sum_x I_b(|\langle v,z_xv\rangle|)
 \le\langle v,Hv\rangle .                                                \tag{4}
$$
具体地，对实值乘算子 $V=\sum_x\operatorname{Re}(t_x z_x)$，令 $c(V)=\log\|e^{V/2}P e^{V/2}\|$。取有限柱按时间长度归一，复相位外场的 Fourier 展开逐项取绝对值后只增加积分，所以 $c(V)\le c(\sum_x |t_x|\cos\omega_x)$。再用同一研究稿的棋盘比较，右侧至多为 $\sum_x P_b(|t_x|)$。由 $P\le e^{c(V)}e^{-V}$ 及对数的算子单调性得 $V\le H+c(V)$ 的二次型界。可先在两侧加 $\epsilon I$，再在有限能带内送 $\epsilon\downarrow0$。每点分别选择 $t_x$ 的相位和大小即得 (4)。

例如任意 $s>0$ 给
$$
 \|\Pi_E A_f\Pi_E\|\le
 \frac{2}{s}\left[E+\sum_x P_b(s|f_x|)\right].
$$
这是算子范数不超过两倍数值半径，故同样控制 (2) 左侧的平方根（取 $F=E$）。对一串非负系数 $\sum c_j^2=1$，令 $v=\sum c_j\psi_j$，则 (4) 还保留了
$$
 \sum_x I_b\left(\sum_j c_{j-1}c_j\langle\psi_j,z_x\psi_{j-1}\rangle\right)
 \le \sum_j c_j^2 E_j .
$$
这种读法同时测试了所有相邻荷。上述约束还缺一种反向估计，把荷窗口的长度转化为相应测试的下界。不同输入态各自使用 (2) 时，不能把它们的平方和自动按单个输入态来计。

## 按整批电荷的实际能量选取时间

取临界自由柱，令 $\mathcal P_p=\Pi_{E_p}$，$p\ge1$。该投影至少包含所有 $|j|\le p$ 的首态，且可同时包含任意多个激发态。在同一条能带的两侧压缩，有与 $R,p$ 一致的界
$$
 \boxed{\qquad
 \|\mathcal P_p z_x\mathcal P_p\|^2
 \le C E_p\big[1+\log(E_p/m)\big]
 \le C E_p\log(2p).
 \qquad}                                                                 \tag{5}
$$
这里即使 $mR$ 很小也没有尺寸的对数。事实上 $E_p>1/4$ 用乘算子的酉性即可。其余取 $L$ 为不小于 $1/E_p$ 的最小正偶数，在 (2) 使用 $E=F=E_p$，则 $L E_p\le 2$，所以 (3) 中只改变绝对常数。最后用[双定向平方倍增 (11)](mass.md)的 $E_p\le p^2 m$。若临界轴向核另满足 $G_\infty(te_1)\le C_\eta (1+t)^{-1-\eta}$，$\eta>0$，同理直接求收敛级数得到 $\|\mathcal P_p z_x\mathcal P_p\|^2\le C'_\eta E_p^{1+\eta}$，此处是条件结论。

例如假想的 $R d_p\le C_0$ 窗口中，$d_p=E_p-E_{p-1}$，用 $E_p\le p d_p$ 得
$$
 \sup_{\substack{v\in\operatorname{Ran}\mathcal P_p\\ \|v\|=1}}
 \sum_i|\langle u_i,z_x v\rangle|^2
 \le C(C_0)\frac{p\log(2p)}R ,
$$
其中 $(u_i)$ 可取整带的任意正交基。单读各个首态时，这也把[跨层切换 (2)](seam.md)点态界中的 $\log^2(2p)$ 降到 $\log(2p)$。
