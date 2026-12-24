# 斜半空间只需检验八阶格差的斜率平均

**研究推导，待复核。** 改选[时间位权](advance.md#每一条竖线上的时间律)，可将该页的 $1+\delta$ 取得任意接近 $3/2$。于是[斜半空间的充分条件](convex.md#所需预测)也只须如[坐标角域](difference.md)一样检验一个固定八阶格差。本页仍用三维最近邻 $N=3,4$ 的周期磁化率端点 $\beta_*$ 和该处的平移不变零场态 $\mu$。

## 一个原图的充分条件

用[固定格差检验](difference.md#检验)的非零实对称无迹 $T$、$q_i=s_i^{\mathsf T}T s_i$、$B_d$ 及 $L=-\Delta_{\rm lat}$。设存在任意小的一个固定 $\sigma_0>0$，使
$$
   \boxed{\qquad
      \int_{-\sigma_0}^{\sigma_0}
         \left\|\mathbb E_\mu[(L^4q)_0\mid
                 \sigma(s_i:\ i_1-s i_2\le -d)]\right\|_2^2\,ds
                      \lesssim d^{-16} B_d^2,\qquad d\ge4 .
                \qquad}                                             \tag{1}
$$
这里 $s$ 为实斜率，$s_i$ 为自旋。则对 $0<\eta\le 10^{-4}$、$\rho=1+\eta$ 的每列二荷纪录，在[两个磁开关](switch.md)的一侧正磁窗上有 $\liminf D>0$。特别在时间上增长指数为二时，(1) 足以排除 W。只要求一个正的 $\sigma_0$，缩小区间不会增大积分。也可在该开关试验的 XY 自由磁化率端点选择上使用本页。

## 较大的参数

取固定大整数 $B$，时间基数 $b_0=2B^3$。本节 $b_0$ 与二荷轴值无关。令
$$
    K_B(y)=\frac1B\left|\sum_{j=0}^{B-1} e^{2\pi\mathrm i j y}\right|^2,
               \qquad
    P_B(y)=1/\log B+(1-1/\log B)K_B(y).
$$
第 $a$ 位使用 $b_0$ 种值，条件位概率为
$$
           p_{a,j}(y)=b_0^{-1}P_B(B^{a-1}y-j/b_0),
                         \qquad 0\le j<b_0 .
$$
它们严格正，和为一，因 $P_B$ 的均值为一，次数至多 $B-1<b_0$。任一有限位数处的乘积在 $y$ 上的均值均为 $b_0^{-m}$，其中 $m$ 是所用位数。事实上取最高的非零频率位，它至少提供 $B^{a-1}$ 的频率模，此前各位至多提供 $(B-1)\sum_{r<a}B^{r-1}=B^{a-1}-1$。

由于 $B^2\max p_{a,j}\le1/2$，各个累积分布函数沿 $y$ 仍有一致有界的一、二阶导数。确实逐位取对数导数至多付 $C_B B^a$ 和 $C_B B^{2a}$，各级拼接至多需要 $b_0-1$ 个区间，故二阶上界按 $2^{-m}$ 可和。条件熵平均为
$$
                  H=\log b_0-\int_0^1 P_B(y)\log P_B(y)\,dy
                          =(2+o(1))\log B .
$$
末步给出细节。积分至多为 $\log B$。对任意 $0<\varepsilon<1$，距整数不超过 $B^{-1+\varepsilon}$ 的区间携带 $1-o(1)$ 的质量，因为
$K_B(y)\lesssim1/(B\,\operatorname{dist}(y,\mathbb Z)^2)$，外部积分至多 $C B^{-\varepsilon}$，混入的常数密度总质量为 $1/\log B$。在该区间用 Jensen，积分至少为 $(1-o(1))(1-\varepsilon)\log B-O(1)$，补集用 $x\log x\ge-1/\mathrm e$，送 $\varepsilon$ 到零即可。

取 $\delta=(\log b_0)/H-1$。由 $H\ge 2\log B+\log2$，可固定 $B$ 使
$$
            0.48<\delta<1/2,\qquad
            z_m=e^{-Hm},\qquad f_m=b_0^{-m}=z_m^{1+\delta}.
$$
条件位的强律和 $B$ 倍映射的遍历性照给[典型区间 (4)、(5)](advance.md#每一条竖线上的时间律)。在[取格点](advance.md#取格点和斜率)时，$B^{M_R}=o(R)$ 因 $\log B/H<1/2$，故该页所有结论成立，子块数改为 $b_0$。截距变量可另记，不再用 $b_0$ 表示。常数允许依赖目前已固定的 $B$。

## 凸面费用

在[凸面开关](convex.md)中改取
$$
           \kappa=1/200,\qquad \theta=1/10,\qquad 0<\eta\le 10^{-4}.
$$
只须核对指数约束。沿用该页 $D_1,\beta_1,\gamma,a,\mu,d_*$，则
$$
 \begin{gathered}
       (1-\kappa)(1-2\eta)> \beta_1>\gamma>D_1/2,
              \qquad D_1>a>\gamma,\qquad 0<d_*<2,\\
       \gamma-\mu+(D_1-\beta_1)/2>0,\qquad
                  \gamma-\mu+3(D_1-\beta_1)/4>0 .
 \end{gathered}
$$
所以逐级的平方积分及第二次累加仍可和，同级先后兄弟段至多多付固定倍数。四阶费用给出的最后一个幂为
$$
       D_1/4+3\beta_1/4-\mu-21\eta
           =\delta/4-3\kappa/2-\theta-(22+\theta)\eta>1/100 .
$$
故只要[凸面预测 (1)](convex.md#所需预测)成立，开关亏损下界仍成立。

## 代入斜率平均

把 $\sigma_0$ 缩小到 $\sigma<1/16$，使给定的紧支磁窗在每张所需面后方仍留固定比例空带，再将 $c_0$ 取小。只须一个 $T$ 的理由同[固定格差](difference.md#检验)。使用该页的[消矩平均 (2)](difference.md#消去格点-laplace-的低阶项)，半径 $r\le l_z$，记为 $A_{j,r}$。对支撑内位置 $i$，$|i-j|_\infty\le 8r$，所以把 $c_1$ 取小后，以 $i$ 为心、间距 $\lfloor h_z/2\rfloor$ 的相同斜率半空间包含以 $j$ 为心、间距 $h_z$ 的半空间。设 $P_{j,z,s}$ 为给定后一半空间全部自旋的投影，$M_h=b_R(R/h_z)^\rho$。由 (1)、平移和该页的卷积恒等式，
$$
       \left(\int_{-\sigma}^{\sigma}
          \|P_{j,z,s}(q_j-A_{j,r})\|_2^2\,ds\right)^{1/2}
                                   \lesssim M_h(r/h_z)^8 .
$$
以 $ds\,d\mu$ 的乘积测度作[逐级插值 (3)–(4)](difference.md#从二阶收回开关先验)，得到 $40/19$ 阶范数至多 $C M_h(l_z/h_z)^{7.09}$。用开关先验密度的二十阶界并缩小到只看振幅和开关的资料，得到
$$
      \int_{-\sigma}^{\sigma}e_{jm}(s)\,ds
            \lesssim z^{-2(1+\kappa)\rho+14.18(\theta-\kappa)}
            \lesssim z^{-9/10}.
$$
$\gamma=1-3\kappa>9/10$，故按档可和。这里未使用任意非坐标斜面上的反射正性，尚未证明 (1)。
