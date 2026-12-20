# 物理层对数在任意低能带上的最优对数损失

取有限横层 $\Lambda$，每点单位 $S^{N-1}$，$N\ge2$，竖向单点核 $e^{v x\cdot y}$，$v>0$，乘积为 $C$。允许每个单点核再按首值归一，结论不变。设 $U=e^{B/2}$，$B$ 为任意有界实乘子，定义
$$
   X=U C^{1/2}/\sqrt\lambda,\quad
   T=XX^*,\quad G=X^*X,\quad H=-\log T,\quad K=-\log G,\quad
   P_E=\mathbf1_{\{H\le E\}},\quad \lambda=\|UC U\|.
$$
这里的 $H$ 在**物理层**，与[半层](dirac.md) $K$ 的横键导数有不同的有界性。以下对原始无截断模型给出算子估计，推导待复核。

## 结论

令 $F$ 是固定有限支撑上的球面多项式乘子，总次数至多 $d$，$E\ge0$，$b_E=1+E/\log(2+E)$。则
$$
 \boxed{\qquad
       \|T^{\pm1/2} F T^{\mp1/2}P_E\|
                               \le C_F b_E^{d/2}.
 \qquad}                                                            \tag{1}
$$
这里与下文的 $C_F$ 可依赖 $N,v$ 和固定测试，不依赖横层大小、层内势 $B$ 或 $E$。进一步，有
$$
       \|\operatorname{ad}_H^j(F) P_E\|
               \le C_F [C(j+d\log b_E)]^j,\qquad j\ge1 .             \tag{2}
$$
对一个真实横键 $V_e=x_i\cdot x_k$，令 $T(t)=e^{t V_e/2}T e^{t V_e/2}$，保持原归一化因子不变。则在 $\operatorname{Ran}P_E$ 上对数的导数存在，且
$$
 \boxed{\quad
       \|[H,V_e]P_E\|+
       \left\|\left.\frac{d}{dt}\log T(t)\right|_{t=0} P_E\right\|
                  \le C_{N,v}\log(2+E) .
 \quad}                                                             \tag{3}
$$
这里是右乘 $P_E$ 后的算子范数导数。随 $t$ 重作首值归一也有 (3)，常数可增加一。两个对数损失在 $B=0$ 的例子中都不能删去。因此不能将半层横键变分的全空间范数界直接搬给物理层。上述各项均只在**输入端**限能。

## 半步相似作用

写 $X=QG^{1/2}=T^{1/2}Q$，$Q$ 为酉。按极分解，
$$
 \begin{aligned}
    Q^*T^{-1/2}FT^{1/2}Q&=C^{-1/2} F C^{1/2},\\
    Q^*T^{1/2}FT^{-1/2}Q&=C^{1/2} F C^{-1/2}.
 \end{aligned}                                                       \tag{4}
$$
第一式可先用 $FX=XC^{-1/2} F C^{1/2}$，第二式用伴随在有限能量输入上的配对。以下给出右边的定义域控制。记 $S$ 为 $F$ 的支撑，$L_S$ 为 $S$ 内球谐次数的总和。每次乘单个坐标只在该点改变一次球谐次数。因此对固定输入表，$F$ 只输出 $\mathbf l'$ 满足 $\sum_{i\in S}|l_i-l_i'|\le d$ 的分量。每个这样的分量上，$C^{\pm1/2}$ 所付的比至多
$$
                  C_F(1+\textstyle\sum_{i\in S} l_i)^{d/2},
$$
由[相邻球谐本征值比](pick.md#bessel-商的两个约束)的线性上界即得。对固定的差表 $\mathbf l'-\mathbf l$，不同输入表的输出彼此正交，且可能的差表数有界，故
$$
             \|C^{\pm1/2} F C^{\mp1/2}\xi\|
                  \le C_F \|(1+L_S)^{d/2}\xi\| .                      \tag{5}
$$
先按有限次数投影证明，再按图范数延拓。对于第一式的右端，所需乘积可按 $C^{-1/2}$ 闭性定义。第二式的输入取 $Q^*\operatorname{Ran}P_E$，包含在 $\operatorname{Ran} G^{1/2}=\operatorname{Ran} X^*\subset\operatorname{Ran} C^{1/2}$，所以也可直接作乘积。

取 $\xi=Q^* P_E u$，$\|u\|\le1$。由[独立 Poisson 上界 (3)](poisson.md#占据与能量)，每个 $\theta\ge0$ 都有
$$
         \|e^{\theta L_S/2}\xi\|^2\le
                       \exp(E+v|S|(e^\theta-1)).
$$
因此 $\|\mathbf1_{\{L_S\ge m\}}\xi\|^2$ 在 $m\ge v|S|$ 时至多
$e^E(ev|S|/m)^m$，且总不超过一。取充分大常数 $C_{S,v}$，在 $m\ge C_{S,v} b_E$ 时已至多 $e^{-m}$，因为 $m\log(m/(e^2 v|S|))\ge E$。于是
$\|(1+L_S)^{d/2}\xi\|^2\le C_{d,S,v} b_E^d$，由 (4)、(5) 得 (1)。空支撑情形直接成立。

## 各阶导数

对 $T^z F T^{-z}P_E$，在直线 $\Re z=\pm1/2$ 由 (1) 与酉共轭控制，虚轴上由 $\|F\|$ 控制。先在有限能量向量间应用三线定理，再取上确界，得
$$
                  \|T^z F T^{-z}P_E\|
                    \le C_F b_E^{d|\Re z|}\qquad(|\Re z|\le1/2).
$$
在原点取半径 $\min(1/4,j/(1+d\log b_E))$ 的圆周作 Cauchy 估计，得到 (2)。这也在能量有限的输入上给出各阶对易子的定义。特别地 $F P_E$ 的输出有半步正指数能量矩，不只是在同一能带内控制矩阵元。

## 真实横键的对数微分

记 $W=V_e$。先说明微分的定义域。固定一张有限横层，允许本段常数依赖该层。在小实 $t$ 下，
$$
     \left\|C^{-1/2}\frac{e^{-tW/2}-I}{t}C\right\|\le C' .           \tag{6}
$$
只需在两个点上计算。若输入总次数为 $m$，$W^k$ 的输出总次数至多 $m+2k$。由[次数阶乘界](sparse.md#指数中间过程的次数权)，左端去掉差商改成 $W^k$ 后，在该输入上有上界
$$
          C_0^{m+2k}\sqrt{(m+2k)!}\,\frac{C_0^m}{m!} .
$$
右端 $C$ 的界由两点单点级数 $C_0^l/l!$ 及二项式系数至多 $2^m$ 得到。用 $(m+2k)!\le2^{m+2k}m!(2k)!$ 和 $\sqrt{(2k)!}\le2^k k!$，对 $m$ 求和后至多为 $C_1^{k+1} k!$，故 (6) 由幂级数成立。

写 $R_r=(T+rI)^{-1}$，$R_{r,t}=(T(t)+rI)^{-1}$。注意
$$
       \frac{T(t)-T}{t}
         =e^{tW/2}\left(
                \frac{I-e^{-tW/2}}t T+
                T\frac{e^{tW/2}-I}t\right).
$$
右侧两项合起来可写为 $e^{tW/2}X Z_t$，其中 $Z_t$ 范数对小 $t$ 一致有界。第一项使用 (6) 及 $[W,U]=0$，第二项用 $T=XX^*$。由于 $T(t)=(e^{tW/2}X)(e^{tW/2}X)^*$，有
$$
     \left\|R_{r,t}\frac{T(t)-T}{t} R_r P_E\right\|
         \le C'_E r^{-1/2}\quad(0<r\le1).
$$
在 $r\ge1$ 时可用 $C' r^{-2}$。这些是可积界。对 $r$ 从正数积分到有限上限，先取两个正算子的截断对数差，再撤去截断。由于 $\log T$ 在 $\operatorname{Ran}P_E$ 上有界，所得强极限也保证这些输入属于 $\log T(t)$ 的算子域，直接用谱积分与 Fatou 即可。随后取 $t\to0$，由范数支配收敛可在该输入带上微分，得
$$
  \left.\partial_t\log T(t)\right|_{t=0}P_E
     =\int_0^\infty R_r(WT+TW)R_rP_E\,\frac{dr}2
     =\Psi(\operatorname{ad}_H)(W)P_E,\qquad
      \Psi(x)=\frac x2\coth\frac x2,\quad \Psi(0)=1.                  \tag{7}
$$
末式是逐个本征矩阵元的标量积分。若重作首值归一，对数首值导数的绝对值至多 $\|W\|$，由首向量或直接比较正实核得到。

为取得体积一致的 (3)，使用
$$
     \Psi(x)=1+\frac\pi2\int_{\mathbb R}
                         \frac{1-\cos(tx)}{\sinh^2(\pi t)}dt .
$$
按 $1/\sinh^2(\pi t)=4\sum_{k\ge1}k e^{-2\pi k|t|}$ 逐项积分得到 $1+2\sum_{k\ge1}x^2/((2\pi k)^2+x^2)$，即双曲余切部分分式。后者也可将 $\cosh(x(t-1/2))$ 在 $[0,1]$ 上按 Fourier 级数展开，在零求值得到。公式中将 $\cos(tx)$ 换为对 $W$ 按 $e^{\pm itH}$ 酉共轭的平均，右乘 $P_E$。分子的范数至多
$$
            \min\{2\|W\|,\ C_{N,v} t^2\log^2(2+E)\},
$$
由 (2) 的二阶估计积分两次即得。按 $|t|=1/\log(2+E)$ 分开积分给 (3)。

## 对数阶确实出现

取仅有两个点的横层，$B=0$，写 $z(x)=x^1+i x^2$。令 $u_l$ 是 $z(x)^l\overline{z(y)}^l$ 的二阶归一，能量记为 $E_l$。一次横键 $W=x\cdot y$ 在 $u_l$ 与 $u_{l+1}$ 间的矩阵元为
$$
             \langle u_{l+1},W u_l\rangle
                 =\tfrac12\,\frac{l+1}{l+N/2}.
$$
事实上只有 $z(x)\overline{z(y)}/2$ 这一项贡献，两点的单点模方矩比由球面偶矩给出。由单点谱比
$$
       E_{l+1}-E_l=2\log(2+l)+O_{N,v}(1),
       \qquad E_l\asymp l\log(2+l)
$$
对大 $l$ 成立。因此该矩阵元分别乘能量差或其 $\Psi$ 函数，均给 $c_{N,v}\log(2+E_l)$ 的模下界。这证明了 (3) 的阶数不能一般改小。半步相似作用的对应矩阵元还给出 (1) 在 $d=2$ 时的同阶下界。
