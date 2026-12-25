# 从横向反射得到速度恰为一的楔形上界

**条件推导，待复核。** 沿用[周期圆值过程](average.md)及[自由磁空间在热双态中的嵌入](thermal.md)的假设，包括自由态二点上界及周期立方余项 (1)。本页的**上界**只需该嵌入的正时间构造，不需要实时间条带传播或中央标记的局域实现。额外的正交坐标记为 $y$，其余为空间 $x$ 及欧氏时间 $t_{\rm E}$，实时间记为 $t$。

## 结论

取周期热双态的第一张面，$C_a$ 是严格包含在 $0<y<an/2$ 内的任意点集，距两端先留至少两格。令
$$
     E_C=\left[
         \overline{\{X\Psi_a:X=X^*\text{ 在 }C_a\}}^{\,\mathbb R}
                  \right]
$$
为格点实闭空间的 Hilbert 超积。这里 $X$ 沿列的范数允许无界，只约束 $\|X\Psi_a\|$。令 $W_+=\{y>|t|\}$，$W_-=\{y<-|t|\}$。则对每个实磁分量，
$$
                    \boxed{\quad jE_1(W_-)\subset E_C^\angle .\quad}   \tag{1}
$$
即在 $j$ 嵌入的一次空间上，$E_C$ 的复正交投影像包含于一次标准实空间 $E_1(W_+)$，由[一次楔形对偶](../equality/compression.md#只嵌入一次空间)即得。因而[模读数的上界](../equality/compression.md#压缩的模读数与虚幂)可用真实的楔形推进。楔形边允许平移，法向允许取任一正负空间坐标轴。若近端边界只相差 $o(1)$ 的物理长度，可先向外平移任意正量，再在开楔内穷尽紧支测试；远端也须有相应的半周期余量。

## 同一份经典数据的两个反射

对 $\|X\Psi_a\|\le1$ 的自伴局部算子先取有限秩连续核。用[整数层的欧氏量子块](../energy/band.md#整数插入的欧氏块)记其经典插入为 $\mathcal X$，只改动时间 $0$ 和第 $1$ 层的记录，空间支撑至多向外扩一格。设 $\theta_y$ 为 $y\mapsto-y$ 的反射，在函数上只换坐标。则
$$
       0\le \nu_n(\overline{\theta_y\mathcal X}\,\mathcal X)
        = \frac{\operatorname{Tr}(A^n\overline{R_y X}\,X)}
                       {\operatorname{Tr} A^n}
        \le\|X\Psi_a\|^2 .                                            \tag{2}
$$
$R_y X$ 为反射后在另一半面上的算子，横杠为核的逐点共轭。两支撑无邻边，故两个量子块的层内权差相加，同层公式给等号。两算子均自伴，热态实且反射不变，用 Cauchy–Schwarz 即得上界。第一个不等式是沿 $y$ 的格点反射正性。对任意经典读数 $F$ 支在 $-an/2<y<0$，遂有
$$
             |\nu_n(\mathcal X F)|
                     \le\sqrt{\nu_n(\overline{\theta_y F}\,F)}.        \tag{3}
$$
有限秩连续核的自伴压缩强收敛到任一指定的有界自伴 $X$，因此当左侧以真实量子矩阵元解释时，可逐个格距放宽到所有 $X$。也可直接在实闭空间的代表中先用有限秩核逼近。式 (3) 对 $\mathcal X$ 自身的经典绝对值没有任何要求。

现在考虑同时严格在 $y<0$ 和 $t_{\rm E}>0$ 的固定有界磁指数词 $F$。由[热双态公式 (2)](thermal.md#正时间词与两个能量截止)，对任一 $h=[X_a\Psi_a]\in E_C$，$\|X_a\Psi_a\|\le1$，
$$
       \lim_{\mathcal U}\nu_n(\mathcal X_a F)=\langle h,JF\rangle .   \tag{4}
$$
须注意此处 $X_a$ 只有向量范数控制。若最远插入在第 $l=O(R)$ 层，令 $B$ 表从时间零至该层的转移乘子串，其范数至多一。原格内积用 $\operatorname{Tr}(A^n X_a B)$，周期读数用 $\operatorname{Tr}(A^{n-l}X_a B)$，分母同为 $\operatorname{Tr}A^n$。以 $A^{n/2}X_a$ 的 Hilbert–Schmidt 范数支付 $X_a$，剩余误差至多
$$
 \frac{\|(A^{n/2-l}-A^{n/2})\|_2}{\sqrt{\operatorname{Tr}A^n}}
 \le C\frac{l}{n}\sqrt{\operatorname{Tr}A^{n/2}}=o(1).
$$
非零的插入间隙和第一段空白保证整串作用后的向量在正则空间内，等时乘子先合并。若 $F$ 在 $t_{\rm E}<0$，取伴随反向读时间，得到
$$
    \lim_{\mathcal U}\nu_n(\mathcal X_a F)
                       =\langle J(\overline{\theta_t F}),h\rangle .    \tag{5}
$$
在量子矩阵元中只用 $X_a^*=X_a$。特别 (4)、(5) 的左侧可先作任意共同线性组合，再用一次 (3)。

## 把成分标记放进象限

总表对两坐标反射及有理平移封闭。[平移不变函数的反射](average.md#远距离的横向位移)证明沿 $y$ 同样适用，故 $\theta_y\mathbf1_D=\theta_t\mathbf1_D=\mathbf1_D$。取有界柱函数依 $L^2(\nu)$ 逼近 $\mathbf1_D$，再整体平移到任意远的 $y<0,t_{\rm E}>0$ 象限，误差保持不变。负时间象限亦同。因而在 (4)、(5) 的每一项上，可先把 $F$ 乘上相应象限里的近似标记，再在格距极限后取标记逼近极限。右边用 $J$ 的收缩性，(3) 右边用 $L^2$ 连续性。为使用共同的圆值条件律，取 $F$ 所用的 $y$ 窗支撑在 $G\cap(-G)$ 内；该集合仍为稠密开集，$F$ 与 $\theta_y F$ 所用的全部窗都在 $G$ 内。集合 $G$ 如[热双态构造](thermal.md#真磁空间和局部自伴实现)，有限表和所需的分窗可预先全部列入。

具体地，对有限个 $F_i$，分别在 $y<0$ 且各自严格处于一侧欧氏时间，定义
$$
 \ell_h(F_i)=
 \begin{cases}
   \langle h,j[F_i]_t\rangle,&t_{\rm E}>0,\\
   \langle j[\overline{\theta_t F_i}]_t,h\rangle,&t_{\rm E}<0 ,
 \end{cases}
$$
其中 $[\,\cdot\,]_t$ 表示真自由磁场的正时间准备。记 $[\,\cdot\,]_{-y}$ 为同一真磁场沿 $-y$ 反射所作的准备。由 (3)–(5) 和
$\nu(\mathbf1_D\,\overline{\theta_y F_i}F_j)=
 \nu(D)\mu(\overline{\theta_y F_i}F_j)$，两边约去 $\sqrt{\nu(D)}$ 得
$$
       \left|\sum_i c_i\ell_h(F_i)\right|
           \le\left\|\sum_i c_i[F_i]_{-y}\right\| .                    \tag{6}
$$
这里最重要的是正、负两个时间象限**共用同一右端范数**。由 Riesz 表示，有单个 $\eta$，$\|\eta\|\le1$，使
$\ell_h(F)=\langle\eta,[F]_{-y}\rangle$。换 $y$ 的原点到有理数 $u$ 时，用 $G\cap(2u-G)$，可为可数多个原点同时预留窗口。若法向改用 $x$，反射根本不改变 $G$ 的坐标。原格横向反射用过格点的面，(1) 的整除安排保证有理原点可以精确放置。

## 横向谱锥的准确半径

在 (6) 先对等时指数作差商，再将单个实磁窗收缩到 $(t_{\rm E},x,y)=(s,x,-d)$，$d>0$，$s\ne0$。两个范数中的同一收缩都只用分离点的反射 Gram 连续性，因为 $\min(d,|s|)>0$。用上段的稠密开集逼近，得到
$$
 \begin{aligned}
 f_d(s)&=\langle\eta,e^{-dH'}e^{isP'}\phi'(0,x,0)\Omega'\rangle,\\
 f_d(s)&=\langle h,j e^{-sH}\phi(0,x,-d)\Omega\rangle
                                                   &&(s>0),\\
 f_d(s)&=\overline{f_d(-s)}                         &&(s<0).
 \end{aligned}                                                        \tag{7}
$$
带撇为沿 $-y$ 方向重构的真磁场，$P'$ 沿原 $t_{\rm E}$ 平移。先对有理时刻读出等式，再由正间隙连续性扩张。$H$ 表原方向的真磁生成元。由[真磁场的欧氏协变与正能量](../../os/field.md)，旋转后谱锥有 $|P'|\le H'$，所以第一式在
$$
                              |\operatorname{Im}s|< d
$$
内全纯。严格内条带上仍有正热留白，点场无界性由[两端估计](../modular/local.md#两端留白)处理。由解析唯一性 $f_d(s)=\overline{f_d(-\overline s)}$，故 $f_d(-it)$ 在 $|t|<d$ 时为实数。

第二式在 $\operatorname{Re}s>0$ 全纯，在两域之交与第一式相同。以紧支于 $|t|<d$ 的实窗取 $s=\epsilon-it$ 的边值。正能量带估计给右边向量的强涂抹极限，第一式在对应紧集上一致收敛，遂得 $\langle h,j\phi(t,x,-d)\Omega\rangle$ 在该区间的虚部为零，按分布理解。空间位置可用 Riemann 和或直接涂抹，因为在紧支于开楔的窗上留白统一为正。这就证明 (1)。

精确常数来自连续真磁场的物理谱锥。格点的横向估计只承担反射正性及向量范数控制，不需对整个周期转移声称格距一致的精确谱锥。此论证首先用于轴向半面，穿过该半面边界的额外窄缝及任意倾斜切面仍需额外处理。
