# 弱轴对其它分量的条件均值

三维最近邻单位球面，$N\ge3$，$\beta$ 在正紧区间 $J$。一根指定轴记为 $Y$，另留两根轴 $X,W$。每点的余下 $N-3$ 个坐标合记为 $z_i$。设 $\nu$ 为零场沿 $X$ 的选向态，$y_*=\nu Y_0^2$。以下为研究推导，待复核。

## 结论

在偶周期盒，边长 $L$，体积 $V$，零场原律 $\mu_0$。任给一份试验律 $\lambda$，记
$$
     e=\frac1L+\frac{D(\lambda\Vert\mu_0)}V,qquad
     d=\left(\frac1V\lambda\sum_i Y_i^2-y_*\right)_+.
$$
以下所有条件均值可同时读取整盒的 $z$。若 $e\le1$，则
$$
 \boxed{\qquad
     \frac1V\sum_i \lambda\left|\lambda(Y_i\mid z)\right|
               \le C(e^{1/46}+d)^{1/6}.
       \qquad}                                                       \tag{1}
$$
还可令试验律带任意辅助记录，对其条件律算相对熵再平均，代替 $D(\lambda\Vert\mu_0)$。此时 (1) 左边也可在条件中读该记录。

在零磁化点，自动有 $d\le C e^{1/46}$，故右边可取 $C e^{1/276}$。一般有序点只需检查所用横轴的一次平方均值。特别地，$N\ge4$ 时，取两根正交横轴 $T,Z$，$Y=(T+Z)/\sqrt2$。留出同它们都正交的 $X,W$，可读 $z$ 中的 $(T-Z)/\sqrt2$，得
$$
  \frac1V\left|\sum_i\lambda(T_iT_{i+b}-Z_iZ_{i+b})\right|
                       \le C(e^{1/46}+d)^{1/6}                     \tag{2}
$$
对任意位移 $b$ 成立。这里对 $b,-b$ 的交叉读数取平均即可消去混合项。$d$ 仍用 $Y$ 计算。结果在每个有限盒中成立，不要求试验律平移不变。

## 额外的点质量

在原模型中加入
$$
                 H\sum_i X_i-u\sum_i Y_i^2+t\sum_i f_i(z)Y_i,
                        \qquad H,u>0,
$$
$f_i$ 是任意有界可测函数。给定 $z$ 后，设三维剩余球面的半径为 $R_i$，条件先验为半径 $R_i$ 的均匀球面。对固定 $z$，$|f_i(z)|\le1$ 时对任意 $t\in\mathbb R$，
$$
     \boxed{\quad
          \operatorname{Var}\Big(\sum_i f_i(z)Y_i\ \Big|\ z\Big)
                     \le C H^{-2/3}u^{-1/3}V .
         \quad}                                                       \tag{3}
$$
这一步不使用空间维数或平移不变性。

具体地，进一步给定 $Y$，隐去剩余的 $X,W$ 平面角，设
$$
     m_i=\mathbb E(X_i\mid z,Y),\qquad
     A_i=\mathbb E(X_i^2-W_i^2\mid z,Y).
$$
则 $A_i\ge m_i^4$，因为实际半径至多一，见[圆周整数荷下界](../../../ising-to-o-n/work/embedding/charge-axis.md#整数电荷的二次幂下界)。对 $Y$ 的映射用[平面投影 (6)–(7)](../../../ising-to-o-n/work/center-kernel/projection.md)，保留凹单点势的 Hessian 项。写 $w_i=\partial_{Y_i}\psi$，略去固定 $z$ 的条件记号，有
$$
 \begin{aligned}
    \mathbb E\left[\sum_i f_iY_i\,\mathcal L\psi\right]
                         &=\mathbb E\sum_i f_i m_i w_i,\\
    \mathbb E(\mathcal L\psi)^2
                         &\ge\mathbb E\sum_i(H m_i+2u A_i)w_i^2.
 \end{aligned}
$$
半径 $R_i>0$ 时也可先化成单位球面，改边强为 $\beta R_iR_j$，改场为 $H R_i$，势为 $-uR_i^2 y_i^2+t f_i R_i y_i$。换回 $Y_i=R_i y_i$ 后即上式，$R_i=0$ 的点可删去。按
$$
            \frac{m^2}{H m+2u m^4}
                 \le C H^{-2/3}u^{-1/3}\qquad(m>0),
$$
作 Cauchy 并用像的稠密性即得 (3)。

## 压强和相对熵

在 $t=0$ 时 $Y$ 有反射对称性。固定 $z$，两次积分 (3)，再去掉条件。$H$ 项在每点压强至多增加 $H$，也可以先以代价 $H$ 把它加到原来无场的试验指数中。依[一根弱轴的压强界 (1)](axis.md#结论)，$0<u\le1$ 时得到
$$
    \frac1V\log\mu_0\exp\Big(-u\sum_iY_i^2+t\sum_i f_i(z)Y_i\Big)
       \le -u y_*+ C\left(L^{-1}+H+u^{1+1/45}
                                  + t^2 H^{-2/3}u^{-1/3}\right).     \tag{4}
$$
这里只对平移不变的单点势使用有限盒到体极限的每点 $O(1/L)$ 误差，由分块和有界的跨界作用即可。即使 $f_i$ 依赖整个盒，也已在此步之前去掉。

用熵不等式，取 $f_i(z)$ 为试验条件均值的符号。于是对 $t>0$，(1) 的左侧上界为
$$
        C\left((e+H+ud+u^{1+1/45})/t
                                  +t H^{-2/3}u^{-1/3}\right).
$$
置 $u=e^{45/46}$，$H=e+u d$，$t=H^{5/6}u^{1/6}$，得 (1)。带辅助记录时先按记录取符号，再平均相对熵不等式即可。$m=0$ 时每根单位轴都有 $y_*=1/N$，对其它每根轴在 (4) 只取 $t=0$，得试验平方均值至少为 $1/N-C e^{1/46}$。用球面约束即得所需上界。

该证明只估计盒平均的绝对条件均值。没有从它推出任意边界下固定中心的唯一性。
