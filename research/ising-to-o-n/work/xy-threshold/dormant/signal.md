# 单源的二次谐波信号和任意弱二值报告

取三维最近邻单位圆铁磁的零场自由态，$\beta_\chi\le\beta\le\beta_m$。沿用[单轴振幅](axis.md)的 $t_x=Y_x^2$、真空律 $\mu$、单源律 $\eta_o^X,\eta_o^Y$。本页记
$$
 \begin{gathered}
  U_x=\cos(2\theta_x)=1-2t_x,\quad G(x)=\langle z_x\bar z_0\rangle,
  \quad K(x)=\langle z_x^2\bar z_0^2\rangle,\quad
  A(x)=a_{2x-0},\quad t_*(x)=A(x)/G(x),\\
  V_R=1+\sum_{x\in Q_R}A(x)^2,\qquad
  Y_R=\sum_{x\in Q_R} K(x),\qquad a_j^*=A(2^j e_1).
 \end{gathered}
$$
$a_P$ 是[一荷远端系数](../separation.md)，$A(x)$ 也是普通无限臂的一访概率。本文为研究推导，待复核。

## 结论

对任意 $0<\epsilon\le1$，给定振幅后各点独立输出 $B_x=\pm1$，条件均值为 $\epsilon U_x$。若满足下列条件之一，则仅靠这些二值报告，真空和两种单源的记录律在跳过任意固定内窗后仍两两互奇。

1. 有
$$
           \limsup_{j\to\infty}
            \frac{2^{3j}(a_j^*)^2}{V_{2^j}+Y_{2^j}}>0 .              \tag{1}
$$
2. 对某个常数 $C$，$K(x)\le C A(x)^2$，$A(r e_1)\le C A(2r e_1)$，并且
$$
              t_*(v)\le C t_*(u)
                 \quad (|v|_\infty\ge |u|_\infty\ge1).              \tag{2}
$$

给定任意内窗，还可在窗外选有限个点，取二值报告的**非负加权和**再截到 $[-1,1]$，使在任意预定有限多个根的第一、第二色源下分别逼近 $+1,-1$，在真空下逼近零，误差均在二阶均值中任意小。

例如若 $A(x)\asymp(1+|x|)^{-a}$，$K(x)\lesssim(1+|x|)^{-2a}$，$a<3/2$，则 (1) 成立。若 $a=3/2$ 且 $G(x)\asymp(1+|x|)^{-g}$，$g\le a$，则第二组条件成立。一般温度上尚未证明 (1) 或第二组假设。以下的二点上界不需要这些条件。

## 单源振幅的二点核

暂取根 $o=0$，写 $A_x=A(x)$，$A_{xy}=A(x-y)$，$G,K$ 同理。由 Fourier 展开直接得到
$$
  \eta_o^X(U_x)=A_x/2,\qquad
  \eta_o^X(U_xU_y)=\eta_o^Y(U_xU_y)
       =\tfrac14\big(a_{o+2x-2y}+a_{o+2y-2x}\big).                    \tag{3}
$$
对 $w=x-y$ 有
$$
 \boxed{\quad
   a_{o+2x-2y}\le A_y A(w)+K(w)
                     +\frac{G_y}{G(w)}\,[A(w)^2+K(w)] .
 \quad}                                                             \tag{4}
$$
确实，记 $C(P)$ 为归一化荷矩，$H_{uv}(z)=C(2z-u-v)$。对固定远端 $b$ 有
$$
 C(o+2x-2y-b)G_{xy}
     \le H_{xo}(y)H_{yb}(x)+K_{xy} C(o+x-y-b).
$$
右侧第一项把 $H_{xo}(y)$ 写成其共轭。三项的双定向展开中，和方向均为 $o+3x-3y-b$，差方向分别为 $o+x-y-b,\ o-x-y+b,\ o-x+y-b$。所以正是[单定向的四端三角式](../../switch/identity.md)。除以 $G(b)$ 并送远端，最后一个因子经[复 Wick 上界](../../sector/matching.md)至多留下 $G_{xy}+G_y$。再用[同号荷的交换三角式](../../embedding/association/three-shell.md#不同根的一次损失)
$$
                  H_{xo}(y)\le A_yG_{xy}+G_yA_{xy}
$$
即得 (4)。标签允许重合。

令 $R=2^j$，$S_j=(R/4)e_1+Q_{\lfloor R/64\rfloor}$，只取充分大 $j$。当 $x,y\in S_j$ 时 $|x-y|_1\le\min(|x|_\infty,|y|_\infty)$。由[位置比较](../../embedding/association/relative.md#以访问概率抽点)，$A_x,A_y\le A_{xy}$，$G_x,G_y\le G_{xy}$。故 (4) 给
$$
 \begin{aligned}
  0\le\eta_o^X(U_x U_y)&\le C[K_{xy}+A_{xy}^2],\\
  \eta_o^X\!\left[\left(\sum_{x\in S_j}B_x\right)^2\right]
     &\le C R^3(Y_R+V_R).
 \end{aligned}                                                       \tag{5}
$$
第二行表示和的二次矩，约定对报告随机性也取平均。两条界对第二色同样有效。真空的不同点相乘更简单，$\mu(B_x B_y)=\epsilon^2K_{xy}/2$。任意固定根 $o$ 只要取 $j$ 充分大，(5) 同样成立。

## 对任意固定测试的首项

先设 $j\to\infty$ 沿
$$
                         a_j^*\ge 2^{-7j/4}.                         \tag{6}
$$
置 $L_j=\sum_{x\in S_j}A(x)\ge c R^3 a_j^*$，则对每个固定的报告柱函数 $f$ 和每个固定根 $o$，
$$
 \begin{aligned}
   \mu\left(f\,\frac{2\sum_{S_j}B_x}{\epsilon L_j}\right)&\to0,\\
   \eta_o^X\left(f\,\frac{2\sum_{S_j}B_x}{\epsilon L_j}\right)&\to\eta_o^X(f),\\
   \eta_o^Y\left(f\,\frac{2\sum_{S_j}B_x}{\epsilon L_j}\right)&\to-\eta_o^Y(f).
 \end{aligned}                                                       \tag{7}
$$
取 $j$ 充分大，先积掉报告随机性，$f$ 变为固定振幅多项式 $\sum_P c_P Z_P$，其中 $c_P=c_{-P}$，$Z_P=e^{\mathrm i P\cdot\theta}$，每个远处 $B_x$ 另给 $\epsilon U_x$。真空一式因两枚同址腿均须接到固定窗，逐腿交换给 $O_f(G(x)^2)$，由 (6) 即够。

在第一色源下
$$
 \eta_o^X(f)=\sum_{\sigma=\pm1}\ \sum_{P:\,\sum P=1-\sigma}
                            c_P a_{P+\sigma o}.
$$
这是把远端取负号，另一选择由共轭给相同结果。再插入 $2U_x$，一类项是 $a_{2x-Q}$，$Q$ 为固定一荷，系数按 $P,\sigma$ 同时反号后正与上式相同。另一类是 $a_{P'-2x}$，$P'$ 为固定三荷。后者沿固定边组移到 $3o$，在 $C(3o-2x-b)$ 中先把 $b$ 的腿与 $o$ 的一枚腿交换，得
$$
                     a_{P'-2x}\le C_{P'} K(x-o)\le C_{P'} G(x)^2 .
$$

对于第一类，按 $S_j$ 中 $A(x)/L_j$ 抽点，有
$$
   G(x)^2/A(x)\to0,\qquad A(x-z)/A(x)\to1
                   \quad\text{每个固定 }z\text{，依概率}.
$$
前者由 (6) 和 $G(x)\le C/R$，后者对每个坐标用单调性沿线求和，$\sum_{S_j}|A(x-z)-A(x)|\le C_z R$，再除以 $L_j$。故由[相对一荷分离](../../embedding/association/relative.md#结论)，$a_{2x-Q}/A(x)\to a_Q$ 依概率成立。比值由沿固定边组移荷一致有界，于是也按均值成立。两类相加即得第二行。交换两色使 $U$ 变号，得到最后一行。

## 一个尺度上有固定比例

在 (1) 的子列上，(6) 成立，且由 (5)，(7) 中的归一化和在所有相应律下有统一二阶矩。因报告柱函数在二阶空间稠密，(7) 是这些空间中的弱收敛。取真空和给定的有限多份两色源的二阶空间的直和，归一化和的共同向量弱收敛到各分量分别为 $0,+1,-1$ 的向量。因此可取只用尾部指标的有限凸组合，在各二阶空间同时强逼近这些常数。也可直接逐次选取子列，使已减去弱极限的向量之间的内积绝对值可和，再取算术平均。截到 $[-1,1]$ 不增大误差。由可以跳过任意有限窗，得到检测和互奇。

## 累积许多尺度

设第二组条件成立。由[普通臂的平方和发散](../../embedding/association/arm-square.md#应用)及位置比较，
$$
 v_j=2^{3j}(a_j^*)^2,\qquad
 W_j=1+\sum_{l\le j}v_l\asymp V_{2^j}\to\infty,\qquad
 Y_{2^j}\le C W_j.
$$
如果 $\limsup v_j/W_j>0$ 则回到 (1)。设 $d_j=v_j/W_j\to0$。则 $\sum_j d_j=\infty$，因为 $W_{j-1}/W_j=1-d_j$。不满足 (6) 的指标有 $v_j\le 2^{-j/2}$，丢去这些指标仍有 $\sum d_j=\infty$。以下只在足够大的保留指标上求和。记
$$
                          T_j=\frac{2\sum_{S_j}B_x}{\epsilon L_j}.
$$
由 (5)，$\mathbb E T_j^2\le C_\epsilon/d_j$ 在各律下一致成立。

对 $k\ge j+2$，$x\in S_j,y\in S_k$。有 $|x-y|_\infty\asymp 2^k$ 且 $|x-y|_\infty\ge |x-o|_\infty$。由倍数比较和 $K\le C A^2$，
$$
      A_{xy}\le C a_k^*,\qquad K_{xy}\le C(a_k^*)^2.
$$
在 (4) 与其换位式中，各余项有
$$
     \frac{G(x-o)}{G(w)}[K(w)+A(w)^2]
        \le C G(x-o)\,t_*(w) A(w)
        \le C A(x-o) A(w).
$$
对 $y-o$ 的对应项也成立，因其与 $w$ 的距离尺度相当，且 (2) 在固定倍数内可双向比较所需的比值。具体说，若 $|y-o|_\infty>|w|_\infty$，由 $G(y-o)\le g(|y-o|_\infty)$，$G(w)\ge g(3|w|_\infty)$；取轴点 $u$ 在 $|w|_\infty/4$ 和 $v$ 在 $4|w|_\infty$，(2) 给 $g(|u|)/g(|v|)\le C A(u)/A(v)\le C'$。故两个 $G$ 双向可比。由此
$$
   |\eta_o^X(T_j T_k)|+|\eta_o^Y(T_j T_k)|\le C_\epsilon,\qquad
   |\mu(T_j T_k)|\le C_\epsilon a_k^*/a_j^* .
$$
只需前一条一致上界，真空的右端同样有界。

故对任意保留指标的有限段 $J$，
$$
    \mathbb E\left(\sum_{j\in J}d_j T_j\right)^2
       \le C_\epsilon\left[\sum_{j\in J} d_j+
                             \left(\sum_{j\in J}d_j\right)^2\right].
$$
相邻项只需 Cauchy–Schwarz 和对角估计。现在选取趋远且满足 $\sum_{j\in J}d_j\ge1$ 的有限段，将加权和除以该段权重总和。由 (7) 及上式，重新得到二阶空间中的弱收敛，沿用上一节的凸组合即证。

本结论涉及任意非零强度的**单轴**逐点信号。即使 $\epsilon$ 很小，不同点仍共用同一个内部轴；[有噪点积记录](equivalence.md)不预置这种方向参照。
