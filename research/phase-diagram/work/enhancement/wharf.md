# 在同一外壁下先平均候选位置

研究推导，待复核。取[原表环及接线](shoal.md)的多项式好表。均在**给定**真实半径表后的零场角图中使用，$s_i=e^{\mathrm i\theta_i}$ 是单位角，磁窗保留 $P_i=r_i s_i$。以下 $t\le l\ll D$ 都在该页多项式范围，常数可依赖所取的范围。外壁 $W=\partial Q_{2D}(z)$，图至少在 $Q_{2D}(z)$ 内完整，其余任意删弱。$\mu$ 为这张图的角律。$x$ 取在 $Q_D(z)$，以 $s_{x+Q_l}$ 表包含整小盒的真角记录，记作 $C_x$。在 $x$ 上给一份确定性位置分布 $\pi$，满足
$$
            \pi(Q_a(y))\le K_* (a/D)^3
                    \quad\text{于 }l\le a\le D\text{ 和任意 }y .     \tag{A}
$$
允许是网距至多 $l$ 的均匀子网，$K_*<\infty$ 固定。$\mu_*$ 是把 $W$ 锁成一个自由角 $\theta_*$ 的律。用复数与二维实向量识别，必要时共轭，令
$$
              h_x\,d\mu_{C_x}
                    = E_{\mu_*}[e^{-\mathrm i\theta_*}; C_x].
$$

## 结论

当 $D/l$ 充分大，可取只读外壁、模不超过一的向量 $v_x(W)$，对任意固定 $p\ge1$ 有
$$
 \boxed{\begin{aligned}
   \left\|\int \mathsf H^2\big(
       \mu_{C_x\mid W},(1+2 h_x^{\mathsf T}v_x(W))\mu_{C_x}
                                  \big)\,d\pi(x)\right\|_p
        &\lesssim_{p,K_*}(b_D/b_l)^2\, g_l/g_D,\\
       \|h_x\|_\infty&\lesssim a_D/a_l,\qquad
       \|E_\mu[h_x\mid s_{x+Q_t}]\|_\infty\lesssim a_D/a_t .
 \end{aligned}}                                                     \tag{1}
$$
$\mathsf H^2(P,Q)=\int(\sqrt{dP}-\sqrt{dQ})^2$。$x+Q_l$ 内任一边长 $\asymp l$ 的格胞均匀窗 $f$，取 $U=(\omega/a_l)\sum f_iP_i$，$[U]$ 是[双位试读](../../../ising-to-o-n/work/xy-cft/fractal/buffer.md#条件与结论)的截断。对充分小 $\omega>0$，
$$
       \sigma_{\min}\big(E_\mu[h_x[U]^{\mathsf T}]\big)
                                    \gtrsim \omega a_D/a_l .        \tag{2}
$$
还允许再把第一式的条件投到更远的共同壁，用 $E[v_x(W)\mid\text{较远壁}]$。

这里把[原格点值预测](../../../ising-to-o-n/work/xy-cft/aperture/kernel.md#内表的一项主积)的高阶矩放在位置平均外。逐张表无法调用空间反射。特别地，尚未从 (1) 给出固定中心、固定外壁半径的相同逐表高矩。

## 不用格距一的环

写 $\gamma=(1+\delta)/2>1/2$ 为[一荷和曲率](shoal.md#格胞的硬端磁化)的可用幂。允许稍减 $\gamma$。取 $2<\beta<\min(4\gamma,3)$。所需的[半周商互信息](../../../ising-to-o-n/work/xy-cft/risk/flags.md#两端真角的互信息和半周商)和[自由外图的平方 Hellinger 界](../../../ising-to-o-n/work/xy-cft/risk/affinity.md)在这里均为 $O((l/D)^\beta)$。其证明中的增边、两色比较、截断簇均是有限角图论证，用每条边自己的 $J_{ij}=\beta_0 r_i r_j$，$\beta_0$ 表本题逆温度。所用小接线都在 $l$ 与 $D$ 之间及相应的固定倍率，唯一需说明的是[截断穿越的尾](../../../ising-to-o-n/work/xy-cft/risk/truncated.md#三维的窄层)。

该处无须取 $k$ 相关的格距。只求全部固定强度的指数矩时，在中截面取 $M^2$ 量级的小片，直径 $\lesssim L/M$，$L$ 是环宽。按该处 (4)，给定整个带外振幅及开闭后，一色不同穿越簇数达到 $k$ 的概率至多
$$
        {k+C M^2\choose k}(C' M^{-\gamma})^k .
$$
只用在中层放一条固定比例的子带，起点为中截面，目标为子带两沿。每个穿越簇在子带内都有这样的一个分量，不同簇所用分量互异。先依所求的固定指数矩取 $M$ 足够大，再放大格距，因此只用 $l$ 的固定比例以上的接线。两色同时计的[穿越 (2)](../../../ising-to-o-n/work/xy-cft/risk/bands.md#解除多余的合并)只用这一固定阶指数矩。原表的环曲率、刚证的小接线及上述尾已包含旗标和外图比较所需的格点输入。


## 两个可逐壁递推的量

用 $A_x=x+Q_l$。以下同时取居中半径 $d$ 从 $D$ 向下递推，$W_d$ 是半径 $2d$、中心 $z'$ 的壁，$x\in Q_d(z')$。以 $\rho_x$ 表 $C_x$ 模去共同反号的记录，$\nu_x$ 固定为完整原表全格自由图上该记录的边缘，记
$$
 \begin{aligned}
   F_x(W_d)&=\mathsf H^2(\mathcal L(\rho_x\mid W_d),\nu_x),\\
   L_x(W_d)&=1-\frac{p(A_x\text{ 接线}\mid W_d)}
                       {p(A_x\text{ 接线}\mid W_d+)} .
 \end{aligned}
$$
$p$ 表各点角相对内端一枚根角都为零时的模板 Haar 密度，$W_d+$ 表壁全对齐。这两函数都只用给定壁后的核。在全图和任何含此完整盒的自由参考图，按该图壁律，
$$
          E F_x\lesssim(l/d)^\beta,\qquad
                  0\le L_x\le1,\quad E L_x\lesssim b_d/b_l .       \tag{3}
$$
第一项先用上节的半周商互信息、再用自由外图平方界换回 $\nu_x$。第二项直接按[两端模板及正交固定 (5)](../../../ising-to-o-n/work/xy-cft/report/wire.md#正交固定只计二荷)，$L_x=1-v_0/K$，均值 $1-1/K\lesssim\tau_2$。接线壳不居中时，完全包含内盒中心的 $d$ 邻域，且在该中心的 $3d$ 邻域内。缩到近壳及放到远壳，都可用[共同转角](../../../ising-to-o-n/work/xy-cft/wire.md#两张角表的共同转角)或增边后合并角，故在此几何仍有 $\tau_1\asymp a_d/a_l,\ \tau_2\lesssim b_d/b_l$。$d/l$ 有界时两项直接用常数。

若另一壁 $W_m$ 包围 $A_x$、在 $W_d$ 内，则
$$
             F_x(W_d)\le E[F_x(W_m)\mid W_d],\qquad
             L_x(W_d)\le E[L_x(W_m)\mid W_d].                      \tag{4}
$$
首式由固定 $\nu_x$ 的凸性，次式因给定 $W_d$ 后的接线密度等于 $W_m$ 条件密度的平均，且 $p(A_x\text{ 接线}\mid W_d+)\le p(A_x\text{ 接线}\mid W_m+)$。后者用内壁任意角型下的接线密度由全对齐上盖。因而变化的是分母最大值，方向恰好给出 (4)。这里不用证明一枚固定、中心化的偶测试在所有外图中的均值逼近。

## 只在网格平均后取高矩

把 $F,L$ 任一个写成 $H_x$，(3) 的单位相应写成 $f(d)=(l/d)^\beta$ 或 $f(d)=b_d/b_l$。对 $d\ge 4l$ 令
$$
       B_d=\frac{(D/d)^3}{f(d)}
                \int_{Q_d(z')}H_x(W_d)\,d\pi(x).
$$
在以 $z'$ 为心的 $Q_{128d}$ 自由图上，
$$
                           E e^{cB_d}\le 2                          \tag{5}
$$
对某固定 $c>0$ 一致成立。先由 (A)、(3) 有 $E B_d\le C$。取大固定整数 $M$，$d\ge 8Ml$ 时用间距 $\asymp m=\lfloor d/M\rfloor$ 的 $O(M^3)$ 座 $Q_m$ 覆盖 $Q_d$，中心在 $Q_d$ 中。由 (4)
$$
       B_d\le E\left[C M^{\beta-3}\sum_j B_{m,j}\ \middle|\ W_d\right],
$$
用了 $f(m)/f(d)\lesssim M^\beta$。分成固定数目的颜色，使同色子盒的 $128m$ 放大互离。$M$ 充分大时各个放大都在 $Q_{128d}$ 内。按[多盒删边 (2)](../../../ising-to-o-n/work/xy-cft/smoothing/sum.md#两个比较)，同色子盒的壁律由各自 $Q_{128m}$ 自由图的乘积在代价 $\exp(C M^3)$ 下支配。只用原表在 $m$ 尺度的环曲率。由 Jensen 及颜色间 Hölder，选定 $M$ 使 $2C M^{\beta-3}$ 乘颜色数小于一，若低层成立则 $E e^{2c B_d}\le C_M$。用 $E B_d\le C$ 和 Cauchy 先截去很高部分，使其对 $E e^{cB_d}$ 的贡献小于 $1/2$。再把 $c$ 取小，使余部至多 $3/2$，且覆盖 $d<8Ml$ 的有界底层，得 (5)。若顶层母图只在 $Q_{2D}$ 完整，可先以其自身的 (3) 及 (4) 走一次，仍可删到所有下一层的自由小盒，因 $128m\ll D$。于是 (5) 在本页实际母图的顶层也成立。


## 逐壁的首荷行列式

按[逐外表行列式 (4)](../../../ising-to-o-n/work/xy-cft/replica/block.md#逐外表控制首荷主积)取 $v_x$ 为相位修正的 $v_1/(K\tau_1)$。在给定 $x,W$ 时按[平方根密度分频](../../../ising-to-o-n/work/xy-cft/replica/entropy.md#先保留完整首荷再对字母取条件)，(1) 第一行中平方距离至多
$$
      C\left[F_x(W)+(l/D)^\beta
                         + \frac{\tau_2}{\tau_1^2} L_x(W)
                         + \tau_2^2\right].
$$
首项来自零频，共同反号后再忘掉共同转角即可。以 $\nu_x$ 代替实际边缘多出的平方误差用上节外图比较。第二频及更高按谐波的对数凹性逐壁求和。首荷误差则用带联合模板密度分母的行列式，不先分开 $v_0$ 与 $K$。对 $x$ 积分后用 (5)，右侧至多付
$$
              C_p\left[(l/D)^\beta
                         + (b_D/b_l)^2 g_l/g_D\right].
$$
相对幂给 $(l/D)^2\lesssim (b_D/b_l)^2 g_l/g_D$，故得 (1) 第一行。$h_x$ 的模由 $K\tau_1$ 上估，投影后即换成较小盒的同一接线密度，得余项。再向外投影用联合凸性。

(2) 先不截断，由共同旋转及反射，两奇异值均为 $W$ 全正时窗磁化乘 $\omega/(2a_l)$。给定更远的 $x+\partial Q_{4D}$ 全正后先预测到 $W$，由[任意壁角的上盖](../../../ising-to-o-n/work/ising-ii/annulus/twist.md#任意角度与全对齐比较)和[硬端格胞 (3)](shoal.md)得下界。上盖可用包围测试窗的更近壳。原律下 $E|U|^2\lesssim\omega^2$ 用补全格后的普通二点窗，故截断损失至多 $C\omega^2 a_D/a_l$。这就给 (2)。
