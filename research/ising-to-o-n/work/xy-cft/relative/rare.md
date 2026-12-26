# 自由横截面上只须检查带有足够自由端投影的单个能级

**原格推导，待复核。** 接[自由端和热回返](../operator/return.md)的 O45。三维临界零场最近邻自由 XY。只讨论该文的有限横截面 $[-4R,4R]^2$，以整层 Haar 概率作参考。$T_R$ 是首值归一为一的传递算子，$\Omega_R>0$ 是单位首向量，$H_R=-\log T_R$。以下 $H_R$ 指能量，不指磁场单位。令
$$
 \begin{aligned}
       c_R&=\langle1,\Omega_R\rangle,\qquad
       f_{R,m}=T_R^m1,\qquad Z_{R,m}=\langle1,T_R^m1\rangle,\\
       u_{R,m}&=f_{R,m}^2/Z_{R,2m},\qquad
       P_R(I)=\mathbf1_I(RH_R).
 \end{aligned}
$$
下标 $R$ 无歧义时略去。取空间方形的全部格点对称及内部 $O(2)$ 作用的不变子空间，称为全对称子空间。

## 一条充要条件

称有稀有低能，若对某个固定 $B<\infty$，存在一列 $R\to\infty$、单位向量 $\xi_R\in\operatorname{im}P_R([0,B])$ 及整层事件 $A_R$ 使
$$
              \int_{A_R}\Omega_R^2\to0,\qquad
                \liminf_R\int_{A_R}|\xi_R|^2>0 .
$$
由[O45 的三种等价形式](../operator/return.md#一次换参考的充要条件)，这等价于自由端中央层 $u_{R,m}$ 对无限长同一横截面柱的 $\Omega_R^2$ 反向一致绝对连续失败，取 $m\asymp R$ 即可。

**结论。** 有稀有低能，当且仅当在某一子列、某个单值 $\lambda>0$ 和某列 $\delta_R\downarrow0$ 上，有全对称的实单位向量
$$
 \boxed{\qquad
        \psi_R\in\operatorname{im}P_R([\lambda-\delta_R,\lambda+\delta_R]),
            \qquad \|(\psi_R)_-\|_2\to0 .
          \qquad}                                                 \tag{1}
$$
每一列满足 (1) 的向量，即使没有要求全对称，也必有
$$
                     \liminf_R\frac{\langle1,\psi_R\rangle}{c_R}
                                                 \ \ge1 .          \tag{2}
$$
因此若存在问题，在正能量中至少有一个能级的自由端投影平方相对真空投影平方不小于一。这里允许实际能级逐渐靠拢，不要求每个 $R$ 的单个特征向量已有这个性质。

## 单带的自由端下界

使用[热对角与自由端 (1)、(4)](../operator/return.md#相同时间的逐点界)。对任何 $m\asymp R$，
$$
     d_m(x)=T^{2m}(x,x)\le C_m f_m(x)^2/Z_{2m},\qquad
         \lim_{t\to\infty}\limsup_R C_{\lceil tR\rceil}=1 .
$$
并有 $Z_{2R}/c_R^2\le C$，故每个固定 $B$ 上
$$
               \|P_R([0,B])1\|/c_R\le C' e^B.                     \tag{3}
$$
对 (1) 中的任意单位向量，由热对角的谱和及 Cauchy，
$$
        |\psi_R(x)|\le
        e^{m(\lambda+\delta_R)/R} \sqrt{C_m}\,f_m(x)/\sqrt{Z_{2m}} .
$$
在正部乘以 $(\psi_R)_+$ 再积分，负部用二阶范数，得
$$
     \frac{\langle\psi_R,f_m\rangle}{\sqrt{Z_{2m}}}
       \ge e^{-m(\lambda+\delta_R)/R} C_m^{-1/2}
                         (1-\|(\psi_R)_-\|_2^2)-\|(\psi_R)_-\|_2.
$$
取 $m=\lceil tR\rceil$，固定 $t\ge1$。由 (3) 及谱区间宽度趋零，
$$
           \frac{\langle\psi_R,f_m\rangle}{c_R}
                 =e^{-t\lambda}\frac{\langle1,\psi_R\rangle}{c_R}
                          +o(1).
$$
因 $\sqrt{Z_{2m}}\ge c_R$，先送 $R$ 后送 $t$ 即得 (2)。这里需按此顺序取极限。

若先得到不要求对称性的实向量，将它对有限方形对称群及内部 $O(2)$ 平均。平均仍在同一能带，负部二阶范数不增，且与 $1$ 的配对保持。由 (2)、(3)，平均后的范数一致离零。归一即得全对称版本。

反向由 (1) 得稀有低能很直接。因 $\lambda>0$，该向量与 $\Omega_R$ 正交，故 $\langle|\psi_R|,\Omega_R\rangle\le2\|(\psi_R)_-\|\to0$。取 $A_R=\{|\psi_R|\ge\Omega_R\}$。在其上 $\Omega_R^2\le|\psi_R|\Omega_R$，补集上 $|\psi_R|^2\le|\psi_R|\Omega_R$，正好给出所需事件，甚至其向量质量趋一。

## 由任意稀有低能抽取一个正向量

以下只用非负核、正谱、共同谱隙和每个有限带的维数界。写 $E_{j,R}$ 为 $RH_R$ 的递增能量，含重数，$E_{0,R}=0$。取实正交基 $\xi_{j,R}$，$\xi_{0,R}=\Omega_R$。有一致的
$$
                  E_{j,R}\ge c>0\quad (j>0),\qquad
                    \#\{j:E_{j,R}\le B\}\le C_B .                \tag{4}
$$
由[有限柱的谱隙](../operator/return.md#尺度谱隙及自由端投影)已得。选取子列使所有 $E_{j,R}$ 在 $[0,\infty]$ 收敛至 $E_j$。在 $J=\{j:E_j<\infty\}$ 上取实 Hilbert 空间 $\ell^2(J)$，把 $v$ 在第 $R$ 张层表的实现记为
$$
                          v_R=\sum_{j\in J}v_j\xi_{j,R}.
$$
这是等距实现。有限维截断在 $R$ 上一致逼近。每一列能量支在同一 $[0,B]$ 的实单位向量，可再抽子列使之与某个 $v_R$ 二阶距离趋零，因为 (4) 只许有限多个指标出现。

先说明此空间保留绝对值。对任意实向量 $f$，由 $T_R$ 的非负核有
$$
          \langle |f|,(1-T_R)|f|\rangle
                       \le\langle f,(1-T_R) f\rangle .
$$
对 $v$ 有限支撑，右侧取 $f=v_R$ 后至多 $C_v/R$。所以
$$
       \|(1-P_R([0,B]))|v_R|\|_2^2
                     \le\frac{C_v}{R(1-e^{-B/R})}.
$$
固定 $B$ 后的上极限为 $O_v(1/B)$。对有限支撑有理向量及可数个基坐标再作共同对角抽取，即得到每个这样的 $v$ 都有 $w\in\ell^2(J)$，使 $\||v_R|-w_R\|_2\to0$。确实先在有限段取各坐标极限，随后用尾界。由模的收缩性，这对全部实 $v$ 成立，记 $w=|v|_{\rm lim}$。这符号指层表上先取模再取极限，不能直接对能量坐标逐项取模。

定义闭线性子空间
$$
       \mathcal N=\{v:\lim_R\langle |v_R|,\Omega_R\rangle=0\}.
$$
上面的构造保证极限存在，三角不等式和二阶连续性给闭性与线性。$\mathcal N$ 对所构造的取模封闭。对 $t\ge0$，令 $S_t$ 在能量坐标上乘 $e^{-tE_j}$，它在原格由 $T_R^{\lfloor tR\rfloor}$ 强实现，先在有限支撑验证再用收缩性即可。由
$$
         |T_R^m v_R|\le T_R^m |v_R|,\qquad T_R\Omega_R=\Omega_R
$$
得 $\mathcal N$ 对 $S_t$ 不变。

现在假定有稀有低能。若起初向量为复数，实部或虚部至少一份保留固定正的事件质量，归一后仍在同一能带。沿上述子列取其实极限 $v$。令 $w_R^*=|v_R|\mathbf1_{A_R}$。未必能把这份截断直接放进极限 Hilbert 空间，故先作用 $T_R^{\lfloor tR\rfloor}$，$t>0$ 固定。所得向量的高能尾以 $e^{-tB/2}$ 上盖，可再抽子列得到实现 $w$。由 $\|w_R^*\|\le1$ 及 $\int_{A_R}\Omega_R^2\to0$，有 $w\in\mathcal N$。它非零。事实上取 $t$ 充分小，利用
$$
     \langle T_R^{\lfloor tR\rfloor} w_R^*, |v_R|\rangle
          \ge \int_{A_R}|v_R|^2-
                 \|(1-T_R^{\lfloor tR\rfloor}) |v_R|\|
$$
及 $S_t$ 在 $t\downarrow0$ 强趋恒等，右侧下极限严格为正。

$\mathcal N$ 正交于真空，因而其非零向量能出现的最低能量 $\lambda$ 严格为正且由 (4) 可取到。取有此分量的向量，先用 $e^{t\lambda}S_t$ 再令 $t\to\infty$，在 $\mathcal N$ 中得到一枚该能量的实单位向量 $v$。令 $u=|v|_{\rm lim}$。由正核性，
$$
                 \langle u,S_t u\rangle
                       \ge\langle v,S_t v\rangle=e^{-t\lambda}.
$$
但 $u$ 仍在 $\mathcal N$ 中且范数一，左侧至多 $e^{-t\lambda}$，故 $u$ 也只在 $\lambda$ 层。它的实现 $u_R$ 的负部趋零。由于 $E_j=\lambda$ 的指标有限，其实际能量均进到某个宽度趋零的共同区间。于是得到 (1)。

## 只读一条标量谱

沿同一子列可进一步让每个有限能量坐标的 $\langle1,\xi_{j,R}\rangle/c_R$ 收敛至 $a_j$，使用 (3)。在每个正时间 $t$ 有
$$
         \lim_R \frac{Z_{R,\lceil tR\rceil}}{c_R^2}
                   =1+\sum_{\lambda>0} A_\lambda e^{-t\lambda},
                     \qquad A_\lambda=\sum_{E_j=\lambda}a_j^2 .
$$
高能尾可在时间 $t/2$ 先用 $Z_{R,\lceil tR/2\rceil}/c_R^2$ 的共同界，再取指数尾。该共同界在 $t/2\ge2$ 时由 [O45 的 (4)](../operator/return.md#尺度谱隙及自由端投影)直接得到，较短固定比例时间则用 $Z_m/Z_{2m}\le C_m^{1/2}$ 有限次倍增。由离散性，逐次读取大时间最慢的指数及其系数即可确定这些原子。

若有稀有低能，则有一份这样的标量极限和一个 $A_\lambda\ge1$，由 (1)、(2) 及 Cauchy 得到。因而只需在所有极限的**这类单个能级**上排除 (1)。若每个极限的全部非真空原子均小于一，反向一致绝对连续已成立。单独发现一个大原子则不能反推有稀有向量。还须有能带中的符号退化。这里未证明原子条件或符号条件，也未处理从有限横截面到无限面的传递。
