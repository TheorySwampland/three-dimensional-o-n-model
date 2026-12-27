# 正侧壁直筒的稀有低能与自由环检验

**原格条件与推导，研究推导待复核。** 三维最近邻铁磁 XY 在 $\beta_\chi$。沿用[六根正侧壁直筒](wire.md)的记号。利用[自由边的热回返](../operator/return.md)和[稀有低能](../relative/rare.md)的方法，证明该文 (1) 只能在**正侧壁**的直筒上产生一类稀有能带时成立。本页没有排除该能带。这里和自由侧壁是两个不同的谱检验。

## 传递和结论

固定横截面 $B_R=[-R,R]^2\cap\mathbb Z^2$，每层将相邻外沿钉到 $(1,0)$。令 $h_i=\beta_\chi$ 乘 $i$ 到外沿的邻边数，取层 Haar 概率作积分底，写
$$
   U(x)=\beta_\chi\sum_{i\sim j\ \mathrm{in}\ B_R}\cos(x_i-x_j)
                    +\sum_i h_i\cos x_i,\qquad
   T(x,y)=\lambda_0^{-1}
     \exp\left(\frac{U(x)+U(y)}2+\beta_\chi\sum_i\cos(x_i-y_i)\right).
$$
层内每条边只算一次。$\lambda_0$ 将首值归一为一。$T$ 紧、自伴、正定，核严格正，理由同[无场的传递](../../lee/spectrum.md#传递算子)。$\Omega$ 为正的单位首向量，$H=-\log T$，
$$
       c_R=\langle1,\Omega\rangle,\quad
       f_j=T^j1,\quad Z_j=\langle1,T^j1\rangle,\quad
       u_m=f_m^2/Z_{2m},\quad d_m(x)=T^{2m}(x,x).
$$
若有[自由环的共同二值事件 (1)](wire.md#结论)，则有 $R\to\infty$ 的子列、固定 $0<\lambda<\infty$、$\varepsilon_R\to0$ 及实单位向量 $\psi_R$，满足
$$
 \boxed{\begin{gathered}
     \psi_R\in\operatorname{im}
                 \mathbf1_{[\lambda-\varepsilon_R,\lambda+\varepsilon_R]}(RH),
       \qquad \|(\psi_R)_-\|_2\longrightarrow0,\\
            \liminf_R\langle1,\psi_R\rangle/c_R\ \ge 1 .
 \end{gathered}}                                                     \tag{1}
$$
可令 $\psi_R$ 在横截面的方形对称以及所有 $x_i\mapsto-x_i$ 同时作用下不变。正侧壁不保持一般内部旋转，未在此要求旋转不变。整个推导不需要 W。

## 在正侧壁下取热对角

设 $t_j$ 为长 $j$ 步的同横截面**无侧壁场**直筒，两端各自接线的相对角曲率。令
$$
                    C_m=\exp[2\log(2)(2t_m+t_{2m})].
$$
则有
$$
 \boxed{\begin{aligned}
       d_m(x)&\le C_m (Z_{2m}/Z_m)^2 u_m(x),\\
       1&\le\operatorname{Tr}T^{2m}
                         \le C_m (Z_{2m}/Z_m)^2\le C_m,\\
       u_{2m}(x)&\le (Z_{2m}/Z_{4m})d_m(x).
 \end{aligned}}                                                     \tag{2}
$$
事实上将 $T^m(x,y)$ 视为 $y$ 的密度，除以 $f_m(x)$。每个 Fourier 系数的模由 $x=0$ 时的值上盖，因侧壁场本来就是非负纵场，仍可用[任意相位比较 (3)](../../ising-ii/annulus/twist.md#任意角度与全对齐比较)。Parseval 给
$$
                   d_m(x)/f_m(x)^2\le d_m(0)/f_m(0)^2 .
$$
记 $a_j=f_j(0)/Z_j$。在长 $j$ 步的柱中，两端同时取零时的密度除以两份单端密度之积，正是两端同时加正场到硬钉的混合压强取指数，原有侧壁场作背景。按[正背景的混合压强 (2)](../risk/background.md#移动一个端分别看另两组)，此比至多 $2^{2t_j}$，因为横核随纵场不增。故
$$
         d_m(0)\le 2^{2t_{2m}} Z_{2m} a_{2m}^2,\qquad
                     a_{2m}\le T^m(0,0)/f_m(0)\le2^{2t_m} a_m .
$$
中间不等式对中层积分，给定中层时首端全零密度仍由中层为零时上盖，可用同一 Fourier 比较和 Fejér 核。代回即得 (2) 首行，积分给次行，末行对 $T^m(x,\cdot)$ 与 $f_m$ 用 Cauchy 即可。

对 $m\ge aR$，$a>0$ 固定，$t_m\le C_a$。$m/R\to\infty$ 时有 $t_m\le C R/m$，按[长柱的分段接线](../operator/return.md#尺度谱隙及自由端投影)即可，这里已去掉侧壁场。故有限能量带 $RH\le M$ 的维数有仅依赖 $M$ 的上界，非零能量有一致正下界。由 (2) 对 $m,2m,4m,\ldots$ 倍增，得
$$
        1\le Z_m/c_R^2\le C_a\qquad (m\ge aR),\qquad
         1\le Z_m/c_R^2\le 1+C e^{-c m/R}\qquad (m\ge R).
                                                                    \tag{3}
$$
第二式先用倍增所得的 $e^{CR/m}$，再从长度 $R$ 起对非真空部分用谱隙。$C_m\to1$ 在 $m/R\to\infty$ 时成立。

## 有两个非零对角块才有稀有低能

取 (2) 中的 $m=2w$。以下六根直筒同时用时，张量积转移记为 $T_6$，首向量为 $\Omega_6$。按[两组端点函数 (2)](wire.md#结论)定义
$$
           A_i=a_i\,(\sqrt{u_m})^{\otimes6},\qquad
           B_i=b_i\,(\sqrt{u_m})^{\otimes6}.
$$
它们是非负的二阶向量，范数至多一，且
$$
           \langle A_i,T_6^m B_j\rangle
                 =(Z_{3m}/Z_{2m})^6\int a_i(x)b_j(y)\,dP^{\otimes6}.
$$
由 (3)，对角两项有正下界，异号交叉项趋零。

对非负二阶单位球内的 $A,B$，若
$\langle A,T_6^m B\rangle\to0$，则
$$
                    \langle A,\Omega_6\rangle
                              \langle\Omega_6,B\rangle\to0 .         \tag{4}
$$
说明从一个时间传到无穷的步骤。用正向量 $\Omega_6$ 将 $T_6$ 化为 $\Omega_6^2$ 律上的对称 Markov 核。对 $A/\Omega_6,B/\Omega_6$ 用[正转移的比值分区 (2)](../entropy/ratio.md#正转移的比值分区)，先将第一项按均值归一再乘回去。若均值为零结论直接成立。对任意 $L\ge1$ 及整数 $m/3\le j\le m$ 得
$$
          \langle A,T_6^jB\rangle
            \le (1+L)\langle A,T_6^mB\rangle+2 L^{-1/2}.
$$
所以短区间上的值也一致趋零。函数 $\langle A,T_6^{mz}B\rangle$ 在 $\Re z>0$ 一致有界全纯，正常族及该区间的稠密格点值使每个极限恒零。取 $z$ 充分大实数，用 $m/R$ 的正下界和一致谱隙消去非真空部分，得到 (4)。

由对角项，$\|A_i\|,\|B_i\|$ 均有固定正下界。若每份 $\langle A_i,\Omega_6\rangle,\langle B_i,\Omega_6\rangle$ 也有正下界，便与 (4) 矛盾。因此沿子列至少一份配对趋零。记相应系数为 $g\in[0,1]$，则
$$
       \int g^2 u_m^{\otimes6}\ge c>0,\qquad
       \int g\,(\sqrt{u_m})^{\otimes6}\Omega_6\longrightarrow0 .
$$
取 $g\ge\sqrt{c/2}$ 的区域，其 $u_m^{\otimes6}$ 质量至少为 $c/2$，且在该区的两份密度平方根乘积积分趋零。再限制到 $u_m^{\otimes6}>\Omega_6^2$，丢掉的前者质量及留下的后者质量都趋零。故 $u_m^{\otimes6}$ 对 $\Omega_6^2$ 的一致绝对连续失败。固定次乘积保持一致绝对连续，因而在**一根**直筒上有事件 $D_R$ 使
$$
             \int_{D_R}\Omega^2\to0,\qquad
                         \liminf\int_{D_R}u_m>0 .                 \tag{5}
$$

## 压到单个能级

$\sqrt{u_m}$ 是 $T^m 1/\sqrt{Z_{2m}}$，在 $RH>M$ 部分的范数平方至多 $e^{-m M/R} Z_m/Z_{2m}$。由 (3) 取充分大的固定 $M$，(5) 在投到 $RH\le M$ 后仍成立，第二式只要求质量保有正下界，归一化也保持。这给一份稀有低能向量。

[从稀有低能到单个正向量](../relative/rare.md#由任意稀有低能抽取一个正向量)的证明只用正核、正谱、非真空谱隙和有限带的维数上界，在本筒上逐项相同。即在能量坐标的共同子列上取极限，模映射保持有限能量尾的紧性。极限空间中与真空绝对值配对为零的子空间封闭且为半群不变。(5) 的事件截断后用一次固定小正时间，给出该子空间的非零元；在其中最低能级取实向量的模，得到同能级的非负极限向量。按[单能带的自由端下界](../relative/rare.md#单带的自由端下界)，(2)、(3) 和 $C_m\to1$ 即给 (1) 第二行。对前述仍保留的对称作平均，负部范数不增，和 $1$ 的配对保持，有限能带对 $1/c_R$ 的投影范数一致有界，平均后范数仍离零。再归一化得到所列版本。
