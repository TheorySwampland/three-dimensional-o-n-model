# 一份固定原格正场和一枚轴点

**原格等价判据，研究推导待复核。** 三维最近邻零场自由 XY 在 $\beta_\chi$。下文的场在**原来的整张格上只指定一次**。没有随观测点向外移动源，也不需一个给定不动场的简单零点。只用[原格两点幂](../aperture/kernel.md)、[同向正场的纵向响应](../../lee/response.md#正场与分离源)、[长尺度区间](../comparison/fixed.md)和[第一色重构](../screening/rebuild.md#结论)。

## 试验与结论

记 $X_x=s_x^1$，$G(x)=E_0[X_0 X_x]$，
$$
          R_n=2^n,\qquad a_n=\sqrt{G(R_n e_1)} .
$$
这里 $a_n$ 带的是层号，采用实色二点的平方根。固定一只开球 $U\Subset\{5/4<|x|<3/2\}$。取非零紧支光滑窗 $0\le g_j\le1$ 于 $U$ 内，取值在所有此类窗中一致稠密，允许每扇窗无限重复。选 $\theta_j$ 使
$1,\theta_1/(2\pi),\theta_2/(2\pi),\ldots$ 在有理数上线性无关，且每扇重复窗的角稠密于圆。可按一列有理开区间，逐次避开已经选定的可数有理张成。

令 $\epsilon_j=2^{-j}$，给原格的第一色施加一次固定正场
$$
   \boxed{\quad
       H_x=\sum_{n\ge1}\frac{1}{R_n^3 a_n}
                 \sum_{j\ge1}\epsilon_j(1+\cos(n\theta_j))g_j(x/R_n).
        \quad}                                                       \tag{1}
$$
每个格点至多涉及一环。$H\in\ell^2(\mathbb Z^3)$，因为按上述两点幂，$\sum R_n^{-3} a_n^{-2}<\infty$。只在第 $n$ 层读一个数
$$
                d_n=\frac{\langle X_{R_n e_1}\rangle_H}{a_n}.
$$
每一探针都在施场区以外。无限源的均值指先在原自由态加有限源再由正场逐渐放开的极限。不要求存在以 $e^{\sum H_x X_x}$ 为全格密度的绝对连续测度。

以下三项等价。

* [全格距非零收敛 W](../normalization.md)。
* 有一份连续实函数 $D$ 在紧群 $\mathbb T^{\mathbb N}$ 上，使得
$$
                     d_n=D(n\theta)+o(1).                          \tag{2}
$$
* 对每一有限支撑整列 $m=(m_j)$，有
$$
       \boxed{\quad
         \lim_{L\to\infty}\sup_{p,q\ge1}
          \left|\frac1L\sum_{n=p}^{p+L-1} d_n e^{-\mathrm i n m\cdot\theta}
              -\frac1L\sum_{n=q}^{q+L-1} d_n e^{-\mathrm i n m\cdot\theta}
          \right|=0 .
                \quad}                                              \tag{3}
$$

还可把 (3) 改成[每点只留一位的版本](#每个点只记一位)。这些是格点序列条件，未证明实际正场的所有移动平均都满足 (3)。

## 同一背景中的不同尺度

令
$$
          X_n(f)=\frac1{R_n^3 a_n}\sum_x f(x/R_n) X_x,\qquad
          Y_n=X_{R_ne_1}/a_n .
$$
各 $f$ 都是支于 $U$、数值在 $[0,1]$ 的窗。对某个 $c>0$ 有
$$
     E_0[X_n(f)X_l(g)]+E_0[Y_n X_l(g)]
                          \le C e^{-c|n-l|}.                        \tag{4}
$$
同层用行和及探针间隙。不同层的距离为较大半径的固定倍，每点费用至多 $C a_{\max(n,l)}^2$，再按两层轴单位比即可。记任意有限非负背景为 $B$，要求在每个第 $l$ 层可写为 $X_l(f_l)$，$0\le f_l\le C_0$ 支在 $U$ 中。可在某些层另加固定有限个这样的窗。以下 $\langle\,\cdot\,\rangle_B$ 指在该源下归一的期望，$Z_B$ 是对应零场的配分比。

由[纵向响应上盖](../../lee/response.md#正场与分离源)，对非负读数窗 $u,v$ 的线性磁读数，包括一枚点腿，
$$
 \begin{aligned}
       0&\le\langle u\rangle_{B+v}-\langle u\rangle_B\le E_0[uv],\\
       0&\le\log\frac{Z_{B+u+v} Z_B}{Z_{B+u} Z_{B+v}}
                                   \le E_0[uv].
 \end{aligned}                                                       \tag{5}
$$
第一式用零场测得的未截断对。于是 $d_n$ 一致有界。改动离第 $n$ 层超过 $L$ 的所有背景，$d_n$ 改变至多 $C e^{-c L}$，先对相同部分再分别增加源即可。对 $u$ 为固定 $k$ 枚窗之和时，同理有
$$
                 Z_{B+u}/Z_B\le C_k,\qquad
               \langle Y_n e^{u}\rangle_B\le C_k ,
$$
第一式在线段上积分，第二式用 $\langle Y_n\rangle_{B+u}$。所有常数均与总背景层数无关。

对 $k$ 枚非负窗 $D_i=X_{n_i}(f_i)$，允许其中至多一枚改为 $Y_{n_i}$。则
$$
   \left|\operatorname{cum}_B(D_1,\ldots,D_k)\right|
        \le C_k \exp\big(-c_k(\max_i n_i-\min_i n_i)\big).
                                                                    \tag{6}
$$
这里及以下的 $C_k,c_k$ 也可依赖固定 $C_0$。先证任意两组读数乘积的协方差在层距 $l$ 下至多 $C_k e^{-c l}$。每个子组矩及任意两组乘积的协方差均非负，由零场 Ginibre 在添加同一个幽灵角后用于非负纵场的余弦展开即得。因此无点腿时，只须对两组各自的和 $u,v$ 控制
$\operatorname{Cov}_B(e^u,e^v)$，由 (5) 及配分比上盖即得。若第一组有一点腿，去掉它后才定义 $u$。写 $\Delta=\log(Z_{B+u+v}Z_B/(Z_{B+u}Z_{B+v}))$，则
$$
 \begin{split}
    \operatorname{Cov}_B(Y_{n_i} e^u,e^v)
       =\frac{Z_{B+u}Z_{B+v}}{Z_B^2}
            \left(e^\Delta\langle Y_{n_i}\rangle_{B+u+v}
                            -\langle Y_{n_i}\rangle_{B+u}\right).
 \end{split}
$$
用 (4)、(5) 得同一层距界。各标签即使同窗也可先看成不同变量，指数的系数逐项非负，所需乘积各出现一次。普通矩亦由前述指数上盖控制。最后在最大层间隙处分两组，所有子组的矩均可在误差 $C_k e^{-cl}$ 内换成两组边缘矩之积，所得联合累积量为零。这就得到 (6)。不需要一般有号场的关联比较。

## 相位函数

对每个不动场 $P$，把第一色按单位距离二点一归一，记其维数为 $h$。仍写 $X$ 为该色，改用连续场的
$$
               X_l(f)=2^{(h-3)l} X(f(\cdot/2^l)),
                      \qquad Y=X(e_1),\qquad l\in\mathbb Z .
$$
$Y$ 只按一枚分离点腿插入。取 $\varphi\in\mathbb T^{\mathbb N}$，置
$$
       f_l^\varphi=\sum_j\epsilon_j
             (1+\cos(\varphi_j+l\theta_j))g_j,\qquad
       D_P(\varphi)=\lim_{L\to\infty}
            \langle Y\rangle_{\sum_{|l|\le L}X_l(f_l^\varphi)} .     \tag{7}
$$
对所有这些连续场有限表，(4)–(6) 保持，点腿的层号为零。直接用固定有限层的原格逼近和[单点指数矩传递](swap.md#沿一个不动场读点)。每个被测窗都可取有界连续函数，单点腿不需自身二阶矩上盖。由 (5) 截尾误差为 $O(e^{-c L})$。每个固定 $L$ 的表达关于全部相位连续，因为窗级数一致收敛。故 (7) 是连续函数。

在 (7) 的任意固定层另插入固定组窗，所得矩及含一枚点腿的矩也都有极限。确实逐层改变远背景，对这些矩的导数就是多一枚远窗与原来乘积的协方差，用 (6) 证明中的两组估计求和。由此定义无限背景 $B_\varphi$ 的各固定累积量，仍满足 (6)。本文只取这些已经有极限的数，不要求无限背景具有共同自由态密度。

若原格场在 $R_n$ 尺度趋向 $P$，则
$$
                         d_n-D_P(n\theta)\longrightarrow0 .          \tag{8}
$$
为证，先令相位在紧群上沿子列趋于 $\varphi$，并只留 $|l-n|\le L$ 的环。在所选场单位下，$a_{n+j}/a_n\to2^{-jh}$ 对每个固定整数 $j$ 成立，有限组窗及点腿按 (4)–(7) 的同一原格逼近给出 (7) 的截断值。用两端的统一尾界放开 $L$。每份相位收敛子列都如此，故得 (8)。

## 小系数的相位可以单独取出

下证 $D_P=D_Q$ 蕴含 $P=Q$。固定任一相位 $\varphi$ 作为背景。对互异的 $j_1,\ldots,j_k$，在这些位置另用独立均匀角 $\psi_i$，其余相位不动。用 $\varphi^{\psi}$ 记新表。由 $D_P$ 读取
$$
  \frac{2^k}{\prod_i\epsilon_{j_i}}
       \int D_P(\varphi^\psi)
              e^{-\mathrm i\sum_i\psi_i}\prod_i\frac{d\psi_i}{2\pi}.
$$
这一数等于
$$
 \begin{aligned}
  &\sum_{l_1,\ldots,l_k\in\mathbb Z}
     e^{\mathrm i\sum_i l_i\theta_{j_i}}
       \operatorname{cum}_{B_\varphi}
        \big(Y,X_{l_1}(g_{j_1}),\ldots,X_{l_k}(g_{j_k})\big)
                  + O_k\Big(\sum_i\epsilon_{j_i}\Big).
 \end{aligned}                                                       \tag{9}
$$
注意右端用的是同一背景 $B_\varphi$，不以 $\psi$ 的平均值重置该背景。

先在有限截断中计算。在每一选中编号上，把现有源与换角后的源沿线段连接，插值参数各在 $[0,1]$。所有中间背景仍非负，且有共同的逐环上界。因为每个 $\psi_i$ 都取非零 Fourier 系数，积分中可先对各位置取一次交错差。交错差是混合导数在参数立方体上的积分。每次求导增加一枚
$$
        \epsilon_{j_i}\sum_l
           \big(\cos(\psi_i+l\theta_{j_i})
                   -\cos(\varphi_{j_i}+l\theta_{j_i})\big)
                                      X_l(g_{j_i})
$$
的联合累积量插入。将混合导数换成初始背景下的值，误差按再多一次导数上盖。按 (6) 对每枚环编号求和，因有零层的固定点，绝对值和有限，界与截断无关。故除以 $\prod_i\epsilon_{j_i}$ 后误差至多 $C_k\sum_i\epsilon_{j_i}$，没有相异振幅的比。初始背景项按各角的一次 Fourier 积分恰得 (9)。送截断至无穷用相同上盖即可。

取固定的测试窗序列 $g^{(1)},\ldots,g^{(k)}$，允许重复。选 $j_i$ 为各自的副本，同时趋于无穷且始终互异，使各 $\theta_{j_i}$ 趋于任意给定角 $\alpha_i$。由 (9)，$D_P$ 决定相应的整个绝对收敛 Fourier 级数在任意角组处的值。故确定每一系数，也即
$$
       \operatorname{cum}_{B_\varphi}
           (Y,X_{l_1}(g^{(1)}),\ldots,X_{l_k}(g^{(k)}))
                 \qquad\text{对任意整层表}.                         \tag{10}
$$
按固定有限层的连续性及远层尾界，测试可扩至任意支于 $U$ 的非负光滑窗及其有限实线性组合，亦可取 (7) 中的一致极限窗。取 $k=0$ 时所读即为 (7)。这一步没有要求在角组中找到一点能把所有层同时关掉。

## 撤去背景

(10) 只给了含 $Y$ 的累积量。但这已经够用。对任意固定有限层窗之和 $u$，写
$$
        A_u(t)=\langle Y e^{t u}\rangle_{B_\varphi},\qquad
        B_u(t)=\langle e^{t u}\rangle_{B_\varphi} .
$$
两者均为整函数。事实上在有界复圆盘上展开，按同色矩非负，把每一测试换成绝对值，并把振幅换为圆盘半径的两倍即可得统一尾界。用 (5) 后的实指数上盖，只需固定有限个被改层，允许常数依赖 $u$。每阶矩已有极限，故整个级数为局部一致极限。对实 $t$ 分母严格为正，由 Jensen 及 $\langle u\rangle$ 的有限性即可。$A_u/B_u$ 在零处的 Taylor 系数由 (10) 读出，遂决定其在实轴上的值。两场比较时 $u$ 在各场中用相同的**层号和窗**给出，不须先知 $h$ 相同。

对任意 $g\ge0$ 紧支于 $U$，取
$$
           u=X_0(g)-\sum_{|l|\le L}X_l(f_l^\varphi).
$$
在 $t=1$ 的值对应撤去全部中间环，改为仅在第零环放 $g$，远处仍依 (7) 加源。先在有限截断上取比值再送极限即为这份解释。送 $L$ 至无穷，由 (5) 得到仅留 $g$ 时的
$$
             \frac{E_0[X(e_1)e^{X(g)}]}{E_0 e^{X(g)}} .             \tag{11}
$$
所以若 $D_P=D_Q$，(11) 对两场相同。对零源取振幅系数，再极化，得到一腿固定在 $e_1$ 而其它腿任选 $U$ 中位置的全部第一色连通矩相同。平移给每阶的一个非空开构形，分离解析性及无接触给全部窗的连通矩。由[第一色重构](../screening/rebuild.md#结论)得到 $P=Q$。

## 层号的移动平均

W 时由 (8) 得 (2)。连续函数可由有限个群字符的线性组合一致逼近。对非恒等字符，沿 $n\theta$ 取平均只是比值不为一的几何级数，余项对起始位置一致。因此 (2) 蕴含 (3)。

任取不动场 $P$，可沿任意晚且长度趋于无穷的[二进格距长段](../comparison/fixed.md#移动长窗内的原格场)使场律一致趋于 $P$。由 (8)，这些段上 (2) 以 $D=D_P$ 一致成立，否则可选坏时刻形成反例子列。故 (3) 中各段的极限分别为 $D_P$ 的相应 Fourier 系数。如果 (3) 成立，则所有不动场的全部系数相同，连续性及 Haar 测度的全支撑性给出同一 $D_P$。按 (11) 所有不动场相同，由[固定集单点推出 W](../comparison/order.md#长窗只需辨认不动场)得证。

## 每个点只记一位

另取 $\zeta$ 使 $\zeta/(2\pi)$ 不在上述可数有理张成中。只存
$$
             b_n=\mathbf1_{\{\, n\zeta\bmod 2\pi\,
                                  <2\pi\,d_n/(1+d_n)\,\}} .
$$
则在 (3) 中把 $d_n$ 换成 $b_n$，并**保留原来的频率表** $m\cdot\theta$，仍与 W 等价。确实，若在任一长段上有 (2) 的一致逼近，则这些长段的极限值为
$$
            \int_{\mathbb T^{\mathbb N}}
                 \frac{D(\varphi)}{1+D(\varphi)}
                       e^{-\mathrm i m\cdot\varphi}\,d\varphi ,
$$
其中 $d\varphi$ 为概率 Haar 测度。在多一枚角的紧群上，阈值图形和角度的端点均为零测集，可先用固定宽度的连续上下夹逼，再用上述对起点一致的群平均。故 W 时有这一位的 (3)，反过来在各不动场的长段上读出同一个 $D_P/(1+D_P)$，即同一 $D_P$。此位是对正场**均值**的比较，不是每处抽一枚原自旋号。
