# 正站势与带钉行列式的混合差

**研究推导，待复核。** 用[带跳跃角的热权](grain.md#局部热权)，先取 $h<N$，写 $s=5^{N-h}$，$P=P_h$，$g=g_h$，$\ell=\ell_h$，$\mu=1/(Ps)$。以 $\sigma=A,0$ 记确定联络。所有标量行列式按复空间计算。记 $\mathcal L_\sigma$ 为确定联络的磁 Laplace，$p$ 为最细非负站表，$0\le p\le M$，支在半径 $D/\mu$，$D$ 固定。$p_s$ 仍记普通块平均。取 $\alpha_s,P_s$ 如[跨层极小化](../convex/magnetic.md#跨层极小化)，置
$$
 \begin{aligned}
   G_{\sigma,p}
     &=\left(\mathcal L_\sigma+\mu^2p+\alpha_s s^{-2}P_s\right)^{-1},
           & W_{\sigma,p}&=\alpha_s s\,G_{\sigma,p}p_s^*,\\
   K_{\sigma,p}&=\alpha_s(I-p_s W_{\sigma,p}),
           & k_p&=\log\det G_{A,p}^{-1}-\log\det G_{0,p}^{-1}.
 \end{aligned}
$$
$k_0=\sum_{i>h}d_{i,n}^A$，$K_{\sigma,0}$ 为原确定粗核。全细格有限周期可先充分大，或取体积极限。只在确定支撑附近读场时，可对半径 $cP$ 的外余量作指数截断。

## 结论

有
$$
       |k_p-k_0|\le C_{M,D}(1+\log P)^C/P .                       \tag{1}
$$
在终点[局部热权 (1)](grain.md#局部热权)中，把真空角在所用大盒内取共同小代表 $O_D(g\ell^{C_B})$，$Z$ 相应旋转，$\|Z\|_\infty\le C\ell^2$，在外部延零。则
$$
              L_h^\sigma
                =\tfrac12(Z,(K_{\sigma,p}-K_{\sigma,0})Z)_{\mathbb R}
                                                               +o(1).
                                                                    \tag{2}
$$
误差对整份 $Z$ 及 $p$ 一致。$P\asymp\ell^B$，选择 $B$ 先压过所有不依赖 $B$ 的幂。仅在带 $g$ 的误差内允许幂依赖 $B$。

## 两个逆与局部小角

加上 $\mu^2p$ 不改变[带钉逆的加权界 (3)–(5)](../convex/magnetic.md#跨层极小化)，因为附加对角非负，与权可换且至多 $Ms^{-2}$。以下 $G=G_{\sigma,tp}$，$0\le t\le1$，另用对角质量参照
$$
       R_\sigma=(\mathcal L_\sigma+t\mu^2 p+s^{-2}I)^{-1},
                \qquad V=s^{-2}(\alpha_s P_s-I).
$$
特别 $\|G\|+\|R_\sigma\|\le Cs^2$，$\|G\delta_x\|_2+\|R_\sigma\delta_x\|_2\le C\sqrt s$，允许指数权 $e^{c|x-y|/s}$。从 $G-R_\sigma=-G V R_\sigma$ 得对角差至多 $C/s$。若已对最细标量另作站旋转，$V$ 相应共轭。

假设全格在某规范下 $s\|A\|_\infty\le\eta$，且 $P_s$ 只改了块内振幅至多 $C\eta$ 的站相位，$\eta$ 充分小。设 $u=R_0\delta_x$，为非负实表。由逐路径取模，
$$
 \begin{aligned}
    0\le R_0(x,x)-R_A(x,x)
       &\le (u,(\mathcal L_A-\mathcal L_0)u)\le C\eta^2/s ,\\
     \|R_A\delta_x-u\|_{R_A^{-1}}^2
       &=R_A(x,x)-R_0(x,x)+(u,(\mathcal L_A-\mathcal L_0)u)
                                                         \le C\eta^2/s .
 \end{aligned}                                                     \tag{3}
$$
首行上界以 $u$ 试探，逐键只留 $1-\cos A$，不需要 $A$ 的散度界。故列差的二阶范数至多 $C\eta\sqrt s$。又两份 $G^{-1}$ 的型差相对于 $\mathcal L_0+s^{-2}$ 为 $O(\eta)$，因为协变差分只多 $O(\eta/s)$ 的乘子，钉的变化为 $O(\eta/s^2)$。所以 $\|G_A-G_0\|\le C\eta s^2$，此处简写 $G_\sigma=G_{\sigma,tp}$。把列差代入
$G_\sigma\delta_x=(1-G_\sigma V_\sigma)R_\sigma\delta_x$，再代入两逆的恒等式，得
$$
   \|(G_A-G_0)\delta_x\|_2\le C\eta\sqrt s,\qquad
      |G_A(x,x)-G_0(x,x)|\le C\eta/s .                             \tag{4}
$$

这些估计可在半径 $Ls$ 的球内局部使用，右侧将 $\eta$ 换成 $\eta+e^{-cL}$，比较列时用该球内较小同心球的同一坐标。确实将小角表及块内相位在球外截断。对原逆和截断后的逆，在半径 $Ls/2$ 附近用切口恒等式，和[磁核局部比较](../convex/magnetic.md#远离核心时的局部核)相同。写 $u$ 为原逆作用于 $\delta_x$ 的列，则切口带的二阶范数至多 $C\sqrt s e^{-cL}$，磁差分的二阶范数至多 $C s^{-1/2}e^{-cL}$，后一式由方程配平方切口取实部。对角比较的两个列都取此界，磁梯度交换付 $O(1/s)$，块投影交换付 $O(s^{-2})$，得 $C s^{-1}e^{-c'L}$。列差与任意单位向量配对时，另一列的两界换成 $C s^2,Cs$，得 $C\sqrt s e^{-c'L}$。

## 对角差的求和

对任何最细点 $x$，以 $d_x$ 表加一后到各标记及中心的最小细格距离。先有较粗的界
$$
              |G_A(x,x)-G_0(x,x)|\le C/\min(s,d_x).                \tag{5}
$$
两份 $G$ 同时含 $tp$。只须比较 $R_A,R_0$。令 $a=\lfloor c\min(s,d_x)\rfloor$，$a$ 有界时直接用对角上界。否则在半径 $a$ 的格球内按[确定磁场界](../lattice/stationary.md#设置与结论)作小角提升，实势至多 $C/a$，因球内无荷。将 $R_0$ 限制为该球的 Dirichlet 逆并延零，所得列二阶范数平方至多 $Ca$，由普通 Green 核的 $C/(1+|y-x|)$ 界。对角误差至多 $C/a$，在首次出去处用返回 Green 核估计，周期先取充分大。使用此列试探 $R_A$，同 (3) 只付 $C/a$，得 (5)。每个 $s$ 块的 (5) 总和至多 $C s^2$。

对到所有标记及中心的粗格距离加一为 $d$ 的块，$d\ge C_0$。取 $L=C_1\log(2+d)$，$C_0$ 充分大，在 $O(Ls)$ 邻域内可选实势至多 $CL d^{-2}/s$，由径向填面或[局部实提升](../convex/pole.md#自由-maxwell-提升与线性项)。原树相位在各块内去掉常量后振幅至多 $CL d^{-2}$，因树长 $O(s)$。取 $C_1$ 足够大，(4) 给每块的绝对对角差总和至多 $Cs^2(1+\log d)^C d^{-2}$。对其余块用 (5) 的块和。于是
$$
    |k_p-k_0|
       \le\mu^2\int_0^1\sum_x p_x
                     |G_{A,tp}(x,x)-G_{0,tp}(x,x)|\,dt
       \le C_{M,D}\mu^2 s^2 P(1+\log P)^C .
$$
这证明 (1)。对角体积项在取绝对值以前已相消。

## 终点标量读数

由加权列估计，$W_{\sigma,p}$ 的逐细点行有共同粗指数尾，$W_{\sigma,p}-W_{\sigma,0}$ 有额外 $O_M(P^{-2})$，后者用 $\mu^2\|p\|_\infty=O_M((Ps)^{-2})$ 在预解式中插入一次。故
$$
 \begin{aligned}
  (Z,(K_{\sigma,p}-K_{\sigma,0})Z)_{\mathbb R}
       &=\frac{\mu^2}{s}
           \sum_x p_x\operatorname{Re}
                 \big[\overline{(W_{\sigma,0}Z)(x)}(W_{\sigma,p}Z)(x)\big]\\
       &= P^{-2}s^{-3}\sum_x p_x |W_{\sigma,0}Z(x)|^2
                                     +O_{M,D}(\ell^4/P) .
 \end{aligned}                                                     \tag{6}
$$
首式是软钉 Schur 补的精确预解式。

在高度 $h$ 的正常站 $q$ 下方，用局部小角提升取 $L=C_2\ell$ 比较 $W_{\sigma,0}$ 与 $W_{0,0}$。在块树规范下，把确定角改至小实代表时，块内相位可分为粗站旋转 $\Omega_q$（作用于邻域内各粗站）和振幅 $O(\ell^C d^{-2})$ 的余相位，依[逐级树与块均值的配平](../convex/pole.md#确定联络的树规范)。在投影中前者只改粗端坐标，后者直接使用 (4)。细端自身的相位对模长无影响。因为 $\|p_s^*\delta_z\|=s^{-3/2}$，(4) 的列界乘 $\alpha_s s$ 再乘该范数，每个近处的粗坐标只付 $C\ell^C d^{-2}+O(g^J)$，远处用一致行尾。因此
$$
        \big||W_{\sigma,0}Z(x)|-|W_{0,0}(\Omega_q Z)(x)|\big|
                   \le C\ell^C d^{-2}+O(g^{10})\qquad(x\prec q).
$$
$\sigma=0$ 时取恒等旋转。这里 $J$ 可先取足够大。所有例外站以 $C\ell^2$ 控制任一模长。把[终点热权 (5)](feedback.md#逐站恒等式)换到当前共同真空规范，再用上式，在 (6) 的求和中总损失至多
$$
        C_{M,D}\big(Pg\ell^{C_B}+P^{-1}\ell^C\big)=o(1) ,
$$
因为 $\sum_{q} d^{-2}\le C_D P$，例外站仅有固定对数幂。合并得 (2)。

还可在 (2) 中比较两份背景的差。$K_{A,p}-K_{0,p}$ 和 $K_{A,0}-K_{0,0}$ 在离确定角支撑距离 $L'$ 处的行绝对和至多 $C e^{-c L'}$，按粗格步计，因外部代表平坦且两份站势相同，用前述切口恒等式即可。故在只需两份之差时可将 $Z$ 在确定支撑外留 $cP$ 余量后延零，不影响 $o(1)$。这一点在终点外值的共同积分中使用。
