# 同一平面上的角耦合与对偶流耦合

取[固定旋转平面](angle-current.md)中的整数流 $j$ 和实对称半正定边矩阵 $D$。允许再按任意多项对偶作用
$$
      \exp\left(-\tfrac12 j^{\mathsf T}D j+
                    \sum_a \lambda_a\cos(v_a\cdot j)\right),
                    \qquad v_a\in\mathbb R^{E},\quad \lambda_a\ge0    \tag{1}
$$
重权并归一化。向量可变号。记未归一配分为 $Z$，包含原始自旋作用及 (1)，记归一函数
$$
          F(w)=\mathbb E e^{\mathrm i w\cdot j},\qquad
                              M=\mathbb E j j^{\mathsf T}.
$$
所有结论也允许附加独立单点振幅权，与[原记号](angle-current.md#固定旋转平面的整数流四阶累积量)相同。本页另外允许任意旋转平面内的正整数角谐波作为单边作用，但仅在整份模型就是 XY 时使用此扩展。

## 两类参数的符号

若 $2\le N\le4$，或 $N>4$ 且余下 $N-2$ 分量满足所需支撑上的两键正关联，则有下列结论。把 $D$ 写成非负线性组合 $\sum_b t_b w_bw_b^{\mathsf T}$。划分为两类参数
$$
      \mathcal A=\{J_e\}, \qquad
      \mathcal B=\{L_e,\lambda_a,t_b\}.
$$
在参数非负的整个区域上，$\log Z$ 关于任意两个同类参数的混合二阶导非负，关于任意两个异类参数的混合二阶导非正。这里的参数各自独立，包括同一条边在两类中各有一项的情形。所有[固定平面的结论 (1)–(3)](angle-current.md#结论)仍成立，单调方向如下。

* $M$ 随 $\mathcal A$ 在半正定序下不减，随 $\mathcal B$ 不增。
* $F(w)$ 对实 $w$ 随 $\mathcal A$ 不增，随 $\mathcal B$ 不减。$F(\mathrm i w)$ 方向相反。

仅对 $F$ 的[高斯下界 (3)](angle-current.md#结论)仍无余图假设。对任意整数 $N\ge2$，这里的实相位配分均严格正，因为 (1) 的角 Fourier 作用是在实相位上作正卷积。具体地，除去常数后，$e^{\lambda\cos(v\cdot j)}$ 是沿 $v$ 加入独立对称 Poisson 差的特征函数，两侧 Poisson 均值各为 $\lambda/2$。第一项是协方差 $D$ 的实高斯特征函数。

## 两份 XY

先取 $N=2$。给两份 $j,j'$ 写 $P=j+j'$，$Q=j-j'$。两份的 (1) 乘积，除了公共高斯因子
$e^{-P^{\mathsf T}DP/4}e^{-Q^{\mathsf T}DQ/4}$，还含
$$
       \prod_a\exp\left(2\lambda_a
              \cos(v_a\cdot P/2)\cos(v_a\cdot Q/2)\right).
$$
在每个 $\lambda_a$ 展开后都是非负系数乘 $P,Q$ 上同一个实函数各一份。因此仍有给定边重数及对偶重数后的条件独立同律表示，但要允许有符号测度，不能对其中单份直接用概率不等式。以下给出可用的精确形式。

对任意实函数 $g,h$，定义
$$
                  \mathscr R(g,h)=\mathbb E[g(P)h(Q)].
$$
只取增长至多指数的函数。则 $\mathscr R$ 对称且半正定。事实上[双角恒等式 (4)](angle-current.md#条件于振幅的两份流)先按边重数写成正测度的张量平方。再对每个重数及上面的对偶幂次，乘入两份相同的实函数，得到实有符号测度的张量平方。取和再除以 $Z^2$ 即得。绝对收敛来自对偶因子的绝对级数至多为 $\exp(2\sum_a\lambda_a)$，而原双角式对任何固定指数矩均绝对可和。$\mathscr R(1,1)=1$，所以减去常数投影
$$
                   \mathscr R(g,h)-\mathscr R(g,1)\mathscr R(1,h)
$$
仍为半正定型。

取 $g(P)=P^{\mathsf T}B P/2$，由[四阶恒等式](angle-current.md#条件于振幅的两份流)，上述减投影后的平方范数的两倍即
$\operatorname{Var}(j^{\mathsf T}B j)-2\operatorname{tr}(B M B M)$。取 $g(P)=\sin(v\cdot P/2)\sin(w\cdot P/2)$，不减投影的平方范数的两倍即两个余弦的协方差。把一个正弦换为双曲正弦后，平方范数给出一只余弦与一只双曲余弦的负协方差的一半。两者同换则又取正号。这就包括全部 $\lambda,t$ 混合导数，因 $t$ 的一次导数可用余弦在参数零点取二阶项读取。

同样对 $g(P)=\cos(v\cdot P)$ 有
$\mathscr R(g,1)=F(v)^2$ 及
$\mathscr R(g,g)=F(2v)$，后一式只须作积化和差。对纯虚向量换作双曲余弦同理。因此 $F(2v)\ge F(v)^4$，说明高斯下界保持。

## 角耦合的导数

仍取 $N=2$，记角耦合为 $K$。在双角恒等式上保留两套位移 $a,b$，则施行对偶乘子正是如下运算。把第一因子视为 $a$ 的函数，第二因子视为 $b$ 的函数。先展开对偶幂次 $k_\ell$，对两份函数分别施行同一个 Fourier 乘子
$$
           e^{-p^{\mathsf T}D p/4}
                           \prod_\ell\cos(v_\ell\cdot p/2)^{k_\ell},
$$
其中 $p$ 为各自的频率，再对幂次按非负系数求和。该乘子与强度无关，保持实函数、奇函数及偶函数各自的性质。

因此[角耦合差分式 (5)](angle-current.md#耦合导数)在此作用后仍是负平方和。因为每个括号是实奇函数，代入实位移时仍为实数，代入纯虚位移时仍为纯虚数。因此 $F(v)$ 随每个 $K_e$ 不增，$F(\mathrm i v)$ 不减，由一、二阶项可读出 $K$ 对 $\lambda,t$ 的混合符号以及 $M$ 的单调性。对两份作两次角耦合差分时，每个括号改成实偶函数，平方和前的符号为正，故角耦合间混合二阶导非负，见[两次差分](angle-current.md#与球面热核的关系)。此外 $\partial_{K_e} Z\ge0$ 可由原 Fourier 权重的非负幂级数直接得到。把单边角差改为任意正整数倍再加位移，所有双角及非负系数的推导不变，条件是相应频率的净流守恒按该倍数计。

## 振幅混合

对 $N\ge3$，振幅上的未归一权是带 (1) 的零扭转 XY 配分乘余方向配分，再乘单点先验及单点权。给定 $r$ 后，令 $K_{ij}=J_{ij}\sqrt{r_i r_j}$。由于前节对 $K$ 的一阶和对数二阶符号，振幅的格条件照旧成立。给定 $r$ 的对数配分导数按 $\mathcal A$ 随 $r$ 不减，按 $\mathcal B$ 随 $r$ 不增，后者对 $\lambda_a,t_b$ 分别用条件余弦均值及负半倍条件流平方均值的单调性。两次导数的全协方差分解即给所需全部符号。固定平面其余各结论逐项沿用[振幅混合](angle-current.md#恢复振幅)，特别 (1) 形式的重权后，条件协方差的 Loewner 单调性仍给四阶累积张量半正定。

## 逆协方差与再约束

在上述假设下，给定全部参数，再加对偶高斯权 $e^{-j^{\mathsf T}T j/2}$，$T\succeq0$。设原协方差为 $M_0$，再加后的为 $M_1$，$P_0$ 表示到 $M_0$ 值域的正交投影。则
$$
          \boxed{\qquad
             M_1^{-1}\succeq M_0^{-1}+P_0 T P_0
                            \quad\text{在 }\operatorname{ran} M_0
                     \text{ 上}.
          \qquad}                                                      \tag{2}
$$
对 $t\in[0,1]$ 乘 $e^{-t j^{\mathsf T}Tj/2}$ 定义 $M_t$。有限 $t$ 时流支撑不变，故各矩阵在同一子空间正定。将 $T$ 分解成秩一外积之和，按[平方的比较 (2)](angle-current.md#结论)，有
$$
            -\frac{dM_t}{dt}\succeq M_t T M_t .
$$
对逆矩阵求导积分即得 (2)。对数配分导数为 $-\operatorname{tr}(T M_t)/2$，故也得到
$$
             \mathbb E e^{-j^{\mathsf T}Tj/2}
                  \ge\det(I+M_0^{1/2}T M_0^{1/2})^{-1/2}.
$$
这一条本身只需[实相位的高斯下界](angle-current.md#结论)按协方差 $T$ 的高斯积分，因而在所有 $N$ 成立。

可在 (1) 中令某些 $\lambda_a$ 或 $t_b$ 趋向无穷，分别对流作约束
$$
                   v_a\cdot j\in 2\pi\mathbb Z
                     \quad\text{或}\quad w_b\cdot j=0 .
$$
约束均容许零流，故剥去因子 $e^{\lambda_a}$ 后可由支配收敛传递其余参数的所有结论。取无理倍数也无妨。尤其在给定原流满足任意批次这类约束后，进一步增加任一此类约束，只会降低各线性流的方差。由 (2)，取 $T=tww^{\mathsf T}$ 且 $t\to\infty$，在 $w^{\mathsf T}M_0 w>0$ 时还有
$$
     \operatorname{Cov}(j\mid w\cdot j=0)
       \preceq M_0-\frac{M_0w w^{\mathsf T}M_0}{w^{\mathsf T}M_0w}.
$$
这只涉及整数流的零值或同余零类。没有证明给定任意非零类别后仍保留对应比较。
