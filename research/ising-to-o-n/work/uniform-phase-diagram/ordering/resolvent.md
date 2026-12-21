# 双向无限路径上一段的有势预解式

沿用[矩阵段](segment.md)的严格零场图、$N\ge2$、有序点以及 $m,c,d,D=\rho/(2d)$。$S$ 是光滑紧支、实对称半正定、非对角元非正的横向矩阵场，$f$ 是光滑紧支实横向列。以下为研究证明，待复核。

## 结论

在 $\mathbb R^3$ 上令 $H_S=-D\Delta+S$。有

$$
 \boxed{\qquad \lim_{R\to\infty}L_R(S;f)=d(f,H_S^{-1}f).\qquad}       \tag{1}
$$

逆算子取齐次能量空间 $\dot H^1\subset L^6$ 的弱解。紧支的 $S$ 给连续半正定型，$D>0$ 给强制性。特别地
$$
   (f,H_S^{-1}f)=
     \sup_{w\in C_c^\infty}
               \left[2(f,w)-D\|\nabla w\|_2^2-(w,S w)\right].         \tag{2}
$$

关键在于同一段乘积可通过两种实数下界读出，分别用实倾斜和虚转动。只用[矩阵段式 (2)](segment.md)时没有沿路的顺序信息。以下把有势的上下界都做到那个系数。

## 虚转动给下界

先取 $w$ 为任意实光滑紧支横向列，暂设 $S\succeq\delta I$ 于 $f,w$ 两支撑上。用记号
$$
  J(w)=\begin{pmatrix}0&-w^{\mathsf T}\\ w&0\end{pmatrix},
  \quad F(f)=\begin{pmatrix}0&f^{\mathsf T}\\ f&0\end{pmatrix},
  \quad S^\#=\operatorname{diag}(0,S),\qquad O=\exp(\mathrm i t J(w)).
$$
在 $Z_R(\mathrm i t)$ 的局部积分中再将每个自旋换成 $O(x/R)s_x$。此式先对实转角成立，用含变动及转动支撑的有限窗条件积分，再对角参数作整函数延拓。格边矩阵变成 $O(x/R)^{\mathsf T}M_b(\mathrm i t)O((x+e_j)/R)$。

在中点写 $K_j=O^{\mathsf T}\partial_j O=B_j+\mathrm i A_j$，两实矩阵均反对称。由 $O^{\mathsf T}O=I$，两端转动单独给 $I+rK_j+r^2K_j^2/2+O(r^3)$。于是[局部刚度上界 (1)–(2)](gauge.md#结论)中的实对称系数为
$$
     P_j=B_j^2/2+
            \operatorname{Re}\big[ O^{\mathsf T}(-S^\#+\mathrm i t F(f))O\big].
$$
这里 $A_j=t J(\partial_j w)+O(t^3)$，$B_j=O(t^2)$。记第二项为 $P$。有 $\operatorname{tr}P=-\operatorname{tr}S$，$P=-S^\#+O(t^2)$，且
$$
                 P_{XX}=t^2(w^{\mathsf T} S w-2 f^{\mathsf T}w)+O(t^4).
$$
对单位向量 $e=(e_X,v)$，三个方向的 $P$ 期望之和含 $\beta$ 等于 $c\operatorname{tr}P+d e^{\mathsf T}P e$。在两支撑上，相比取 $e=X$，被取上确界的量至多增加
$-d\delta |v|^2+C t^2 |v|+O(t^4)\le C' t^4$，因为可用 $e\mapsto-e$ 令 $e_X\ge0$。支撑外仅余 $-S^\#$。实反对称的额外代价亦为 $O(t^4)$。故
$$
 \limsup_R R^{-1}\log|Z_R(\mathrm i t)|
   \le -c\int\operatorname{tr}S
       +d t^2\left[D\|\nabla w\|_2^2+(w,S w)-2(f,w)\right]+O(t^4).
$$
结合[矩阵段式 (1)](segment.md#一段上的矩阵乘积)，先令 $R\to\infty$ 再送 $t\to0$，有
$$
   \liminf_R L_R(S;f)\ge
           d\left[2(f,w)-D\|\nabla w\|_2^2-(w,S w)\right].             \tag{3}
$$

## 去掉局部正下界

给任意非负紧支光滑标量 $\chi$。对标量 $g\ge0$ 光滑紧支，在标量势下用一根横轴记 $L_R(\delta\chi I;g)$。有
$$
   \lim_{\delta\downarrow0}\limsup_R
     \left[L_R(0;g)-L_R(\delta\chi I;g)\right]=0 .                     \tag{4}
$$
确实，给定任意标量试验 $w$，可先把 $\chi$ 放大成一个在 $w,g$ 支撑上至少为一的光滑紧支函数。放大只减小每段非负权。对放大后的势用 (3)，送 $\delta\downarrow0$ 后再对 $w$ 取上确界，由 (2) 及无势归一化即得 (4)。

一般 $f$ 取光滑紧支 $g\ge |f|$。逐段的标量因子可从矩阵乘积中提出，余下乘积算子范数至多为一。故
$$
   |L_R(S;f)-L_R(S+\delta\chi I;f)|
                  \le L_R(0;g)-L_R(\delta\chi I;g).                  \tag{5}
$$
现在给定 $w,f$，取 $\chi$ 在其支撑上至少为一，用 (3) 于 $S+\delta\chi I$，由 (4)–(5) 得到原势的 (3)。取上确界即为 (1) 的下界。

## 实倾斜下的方向代价

对实 $t$ 在 $\nu=\nu_X$ 下按 $Z_R(t)$ 的被积函数乘权归一，得 $Q_R$。熵 $H(Q_R\mid\nu)$ 至多为 $O(R)$，因为对数密度一致如此。取一固定有界物理盒 $B$ 含全部支撑，沿子列使熵除以 $R$ 趋于 $H$。按[横向削键的局部压强](occupation.md#横向削键的局部压强)，在盒内均匀抽根，保留其物理位置及平移后的自旋。再抽子列后，给定位置 $u$ 的局部极限为平移不变的零场 Gibbs 态，故是 $\nu_e$ 的混合。记给定 $u$ 的方向平均为 $\mathbb E_u$，$e=(e_X,v)$。则
$$
                  \int_B\mathbb E_u |e-X|^2\,du\le C_B H.           \tag{6}
$$

为证 (6)，取边长 $k$ 的格点移动盒平均 $A_k$，$P_B$ 限制到 $RB$ 的格点。在 $\nu$ 下，$P_B A_k(s-mX)$ 有[次高斯矩阵](../../continuity/ergodic.md#一任何平移不变态的高斯支配)
$$
   \beta^{-1}P_B A_k(-\Delta_{\rm lat})^{-1} A_k^* P_B^*\otimes I_N .
$$
当 $k\le R$ 时算子范数至多 $C_B R^2$，迹至多 $C_B R^3/k$，分别由三维格林核行和和盒平均的自身能量得到。按[弱场剖面式 (5)](../../continuity/weak-profile.md)的实高斯线性化，对充分小固定 $\lambda>0$，
$$
   \log\nu\exp\left(\lambda R^{-2}\|P_B A_k(s-mX)\|_{\ell^2}^2\right)
                                                           \le C_B R/k .
$$
对 $Q_R$ 用熵不等式再除 $R$。先取上述子列极限，随后令 $k\to\infty$，各 $\nu_e$ 下 $A_k s\to m e$ 于二阶均值，得 (6)。

实倾斜的对数配分比除以 $R$ 沿此子列趋于
$$
       -c\int\operatorname{tr}S
        +d\int_B\mathbb E_u[-v^{\mathsf T} S v+2t e_X f^{\mathsf T}v]\,du-H.
                                                                         \tag{7}
$$
在 $\nu$ 下直接用 Jensen，下界为 $-c\int\operatorname{tr}S$。故由 (6) 和 Cauchy，
$H\le C |t|\sqrt H$，于是
$$
              H+\int_B\mathbb E_u(1-e_X)\,du\le C t^2.                \tag{8}
$$
不必假定实倾斜选取了单一新方向。这里保留 $e_X$ 的符号很重要。

## 用一根横轴给匹配上界

先取 $g$ 为沿一根固定横轴的非负光滑紧支测试，记 $y=H_0^{-1}g$，选择
$$
                       f=g+S y=H_S y.                                \tag{9}
$$
允许在实倾斜中把势取为 $S'=S+\delta\chi I$，$\chi\ge0$ 在 $f$ 支撑上至少为一，但保持 (9) 的 $f$ 不变。比较试验外场
$$
                  W_R=\frac{2d t}{m R^2}\sum_x g(x/R)\cdot Y_x .
$$
有
$$
        \limsup_R R^{-1}\log\nu e^{W_R}
                       \le d t^2 (g,H_0^{-1}g).                      \tag{10}
$$
实际上，有限正场周期图上，给同一横轴加 $a g$ 后，任一点该方向均值除以 $a>0$ 不增，见[同轴探针式 (3)](../../continuity/probe-field.md#二同时加探针)。那里 (3) 仅用场末腿恒等式和[实场协方差式 (1)](../../continuity/real-wick.md)，故也适用于 $N=2$。乘 $g$ 求和并积分，传到零场纯态，得 $\log\nu e^{W_R}\le\nu(W_R^2)/2$。由[横向极限](../../continuity/transverse.md)和 $A=m^2/\rho$ 即为 (10)。

对势 $S'$ 的倾斜律用 $H(Q_R\mid\nu)\ge Q_R W_R-\log\nu e^{W_R}$，在 (7) 中扣除试验外场。其方向项除以 $d$ 为
$$
          -v^{\mathsf T} S' v+2t(e_X f-g)^{\mathsf T} v
        \le t^2 y^{\mathsf T} S y
               -(v-t y)^{\mathsf T} S(v-t y)+2|t|\,|f|(1-e_X).
$$
由 (8)，末项积分为 $O(|t|^3)$。加上 (10)，得到
$$
   \limsup_R R^{-1}\log Z_R(t;S')
           \le -c\int\operatorname{tr} S'+d t^2(f,y)+O(|t|^3).
$$
对 $S'$ 用实轴的[矩阵段下界](segment.md)，送 $t\to0$ 再用 (4)–(5) 送 $\delta\downarrow0$。这就对 (9) 证明了 (1) 上界。

最后对任意 $f$ 取 $y=H_S^{-1}f$，则 $g=f-S y$ 是光滑紧支列，由局部椭圆正则性逐次提升即可。因 $H_0 y=g$ 于 $\dot H^1$，把 $g$ 写成有限个非负单轴测试的实线性组合，(9) 即把 $f$ 写成相应测试的同一组合。在这些测试张成的有限维空间，沿任一子列可再取子列使 $L_R$ 的二次型收敛，因逐段取模由无势非负标量式控制。极限减去 $d(\,\cdot\,,H_S^{-1}\,\cdot\,)$ 是半正定型，且在每一生成元上为零，故恒为零。这就得到 (1)。
