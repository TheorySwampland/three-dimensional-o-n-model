# 只在中段增加单侧荷源

令 $z_i=T_i+\mathrm i Z_i$，$Y$ 为另一条正交轴。考虑有限最近邻柱，保留原来的非负点积耦合，另加指数
$$
                 q\cdot z+p\cdot\bar z ,\qquad q\ge p\ge0 .
$$
允许另有在 $T,Z,Y$ 之外的任意实场。用 $\langle\cdot\rangle$ 表示归一化积分。它一般不是正测度，但给定除 $T,Z$ 以外的记录 $\mathcal R$，圆周角积分是带两个非负荷源的配分函数，严格正。因此记录本身有概率律，用 $\mathbb E$ 表示。记
$$
  K_{ij}=\langle Y_iY_j\rangle,\quad
  M_i=\langle z_i\mid\mathcal R\rangle,\quad
  N_i=\langle\bar z_i\mid\mathcal R\rangle,\qquad
  \rho_i^2=T_i^2+Z_i^2 .
$$
$K_{ij}\ge0$，因为剩下的 $Y$ 符号仍是无场铁磁 Ising。若 $p=0$，无论 $q$ 多大，配分函数和 $\mathcal R$ 的律都与 $q=0$ 相同，这是圆周总荷守恒。本文证明 $p$ 只在两端非零而 $q$ 在中段增大时，真实的未受场横核有强衰减。还需将该核与端场的混合响应联系起来。

## 条件圆周

在给定记录的圆周上写 $P(q,p)$ 为对数配分。真实带长度的坐标已包括 $\rho_i$，即单位角的实际两源为 $\rho_i q_i,\rho_i p_i$。由[单侧比较](../embedding/magnetic.md#两个方向的源可以分开)及[有符号方向的 Pick 性](../ising-i/pick.md#三阶符号)，
$$
 M_i=P_{q_i},\quad N_i=P_{p_i},\quad
 A=-P_{qq}\succeq0,\qquad
 P_{p_iq_j}\ge0 .
$$
还有 $A_{ij}\ge0$，由[有限实稳定逼近](../walsh/finite/pencil.md)的同侧 Rayleigh 不等式得到。因此增加 $q$ 时 $M_i$ 不增，先降回 $q=p$ 得
$$
       0\le M_i\le\rho_i,\qquad M_i N_i\le\rho_i^2 .
$$
最后一式用 $P_{p_i q_i}=\rho_i^2-N_iM_i\ge0$。对任意支在 $\{q_i>0\}$ 的实向量 $c$，
$$
 \boxed{\qquad 0\le c^{\mathsf T} A c
                              \le\sum_i M_i c_i^2/q_i .\qquad}         \tag{1}
$$
事实上把 $q_i$ 换成 $q_i e^{t c_i/q_i}$，对数配分在实 $t$ 上凸，因为配分是非负系数的指数和。取在零点的二阶导数即得上界。

## 只给一侧加大源

若 $p_i=0$ 且 $q_i$ 及其所有邻点的 $q_j$ 均至少为 $\mu\ge1$，则
$$
                   (\mu M_i)^2\le
              \frac12\sum_{j\sim i}J_{ij}(1+\mu M_j).               \tag{2}
$$
对本点的角变量分部积分得
$$
 q_i M_i-p_iN_i
 =\tfrac12\sum_j J_{ij}
       \langle \bar z_i z_j-z_i\bar z_j\mid\mathcal R\rangle .
$$
两项分别非负。固定 $p$ 后，$N_i(q)$ 随 $q$ 各坐标递增，且联合凹，由[另一侧一阶导数的凹性](../embedding/magnetic.md#两个方向的源可以分开)。故
$P_{p_i q_j}\le N_i/q_j$。于是
$\langle \bar z_i z_j\mid\mathcal R\rangle\le N_i(M_j+1/\mu)$。
乘 $\mu M_i$ 并用 $M_iN_i\le1$ 得 (2)。

若某点的半径 $r$ 邻域内都满足 $p=0,q\ge\mu$，且各点的耦合度有统一上界，则
$$
                     M_i\le C\mu^{-1+2^{-r}} .                       \tag{3}
$$
从 $\mu M_j\le\mu$ 出发递推 (2)，常数取 $C\ge1$ 且 $C^2\ge(1+C)\sup_i\sum J_{ij}/2$ 即可。所以若 $2^r\ge\log\mu$，就有 $M_i\le e C/\mu$，对所有给定记录统一。

## 单侧转动

将 $p=p_L+p_R$ 分为两个不交支撑，取 $f$ 在这两个支撑上分别为零和一。令
$$
   c_i=\sum_jJ_{ij}(f_i-f_j)Y_j,\qquad
   Q_f=\sum_i c_i z_i .
$$
用转动微分 $D_i=D_i^{TY}+\mathrm i D_i^{ZY}$，约定
$$
                 D_iY_i=z_i,\quad D_i z_i=0,\quad
                       D_i\bar z_i=-2Y_i .
$$
它是两个实旋转的复线性组合，分部积分照常成立。整体转动及交换正负荷分别给出
$$
                   \mathbb E M=2Kp,\qquad \mathbb E N=2Kq .           \tag{4}
$$
转动 $\sum_i f_i D_i$ 下指数的一阶导数为 $Q_f-2p_R\cdot Y$。用 $p_R\cdot Y$ 和 $Q_f$ 依次测试便得到
$$
 \begin{aligned}
   \langle Q_f(p_R\cdot Y)\rangle&=-2p_L^{\mathsf T} K p_R,\\
   \langle Q_f^2\rangle&=\sum_{i<j}J_{ij}(f_i-f_j)^2
                         \langle z_i z_j\rangle-4p_L^{\mathsf T}Kp_R .
 \end{aligned}
$$
另一方面，给定 $\mathcal R$ 后
$\langle Q_f^2\mid\mathcal R\rangle=(c\cdot M)^2-c^{\mathsf T}A c$。
因为 $0\le\langle z_i z_j\mid\mathcal R\rangle\le M_i M_j$，有
$$
 \boxed{\quad
  4p_L^{\mathsf T}Kp_R+\mathbb E(c\cdot M)^2
   \le\sum_{i<j}J_{ij}(f_i-f_j)^2\mathbb E(M_i M_j)
          +\sum_{i:q_i>0}\mathbb E[c_i^2 M_i/q_i] .
 \quad}                                                              \tag{5}
$$
这里要求 $f$ 只在两端 $q_i,q_j$ 均正的边上变化，以便用 (1)。特别地，若耦合度有界，一条宽度 $\ell$ 的过渡带及其半径 $r$ 的邻域内 $p=0,q\ge\mu\ge1$，$2^r\ge\log\mu$，取带上线性变化的 $f$，横截面积为 $S$，则
$$
                       p_L^{\mathsf T}Kp_R
                             \le \frac{C S}{\ell\,\mu^2}.            \tag{6}
$$
取 $r$ 邻域时包括变化边的两个端点。事实上 (3) 使上式每条边的代价至多为 $C/(\ell^2\mu^2)$。对距离为 $n$ 的两原端面，过渡带宽度与 $n$ 同阶时，可允许 $\mu$ 为 $n$ 的任意固定次幂，甚至在保留 $r$ 邻域的范围内取更快的增长。

以上只估计未受场实方向 $Y$ 的二点核。在复荷源背景中，$T$ 分量的端面协方差不是这一个核，$N_i$ 也不能用 $M_i$ 的上界代替。

## 中段的荷数总量

令 $q=p+\mu\mathbf1_B$，其中 $\mu>0$，$p$ 在两原端面，$B$ 是中段，距端面至少 $c n$，$D=S/n$。在每份给定记录上都有
$$
 \begin{aligned}
     0\le P(p+\mu\mathbf1_B,p)-P(p,p)
       &\le C D\{\log(2+\mu n^2)\}^2,\\
  \boxed{\qquad
      \mu\sum_{i\in B} M_i
       =\sum_i p_i(N_i-M_i)
       \le C D\log(2+\mu n^2) .\qquad}                               \tag{7}
 \end{aligned}
$$
这里假设 $\log(2+\mu n^2)\le c_1 n$，常数可依赖 $c_1$。第一行实际允许 $q=p+w$，$0\le w\le\mu\mathbf1_B$。第二行此时将左端改成 $\sum_i w_i M_i$。

确实，令 $s=\log(2+\mu n^2)$。在 $T,Z$ 圆周上按[角积分的复平移](pencil.md#内外两次变换)，取 $\psi$ 在 $B$ 上为 $s$，在两端为零，逐层线性插值。边上模长代价至多 $C D s^2$，所加源代价至多 $\mu e^{-s}|B|\le C D$，得首行。对 $\tau\mapsto P(p+e^\tau w,p)$ 用凸性，从 $\tau=0$ 到 $s$ 的割线控制零点导数。上端再用首行，新的对数至多 $2s$。等号由 $q^{\mathsf T}M=p^{\mathsf T}N$ 得出。左端也是在正的荷展开中额外 $w$ 源出现次数的均值。

在 $w=\mu\mathbf1_B$ 且 $\mu\ge1$ 时，(5) 可进一步给出
$$
       p_L^{\mathsf T}Kp_R+\mathbb E(c\cdot M)^2
                  \le C D\,\frac{\log(2+\mu n^2)}{\mu^2 n^2}.        \tag{8}
$$
此处 $f$ 在 $B$ 内部宽度与 $n$ 同阶的一带上线性过渡，带离 $B$ 边界至少 $c n$。因为在变化边上 $M_i\le C/\mu$，两项上界均至多 $C(n^2\mu)^{-1}\sum_{i\in B}\mathbb E M_i$。若 $0<\mu\le1$，直接用 $M_i\le1$ 也得 (8)。结合两种情况，在所给对数范围内都可使用 (8)。

## 只在右端放负荷

例如左端面 $L$ 加 $tX$，右端面 $R$ 加 $sT$，$X\perp T,Z,Y$。在中段另加 $w_i z_i$。于是 $p=(s/2)\mathbf1_R$，$q=p+w$。令 $Z$ 表示配分。由总荷守恒有
$$
   s\partial_s\log Z
      =\Big\langle s\sum_{j\in R}z_j+\sum_{j\in B}w_j z_j\Big\rangle ,
$$
进而
$$
 t s\partial_t\partial_s\log Z
     =\operatorname{Cov}\Big(t\sum_{i\in L}X_i,\
                     s\sum_{j\in R}z_j+\sum_{j\in B} w_j z_j\Big).     \tag{9}
$$
协方差用双线性形式。这里已消去所有 $\bar z$ 插入，但还需估计 $X$ 与 $z$ 的混合项。
