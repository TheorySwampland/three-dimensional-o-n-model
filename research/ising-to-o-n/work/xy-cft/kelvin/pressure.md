# 热隙插入的取范数泛函与条件符号余项

**研究推导，待复核。** 取[整链单侧指数](slab.md)的伸缩协变三维自由 XY 磁极限，$1<q=2\Delta<2$，$s<1/256$，$N=1+\log(1/s)$。以第三轴为时间，$\theta$ 为时间反射，$M$ 为第一坐标反射。用 $\mathcal B=\mathcal B_1$ 记[两侧保留热隙的插入](../concentration/sandwich.md)。在实读数上 $\mathcal B(\theta W)=\mathcal B(W)^*$。

对一条长链的中央插入换位时，直接对全部其余插入作 Hölder 会付出随链长增长的常数。这里改为同时比较每一处单次换位，**对一份正密度只付每板的相对熵**。最后从压力的对数取一个线性泛函。无需假定算子有最大本征向量。

## 结论

称为正词是指在[折叠四坐标](multicolor.md#给定绝对值后的下界)上有非负系数的多项式，允许有限个紧集平均或其有限正和，不要求在自旋上逐样本非负。记 $W^\natural=(W+\theta W)/2$。给定有限个 $Q_{1/8}$ 内的正词 $W_a$，以及
$$
        F=\sum_a t_a W_a^\natural,\qquad t_a>0,\qquad
        h=\|\mathcal B(F)\|\ge K_k s^{q+1},\qquad K_j=\sqrt{j!}.
$$
假设 $k\ge2$，$F$ 是至多 $k$ 次的实磁窗乘积的有号平均，各腿支于各自半径 $s$ 的小盒，权绝对值不超过 $s^{\Delta-3}$。在次数 $j$ 的乘积上权的总变差为 $c_j$，设
$$
                \sum_{j\le k} c_j K_j
                        \le K_k e^{C_0(k+N)}.                       \tag{1}
$$
以下常数可依赖 $q,C_0$。规定有限对正词 $A,T$，其中 $T$ 是[位置平均的正偶次](slab.md#链上结论)，次数 $n\le k$，$A$ 以及 $AT$ 都在所给的正词表中。设 $t_A\ge\alpha>0$，各对可用不同 $\alpha$ 和位置宽度 $l$。有实线性泛函 $\Psi$，同时满足
$$
 \boxed{\quad
 \begin{aligned}
        \Psi(F)&=1,\qquad
        |\Psi(W)|\le h^{-1}\|\mathcal B(W)\|,\qquad
        \Psi(\theta W)=\Psi(W),\\
        \Psi(W_a)&\ge0,\\
        \Psi\big(A(T-ET)\big)
          &\ge -\frac{C(k+N)}{\alpha}
                          C^n(n+N)^{n/2}\min(1,s/l).
 \end{aligned}
 \quad}                                                             \tag{2}
$$
$\Psi$ 可在所有有界插入上使用。最后两条仅对所给有限表断言。$AT$ 的系数不须有任何预定下界。

## 整条链只用一份权

取一列固定的正时间正词 $u_b$，其实线性张成在实重构空间稠密。确实任一正时间的实磁多项式都可在第一坐标上折叠展开成正词的线性组合，磁窗的指数矩与可分性保证只需可数族。取偶数 $m$，把 $F$ 分别放在时刻 $2i-1$，写 $F_i$。右端放 $\tau_{2m}u_b$，左端放 $\theta u_b$，其中 $\tau$ 表时间平移。固定 $J$ 个端词，记
$$
         Z=\sum_{b=1}^J(\theta u_b)(\tau_{2m}u_b)\prod_{i=1}^m F_i,
       \qquad
         P_{m,J}=E Z=\sum_{b=1}^J
                      \langle u_b,\mathcal B(F)^m u_b\rangle .
$$
以下取 $P_{m,J}>0$。$Z_i(A)$ 表把第 $i$ 板的 $F_i$ 换成 $A_i$，其余不变。先在格点有限自由盒作比较，所有时间和支撑按相同网格取整。给定全部折叠坐标绝对值 $\mathcal D$，记 $z=E[Z\mid\mathcal D]$。由正词条件正性，$z\ge0$ 且
$$
           0\le E[Z_i(A)\mid\mathcal D]\le 2 z/\alpha .
$$
因 $F$ 中单是 $t_A A^\natural$ 就含权至少 $\alpha/2$ 的 $A$。按[条件符号正关联 (5)](multicolor.md#给定绝对值后的下界)，
$$
  \sum_i E[Z_i(A)(T_i-E T_i)]
     \ge -\frac{2}{\alpha} E\!\left[
                 z\sum_i(E T_i-E[T_i\mid\mathcal D])_+\right].
$$
对 $z/P_{m,J}$ 用熵不等式。相对熵由 Jensen 至多 $\log(E[Z^2]/P_{m,J}^2)$，再对指数内的条件平均用凸性，得
$$
 \frac{\sum_i E[Z_i(A)(T_i-ET_i)]}{m P_{m,J}}
    \ge -\frac2{\alpha\tau}
           \left(
             \frac1m\log\frac{E[Z^2]}{P_{m,J}^2}
                 +\frac1m\log E e^{\tau\sum_i(ET_i-T_i)_+}
           \right).                                                 \tag{3}
$$
同理可将 $A,T$ 同时换成 $\theta A,\theta T$，然后把两个左侧平均。

此式中只余未条件化的有限磁矩和负偏差指数。先送自由盒耗尽和格距趋零，再取每个固定位置平均。$T_i$ 是正偶次的非负平均，指数有固定上盖。原格取整时各板的中心化均用实际期望。支撑边界可用光滑逼近及无接触二点传递。因而 (3) 对连续磁场成立。对时间反射过的读数亦用[单侧指数 (1)](slab.md#链上结论)，括号中末项至多固定常数。

## 每板的熵

对固定 $J$ 有
$$
       \limsup_{m\to\infty,\ m\ {\rm 偶}}
                         (E[Z^2])^{1/(2m)}
                                  \le K_k e^{C(k+N)}.              \tag{4}
$$
在每板展开 $F_i^2$，端词的有限条腿先指定配对，只付 $m$ 的固定次幂和依赖于固定端词及 $s,k$ 的常数。同一板的其余二点配对费用至多常数，跨 $l$ 板的至多 $C l^{-q}$。每条腿到全部可配腿的行和不超过 $Ck$，因为 $q>1$。故对每次出现的 $j$ 次乘积只须计 $(Ck)^{j/2}\le e^{Ck}K_j$，由 (1) 即得 (4)。此步不需要 $F$ 中不同磁窗的中心相合。

## 对数压力的支撑泛函

将 $t_a$ 写成 $e^{x_a}$，记 $p_{m,J}(x)=m^{-1}\log P_{m,J}(x)$。$P_{m,J}$ 是 $t_a$ 的齐次多项式，各系数非负，由整链折叠正性得到。故 $p_{m,J}$ 凸，梯度各项非负、和为一。取 $x$ 在所指定的 $t$ 处。对充分大的固定 $J$，所有偶次 $P_{m,J}$ 在此非零，因而在全部正系数处非零。由自伴谱定理和端词族的稠密性，
$$
       \lim_{J\to\infty}\lim_{m\to\infty,\ m\ {\rm 偶}}p_{m,J}(x)
           =\log\left\|\mathcal B\left(\sum_a e^{x_a}W_a^\natural\right)
                \right\|=:p(x).
$$
确实内极限取 $J$ 个端词的谱支撑绝对值上端的最大值再取对数。上述极限也对每个邻近的 $x'$ 成立。

按相同次序取梯度的任一逐次聚点 $g$。由支撑不等式在每个 $x'$ 取极限，$g$ 是 $p$ 在 $x$ 的次梯度。定义 $\Psi(W_a)=g_a/t_a$。对任意实 $v_a$，取 $x'_a=x_a+\epsilon v_a/t_a$，由次梯度下界和算子范数的三角上界，正负两向给出
$$
       \left|\sum_a \frac{g_a}{t_a}v_a\right|
               \le h^{-1}\left\|\mathcal B\left(
                           \sum_a v_a W_a^\natural\right)\right\|.
$$
这也证明定义相容。在有界自伴插入上作 Hahn–Banach 延拓，对一般 $W$ 先取 $W^\natural$，范数不增。于是得到 (2) 前两行。

最后，$t_a^{-1}\partial_{x_a}p_{m,J}$ 是 $m$ 次单板换成 $W_a^\natural$ 的配对和除以 $m P_{m,J}$。因此 (3) 及其时间反射版的平均恰给最后一行的有限链下界。用 (4) 和 $h\ge K_k s^{q+1}$，两次极限后 (3) 括号至多 $C(k+N)$，代入 $\tau$ 得证。全部换位使用同一梯度聚点，未对每个不等式另选泛函。
