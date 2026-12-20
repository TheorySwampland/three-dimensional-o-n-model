# 只经两个出口的任意整体删除

设有限零场铁磁 XY 图的点集分成保留侧 $D$ 与删除侧 $S$。作用为 $\sum_{i<j}J_{ij}\operatorname{Re}(z_i\bar z_j)$，$J_{ij}\ge0$，$z_i$ 取独立圆周均匀先验。只要求从 $D$ 到 $S$ 的每条边在 $S$ 一侧的端点属于同一对顶点 $s,t$。两侧内部图任意，跨割的两列耦合任意。对 $W=\sum_{i\in D}w_i z_i$，$w_i\ge0$，有
$$
 \boxed{\quad \min_{\alpha,\beta\in\mathbb R}
            \mathbb E|W-\alpha z_s-\beta z_t|^2
                    \ \le\ \mathbb E_D|W|^2 .\quad}                    \tag{1}
$$
$\mathbb E$ 是全图期望，$\mathbb E_D$ 是自由删除后的期望。因而
$$
       w^{\mathsf T}(G_{DD}-G_{DS}G_{SS}^{-1}G_{SD})w
                         \le w^{\mathsf T}G^D w
$$
对点积核 $G$ 及删除后的 $G^D$ 成立。与[各块只有一条合成场方向](port-pair.md)相比，本页允许同一连通块接入两个不同方向。证明还需要[任意实平面场的协方差界](probe-root.md)。以下为研究推导，待独立复核。

## 归结为角度上的线性预测

给定 $S$ 上的自旋，用 $\mu$ 记 $D$ 内的条件律，令
$$
   m=\mu(W),\qquad \Delta=m^2-\mu(W^2).
$$
由[混合协方差界 (3)](probe-root.md#任意有限铁磁-xy-图)，以普通配对中两标签不经外场相连的核 $U$ 记
$U_w=\sum_{i,j}w_i w_j U_{ij}$。则
$$
            \mu(|W-m|^2)+|\Delta|\le U_w,\qquad
            \mathbb E U_w\le \mathbb E_D|W|^2 .                      \tag{2}
$$
第一式取平面协方差矩阵最大特征值的二倍，并用 $w\ge0$。第二式在全图真空普通配对中披露所有接触 $S$ 的闭迹，剩下的是 $D$ 上的零场削弱图。$\mathbb E U_{ij}$ 是
$\sqrt{t_i t_j}G_{J_t}(i,j)$ 的平均，其中 $t\le1$，详见[披露后的精确读数](probe-mirror.md#披露后的精确读数)。此步不要求反射对称。每一项用 Ginibre 不等式放大到 $G^D(i,j)$ 即得。

由整体旋转可固定 $z_s=1$。下文写 $z_t=r^{-1}$，$|r|=1$。$m,\Delta$ 仅依赖 $r$。由 (2) 及条件方差公式，只须证明
$$
  \min_{\alpha,\beta\in\mathbb R}\mathbb E|m(r)-\alpha-\beta/r|^2
                              \le\mathbb E|\Delta(r)|.                 \tag{3}
$$

## 一个两变量行列式

给定 $z_s=1,z_t=r^{-1}$，在原配分额外乘 $e^{h W}$，再积分其余各点，记所得函数为 $F(r,h)$。在 $h=0$，$F$ 为 $r$ 边缘关于归一 Haar 测度的未归一密度。另有
$$
       m=\partial_h\log F\big|_0,\qquad
       \Delta=-\partial_h^2\log F\big|_0 .
$$
$F$ 由 Laurent 多项式 $F_m$ 逼近，要求 $r^{N_m}F_m(r,h)$ 为非负系数的二元实稳定多项式。具体地，用
$$
   \prod_{i<j}
   (1+J_{ij} z_i/(2m z_j))^m (1+J_{ij} z_j/(2m z_i))^m
   \prod_{i\in D}(1+h w_i z_i/m)^m
$$
代替积分中的指数。固定 $s,t$，清除 $r$ 和其余待积变量的负幂。当 $r,h$ 在开上半平面、未固定的 $z_i$ 在开下半平面时，所有因子非零。事实上 $z_t=1/r$ 也在下半平面，有限两个下半平面数之比不为负实数，上、下半平面数之积也不为负实数。对各待积变量抽取用于清分母的次数，即得 $r^{N_m}F_m$。微分和特化实数保持无零性或给零，常数边选择说明多项式不恒零。$F_m$ 及其固定阶 $h$ 导数在单位圆及有界 $h$ 上一致收敛，$F_m(r,0)$ 对充分大的 $m$ 严格正。

以下暂省去逼近下标，写 $L(r)=F_m(r,0)$。实稳定及零场反射说明 $L$ 为对称 Laurent 多项式，除去单项式后所有非零根为负实数，按倒数成对。故
$$
        L(r)=c r^{-n}\prod_{\ell=1}^{2n}(r+a_\ell),\qquad c>0,
                    \quad a_\ell>0,\quad a_\ell\ne1.                 \tag{4}
$$
由[二元实稳定铅笔](../../walsh/finite/pencil.md#对称行列式与收缩)，$r^{N_m}F_m$ 为正数倍的
$\det(A+r B+h H)$，$B,H\succeq0$，矩阵皆实对称。沿 $r=h>0$ 最高项不消失，故可以使 $B+H$ 正定。在正象限行列式不为零，大参数时矩阵正定，故 $A\succeq0$。$r=1,h=0$ 时行列式仍非零，可作合同变换使 $A+B=I$，并令 $B$ 为对角阵。

吸收对角缩放后，求导所得的两个近似读数为
$$
  m_m(r)=\sum_i h_{ii} f_i(r),\qquad
  \Delta_m(r)=\sum_{i,j} h_{ij}^2 f_i(r) f_j(r).                       \tag{5}
$$
这里 $(h_{ij})$ 实对称半正定，$f_i$ 取 $1$、$1/r$ 或 $1/(r+a_\ell)$。确实 $B_{ii}=0,1$ 时 $(A+rB)^{-1}_{ii}$ 分别为 $1,1/r$。当 $0<B_{ii}<1$，它是 $1/B_{ii}$ 乘 $1/(r+a_\ell)$，其中 $a_\ell=(1-B_{ii})/B_{ii}$。把 $1/\sqrt{B_{ii}}$ 同时乘到 $H$ 的相应行列即可。此类指标与 (4) 的根按重数一一对应。常数多项式时取空和。

## 简单极点的投影

用 $\langle f,g\rangle_L=\int f(r)\overline{g(r)}L(r)\,d\sigma(r)$，$d\sigma$ 为归一圆周测度。以下所有未指定的圆周积分都用 $d\sigma$。记 $P$ 为到 $1,1/r$ 的正交投影。写 $f_a=1/(r+a)$，$a$ 属于 (4) 的根参数。下节证明
$$
 R_{ab}:=\langle (I-P)f_a,(I-P)f_b\rangle_L\ge0
                  \qquad\text{逐项成立}.                              \tag{6}
$$
投影系数和 Gram 元都实，由圆周共轭对称即得。包括重根在内对全部 $b$ 求和，置 $\mathcal D=r\partial_r$，有
$$
 \sum_b(1+b)f_b=n(1+1/r)+(1/r-1)\mathcal D\log L .
$$
若 $P f_a=\alpha+\beta/r$，则 $\alpha+\beta\ge0$。事实上将投影式与 $1+1/r$ 取内积，右边是 $\alpha+\beta$ 乘 $\int(1+r)L>0$，而 $\int (1+r)L f_a\ge0$ 由 (4) 的因子约去后系数非负。因 $\mathcal D\log L$ 在圆上纯虚，分部积分给
$$
 \begin{aligned}
 \sum_b(1+b)R_{ab}
   &=\int L\,\mathcal D\!\left[(r-1)(f_a-Pf_a)\right] \\
   &=(1+a)\int L\, r f_a^2-(\alpha+\beta)\int L\,r
      \le(1+a)\int L\, r f_a^2 .                                     \tag{7}
 \end{aligned}
$$

以 $1+a$ 为权，对每个二次项使用
$2|c_a c_b|\le c_a^2(1+b)/(1+a)+c_b^2(1+a)/(1+b)$。按 (6)、(7) 及 (5)，
$$
   \|(I-P)m_m\|_L^2
        \le \sum_{i:\, f_i=f_a} h_{ii}^2\int L\,r f_i^2
        \le \int L\,r\Delta_m
        \le \int L|\Delta_m| .                                      \tag{8}
$$
首个和只取非零有限极点的全部指标。第二个不等号中，(5) 的不同指标项即使对应同一根，仍可从 (4) 中各约去一枚因子，故 $\int L\,r f_i f_j\ge0$。涉及 $1,1/r$ 的项同理，包括它们的自身平方。最后按一致收敛传到极限，投影 Gram 矩阵在极限仍正定，得到 (3)。

## 残差 Gram 的符号

对 Laurent 多项式 $T$，记
$$
     D_k(T)=\det\left(\int r^i \bar r^{\,j}\,T(r)\,d\sigma(r)
                                            \right)_{0\le i,j<k}.
$$
若 $T$ 为正数倍的单项式乘一族 $r+a$ 的积，$a>0$，则其双边 Toeplitz 矩阵各有限子式非负。单项式只造成平移，每个 $r+a$ 给非负双对角矩阵，其子式显然非负。对卷积乘积应用 Cauchy–Binet 即得，各次只有有限项。

在 $1,1/r$ 两个向量的 Gram 行列式上添入 $f_a$ 的行、$f_b$ 的列。按 Schur 补，所得行列式为 $D_2(L)R_{ab}$。逐项展开行列式并对三个圆周变量对称化，等于两个取值行列式之积按 $L^{\otimes3}$ 的积分除以 $3!$，其中第二个取值行列式共轭。将 $1,1/r,f_a$ 的取值行列式中每一列乘 $r(r+a)$，所得为 Vandermonde 行列式乘 $\pm a$，符号与 $a$ 无关。故
$$
   D_2(L)R_{ab}
      = ab\, D_3\!\left(\frac{L}{(r+a)(r^{-1}+b)}\right).            \tag{9}
$$
这里 $D_k$ 对连续符号也按同一积分定义。若 $ab\ne1$，分母的两个非零根都可消去，(9) 非负。若 $ab=1$ 而倒数对重数至少二，也可照此消去。

剩下 $ab=1$ 的情形。交换两指标可取 $0<a<1$。去掉该对后，写 $L=(r+a)(r^{-1}+a)L_0$。式 (9) 的符号等于
$$
        a L_0(r) B_a(r),\qquad B_a(r)=\frac{1+a r}{r+a}.
$$
以下用圆周正交多项式证明 $D_k(L_0 B_a)\ge0$ 于每个 $k\ge1$。$L_0$ 仍为 (4) 型，且处处严格正。

### 压缩成一个点值

在 $L_0$ 内积记 $\Pi$ 为到 $\operatorname{span}(1,r,\ldots,r^{k-1})$ 的投影。乘 $B_a$ 再投影的行列式恰为 $D_k(L_0 B_a)/D_k(L_0)$。取输入基
$1,(r+a),\ldots,(r+a)r^{k-2}$，基变换行列式一。后 $k-1$ 个向量映到 $(1+a r)r^j,\ 0\le j<k-1$。展开第一列可知
$$
                 D_k(L_0 B_a)/D_k(L_0)
                    =a^{k-1}(\Pi B_a)(-1/a).                         \tag{10}
$$

对 $L_0\,d\sigma$ 的首一正交多项式记作 $\Phi_n$，写
$\Phi_n^*(z)=z^n\Phi_n(1/z)$，$h_n=\int|\Phi_n|^2 L_0$。系数均实。投影核为
$$
 \sum_{j<k}\frac{\Phi_j(z)\overline{\Phi_j(r)}}{h_j}
   =
 \frac{\Phi_k^*(z)\overline{\Phi_k^*(r)}-
                \Phi_k(z)\overline{\Phi_k(r)}}{h_k(1-z\bar r)} .
$$
此式由下面的一步递推相减望远镜求和即得。在 $z=-1/a$ 有
$B_a(r)/(1-z\bar r)=a/(1+a\bar r)$。变换 $r\mapsto-r$，置
$d\lambda=L_0(-r)d\sigma(r)$，
$\phi_n(z)=(-1)^n\Phi_n(-z)$，它是 $\lambda$ 的首一正交多项式。于是
$$
 \begin{aligned}
  (\Pi B_a)(-1/a)
      &=\frac a{h_k}\left[
                 \phi_k^*(1/a) B_k-\phi_k(1/a) A_k\right],\\
   A_k&=\int\frac{\phi_k(r)}{1-a r}\,d\lambda(r),\qquad
   B_k=\int\frac{\phi_k^*(r)}{1-a r}\,d\lambda(r).
 \end{aligned}                                                         \tag{11}
$$
式中用到了积分为实数。下面证反射后的 $\phi_k$ 各系数非负，且 $A_k\le0,\ B_k\ge0$，从而 (11) 非负。

### 圆周递推的符号

正交性给
$$
 \phi_{n+1}=z\phi_n+c_n\phi_n^*,\qquad
 \phi_{n+1}^*=\phi_n^*+c_n z\phi_n,\qquad
 h_{n+1}=(1-c_n^2)h_n .
$$
事实上前式中 $z\phi_n$ 与 $\phi_n^*$ 均正交于 $z,\ldots,z^n$，用常数项 $c_n=\phi_{n+1}(0)$ 即定出系数。第二式为反序，第三式用 $\phi_{n+1}$ 正交于 $\phi_n^*$ 即得。对 $\Phi_n$ 同理。由正范数有 $|c_n|<1$。又因 $\Phi_{n+1}$ 的常数项乘 $(-1)^{n+1}$ 非负，得 $c_n\ge0$。确实，将首一条件下的 $n+1$ 条正交方程用 Cramer 法则解出常数项，乘该符号后，分子是 $L_0$ 的行列指标相差一的 Toeplitz 子式，分母为 $D_{n+1}(L_0)>0$。故从 $\phi_0=1$ 归纳得 $\phi_n$ 系数非负。

为控制 (11) 的积分，可将 $\lambda$ 除以总质量。固定 $N\ge k$，先用概率测度
$$
           d\lambda_N(r)\ \propto\ |\phi_N^*(r)|^{-2}d\sigma(r)
$$
代替。$\phi_N$ 的每个根在单位圆内。若 $\phi_N=(z-b)Q$，正交于 $Q$ 表明 $b$ 是 $r$ 在严格非退化权 $|Q|^2d\lambda$ 下的均值，故 $|b|<1$。从而 $\phi_N^*$ 在闭单位圆盘上不为零。$\phi_N$ 也是 $\lambda_N$ 的首一正交多项式，因为
$\phi_N(r)/|\phi_N^*(r)|^2=r^N/\phi_N^*(r)$ 只含次数至少 $N$ 的幂。反解上面两式递推可知 $\lambda_N$ 在各阶 $0,\ldots,N$ 上有相同的首一正交多项式。特别它和归一化的 $\lambda$ 有相同的前 $N$ 阶 Fourier 矩，故 $\lambda_N$ 弱收敛于该律。

按 $\lambda_N$ 定义 $A_j,B_j$，有 $A_N=0$，而 $B_N$ 为正数倍的 $1/\phi_N^*(a)>0$，由幂级数积分得到。对 $1\le j<N$，用 $\int\phi_j\,d\lambda_N=0$ 及上述递推，
$$
 \binom{A_{j+1}}{B_{j+1}}=
   \begin{pmatrix}1&c_j\\c_j&1\end{pmatrix}
                 \binom{A_j/a}{B_j}.
$$
因 $0\le c_j<1$，从 $N$ 逆推到 $k$ 得 $A_k\le0,\ B_k\ge0$。送 $N\to\infty$ 仍保留两式。于是 (10) 非负，证明 (9) 所需的最后一种情形，完成 (6) 及整体删除式 (1)。

本证明仅处理经两个顶点的割。多出口情形仍需处理多角线性预测，不能在第一次投影后对出现负号的剩余源重复 (1)。
