# 给定整张表后的共形链和插入的连通部分

**固定共形聚点上的推导，待复核。** 使用[两张球面坐标图](../interior/sphere.md)、[有限极点](finitepole.md)和[实际四循环](../comparison/star.md)。先保留每个位置的真实值，暂把星形边界中撤去值的部分搁开。此时可以在整张有限表上逐点除去没有插入的生成函数。所得每一项都在插入点附近指数局部化。下文还给出只用这些量的一个显式五次式。恢复撤值边界时还有指定的余项。

## 两份外积

取[球面共同报告](../interior/sphere.md#结论)的单张整字，或固定几张整字作为一组，每一处的联合读数合为一枚字母。位集记为 $\Lambda$。用 $x=(x_i)$ 记一份取值，$p_i=p_i(x_i)$ 为给定真磁场后的单格概率，$p=\prod_i p_i$，$\mu=Ep$。取 $z$ 为空隙点，$Z_*$ 为该处的真实代表，$J_z(f)=E[Z_* f]$。取生成元
$$
                 D=D_z,\qquad L_i=K_i^z,\quad 1\le i\le3 .
$$
它们张成 $\mathfrak h$。此处指标中的 $i$ 表坐标号，作为 $p_i$ 的下标时才表示格位。$[D,L_i]=-L_i$，$[L_i,L_j]=0$。设 $\chi(D)=-3,\ \chi(L_i)=0$。对真场读数，$d$ 表沿这组共形运动的外微分。记
$$
              v_i=d\log p_i,\qquad
              v_I=v_{i_1}\wedge\cdots\wedge v_{i_k}.
$$

另设每个格位对应一枚外积基向量 $e_i$，$e_I$ 按同样次序作外积。两份外积间约定无额外交错号，即
$(e_I\otimes a)(e_J\otimes b)=e_I\wedge e_J\otimes(a\wedge b)$。写
$$
 \begin{aligned}
       F&=\sum_{I}e_I\,\frac{E[p v_I]}{\mu},
 &     M&=\sum_{I}e_I\,\frac{E[Z_* p v_I]}{\mu},&
       G&=M F^{-1}.
 \end{aligned}                                                       \tag{1}
$$
和只取递增指标，含空列。记 $F_I,M_I,G_I$ 为给定位置的系数。$F_\varnothing=1$，$G_\varnothing=M_\varnothing=E[Z_*\mid x]$。正次数部分只到四次，除法是有限多项式，同次数的两种外积号相消使这三个量彼此交换。下文 $F(V)$ 表代入一条 $k$ 次李代数链 $V$ 后的 $k$ 次位置链。

令 $\partial$ 为位置链上与全一协向量的内乘，即
$(\partial F)_I=\sum_j F_{j,I}$。令 $d_0$ 是 $\mathfrak h$ 上取平凡标量系数的外微分，$d_\chi=d_0+\chi\wedge$。它们只在第二份外积上作用，不微分 $x$。有
$$
       \boxed{\qquad
          \partial F=d_0 F,\qquad \partial M=d_\chi M,\qquad
                                  \partial G=d_\chi G .
             \qquad}                                                \tag{2}
$$
确实 $d v_i=0$ 而 $d p=p\sum_i v_i$。故 $\partial$ 给出对 $p v_I$ 作真场外微分再取期望的结果。
用场律不变和[空隙中的一阶公式 (1)](finitepole.md#空隙中的点态)，分别只余 $d_0,d_\chi$。在 $M=GF$ 上用 $\partial,d_0$ 的乘积公式，经过 $G$ 各项时二者给出的符号相同，故也得第三式。

## 只有连通簇

以 $d_N$ 表[两图的共同距离](../interior/sphere.md#结论)，每个传感器取所属小格内一点。对任意固定 $1\le p_0<\infty$，有
$$
 \boxed{\qquad
          \|G_I\|_{L^{p_0}(\mu)}
                 \le C N^C \exp\{-c\min(N^{1/3},
                            \operatorname{diam}_{d_N}(I\cup\{z\}))\}.
         \qquad}                                                    \tag{3}
$$
各范数在第二份外积上用固定基。没有 $Z_*$ 时，$\log F$ 的非空位置系数也有相同上盖，直径去掉 $z$。

给定 $x$ 的真实后验下，考虑
$$
                 T=\prod_i(1+e_i v_i).
$$
于是 $F=E[T\mid x]$，$G=E[Z_*T\mid x]/E[T\mid x]$。取一个平方为零的标量参数 $\epsilon$，$G$ 是 $\log E[(1+\epsilon Z_*)T\mid x]$ 的一次项。因此只读给定 $x$ 的连通累积量。更具体地，若由 $I\cup\{z\}$ 所指的局部变量在此后验下分成两组独立的非空部分，则只用这批 $e_i$ 时，所述对数分成两份，含全部位置和 $\epsilon$ 的项为零。

一般地，记 (3) 中指数里的最小值为 $r$。当 $r$ 大时，以任一点为心，在局部坐标半径 $[c_1r,2c_1r]$ 内取环，$c_1$ 充分小使其余点中至少一枚在外。避开其余固定数目的位置，留宽 $c_2r$ 的完整环，两侧都有固定比例余量。在每一侧都可将局部点变量的报告并入给定资料。用两图覆盖的分隔，给定 $x$ 后两组局部变量的联合律与边缘积的平均总变差至多 $C N^C e^{-cr}$。把每枚 $v_i$ 和 $Z_*$ 截在 $e^{\eta r}$ 后，固定数目的所有混矩可逐一换成乘积情形，误差在一阶至多给多项式乘指数小量，$\eta$ 取充分小即可。变量有所有固定阶矩的多项式界，故撤截断及插值给 (3)。同样的证明让 $Z_*$ 缺席即得 $\log F$ 的结论。

## 一个保留读值的原像

对 $I\subset\{1,2,3\}$ 写 $q=|I|,\ J'=\{1,2,3\}\setminus I$，$L_I$ 为按升序排列的外积，$L=L_1\wedge L_2\wedge L_3$，$\epsilon_I$ 为将 $I,J'$ 依次排出所得的置换符号。约定 $F(D,L_I)$ 表 $F(D\wedge L_I)$。另取 $P=P_1$ 为第一方向平移，只在普通 $F$ 中使用。为计算 $F(P,L_1)$，可在 (1) 的 $F$ 中临时用全体共形生成元，第一条 (2) 对该扩张照旧成立。

令 $\xi_z=D\wedge L$。以下乘积均仅在位置链上取外积。定义
$$
 \begin{aligned}
       B_*={}&
         -\sum_{q\le2}
               \frac{(-1)^q\epsilon_I}{3-q}\,
                      G(D,L_I)\wedge F(D,L_{J'})
                       +\tfrac12 G(L)\wedge F(P,L_1),\\
        \partial B_*={}& M(\xi_z)-G(\xi_z).
 \end{aligned}                                                       \tag{4}
$$
和对满足 $q\le2$ 的全部子集 $I$ 求。证明用
$$
 \begin{array}{ll}
     \partial F(D,L_I)=q F(L_I),&
     \partial G(D,L_I)=(q-3)G(L_I),\\
     \partial G(L)=0,& \partial F(P,L_1)=2F(D).
 \end{array}
$$
这由 (2)、$[P,L_1]=-2D$ 及 $L_i$ 彼此交换得到。每个求和项取边界后给
$$
     \epsilon_I\,\big[
          (-1)^q G(L_I)\wedge F(D,L_{J'})
             +G(D,L_I)\wedge F(L_{J'})\big] .
$$
这正是 $M=GF$ 在 $\xi_z$ 上按 $L_i$ 归属拆开的两项。未进和的 $q=3$ 部分中，$-G(L)\wedge F(D)$ 用第一行的末项给出，$G(\xi_z)$ 留在右侧。

若只想解完整的 $\partial$ 方程，任选插入点附近一格 $o$，令
$$
           B=B_*+e_o\wedge G(\xi_z).
$$
因 $\partial G(\xi_z)=0$，故 $\partial B=M(\xi_z)$ 精确成立。每个固定矩下 $B$ 的位置范数和只有多项式费用。

## 撤去读值的余项

在[星形边界](../sampling/star.md#边与上端)中，$\partial$ 是把活动方向变为普通读数而不撤值的部分。在每个格位都只读一份时，$\mu M(\xi_z)$ 各方向撤值的边界分别为零，因为相应一枚概率微分的和为零。$B$ 的乘积和除法没有保留这一性状。

仍可直接在单格链上写出要控制的量。对位置方向 $i$，以 $r_i$ 为本格固定概率向量，令
$$
    (\mathcal P_i b)(x)
        =b(x)-r_i(x_i)\sum_{a}b(x^{i=a}),\qquad
    b_I^{\,c}=\left(\prod_{i\in I}\mathcal P_i\right)(\mu B_I) .
$$
这里 $b$ 表有号质量，$\mathcal P_i$ 彼此交换，输出在该位求和为零。$|I|=5$，故相对 $\mu$ 的任意固定阶密度只付常数。取[有限四形式截断](../weakform/tetrahedron.md#有限闭形式的充分条件) $u$，只截在未改变的原表内，例如原点至多 $N$ 处，$d u$ 的 $\ell^1 L^s$ 费用指数小，某固定 $s>1$。以 $\langle\cdot,\cdot\rangle$ 表位置链对字母余链的配对，一个取向计一次。则
$$
   \boxed{\qquad
     -J(H)/3=
        \big\langle\partial(\mu B-b^{\,c}),u\big\rangle
                                      +O(e^{-cN}).
         \qquad}                                                   \tag{5}
$$
确实 $\langle\mu M(\xi_z),u\rangle$ 为[固定极点 (2)](finitepole.md#空隙中的点态)的截断，尾由该页的单个固定球面代表和指数层尾控制。
配对未中心化的链时，将 $u$ 固定为参考字母处为零的分量表示，即在活动位置有任一位等于参考字母时该系数为零。对 $b^{\,c}$，每个活动位的零和允许把相应位置微分的参考值项加回去。因此 $\langle\partial b^{\,c},u\rangle=\langle b^{\,c},d u\rangle$，右边由多项式上盖与指数小量给出 (5) 所列的误差。未证明 (5) 右边的主项趋零。

特别地，不能只在远离 $z$ 的四个活动位置使用 (3) 就把 (5) 的误差全部消去。若四个在一起、另一枚在 $z$ 附近，(4) 中仍有
$-\tfrac13G(D)\wedge F(\xi_z)$。单看第一度，
$$
       G_i(D)=M_i(D)-M_\varnothing F_i(D),\qquad
          \sum_i G_i(D)=-3M_\varnothing .
$$
若每份 $\mu G_i(D)$ 都能撤值为零，则对任意只读离 $z$ 至少 $r$ 的位置、模不超过一的 $Y$，将第二式乘 $Y$ 后求期望，所有近端项消失，(3) 会给
$|E[Z_*Y]|\le C N^C e^{-c\min(N^{1/3},r)}$。单凭位置局部化得不到这一界。
