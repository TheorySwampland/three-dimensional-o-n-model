# 内部位移和双向导数代价可互相控制

**研究推导，待复核。** 取[有界位移](shift.md#最优输运上的一致位移界)中真边高斯读数的最优配对 $x,y=T(x)$。写
$$
   \delta=x-y,\quad
   A=\nabla V_0(x)-\nabla V_1(y),\quad
   \mathcal D=-\mathbb E A\cdot\delta .
$$
两图的读数密度是 $e^{-V_0},e^{-V_1}$，$U$ 表示 $T$ 的通常导数。设柱长及截面满足[上述长宽条件](shift.md#两端的共同近似)，$S$ 为截面点数。则
$$
 \boxed{\qquad
     \mathbb E|\delta|^2\le C(S+\mathcal D),\qquad
     \mathcal D\le C(S+\mathbb E|\delta|^2).
                    \qquad}                                       \tag{1}
$$
其中 $C$ 只依赖固定 $\beta,N$ 及长宽比。第一条的格点输入是每点有多条独立的高斯边，后验单点均值对总局部场严格非线性。因此不能仅靠整体平移或几乎保持所有微分方向的刚性变换产生异常。

## 导数的含义

有
$$
 \mathcal D=
  \mathbb E\operatorname{Tr}(U+U^{-1}-2I)
       +\int e^{-V_0}\operatorname{Tr}\,dD^sT
       +\int e^{-V_1}\operatorname{Tr}\,dD^s T^{-1} .               \tag{2}
$$
末两项保留凸梯度的分布导数相对 Lebesgue 的奇异部分。它们是非负项，不需事先求出最优输运的光滑度。确实在 $x$ 下对 $x-T(x)$ 分部，在 $y$ 下对 $y-T^{-1}(y)$ 分部。用[位移上界 (5)](shift.md#最优输运上的一致位移界)先作紧支截断再去掉即可。凸函数分布 Hessian 为半正定矩阵测度，通常导数及逆的关系可用[中点参数](complex.md#变量替换的正则性)说明。这里各分布导数只在全空间计算，凸势在全空间有限，因为梯度在正密度的源律下几乎处处存在。

记场 $H_i=\sqrt\beta\sum_{e\ni i}x_e$，$K_i$ 同理用 $y$，$d_i=H_i-K_i$，$\mathfrak m=\nabla\log\Phi_N$。在不接触两端层的边上有
$$
     A_{ij}=\delta_{ij}
           -\sqrt\beta\sum_{u=i,j}\left[\mathfrak m(H_u)
                                         -\mathfrak m(K_u)\right]. \tag{3}
$$
边界附近 $O(S)$ 条边的各份后验均值仍一致有界。由 (3) 和 $\mathfrak m$ 的 Lipschitz 性，
$$
    \mathcal D+\mathbb E|\delta|^2
        \le C(S+\mathbb E\sum_{i\in D_0}|d_i|^2),                 \tag{4}
$$
$D_0$ 为离柱边界至少两格的内点。这是[上页 (6)](shift.md#最优输运上的一致位移界)的同一证明，保留 (2) 的奇异部分。故 (1) 的第二条已证。

## 两个分数的差

令 $P$ 投到不碰端层的所有边，$M_a$ 为 $V_a$ 的 Hessian。由单点场形式，$\|P M_a\|_{\rm op}\le C$，且
$$
       \|P(M_0(x)-M_1(y))\|_{\rm HS}^2
                                   \le C\sum_{i\text{ 内点}} |d_i|^2 .
$$
这是逐边只读邻边，单点对数配分的二阶及三阶导数一致有界的结果。再次双向分部，得到
$$
 \begin{split}
 \mathbb E|P A|^2
 &\le \mathbb E\operatorname{Tr} P\left[
       M_0(x)(I-U^{-1})+M_1(y)(I-U)\right]+C\mathcal D\\
 &\le C\mathcal D+
            C\sqrt{\mathcal D}\left(\mathbb E\sum_i|d_i|^2\right)^{1/2}.
                                                                    \tag{5}
 \end{split}
$$
第一行的通常导数由对 $P A$ 分部得到。奇异项的绝对值按 (2) 处理。具体地，先在紧集附近将 $T$ 卷积为 $T_\epsilon$。因 $D T_\epsilon$ 半正定，
$$
 |\operatorname{Tr}\,P M_1(T_\epsilon)D T_\epsilon|
                              \le C\operatorname{Tr}D T_\epsilon .
$$
分布极限的散度绝对值作为测度同样受 $C\operatorname{Tr} DT$ 支配。通常部分按几乎处处的导数计算，亦可直接把 $DT$ 的绝对连续部分和奇异部分分开卷积，前者局部一次收敛，后者的极限受奇异测度支配。反向相同。第二行把矩阵和改成
$$
     M_0(x)(2I-U-U^{-1})+(M_1(y)-M_0(x))(I-U).
$$
前一项直接按 (2) 估计。后一项在 $U$ 特征值大于二处，$|I-U|$ 的迹由 (2) 控制，其余部分的 Hilbert–Schmidt 范数平方则由 (2) 控制。再用 Cauchy 即得。

## 只改变一星的高斯

现在证明反向局部估计
$$
           \sum_{i\in D_0}\mathbb E|d_i|^2
                     \le C\left(\mathbb E|P A|^2+\mathcal D\right). \tag{6}
$$
在第一张图按真实自旋和独立边噪声生成 $x$。给定所有真实自旋，及不接 $i$ 的全部边噪声，剩下 $i$ 处六条边的高斯噪声独立。记为 $Z_1,\dots,Z_6$。选定 $i$ 的一个邻点 $j$，令 $ij$ 为第一条边。把 $\delta_{ij},d_i,d_j$ 的每个实坐标分别替成此条件下的中位数，均加横线。定义
$$
 \overline A_{ij}=\overline\delta_{ij}
  -\sqrt\beta\left[
     \mathfrak m(H_i)-\mathfrak m(H_i-\overline d_i)
        +\mathfrak m(H_j)-\mathfrak m(H_j-\overline d_j)\right].
$$
这里不替换 $H_i,H_j$。给定 $Z_1$，$H_j$ 已定，而
$H_i=b+\sqrt\beta\sum_{\ell=1}^6 Z_\ell$，其中 $|b|\le12\beta$。因此
$$
         \mathbb E\left[|\overline A_{ij}|^2\mid
                          \text{星外噪声及所有自旋}\right]
                          \ge c|\overline d_i|^2.                  \tag{7}
$$
确实可只取 $|Z_1|\le1$，在其余高斯下取条件方差。对 $a\ne0$，
$(\mathfrak m(h)-\mathfrak m(h-a))/|a|$ 绝非常向量，因为沿 $a$ 指向无穷时趋于零，而在原点不为零。$a$ 趋零时的方向导数同样非常向量。在任意固定紧集中的高斯中心、有界 $a$ 及全部单位方向上，方差由紧性有一致正下界。所用中位数按 (5) 的位移界有固定上界。

还要证明冻结的总代价至多为 $C\mathcal D$。给定上述资料，若 $f$ 是某个待冻结的有界实坐标，$m$ 是中位数，则在这 $6N$ 维标准高斯下
$$
 \mathbb E_Z |f-m|^2\le
    C\left(\mathbb E_Z|B|^2+\mathbb E_Z|R|
                              +\int \varphi\,d|D^sf|\right),
       \qquad \nabla_Z f=B+R.                                     \tag{8}
$$
这里 $\varphi$ 为高斯密度。对 $(f-m)_+^2$ 和 $(m-f)_+^2$ 分别用高斯一次 Poincaré 不等式，两者均以零为中位数。通常导数中 $|f-m|\,|B|$ 用 Cauchy 吸收，$|f-m|\,|R|$ 及奇异部分用有界性。亦可先对光滑函数证明再作截断卷积。一次 Poincaré 可由两份独立标准高斯沿正交圆弧插值，位置和速度独立，积分梯度得到。

应用 (8) 时，$B$ 取 $I-U$ 在 $U\le2$ 谱段的相应局部线性组合，$R$ 取其余谱段。每个坐标只涉及固定邻域的行和列，所有 $i$ 求和时重数有界。$B$ 的平方和因此至多为 $C\operatorname{Tr}(U+U^{-1}-2I)$。$R$ 所用矩阵半负定，单个元素的绝对值由两个对角绝对值的平均控制，其总和亦由同一迹控制。奇异部分对 $D^sT$ 同样用半正定性。为免用条件切片的奇异导数公式，可先将整个有界位移卷积，对通常谱段和奇异测度分别卷积后作 (8)，再对全部资料平均。固定有限图时 $x$ 的密度光滑，紧集上的加权积分按测度收敛。处理无穷远时先对有界位移乘光滑截断，新增导数的一次积分趋零，最后移去截断。上述中位数的平方误差也可先换成两份条件独立副本的平方差，再换回去，至多损失固定因子。这样只需有界收敛。由 (2) 得所有冻结误差平方的总期望至多为 $C\mathcal D$。结合 (7)、(3) 的 Lipschitz 性及选边的有界重数得 (6)。

把 (5) 代入 (6)，用 Young 吸收并由 (4) 得 (1)。故若有[固定中心异常](shift.md#若有中心异常)，则 $\mathcal D\ge c L^2\log L$。本估计没有给出足够小的系数来直接和[正交转动的雅可比](../oneaxis/cayley.md)闭合，后者对于很大的特征值还可能只给对数阶。
