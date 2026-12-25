# 用一根实轴的弱观测估计二点势及单泡常数的拼接

**研究推导，待复核。** 下面证明[根号对数估计](../../../large-charge/ratiochain.md#定理)的任意分量版本。由此可无条件地将[块的单泡常数拼接](../../../large-charge/bloclift.md#定理)推广至所有固定有限 $N\ge3$，并去掉接点相关必须一致小于一的限制。无需先构造有正确一次与二次访问的随机集合，也不使用边强单调性。尚未由此证明整张三维临界图上的[受限四点不等式](../ising/four.md#余下的准确问题)。

## 二点势估计

取零场任意有限铁磁球面图，先验为单位球面均匀概率，边强非负有限。令 $N\ge3$，$X_i=\sqrt N\,s_i^1$、$Y_i=\sqrt N\,s_i^2$，
$G_{ij}=\mathbb E X_iX_j=\mathbb E s_i\cdot s_j$。
设 $a,c,h\ge0$，记
$$
 H=\operatorname{diag}h,\quad b=\|\sqrt H G\sqrt H\|_{\rm HS},\quad
 y=a^{\mathsf T}Gc,\quad Q_a=\|\sqrt H Ga\|_2,\quad
 A=a^{\mathsf T}GHGc .
$$
$Q_c$ 同理。则有
$$
 \boxed{\qquad
 A\le C b y\sqrt{1+\log_+\!\left(\frac{Q_a Q_c}{b y}\right)} .
 \qquad}                                                           \tag{1}
$$
约定 $by=0$ 或 $Q_a Q_c=0$ 时整个右边为零。常数 $C$ 可取绝对常数。在 $N=2$ 时可用所引原文。即使对每个固定 $N$，根号对数因子也不能统一改小到低一阶。确实取单边点积相关为 $s\in(0,1)$ 的 $n$ 边自由链，两个端点各给一个单位源，$h\equiv1$。沿链条件均值相乘给
$G_{ij}=s^{|i-j|}$，故 $A=(n+1)s^n$、$y=s^n$、$Q_a,Q_c\asymp_s1$、$b\asymp_s\sqrt{n+1}$。

### 后验的上界

对每个点给一个高斯观测
$$
      O_i=\sqrt{t h_i}\,X_i+\xi_i,\qquad \xi_i\ {\rm 独立标准正态},
 \qquad m_a=\mathbb E[X_a\mid O],\quad X_a=\sum a_i X_i .
$$
噪声与自旋独立。对所有 $t\ge0$，
$$
             0\le \mathbb E m_a m_c\le 2 y .                         \tag{2}
$$
确实，给定观测后的单点权为
$\exp\{\sqrt{t h_i}O_i X_i-t h_i X_i^2/2\}$，是第一坐标的对数凹权。由[余维二协方差支配](../../../ising-ii/lorentz.md#任意分量数的协方差支配)，
$$
 |\operatorname{Cov}(X_a,X_c\mid O)|\le\mathbb E[Y_aY_c\mid O].
$$
取平均，用全协方差公式即可。这里未把后验的某个二点逐样本地换成原图二点。

### 任意源和权的低精度展开

置 $S=\sqrt H X$、$B=\sqrt H G\sqrt H$、$v_a=\sqrt H Ga$，记标准高斯测度为 $\gamma$。若 $tb\le c_0$，则
$$
 \boxed{\quad
 \left|\mathbb E m_a m_c-
          t v_a^{\mathsf T}(I+tB)^{-1}v_c\right|
         \le C t^3 b^2 Q_a Q_c .
 \quad}                                                             \tag{3}
$$
这里 $c_0>0$ 为充分小的绝对常数。为清楚起见给出范数证明，尤其保留两端各自的 $Q$，它们可以很小。

设 $L=L_t=d\mathcal L(O)/d\gamma$、$F_a=L m_a$。则
$$
       L(o)=\mathbb E e^{\sqrt t S\cdot o-t|S|^2/2},
 \qquad F_a(o)=\mathbb E X_a e^{\sqrt t S\cdot o-t|S|^2/2}.
$$
有
$$
 \|L-1\|_{L^8(\gamma)}\le Ctb,\qquad
 \|F_a-\sqrt t\, v_a\cdot o\|_{L^4(\gamma)}
          \le C\sqrt t\, Q_a\,tb,\qquad
 \int L^{-2}d\gamma\le C .                                            \tag{4}
$$
前两式按高斯 Hermite 次数 $k$ 展开，其 $L^2(\gamma)$ 范数依次为
$$
    \frac{t^{k/2}}{\sqrt{k!}}\|\mathbb E S^{\otimes k}\|_{\rm HS},
 \quad
    \frac{t^{k/2}}{\sqrt{k!}}\|\mathbb E X_a S^{\otimes k}\|_{\rm HS}.
$$
第一份只取偶数，第二份只取奇数。任意 $2n$ 个 $X$ 的矩由[同平面积和式 (1)](../../discovery/charge.md#带重数的两端)至多为全部配对乘积之和乘 $e^n$。的确，将每腿写成 $\sqrt N(z+\bar z)/2$，每个配对有 $2^n$ 种定向，复二点为 $2G/N$。于是两项张量范数分别至多为
$$
 e^{k/2}(k-1)!!\, b^{k/2},\qquad
 e^{(k+1)/2} k!!\, Q_a b^{(k-1)/2}.
$$
每项配对中报告指标互不复用，故可逐边取范数。固定阶高斯超收缩把 $L^2$ 到 $L^8$ 的代价限制在 $7^{k/2}$，双阶乘除以 $\sqrt{k!}$ 至多指数增长。扣除零、一次项后作几何求和，即得前两式。

对末式先取 $t'=6t$，减小 $c_0$ 使 $\|L_{t'}-1\|_2\le1/4$，则 $\int L_{t'}^{1/2}d\gamma$ 有绝对正底。用[报告密度的反向超收缩](../../transport/density.md#把分母从匹配高斯换成真报告)，$L_t=T_{1/\sqrt6}L_{t'}$，其中 $T_\rho$ 为高斯噪声算子，$1/6=(1-1/2)/(1-(-2))$。故 $\|L_t\|_{-2}\ge\|L_{t'}\|_{1/2}$，得到 (4)。

现在由 Hölder，
$$
 \mathbb E |m_a-\sqrt t\,v_a\cdot O|^2
   =\int |F_a-\sqrt t\,L\,v_a\cdot o|^2 L^{-1}\,d\gamma
   \le C t^3 b^2 Q_a^2.
$$
右边用 (4) 和 $\|v_a\cdot o\|_8\le C Q_a$。将左边的线性项换成最优线性预测只会减小该式。后者为 $\sqrt t\,v_a^{\mathsf T}(I+tB)^{-1}O$，因为 $\operatorname{Cov}O=I+tB$，$\mathbb E O m_a=\sqrt t\,v_a$。两个残差都与全部线性项正交，Cauchy–Schwarz 给 (3)。

### 按势之比求和

由 $\|B\|_{\rm op}\le b$ 及 (2)–(3)，
$$
                 t A \le 2y+C t^2 b Q_a Q_c \qquad (tb\le c_0).
                                                                    \tag{5}
$$
令 $l=Ga,r=Gc$。在任一集合 $I$ 上用下标 $I$ 表示将 $h$ 限于 $I$。若在 $I$ 上 $0<d\le l_i/r_i\le2d$，则 $Q_{a,I}Q_{c,I}\le 2 A_I$。在 (5) 取 $t$ 为充分小的常数除以 $b_I$，吸收末项即得
$$
                         A_I\le C y b_I.                              \tag{6}
$$
若 $b_I=0$ 则 $h$ 在 $I$ 恒零。若 $y=0$，对每个两势都正的位置用 (6) 即可。

在 $Q_a Q_c\le b y$ 时 (1) 由 Cauchy–Schwarz 成立。反之删去任何一势为零的点，再将
$l_i/r_i\ge Q_a^2/(by)$ 与 $l_i/r_i\le by/Q_c^2$ 的两端各用平方和上控，合计至多 $2by$。中间分成 $O(1+\log(Q_aQ_c/(by)))$ 个二进组。用 (6) 及 $\sum_I b_I^2\le b^2$ 即得 (1)。

## 单泡常数在任意单点拼接下保持

下面还去掉[原拼接定理](../../../large-charge/bloclift.md#定理)要求的 $G_{p_A v}\le r<1$ 的统一上界。结果允许各个块内部出现任意接近锁定的接点。

记
$$
 M_f=\sum f_i s_i,\qquad
 J(f)=\frac{(N+2)(f^{\mathsf T}G f)^2-N\,\mathbb E |M_f|^4}{2}.
$$
在[四流稿](../ising/four.md)中用的 $J(f,f,f,f)$ 是这里的 $3J(f)/(N+2)$。称块 $A$ 有单泡常数 $C_0$，若对该块的独立自由律及任意 $f,h\ge0$ 有
$$
       \left(\sum_i h_i(G^A f)_i^2\right)^2
             \le C_0 J_A(f) \sum_{i,j}h_i h_j (G^A_{ij})^2 .          \tag{7}
$$

**定理。** 由一个根点出发，每次取一张仅在任意一个旧点与此前图相交的新块作粘合。若每块有单泡常数 $C_0$，则任意有限次这样拼接得到的图有单泡常数 $C_N C_0$。$C_N$ 只依赖于分量数，整张图只付一次，不限制块内度数、顶点数、耦合、距锁定的余量或拼接深度。除前文所取的 $N\ge3$，本定理也适用于 $N=2$，此时 (1) 改引 [XY 版](../../../large-charge/ratiochain.md#不同端点与真实双层扰动)。

证明按[单点拼接](../../../large-charge/blockbubble.md#子树递推)定根。根块是单个根点，自动有常数一，其它块 $A$ 的父接点为 $p_A$，引入的新点集为 $V_A$。块内二点等于整图相同两点的二点，跨块二点经过割点时相乘。给定 $f\ge0$，把从 $v$ 向下的全部子树上的源（含 $v$ 自身）记为 $F_v$，令 $F_A=\sum_{v\in V_A}F_v$。用
$$
 \begin{gathered}
 u=Gf,\qquad a_v=(GF_v)_v,\qquad t_v=G_{v p_A},\qquad
 \delta_v=1-t_v^2,\qquad y_A=\sum_{v\in V_A} t_v a_v,\qquad
 U_A=u_{p_A},\\
 L_A=J(F_A)-\sum_{v\in V_A}J(F_v),\qquad
 L_v=J(F_v)-f_v^4-\sum_{D:\,p_D=v}J(F_D).
 \end{gathered}
$$
根块取 $t_v=y_A=U_A=0$。有 $y_A\le U_A$ 且 $a_v=f_v+\sum_{D:\,p_D=v} y_D$。块内权 $a$ 在父接点取零，下同。由所引单点拼接稿 (5)–(6)，$L_v,L_A\ge0$，
$$
 \sum f_v^4+\sum L_v+\sum L_A=J(f).
$$
该稿 (6) 中若保留第四次幂的精确系数，则实际还有
$$
               a_v^4\le f_v^4+\sum_{D:\,p_D=v} y_D^4+C_N L_v.        \tag{8}
$$
确实，在 $v$ 处把各来源任意分为两组，传入量为 $a',a''$。三同窗腿对单点的[下界 (4)](../../../dimer-hit/rigidity.md#三条同窗腿的增强)在本页单位下给 $J(B,B,B,{\bf e}_v)\ge (GB)_v^3$，此处 $J$ 也指同名多线性极化。通过 $v$ 的条件均值传递，另一组作第四腿的读数至少为 $(a')^3a''$。由[接点收缩证明](../../../large-charge/bloclift.md#任意有限分量的接点收缩)中的两组展开，合并的增量至少为这一读数的两倍。若某一来源占 $a_v$ 一半以上就令其单独作第一组，其余作第二组，$a_v^4-(a')^4\le C(a')^3a''$。否则可分为两组各至少 $a_v/4$，此时 $a_v^4\le C L_v$。这就证明 (8)，包括零量的情形。

### 退化接点的源费用

固定块，暂略下标 $A$。称 $t_v<1/2$ 的新点为远点，余者为近点，以 $F,D$ 分别表示这两个集合。令 $a_F,a_D$ 为分开的两份局部权，记
$$
              R_A=\sum_v \delta_v t_v a_v,\qquad
              y_F=\sum_{v\in F} t_v a_v .
$$
将证存在 $c>0$ 使
$$
 \begin{aligned}
 y^4&\le \sum_v(1-c\delta_v)a_v^4+C_N L_A,\\
 R_A y^3+J_A(a_F)&\le C_N\left(\sum_v\delta_v a_v^4+L_A\right).
 \end{aligned}                                                       \tag{9}
$$
下列三个局部界直接使用[接点收缩 (4)–(5)](../../../large-charge/bloclift.md#任意有限分量的接点收缩)中只在一个块上作的推导。先仅在远点保留 $F_v$，其增量不超过原来的 $L_A$，由超可加性即得。该推导 (5) 只要求非零权位置有 $t_v\le r$，所以可取 $r=1/2$。另对任意分组 $b+c'=a$，每个位置只给其中一组。从该文 (4) 的全组版本及超可加性知 $J_A(a)-J_A(b)-J_A(c')\le L_A$，再用其两组展开及三同窗腿下界。总之有固定 $\alpha<1$ 使
$$
 \begin{aligned}
 J_A(a_F)&\le \sum_{v\in F}a_v^4+L_A,\qquad
 y_F^4\le\alpha\sum_{v\in F}a_v^4+C_N L_A,\\
 L_A&\ge 2\sum_i c'_i ((G^A b)_i)^3
       \ge 2\left(\sum_i c'_i t_i^3\right)\left(\sum_j b_j t_j\right)^3 .
 \end{aligned}                                                       \tag{10}
$$
最后用[单点传递](../../../dimer-hit/pin.md)的 $G_{ij}\ge t_i t_j$。

取充分小的固定 $\epsilon>0$ 使 $\alpha/(1-\epsilon)^4<1$。若 $\sum_D t_v a_v\le\epsilon y$，则 $y\le y_F/(1-\epsilon)$，得到 (9)。若近点超过 $\epsilon y$ 且没有单个近点达到 $\epsilon y/2$，从近点中取出传入量在 $[\epsilon y/4,3\epsilon y/4]$ 的一组为 $c'$，其余为 $b$。由 (10) 末行，$y^4\le C L_A$，也足够。最后设近点 $j$ 有 $t_j a_j\ge\epsilon y/2$。在 (10) 取 $b=a_j{\bf e}_j$，保留两组展开中 $2J_A(b,b,b,c')$ 的精确值。用 $J_A({\bf e}_j,{\bf e}_j,{\bf e}_j,{\bf e}_i)=G_{ji}$ 得
$$
   L_A\ge 2 a_j^3\sum_{i\ne j}G_{ji}a_i
         \ge 2a_j^3 t_j(y-t_j a_j).                                  \tag{11}
$$
故 $y^4-(t_j a_j)^4\le C L_A$，而 $R_A y^3\le C(\delta_j a_j^4+L_A)$。由 $t_j^4\le1-\delta_j$ 得 (9)。

把 (8) 及 (9) 首行分别求和相消，再用第二行，有
$$
 \sum_v\delta_v a_v^4+\sum_A\left[J_A(a_F)+R_A y_A^3\right]
                        \le C_N J(f).                                  \tag{12}
$$

### 把上游的三次幂一起传下去

还有
$$
                      \sum_A R_A U_A^3\le C_N J(f).                   \tag{13}
$$
固定一块，写 $l^F=G^A a_F$、$l^D=G^A a_D$。有
$$
 u_v=t_v U_A+d_v,\qquad
 d_v=d_v^F+d_v^D,\qquad
 d_v^F=\sum_{w\in F}(G_{vw}-t_v t_w)a_w
$$
及相应近点式。由 $G_{vw}\ge t_v t_w$ 和 $t_vG_{vw}\le t_w$，
$$
 0\le d_v^F\le\delta_v l_v^F,\qquad 0\le d_v^D\le\delta_v l_v^D .
$$
对近点 $v$ 有 $l_v^F+l_v^D\le y_A/t_v\le 4 t_v y_A$，对任意 $v$ 有 $l_v^D\le 4 t_v y_A$，后式用 $t_wG_{vw}\le t_v$。

展开 $a_v u_v^3$，扣去首项 $a_v t_v^3 U_A^3$，余量至多为
$C a_v (t_v^2 U_A^2 d_v+d_v^3)$。近点用 $d_v\le 4\delta_v t_v y_A$，远点用 $d_v\le l_v^F+4t_v y_A$ 以及 $\delta_v\ge3/4$。用 Young 不等式，上述余量求和后至多为
$$
  \tfrac12 R_A U_A^3+C\left(R_A y_A^3+\sum_{v\in F}a_v(l_v^F)^3\right).
$$
具体地，近点和远点中含 $y_A$ 的项用 $C U_A^2 y_A\le U_A^3/4+C' y_A^3$（将 $\delta_v t_v a_v$ 提出后）。远点另用
$C t_v^2 U_A^2 l_v^F\le \delta_v t_v U_A^3/4+C'(l_v^F)^3$。
最后的立方和由三同窗腿界至多 $J_A(a_F)$。因 $\sum_v a_v t_v^3=y_A-R_A$，得到
$$
 \sum_{v\in V_A} a_v u_v^3
 \le y_A U_A^3-\tfrac12 R_A U_A^3+C\left(R_A y_A^3+J_A(a_F)\right).
$$
在所有块上求和，左侧比右侧首项之和多出 $\sum f_v u_v^3\ge0$。由 (12) 得 (13)。

### 探针的费用与源的费用匹配

对 $v\in V_A$ 令
$$
 h_v^A=\sum_{x\text{ 在 }v\text{ 的子树中}}h_x G_{xv}^2,\quad
 k_v^A=\sqrt{\delta_v}\,h_v^A,\quad
 B_A^2=\sum_{v,w\in V_A} k_v^A k_w^A G_{vw}^2 .
$$
父接点权取零。按祖先逐步展开 $u_v^2-t_v^2 U_A^2$，有
$$
 \sum_x h_x u_x^2=\sum_A\sum_{v\in V_A}h_v^A(u_v^2-t_v^2 U_A^2),
 \qquad \sum_A B_A^2\le 2\sum_{x,y}h_xh_y G_{xy}^2 .                 \tag{14}
$$
说明第二式。固定一对 $x,y$，在最深公共块，两者从 $v,w$ 进入的两份传递因子乘 $G_{vw}$ 正好是 $G_{xy}$，故贡献至多 $G_{xy}^2$，允许 $v=w$。再向上，二者必经同一点 $z$ 进入各祖先块。令 $P_z=G_{xz}^2 G_{yz}^2$，则该块贡献 $\delta_z P_z$，而上一级的 $P$ 等于 $t_z^4 P_z$。因 $\delta_z\le1-t_z^4$，这部分之和至多为第一个 $P_z\le G_{xy}^2$，在根块用 $t_z=0$ 结束。

对近点来源，因 $G_{vw}-t_vt_w\le\min(\delta_v,\delta_w)G_{vw}$ 且 $t_w\ge1/2$，
$$
        d_v^D\le 4 t_v\sqrt{\delta_v}\sum_{w\in D}\sqrt{\delta_w}\,t_w a_w
                 \le 4 t_v\sqrt{\delta_v}\sqrt{R_A y_A}.              \tag{15}
$$
又 $d_v^D\le 4t_v y_A$。因此
$$
 \begin{aligned}
 \sum_{v\in V_A}h_v^A(u_v^2-t_v^2U_A^2)
 &\le C\sum_v k_v^A
       \left[(l_v^F)^2+U_A t_v l_v^F+
                        t_v^2 U_A\sqrt{R_A y_A}\right].
 \end{aligned}                                                       \tag{16}
$$
这是展开 $2t_v U_A d_v+d_v^2$，并用 $d_v^F\le\delta_v l_v^F$、$(d_v^D)^2\le4t_v U_A d_v^D$。

右侧第一项由块假设至多 $B_A(C_0 J_A(a_F))^{1/2}$（省略公共常数）。末项因 $\sum k_v^A t_v^2\le B_A$，至多 $B_A (R_A U_A^3)^{1/2}$。中间项只在非根块出现。对块内两个源 $a_F,{\bf e}_{p_A}$ 和权 $k^A$ 用 (1)。若 $Q_{a_F} Q_{{\bf e}_{p_A}}\le B_A y_F$，用 Cauchy–Schwarz 插值，否则用 $\sqrt{1+\log x}\lesssim x^{1/3}$ 于 $x>1$，合起来有
$$
 \sum k_v^A t_v l_v^F
 \le C (B_A y_F)^{2/3}
          \left(Q_{a_F} Q_{{\bf e}_{p_A}}\right)^{1/3}
 \le C B_A y_F^{2/3} (C_0 J_A(a_F))^{1/12}.
$$
最后一步用 $Q_{{\bf e}_{p_A}}^2\le B_A$ 和 (7)。因 $y_F\le(4/3)R_A$，且 $y_F^4\le C_N J_A(a_F)$ 由[单点四次下界 (5)](../../../dimer-hit/rigidity.md#三条同窗腿的增强)，有
$$
 U_A^2 y_F^{4/3} J_A(a_F)^{1/6}
  =(U_A^3 y_F)^{2/3}y_F^{2/3}J_A(a_F)^{1/6}
  \le C_N(R_A U_A^3+J_A(a_F)).
$$
合并三项，(16) 至多为
$C_N \sqrt{C_0} B_A (R_A U_A^3+J_A(a_F))^{1/2}$。跨块应用 Cauchy–Schwarz 和 (12)–(14) 即得定理。

## 可以直接使用的图类

例如各块观测端口数至多 $k$ 时，块内可取 $C_0=C_N k$，内部隐藏任意多点也允许。因为 $\max_i (G^A f)_i^4\le C_N J_A(f)$，且 $\sum h_i\le\sqrt{k}\,(\sum h_i h_j G_{ij}^2)^{1/2}$。拼接点均计入端口即可。更一般地，若端口能分成至多 $k$ 组，同组内两点相关至少 $\rho>0$，则 $C_0=C_N k/\rho^2$ 足够，组内人数可无界。证明只需把上式换成先对每一组的 $\sum h_i$ 平方再求和。这个结论比[三端口的四腿比较](../ising/four.md#每块至多三个端口的图)容许更多的端口，但只比较同一非负窗。

三维临界整格没有这样的单点分解。上面的弱观测只保证 (3) 在 $t\|\sqrt H G\sqrt H\|_{\rm HS}$ 小时可用，不能将该条件直接换为算子范数小，更不能把 $t$ 一次送至无穷用来控制整个分隔层。
