# 非均匀单环的真键与有符号四阶矩阵

**定理。** 取 $N=d+1\ge3$，零场单位球面铁磁有限单环，边强任意非负。以 $p,q$ 为环上一条边的两端，记 $C_{ij}=\sigma_i\cdot\sigma_j$，$G_{ij}=\langle C_{ij}\rangle$，$S_w=\sum_i w_i\sigma_i$。则
$$
      \boxed{\quad
           \operatorname{Cov}(C_{pq},|S_w|^2)
                    \le\frac2N G_{pw}G_{qw}
               \quad\text{对每个实列 }w .
         \quad}                                                       \tag{1}
$$
特别对环上任意另一对点 $i,j$，有[两键夹逼](../../dimer-hit/direct.md#结论)
$$
 \frac{(\sqrt{G_{ip}G_{jq}}-\sqrt{G_{iq}G_{jp}})^2}{N}
       \le \operatorname{Cov}(C_{ij},C_{pq})\le
 \frac{(\sqrt{G_{ip}G_{jq}}+\sqrt{G_{iq}G_{jp}})^2}{N}.
$$
可在环上任意点悬挂只以该点相交的任意零场图，同时将 $w$ 和第二对点扩展到全图。给定整个环后，各悬挂图独立，其中线性组合的条件均值是接点自旋的常数倍，迹方差为常数。故 (1) 可在各悬挂图作条件回归后直接使用。$pq$ 仍须是指定环的一条边。本页没有证明两个端点在原环上互不相邻时的有符号比较。

以下保留[三分量证明](heat-edge.md)的热核微分方法，把标量首次穿越换为矩阵首次穿越。这样在 $d=2$ 时不需要单变量的分段计算，而在 $d>2$ 时要保留[无穷小热缝证明](discrete-loop.md#一条矩阵值谱的行和)中的一项谱余量。二维自旋的[四点环反例](square-signed.md)表明维数限制不能完全删去。

## 矩阵检验

删去 $pq$ 后先假设留下的路径边强均严格正，$J\ge0$ 表示测键 $pq$ 的强度。用[热核微分式](heat-seam.md)的记号，固定 $p$ 于 $X$ 轴，选任一横向 $Y$，置
$$
 \begin{gathered}
  m=G e_p,\qquad g=m_q,\qquad K=G-mm^\mathsf T,\qquad A=-K',\\
  H=m',\qquad T_i=\langle Y_iY_q\rangle,\qquad
  R=d(T-H),\qquad D=J(g-J T_q).
 \end{gathered}
$$
撇号对 $J$ 求导。路径连通保证 $g>0$，并有 $g'=\operatorname{Var}C_{pq}>0$。由[单场 Schur 比较](variance-turn.md#只用一个场增量)，(1) 等价于
$$
                         A\succeq\frac{R R^\mathsf T}{2Ng}.           \tag{2}
$$
两边在 $p$ 行列都为零，只需检验 $w_p=0$ 的列。还会使用 $K e_q=H+dT$。

## 路径初值

先证 $J=0$ 时 (2) 在 $w_p=0$ 的子空间严格成立。给每条路径边记球谐零次到一次、一次到二次的相邻特征值比分别为 $u_e,v_e$，均在 $(0,1)$ 内。记 $L_u$ 为两点间各 $u_e$ 的乘积核，$L_v,L_{1/u}$ 同理。此时 $G=L_u$。由条件于路径的一段 $[i,j]$ 后对两边作回归可得
$$
               G'=\frac gN (L_{1/u}+d L_v-N L_u).                  \tag{3}
$$
确实 $\mathbb E[C_{pq}\mid(\sigma_x)_{x\in[i,j]}]
   =g C_{ij}/L_u(i,j)$，而 $C_{ij}^2$ 的期望为
$(1+d L_u(i,j)L_v(i,j))/N$，由二次球谐沿路相乘得到。

$L_{1/u}+L_u$ 在 $m^\perp$ 上的二次型为零。若 $m_i=L_u(p,i)$，则其 $ij$ 元恰为 $m_i/m_j+m_j/m_i$。因此对 $z^\mathsf T m=0$，
$$
     z^\mathsf T A z=\frac gN z^\mathsf T[(N+1)L_u-d L_v]z .
$$
方括号严格正定。事实上 $(N+1)L_v^{-1}\succ d L_u^{-1}$，由[路径精度的逐边式 (4)](../../dimer-hit/cubic/cycle-matrix.md#共用的预解式)比较 $t=d$ 与 $t=d+2$ 即得。两端单点项增加，每条边的和、差系数也都严格增加，因为该文式 (5) 的极小能量在非零端值下随 $t$ 严格增加。取更大 $t$ 的极小函数即可看出严格性。于是 $A$ 在 $m^\perp$ 正定，用 $z=w-(m^\mathsf T w)e_p$ 也得到 $A$ 在 $w_p=0$ 上正定。

由[强辅助边式 (5)](heat-seam.md#强辅助边)送 $J$ 到零，$D'(0)=g(0)$，得 $R R^\mathsf T\preceq d g A$。这里辅助边仍只使路径多一段，故该式可用。因 $d<2N$，(2) 的严格初值成立。

## 单点核与横向响应

对 $J>0$ 有
$$
       0<H_q=g'\le T_q,\quad 0<D,\qquad
                 0\le D'\le g-JT_q .                                \tag{4}
$$
确实 $C_{pq}$ 的密度为单点球面坐标先验乘 $e^{Jx}k(x)$ 再归一化，其中 $k$ 是删边后的路径角核。[两端核的对数凹性](../../longitudinal-zero/terminal.md)给出 $h(x)=(\log k)'(x)$ 非负不增且不恒零。由[同均值的指数倾斜比较](../../dimer-hit/cubic/angle.md#球谐估计)，当前方差至多为同均值的球面单点指数倾斜的方差。后者至多为该单点的横向方差，因其磁化除以场强递减，例如将球面单点矩母函数和导数的偶幂级数按系数比比较即可。明确地，若单点矩母函数为 $B(r)$，则 $B'(r)/r$ 与 $B(r)$ 的 $r^{2l}$ 系数之比为 $1/(N+2l)$。而当前横向方差 $T_q=(1-g^2-g')/d$ 不小于该指数倾斜的横向方差。这就证明了 $g'\le T_q$。

球面分部积分给
$$
        d(g-J T_q)=\mathbb E[(1-X^2)h(X)],\qquad X=C_{pq} .
$$
故 $D>0$。右侧关于 $J$ 的导数非正。事实上 $\operatorname{Cov}(X,1-X^2)\le0$，因为给定 $|X|=t$ 后正负概率之比为 $e^{2Jt}k(t)/k(-t)$，不小于一且不减，故 $\mathbb E[X\mid |X|]$ 关于 $|X|$ 不减。乘以 $1-X^2$ 后的律下，$X$ 与 $h(X)$ 仍因相反单调性而非正关联，且该律下 $X$ 的均值不超过 $g$，得所说的导数符号。于是 $D'\le g-JT_q$。另一面 $D'\ge0$ 来自[强辅助边](heat-seam.md#强辅助边)。

## 热核微分式中的谱余量

对 $J>0$，令 $U=JH'+2JgH-R$。有
$$
      \boxed{\quad
        A'+(d/J+2g)A
           \succeq 2HH^\mathsf T+2dTT^\mathsf T+
                         \frac{d-2}{2dD}\, U U^\mathsf T .
            \quad}                                                    \tag{5}
$$
$d=2$ 时这正是[热缝式 (2)](heat-seam.md#热核导数给出微分不等式)。以下说明 $d>2$ 的额外项。

在 $p$ 和测键之间插入热核，把测键一侧的点记为 $r$。此时除热核之外的路径从 $p$ 到 $r$，包括最后的 $J$ 边。用[非均匀单环的预解式](discrete-loop.md#闭合与无穷小时间)的 $F,\pi_l,\nu_l,P_l,p_l,q_l,\lambda_l,\kappa_l$，规定 $p$ 对应该文的零点，$r$ 对应末点，$E$ 为 $\nu$ 平均。写 $\xi_l=\lambda_l^2$ 及
$$
                      B=-\operatorname{Cov}_\nu(\xi_l,P_l).
$$
$B$ 半正定，因为式 (5) 的正预解式表示使 $P_l$ 随 $l$ 半正定递减。给定 $w$ 只支撑在原点集且 $w^\mathsf T m=0$，记 $T_w=w^\mathsf T T$，其它列也同样记。保留[行和余量 (7)](discrete-loop.md#一条矩阵值谱的行和)，在该文式 (8) 中便有
$$
       w^\mathsf T F w\ge d J^2 T_w^2+\frac{d-2}{2}w^\mathsf T B w .    \tag{6}
$$
这里用了 $w^\mathsf T F(e_p-e_r)=-dJ T_w$，方向与[热缝的端点差](heat-seam.md#热核导数给出微分不等式)相反。

现计算 $B$ 的一列。记 $\bar C=\sum_l\pi_l l(l+d-1)$，则
$$
  \bar C=dD,\qquad
    E\kappa_l=d/2+2\bar C/d,\qquad
    E\xi_l=\bar C+d(d-2)/4+E\kappa_l .
$$
第一式由配分对热时间求导。谱导数是 $-\bar C/2$，在测键上用 $\Delta_p/2$ 的导数为
$[J^2(1-\langle C_{pq}^2\rangle)-dJg]/2=-dD/2$。第二式在 $E\kappa_l$ 中把降次项换下标，用
$\gamma_l\lambda_l^2+\mu_l^{\rm down}(\lambda_l-1)^2=l(l+d-1)+d^2/4$，第三式为该文式 (3)。于是
$$
     B_{pp}=E\xi_l/d-E\kappa_l/2=2D/d .
$$
再由 $E p_l=m/d$ 在原点集成立、(2) 的 $F$ 谱式和热缝微分式，
$$
 \begin{aligned}
    w^\mathsf T B e_p
       &=-E[\xi_l w^\mathsf T p_l]
         =\frac2d w^\mathsf T F e_p+J T_w\\
       &=-\frac{J^2}d[H'_w+(d/J+2g)H_w]+J T_w
         =-J U_w/d .
 \end{aligned}
$$
因此 $w^\mathsf T B w\ge J^2 U_w^2/(2dD)$。代入 (6)，并如[热缝式 (2)](heat-seam.md#热核导数给出微分不等式)将任意原图列换为 $w-(w^\mathsf T m)e_p$ 再移回，就得到 (5)。

## 首次矩阵穿越

由[热缝的积分因子](heat-seam.md#热核导数给出微分不等式)以及初值的严格性，$A$ 在 $w_p=0$ 上对所有 $J>0$ 正定。若 (2) 左侧减右侧在该空间首次出现零方向，固定该处一根非零零方向 $w$，在求导中保持不动。写
$$
      a=w^\mathsf T A w,\qquad r=w^\mathsf T R,\qquad
      y=w^\mathsf T K e_q .
$$
则
$$
          r^2=2Nga,\qquad
          Aw=Rr/(2Ng),\qquad
          J\left(2r'/r-g'/g-a'/a\right)\ge0 .                        \tag{7}
$$
向量等式来自半正定矩阵在零二次型方向的作用为零。特别 $r\ne0$。引入
$$
 \begin{gathered}
      t=Jg,\qquad \eta=Jg'/g,\qquad c=JT_q/g,\qquad u=1-c,\\
      s=Jr'/r,\qquad b=J w^\mathsf T A e_q/r
                 =\frac{d(c-\eta)}{2N},\qquad
      z=s+N+b,\qquad \beta=y/r .
 \end{gathered}
$$
由 (4)，$0<\eta\le c<1$，$D=tu$。利用[强辅助边式 (5)](heat-seam.md#强辅助边)，
$$
     |s+N-d b|\le\sqrt{\frac{dN D'}{2g}}
                    \le\sqrt{\frac{dN u}2} .
$$
故
$$
       z\le\frac d2(1-u)+\sqrt{\frac{dN u}2}
                       \le\frac{3d+1}{4}=:Z_* .                     \tag{8}
$$

另一方面，$y=H_w+dT_w$，$r=d(T_w-H_w)$ 以及 $y'=-w^\mathsf T A e_q$ 给
$$
  2H_w^2+2dT_w^2=\frac2N(y^2+r^2/d),\qquad
                 U_w=-\frac rN [z+2t(1-\beta)] .
$$
由 (5)、(7) 得
$$
 \begin{aligned}
 0&\le J(2r'/r-g'/g-a'/a)\\
  &\le 2z-(d+2)-\eta-2b+\frac{2(d-2)}d\,t
            -4t\beta^2-\frac{d-2}{dN u}\,[z+2t(1-\beta)]^2 .         \tag{9}
 \end{aligned}
$$
若 $d=2$，由 $2Z_*<4$ 已经矛盾。若 $d>2$，置 $P=dN/(d-2)$。因 $u\le1$，对 $\beta$ 取最优值后，(9) 的右端至多为
$$
         2z-(d+2)+\frac{2(d-2)}d t-\frac{(z+2t)^2}{P+t}.
$$
乘以 $P+t$ 后为
$$
     (2z-d-2)P-z^2+(d-2z)t-\left(2+\frac4d\right)t^2 .               \tag{10}
$$
当 $z\ge d/2$，带 $t$ 的部分非正，余下部分因 $z\le Z_*<P$ 而至多
$$
           (2Z_*-d-2)P-Z_*^2
                     =\frac{-d^3-4d^2-13d+2}{16(d-2)}<0 .
$$
当 $z<d/2$，置 $h=d/2-z>0$ 及 $M=2+4/d$。对 $t$ 取最大值，(10) 至多
$$
          -2P-d^2/4+(d-2P)h-(1-1/M)h^2<0 .
$$
两种情况都矛盾。因此始终保持 (2)，从而有 (1)。最后取连续极限允许路径边强为零。
