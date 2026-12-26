# 一个开形状上的低谱实方向判据

**条件定理，研究推导待复核。** 在三维自由 XY 的 $\beta_\chi$ 假设 [W](../normalization.md)。由[严格谱带检验](band.md)把 $B$ 的上界进一步换成只看低谱向量的 Hilbert 范数条件。这里的条件只含 $C$、形状乘子及实结构 $j$，没有 $B$ 的算子核心、外整锥标准性或格点压强前提。

## 结论

固定一个实光滑形状乘子 $F$，在任一非空相对开片上恒一，$|F|\le1$。记 $E_T=\mathbf1_{[0,T^2]}(C)$，$\Im_j v=(v-jv)/(2i)$。对给定 $T$ 可用任意有限个实光滑形状乘子 $W_l$，要求
$$
      \sum_l W_l^2=1,\qquad
      \sum_l\frac{\Gamma(W_l)^2}{W_l^2}\le K T^4.                    \tag{1}
$$
这里 $\Gamma$ 是[形状梯度的平方](resolution.md#可以随高度改变的形状测量)，第二式在共同谱上，分母为零时要求分子也为零并将商取零。$K$ 固定，与次数及结果数无关。特别允许通常格宽 $1/T$ 的平滑形状格网，见末节。

若沿一列 $T\to\infty$ 有
$$
   \boxed{\qquad
    \sup_{v=E_Tv,\ \|v\|=1}\quad
       \inf_{\{W_l\},\,\theta_l\in\mathbb R}
          \sum_l\|F W_l\Im_j(e^{i\theta_l}v)\|^2
                                 \longrightarrow0,
         \qquad}                                                    \tag{2}
$$
则 $B=0$ 且磁极限全阶共形。空谱带上上确界取零。每个向量可自行选一张满足 (1) 的表及每个结果的一个实相位。不要求表中各实方向是固定的低能本征向量，也不要求逼近的 $C$ 图误差。若非共形，则每片这样的 $F$、每个固定预算 $K$、每个充分大的 $T$ 都有一枚严格低谱向量，其两个实方向即使按 (1) 读出形状后仍有一致非零的小特征值总和，参看[实 Gram 的意义](rank.md#仅用低角能量的实一维逼近)。

## 把虚部的小范数换回小能量

取单位 $v=E_Tv$，一份测量和相位。置
$$
       a_l=\Re_j(e^{i\theta_l}v),\quad
       d_l=\Im_j(e^{i\theta_l}v),\quad
       L_l=F W_l,\qquad
       r^2=\sum_l\|L_l d_l\|^2 .
$$
$C$ 保持实结构，所以 $a_l,d_l$ 都在 $C$ 的算子域，$C d_l=\Im_j(e^{i\theta_l}C v)$。双交换子给
$$
             C[L_l d_l]=
               \Re\langle C d_l,L_l^2 d_l\rangle+
                             \langle d_l,\Gamma(L_l)d_l\rangle .      \tag{3}
$$
第一项求和的绝对值至多 $T^2 r$，因为
$\sum_l\|L_l C d_l\|^2\le\|Cv\|^2\le T^4$。
对第二项用乘积法则，
$$
        \Gamma(L_l)\le 2 W_l^2\Gamma(F)+2F^2\Gamma(W_l).
$$
第一部分的和至多 $2\|\Gamma(F)\|$。第二部分除去因子二，用 Cauchy 估计为
$$
 \begin{aligned}
    \sum_l\langle d_l,F^2\Gamma(W_l)d_l\rangle
      &\le r\left(\sum_l
             \left\|F\frac{\Gamma(W_l)}{W_l}d_l\right\|^2\right)^{1/2}
      \le \sqrt K\,T^2 r .
 \end{aligned}
$$
最后因所有乘子为实，每一项除去虚部投影只增大范数。故
$$
      \sum_l C[L_l d_l]\le C_{F,K}(1+T^2r),\qquad
      \sum_l C[L_l a_l]\le C_{F,K}(1+T^2).
                                                                    \tag{4}
$$
后一式同样计算，只用 $\sum_l\|L_l a_l\|^2\le1$。这些估计解释了为何只需在施加测量之前取一次严格谱截断。

## 形状保持的一次项

由[形式上的形状交换及反实性](../modular/shape.md#实结构的一个充分条件)，
$$
        B[Fv]=\sum_l B[L_l v]
             =\sum_l B[L_l(a_l+i d_l)] .
$$
实向量上的 $B$ 为零，故每项的绝对值至多 $2|B(L_l a_l,L_l d_l)|$。用[一次项的极化界](band.md#从真实能量作用控制高谱尾)、Cauchy 和 (4)，得
$$
         |B[Fv]|\le C'_{F,K}\big(1+T\sqrt r+Tr\big).
$$
除以 $T$，先取下确界再取上确界。于是 (2) 给[严格低谱检验 (1)](band.md#判据)所需的小量，得证。这个推论不假定乘子本身保持 $C$ 的算子域。

## 平滑格网与一条实直线

取有限份实形状统计量 $\Phi_{f_j}$。按[平滑格网](resolution.md#一份具体读法)，格宽 $1/T$，以非负光滑紧支函数作单位格的平方分割，再取各坐标的乘积，所得 $W_l$ 非负。每点有固定的重叠数，格网函数的二阶导数至多 $C T^2$。由非负性，普通坐标梯度平方至多 $C' T^2 W_l$，沿负梯度作一次 Taylor 上界即可。各 $\Gamma(\Phi_{f_j})$ 有界，故链式法则给 $\Gamma(W_l)\le C''T^2W_l$。零值处梯度也为零，重叠数有界给 (1)。

如果对每个格子选了一条实直线，对应复直线的投影记作 $P_l$，则
$$
           \inf_{\theta_l}\|F W_l\Im_j(e^{i\theta_l}v)\|^2
                        \le\|(1-P_l)F W_l v\|^2 .
$$
因此一张这样的表能在严格低谱单位球上给实一维逼近也足够。一般 (2) 只比较同一向量实部与虚部的可分辨性。这里尚未给出实际 XY 的一维逼近上界，单独的形状谱重数也没有提供随 $T$ 变化的估计。
