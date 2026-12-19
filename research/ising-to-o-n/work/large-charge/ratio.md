# 任意荷背景下的访问概率与逐边温度导数

这里比较有荷与真空两条开迹的条件访问概率。先在有限图得到逆二点矩阵的二次型界，再利用临界自由态的红外估计，同时控制任意多个目标点。对题设横截面，常数对全部电荷和宽度一致。

## 有限图

取有限连通零场铁磁 XY 图，所有使用的边强度严格正。记
$$
 C(A)=\langle e^{\mathrm i A\cdot\theta}\rangle,\qquad
 G_{uv}=C(u-v),\qquad K_{uv}=\frac{C(P+u-v)}{C(P)},
$$
点名兼表示单位整数荷，$P$ 是和为零的任意整数荷向量。由连通性与正的边 Fourier 系数，上列读数均正。按[带荷开迹 (1)](../switch/background.md)，从 $i$ 到 $k$ 的归一化开迹访问 $j$ 的概率为 $K_{ij}K_{jk}/K_{ik}$，在真空时为 $G_{ij}G_{jk}/G_{ik}$。下面只使用这些公式和该文的矩阵不等式 (2)。

选普通边 $e=ij$，令
$$
 A=K_{ij},\quad B=K_{ji},\quad S=G_{ij},\qquad
 b_e=\partial_{J_e}\log C(P)=\tfrac12(A+B)-S,\quad
 \Delta_e=AB-S^2.
$$
对任意非空点集 $F$，记 $G_F$ 为真空核的主子矩阵。该矩阵正定，因 Gibbs 密度严格正，互异点的角谐波线性无关。置
$$
 r_k=K_{jk}/K_{ik},\qquad
 D_k=\log\frac{K_{ij}K_{jk}/K_{ik}}{G_{ij}G_{jk}/G_{ik}}
 \qquad(k\in F).
$$
在 $F$ 上的向量用 $\|f\|_{G_F^{-1}}^2=f^{\mathsf T}G_F^{-1}f$。则
$$
 \boxed{\begin{aligned}
 A\,\|G_{j\cdot}-r G_{i\cdot}\|_{G_F^{-1}}^2&\le 2 b_e,\\
 \|G_{j\cdot}(e^D-1)\|_{G_F^{-1}}^2&\le \Delta_e/S^2 .
 \end{aligned}}                                                        \tag{1}
$$
乘法与指数逐点进行。第二式中 $0\le\Delta_e\le 2b_e$，因为 $AB\le1$ 且 $\sqrt{AB}\le(A+B)/2$。它把两个方向不对称但乘积接近真空平方的情形分离出来。只用单点主子式时不会得到下面的多尺度求和界。

## 一组向量的投影

用[四腿 Gram 表示](disorder.md)，逐点模二相同的整数向量 $v$ 对应实向量 $W_v$，内积为
$$
 \langle W_v,W_w\rangle=
 \frac{C((v+w)/2) C((v-w)/2)}{C(P)} .
$$
取
$$
 U=W_{P+i-j},\qquad V=W_{P-i+j},\qquad
 T_k=\frac{W_{P+i+j-2k}}{K_{ik}} .
$$
则 $\|U\|^2=A,\ \|V\|^2=B,\ \langle U,V\rangle=S$，特别是 $\Delta_e\ge0$，且
$$
 \langle U,T_k\rangle=G_{jk},\qquad
 \langle V,T_k\rangle=r_k G_{ik}.
$$
对 $T_k$ 族本身有矩阵序
$$
 \left(\langle T_k,T_l\rangle\right)_{k,l\in F}
 =
 \left(G_{kl}\frac{C(P+i+j-k-l)}{C(P) K_{ik} K_{il}}\right)_{k,l\in F}
 \preceq A^{-1} G_F .                                                 \tag{2}
$$
事实上在[背景矩阵不等式 (2)](../switch/background.md)取总荷一的向量 $P+i$ 和点 $j$，给出
$$
 \left(K_{ik}K_{il}-A\frac{C(P+i+j-k-l)}{C(P)}\right)_{k,l\in F}
 \succeq 0.
$$
左右乘以对角元 $1/K_{ik}$ 的矩阵，再与 $G_F$ 作 Schur 乘积即得 (2)。

因此任一向量 $W$ 满足
$A\|(\langle W,T_k\rangle)_{k\in F}\|_{G_F^{-1}}^2\le\|W\|^2$，这可用 $\sum_k f_k T_k$ 测试后对 $f$ 取上确界。依次用 $W=U-V$ 及 $W=U-(A/S)V$，两次范数平方分别为 $2 b_e$ 和 $A\Delta_e/S^2$，证明 (1)。

## 任意荷自由柱

取三维最近邻模型 $\beta=\beta_\chi$，题设横截面 $B_R$，侧壁自由。先取有限柱 $[-N,N]\times B_R$，端面自旋积分，端层横边半权。以两端同一横向位置的点 $u,v$ 定义 $P=p(u-v)$，$p\in\mathbb Z$。对固定截面、固定荷和有限点组，先令 $N\to\infty$。此后 $G,K$ 指上述读数的柱极限，$b_e$ 等于
$$
 b_e=-\partial_{J_e} E_p(R),
$$
其中导数改变沿时间重复的整类边。事实上带荷或真空中部的有限插入由[真实转移](../lee/spectrum.md)的首投影得到，端面重叠在比值中约去。对数导数是带荷与真空的一步普通边点积之差，等于两个首特征值的对数导数之差。横向边可由相邻两步各计一半，时间边只在一步出现。各 $K$ 的极限有限且正，因首向量 Fourier 系数严格正，所有整数移位及中间的正步传递都有非负且非零的矩阵元。$G_F$ 仍正定，由有限区域条件分布局部密度严格正即得。故 (1) 对柱上的所有有限点集成立。

令 $X_r=\sum_{|x|_\infty\le r}G_{\beta_\chi}^{\mathrm{free}}(0,x)$ 为**三维全格**的点积和。对柱上任意有限点集 $F$，将 $|G_{jk}D_k|$ 作非增重排得 $d_m^*$，从 $m=1$ 开始。存在仅依赖模型的常数，使
$$
 \boxed{\qquad
 \sum_{m=1}^{|F|}\frac{(d_m^*)^2}{X_{\lceil m^{1/3}\rceil}}
 \le C\Delta_e .
 \qquad}                                                             \tag{3}
$$
特别地，在整根柱上有
$$
 \boxed{\qquad
 \left(\sum_{k\in\mathbb Z\times B_R} G_{jk}^6 |D_k|^6\right)^{1/3}
 \le C\Delta_e\le -2C\partial_{J_e} E_p(R).
 \qquad}                                                             \tag{4}
$$

**证明。** $S$ 由只保留此边有统一正下界。由开迹的访问概率不超过一，
$K_{jk}\ge K_{ji}K_{ik}$，而 $G_{ij}G_{jk}/G_{ik}\le1$，故 $e^{D_k}\ge AB\ge S^2$。因此 $|D_k|\le C|e^{D_k}-1|$。令 $w_k=G_{jk}(e^{D_k}-1)$，只须对 $|w|$ 的重排证明 (3)，由 (1) 有
$$
 |\textstyle\sum_{k\in F} f_k w_k|^2\le C\Delta_e f^{\mathsf T} G_F f .
$$

由增边至全格及[自由态两尺度估计 (1)](../infrared/scale.md)，对任意大小不超过 $n$ 的集合，$G$ 在此集合上的行和至多为 $C X_{\lceil n^{1/3}\rceil}$。确实，半径 $r=\lceil n^{1/3}\rceil$ 内用 $X_r$，外部每点至多为 $C X_r/r^3$。按 $|w|$ 的非增次序取互不相交的组 $A_0=\{1\}$，$A_l=(2^{l-1},2^l]$，只保留 $2^l\le |F|$ 的整组，记 $Y_l=X_{\lceil2^{l/3}\rceil}$。取
$$
 f_k=\frac{c_l\operatorname{sgn}w_k}{\sqrt{2^l Y_l}}\quad(k\in A_l),\qquad c_l\ge0,
$$
其余点设为零。若 $l\le t$，两组间对 $f^{\mathsf T}G_F f$ 的绝对贡献至多为
$$
 C c_l c_t\sqrt{2^{l-t}Y_t/Y_l}\le C' c_l c_t 2^{-(t-l)/6}
$$
因 $Y_t/Y_l\le C2^{2(t-l)/3}$。求和得 $f^{\mathsf T}G_F f\le C\sum_l c_l^2$。另一方面每组贡献的线性项至少为
$c_l\sqrt{2^l/Y_l}\,|w|^*_{2^l}/2$。优化 $c_l$ 后得到
$$
 \sum_{2^l\le |F|}(2^l/Y_l)(|w|^*_{2^l})^2\le C\Delta_e .
$$
用每个 $2^l$ 项控制 $2^l\le m<2^{l+1}$ 的和，得 (3)。再用 $Y_l\le C2^{2l/3}$，将 $2^{l/3}(|w|^*_{2^l})^2$ 的立方求和，以和的立方控制，得有限集上的 (4)。令 $F$ 穷竭整根柱即可。

这里临界点用于与无长程序的全格自由二点上界比较，(1) 本身适用于一般温度。若 $K_{uv}$ 仅由 $G_{uv}$ 乘上 $a_u/a_v$，所有 $D_k$ 都为零。因而 (3)–(4) 尚缺把传递荷数与这种访问概率变化相联系的下界，不能由此断言大荷能量已超线性。
