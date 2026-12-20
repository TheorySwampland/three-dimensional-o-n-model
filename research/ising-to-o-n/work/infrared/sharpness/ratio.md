# 两种荷的方向比与内带局部次数

取有限球面铁磁图，$N\ge2$，$z_i=T_i+\mathrm i Z_i$，平面外坐标写为 $u_i$。取非负源 $q\cdot z+p\cdot\bar z$，允许两组支撑不交。对数配分为 $P$，写
$$
   M_i=\langle z_i\rangle,\quad N_i=\langle\bar z_i\rangle,
        \quad V_{ij}=\langle z_i\bar z_j\rangle .
$$
未受场的单位分量数亦记 $N$ 时，以带下标的 $N_i$ 专指上述读数。先对平面角积分，源与平面边的正展开保留每点平衡的表，故这些读数非负。以下只有同号导数非正、异号导数非负的部分使用[两种荷的协方差符号](../../center-plane/charge.md#全图的二阶符号)。

## 方向比

对任意两点有
$$
 \boxed{\qquad
       M_j V_{ij}\le2e\,M_i,\qquad
       N_i V_{ij}\le2e\,N_j .
 \qquad}                                                             \tag{1}
$$
证明只须同号符号和 $M_jN_j\le\langle |z_j|^2\rangle\le1$，故还允许上述参考页中的平面外作用。令 $q$ 在 $i$ 处增加 $t>0$，以撇号标新读数。对数配分增加至多 $t M_i$。未归一读数展开中保留零次和一次项，分别得
$$
        M'_j\ge e^{-t M_i}M_j,\qquad
        N'_j\ge t e^{-t M_i} V_{ij} .
$$
将两式相乘并用 $M'_j N'_j\le1$，取 $t=1/(2M_i)$。若 $M_i=0$ 则直接让 $t\to\infty$。另一式交换正负荷与点名即可。

因此当所有一次读数为正，写 $\lambda_i=\frac12\log(N_i/M_i)$，则
$$
       V_{ij}V_{ji}\le (2e)^2,\qquad
       e^{\lambda_i-\lambda_j}V_{ij}\le2e .                           \tag{2}
$$
第二式不需要比较相邻点的磁化。尤其可用于[配平补荷](../relax.md)中已经加入补荷的图，此时极小点的伸缩参数就等于这里的 $\lambda_i$。

### 圆周情形

在纯圆周图上 (1) 的常数可以取一。将两个符号的源视为接同一个固定角鬼点 $o$ 的单向箭。记按普通边和这些箭作非负展开后，散度为 $h$ 的未归一权为 $F_h$。加一条读数 $z_i$ 相当于把需要的散度改为 $\delta_o-\delta_i$。比较
$$
    F_{\delta_o-\delta_j}F_{\delta_j-\delta_i}
                  \quad\text{与}\quad F_{\delta_o-\delta_i}F_0 .
$$
两份箭的总散度相同。固定各方向合计的箭数并加标号，颜色分配等权；把第二色箭反向后恰是无向标号重图的任意定向。左侧要求的差散度为 $\delta_o+\delta_i-2\delta_j$，右侧为 $\delta_o-\delta_i$。后者定向数至少与前者一样多，这正是[带荷余图的到访比较](../charged.md#证明)中第一组比较。论证只对已固定的箭着色，因此允许某些反向箭权为零。于是 $M_j V_{ij}\le M_i$。反转全部箭得第二个方向比。

## 裸端荷柱

以下取三维最近邻柱，横截面积 $S\asymp n^2$，两原端间距 $n$，$B$ 是中间三分之一，延伸长度任意。设
$$
       q=\mathbf1_B,\qquad
       p=a\mathbf1_L+b\mathbf1_R,\qquad
       a,b\ge0,\quad \log(2+a+b)\le n^K
$$
其中 $K$ 固定。普通各向同性边强 $\beta>0$，允许把任意边的平面部分同时增到 $J_e\in[\beta,\beta_*]$，平面外保持 $\beta$，无其它场。令 $D_{ij}$ 为来自 $(J_{ij}/2)z_i\bar z_j$ 的箭数，
$$
       W_{ij}=\mathbb E D_{ij}=\tfrac12 J_{ij}V_{ij},\qquad
                              j_{ij}=W_{ij}-W_{ji}.
$$
每点角度守恒给
$$
                 \sum_{j\sim i} j_{ij}=-M_i\quad(i\in B).              \tag{3}
$$
读数 $N_i$ 为正，且由 $p$ 增加时 $N_i$ 不增，
$$
                    N_i\le N_i|_{p=0}
                     =\sum_{x\in B}\langle z_x\bar z_i\rangle_0
                     \le |B| .                                       \tag{4}
$$
下标零表示删去全部荷源；该图为真实测度。第二步来自总荷平衡。

对离 $B$ 外至少 $C_K\log(2n)$ 的点，一致有
$$
                         M_i\le C,\qquad N_i\ge c>0 .                \tag{5}
$$
确实，全图的 $\sum_B M_i$ 至多为把 $q$ 乘 $e$ 的压强增量，由对数参数的凸性即可。增源后将正荷乘 $\sqrt{1+a+b}$、负荷除以同一数，各项总荷守恒。再取模并用原配分不低于无荷配分，给出 $\sum_B M_i\le C|B|\sqrt{1+a+b}$。乘 (3) 以 $M_i$ 并应用 (1)，得
$$
                         M_i^2\le C\sum_{j\sim i}M_j .
$$
向内反复开平方，即得 (5) 的第一个结论。

令 $n_i^+$ 为原正荷次数。逐项插入负荷读数，同时在原表的 $i$ 处加一个正荷，得到
$$
               N_i\ge\mathbb E\frac{|z_i|^2}{1+n_i^+}.
$$
这里保留新表在该点至少用一个正荷的项。又 $\mathbb E|z_i|^2\ge c$。为此给定全部次数、其余各点和平面外的单位方向，该点半径先验乘了非负次幂，再乘一个振幅比有界的平面外实作用。半径非负次幂使二阶矩只增不减，而球面先验的二阶矩为 $2/N$。由 Cauchy 和 $\mathbb E n_i^+=M_i$ 得 $N_i\ge c/(1+M_i)$。这证明 (5)，也包括 $N=2$ 的固定半径。

## 对数邻域的熵和总量

记 $\ell=\lceil\log(2n)\rceil$，$A_r$ 为点集 $A$ 的图距 $r$ 邻域。若 $A_{C_0\ell^2}\subset B$，其中 $C_0$ 充分大，只依赖固定参数，则有
$$
 \boxed{\quad
  \ell\sum_{i\in A}M_i+
     \sum_{\{i,j\}\subset A}\left[
           |j_{ij}|\log(2+|j_{ij}|)+W_{ij}+W_{ji}\right]
                  \le C |A_\ell| .
 \quad}                                                              \tag{6}
$$
第二个求和只取底边。这个界不限制 $A$ 的形状。

首先，$N_i>0$，由 (1)，若 $j_{ij}>0$，则
$$
                j_{ij}\le W_{ij}\le C_* N_j/N_i .                     \tag{7}
$$
取 $r=\lceil 20\ell^2\rceil$，在 $A_r$ 给点权
$$
                v_i=\exp\big(-(\operatorname{dist}(i,A)+\log N_i)/\ell\big)
$$
并在外部置零。按 (4)、(5)，在 $A_r$ 内 $v_i$ 与 $\exp(-\operatorname{dist}(i,A)/\ell)$ 一致可比。$C_0$ 取到使 (5) 可用于 $A_{r+1}$。对内部任一边，按正流方向 $i\to j$ 写 $j=j_{ij}$ 和 $u=\log(N_j/N_i)$。为免点名与流量混淆，下式用 $j_{ij}$ 写流量。有
$$
 \ell\,j_{ij}(v_i-v_j)\ge
        (v_i+v_j)\big[c j_{ij}\log(2+j_{ij})-C\big].                 \tag{8}
$$
因为 $\ell\log(v_i/v_j)=u+\operatorname{dist}(j,A)-\operatorname{dist}(i,A)$，其绝对值为 $O(\ell)$。故当 $u\ge2$ 时，$\ell(v_i-v_j)/(v_i+v_j)$ 至少为 $c u$，用 (7) 即可。$u\le2$ 时 $j_{ij}$ 有界，且 $j_{ij}(1+|u|)$ 由 $(1+|u|)e^u$ 控制，故也成立。零流无需定向。

将 (3) 乘 $\ell v_i$ 求和，移项并用 (8)。穿出 $A_r$ 的边只有 $O(n^3)$ 条，每边的 $|j_{ij}|$ 由 (4)、(5)、(7) 至多为 $C n^3$，而内部端的 $v_i$ 至多 $C e^{-20\ell}$，故截断误差为 $O(1)$。余下右侧至多是 $C\sum_i v_i$。将柱按边长 $\ell$ 的立方格块覆盖，接触 $A$ 的块数至多 $C|A_\ell|/\ell^3$，每一块的指数距离权总和至多 $C\ell^3$。第一项计数可由每块任选一点，其 $\ell$ 邻域体积至少 $c\ell^3$ 且重叠度有界看出。故 $\sum v_i\le C|A_\ell|$。最后由 (1)、(4) 有 $W_{ij}W_{ji}\le C$，于是 $W_{ij}+W_{ji}\le |j_{ij}|+C$，证明 (6)。

同样可给箭数指数矩。对任意固定 $t>0$，增加 $A$ 内全部底边的平面耦合到 $e^t J_{ij}$。一路上仍可用 (6)，常数中的 $\beta_*$ 相应放大。沿平面耦合的对数积分，得到
$$
    \log\mathbb E\exp\left(t\sum_{\{i,j\}\subset A}
                              (D_{ij}+D_{ji})\right)\le C_t|A_\ell|. \tag{9}
$$
特别地单支边的均值至多 $C\ell^3$，只要该边离 $B$ 外至少 $C_0\ell^2$。

### 只留一个裸端时的读数

若 $b=0$，对中段每道截面，越过该面的总净箭数等于较远一侧全部正源次数，方向约定为从左到右。逐项守恒即可。沿固定比例的连续内带 $I$ 求和，(6) 给
$$
    \sum_{\text{比 }I\text{ 更远的正源点}} M_i
       \le \frac1{|I|}\sum_{\text{穿过 }I\text{ 的边}} |j_{ij}|
       \le C S .
$$
这一步仍按面积计。提高到 $O(S/n)$ 要利用小净流的抵消，不能只对累积次数取绝对值。
