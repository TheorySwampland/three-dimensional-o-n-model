# 沿正场开链传递两场的条件圆周二点

三维最近邻铁磁单位球面，$N=3,4$，$\beta$ 在任一正紧区间 $J$ 内。$X$ 为场方向，$Y,Z$ 为另外两根正交轴。$M_\beta(h)$ 表示正场体磁化，$M_\beta(0)=m_\beta$。本页为研究推导，待复核。

## 结论

任意 $0<\gamma<1/5832$，在 $J$ 上一致地有

$$
   \boxed{\qquad
      0\le M_\beta(h)-m_\beta\le C_\gamma h^\gamma,
        \qquad
      |m_{\beta'}-m_\beta|\le C_\gamma |\beta'-\beta|^{6\gamma/(5+6\gamma)} .
           \qquad}                                                   \tag{1}
$$

$0<h\le1$。两个温度不要求处在同一分支。此处在所有有序点也能使用，包括任意接近磁化消失处的点，改进了[轴向矩的对数界](moment.md)。若 $m_\beta=0$，原单元[平方和的端点结论](../../../ising-to-o-n/work/uniform-phase-diagram/ordering/bubble.md)的场指数 $1/125$ 与变温指数 $3/314$ 更大。

证明把[混合场 Gram 矩阵](../../../ising-to-o-n/work/xy-threshold/field.md#两个不同场的-gram-矩阵)用于两张逐边有序、允许不均匀的条件圆周图。沿[正场开链](visit.md)中每次访问走一步，步数的平均密度可以支付 Gram 估计中较小的条件角磁化。比较整段两端时，低场的条件横向二点仍需估计。下节从三条指定路径给它的九次矩，足以在三维空间中按段长度取到负幂。

## 条件横向二点的九次矩

本节允许 $N\ge3$ 任意、有限铁磁图与任意非负同轴场。给定 $XZ$ 平面以外的全部坐标，记平面半径为 $r_i$，条件角期望为 $\langle\cdot\rangle_r$，置 $K_{ij}=\langle Z_i Z_j\rangle_r$、$G_{ij}=\mathbb E K_{ij}$，保留半径因子。对每个整数 $p\ge1$，

$$
       \boxed{\qquad 2^{p^2-p}\mathbb E K_{ij}^{p^2}\le p!G_{ij}^p .\qquad}   \tag{2}
$$

这是[条件四次矩](../../../ising-to-o-n/work/uniform-phase-diagram/arm/conditional.md)的同阶推广，下文用 $p=3$。在条件配对图上给 $i,j$ 各加 $p$ 枚编号标签，指定第 $l$ 枚 $i$ 标签走至第 $l$ 枚 $j$ 标签，均不得接至场腿，位置重合也保留编号。把各路颜色固定为 $Z$，以条件配分归一的总权为 $W_p$。

依[抽掉所有场路](../../../ising-to-o-n/work/uniform-phase-diagram/arm/conditional.md#一两条路都避开场)，给定所抽路径后，余图是随机半径 $R_i\le r_i$ 上的零场圆周。对 $p$ 条指定连接仍是同一个无标签的混合权。确实先抽的每次访问只把该点剩余的圆周分母起始维数加二，乘独立 Beta 半径再按余配分加权即可。写 $K',W'_p$ 为该零场余图的读数，$C_l$ 为余图的 $l$ 倍角差的余弦均值。由零场旋转与配对，

$$
       K'=R_iR_j C_1/2,\qquad
       2^p p! W'_p=(R_iR_j)^p C_p.
$$

第二式把 $i$ 的每枚标签换为 $X+\mathrm i Z$，$j$ 的每枚换为 $X-\mathrm i Z$。同号不能相连，相反号收缩给二，有 $p!$ 种等权匹配。由[圆周谐波下界](../../../ising-to-o-n/work/embedding/charge-axis.md#整数电荷的二次幂下界)，$C_p\ge C_1^{p^2}$。故 Jensen 给 $2^p p! W_p\ge (2K_{ij})^{p^2}$。

再平均可见分量，恢复原球面图，所有指定路径仍不遇场。此时可以改用两根横轴 $Y,Z$，以 $\zeta=Y+\mathrm i Z$ 作同一配对计数。由[单侧荷上界 (2)](../../../ising-to-o-n/work/phase-diagram/charge.md)，

$$
   2^p p!\mathbb E W_p=\mu(\zeta_i^p\bar\zeta_j^p)
               \le p!\mu(\zeta_i\bar\zeta_j)^p=p!(2G_{ij})^p.
$$

所以 (2) 成立。下文只需其三路情形

$$
                  \mathbb E K_{ij}^9\le (3/32) G_{ij}^3 .
                                                                    \tag{3}
$$

## 两张有序圆周图

取同一有限图上两组逐边有序的圆周耦合 $J^0\le J^1$，允许共同的零角固定点 $o$，用它表示所有场。写 $C^s_{ij}$ 为角差余弦的期望，$q_i^s=C^s_{io}$，假定 $q^1$ 各点严格正。对一条边 $ij$ 写 $d_{ij}=C^1_{ij}-C^0_{ij}\ge0$。固定任意锚点 $x$，则

$$
        U_i=\frac{C^0_{xi}}{C^1_{xi}},\qquad
        q_x^1 |U_i-U_j|
                  \le 2\sqrt{d_{ij}/(q_i^1 q_j^1)}.                 \tag{4}
$$

证明用[混合场 Gram (3)](../../../ising-to-o-n/work/xy-threshold/field.md#两个不同场的-gram-矩阵)。对同奇偶的中性荷 $u$，存在向量 $v_u$，使

$$
 \langle v_u,v_v\rangle=C^1((u+v)/2)C^0((u-v)/2).
$$

两份角的和差变换后，先按 $J^0$ 作双角余弦乘积的幂展开，再将第一份额外的 $(J^1-J^0)$ 按每边的整数 Fourier 级数展开。每条新边的两角指数相同，系数非负，故仍为实 Gram 表示。把 $o$ 也作自由点积分即可。对 $w=v_{i-j}-v_{j-i}$、$v=v_{2x-i-j}$，用顶点代表单位荷，则

$$
 \begin{aligned}
   \|w\|^2&=2d_{ij},\\
   \langle w,v\rangle&=C^1_{xj}C^0_{xi}-C^1_{xi}C^0_{xj},\\
   \|v\|^2&=C^1(2x-i-j)\le 2 C^1_{xi} C^1_{xj}.
 \end{aligned}
$$

末式用[同号四腿配对](../../../ising-to-o-n/work/switch/identity.md)。又 $C^1_{xi}\ge q_x^1 q_i^1$，由圆周 Ginibre 及垂直正弦二点非负。于是 Cauchy 给 (4)。

## 对一段的两端

在边长 $L$ 的偶周期立方体取 $0<h_0<h_1=h\le1$，$V=L^3$。按[半径的随机序](frequency.md#三维模型的实际撤场)，对 $r_i^s=\sqrt{X_i^2+Z_i^2}$ 的两张表作 $r^0\le r^1$ 的耦合。可按平移和立方对称平均。两张条件圆周图采用

$$
      J_{ij}^s=\beta r_i^s r_j^s,\qquad J_{io}^s=h_s r_i^s .
$$

令 $g_i^s=r_i^s q_i^s$、$a_i=g_i^1-g_i^0\ge0$，$K^s$ 如 (3)。记两个局部均值差为

$$
 B=\mathbb E[(r_i^1)^2-(r_i^0)^2],\qquad
 D=\mathbb E[r_i^1 r_j^1 C^1_{ij}-r_i^0 r_j^0 C^0_{ij}]
                                                     \quad(i\sim j).
$$

由[纵横支配](../../../ising-to-o-n/work/continuity/real-wick.md#被标记的一条路)，有 $0\le r_x^s r_y^s C^s_{xy}-g_x^s g_y^s\le 2 K^s_{xy}$，对角也成立。故对于连接任意两点 $x,y$ 的任意最近邻路 $P$，有

$$
 \begin{aligned}
    a_x g_y^1
    &\le g_x^1g_y^1-g_x^0g_y^0\\
    &\le g_x^1 g_y^1(1-U_y)+r_x^1r_y^1-r_x^0r_y^0+2 K^0_{xy}\\
    &\le 2\sum_{ij\in P}\sqrt{d_{ij}/(q_i^1 q_j^1)}
              +(r_x^1-r_x^0)+(r_y^1-r_y^0)+2 K^0_{xy}.
 \end{aligned}                                                       \tag{5}
$$

第二步使用 $g_x^1g_y^1 U_y\le r_x^1r_y^1 C^0_{xy}$，末步从 $U_x=1$ 沿路用 (4)，步数可重复。

## 开链访问作平均

给定两表后，只在高场角图中按[每一次访问](visit.md#条件圆周与每一次访问)抽全体开链。令 $u_i$ 为点 $i$ 的条件平均访问数，$M_{ij}$ 为该页两腿各接场的权。于是

$$
        c(g_i^1)^4\le u_i\le Cg_i^1,\qquad
      \mathbb E[\#\{ij\text{ 上的开链步}\}\mid r^0,r^1]
                   =\beta M_{ij}\le C g_i^1 g_j^1.                  \tag{6}
$$

每条链任取方向，切成连续不交的 $n$ 次访问段，最后小于 $n$ 的部分留空。段集记作 $\mathcal B$。对非负点表 $v$，写 $\bar v_B=n^{-1}\sum_{a\in B}v_{x_a}$，允许访问重合。定义

$$
           W=V^{-1}\mathbb E\sum_{B\in\mathcal B}
                         n\bar a_B\bar g_B^1 .
$$

在每段内将 (5) 对全部有序访问对求和再除以 $n$，包括同一个访问。每一步最多出现 $n^2$ 次，故步项总贡献由 (6) 至多为

$$
   C n\,\mathbb E\left[g_i^1 g_j^1\sqrt{d_{ij}/(q_i^1 q_j^1)}\right]
       \le C n\sqrt{\mathbb E[r_i^1r_j^1 d_{ij}]}\le C n\sqrt D.
$$

半径项支付 $C\mathbb E[u_i(r_i^1-r_i^0)]\le C B$。

对最后的 $K^0$ 项，以 $P_{xy}$ 记给定两表时，所有段中从 $x$ 的一次访问到 $y$ 的一次访问的有序对数的条件期望。由 (6)、[两次访问界 (5)](visit.md#两次访问之间的路径)及 $H_i\le C$，

$$
        \sum_y P_{xy}\le C n,\qquad
        P_{xy}\le C K^1_{xy}+C\mathbf1_{x=y},\qquad
        P_{xy}=0\quad (|x-y|_\infty>n).
$$

取 $L>4n$。先用八次 Hölder，再在两份半径上用九次 Hölder 及 (3)，得到

$$
 \begin{aligned}
     n^{-1}\mathbb E\sum_y P_{xy} K^0_{xy}
        &\le C\left(n^{-1}\mathbb E\sum_y P_{xy} (K^0_{xy})^8\right)^{1/8}\\
        &\le C\left(\frac{1+\sum_{|x-y|_\infty\le n}
                   (G^1_{xy})^{1/3}(G^0_{xy})^{8/3}}n\right)^{1/8}.
 \end{aligned}
$$

这里 $G^s=\mathbb E K^s$。取 $L\to\infty$，由[横向轴向界](../../../ising-to-o-n/work/uniform-phase-diagram/arm/transverse.md#避免预先指定相关长度)，两份 $G^s$ 都至多为 $C/(1+|x-y|)$。综上

$$
    \limsup_L W\le C\limsup_L(n\sqrt D+B)
                              +C(\log(2n)/n)^{1/8}.                 \tag{7}
$$

## 从访问回到磁化

在所有访问上把 $a_i/u_i$ 作为读数，其每点期望恰为 $\mathbb E a_i=M_{h,L}-M_{h_0,L}$。先估算留空部分，其访问数每点期望至多 $nh/2$，因为链数平均为场腿数的一半。由 (6)，$a_i/u_i\le C u_i^{-3/4}$，而在全体访问上读 $u_i^{-1}$ 的每点期望是一。因此留空贡献至多 $C(nh)^{1/4}$。

对长度 $n$ 的完整段，记 $b_B=\overline{(1/u)}_B$。由 (6)，$a_i\le g_i^1\le C u_i^{1/4}$，且 $u_i\le Cg_i^1$。因此

$$
     a_i/u_i\le C a_i^{1/9}(1/u_i)^{7/9},\qquad
        (\bar g_B^1)^{-1}\le C b_B.
$$

先对第一式在段内用 Hölder，再用第二式得到

$$
     \overline{(a/u)}_B\le C\bar a_B^{1/9} b_B^{7/9}
                       \le C(\bar a_B\bar g_B^1)^{1/9} b_B^{8/9}.
$$

对所有段及随机性按 $n/V$ 求和，$b_B$ 的积分至多一。再用 Hölder 得

$$
         M_{h,L}-M_{h_0,L}
                     \le C W^{1/9}+C(nh)^{1/4}.                    \tag{8}
$$

## 取极限与变温

先固定 $n$ 及两个正场取体极限，再送 $h_0\downarrow0$。在此顺序下，$B$ 由一个横向平方给出，$D$ 为总点积减去 $N-2$ 份横向二点的增量。每一份横向读数均可用[固定窗 (2)](../../../ising-to-o-n/work/uniform-phase-diagram/ordering/bubble.md#结论)，总点积用[能量 (2)](../../../ising-to-o-n/work/uniform-phase-diagram/arm/thermal.md#结论)。故两者的极限均至多 $C h^{1/36}$。由 (7)、(8) 得

$$
          M_\beta(h)-m_\beta\le
          C\left(n h^{1/72}+(\log(2n)/n)^{1/8}\right)^{1/9}
                                   +C(nh)^{1/4}.
$$

取 $n=\lceil h^{-1/81}\rceil$，得 (1) 第一式。

变温比较需要注意，原单元在 $m_\beta=0$ 时使用的平方根估计若直接应用在正磁化点，损失会随 $m_\beta$ 改变。记 $\Delta=|\beta-\beta'|$。用[正场变温 (2)](../../../ising-to-o-n/work/uniform-phase-diagram/arm/thermal.md#结论)及 $M\le1$，先得

$$
             |m_\beta-m_{\beta'}|
                      \le C_\gamma h^\gamma+C\Delta h^{-5/6}.
$$

取 $h=\Delta^{6/(5+6\gamma)}$，即给出温度连续模。
