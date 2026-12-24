# 细柱时间、倒数权与命中上界

**研究推导，待复核。** [根闭迹命中](hit.md)的三维近邻、周期磁化率端点 $\beta_*$、W、可积二荷纪录、牛顿核 $G(x)=1/|x|$ 及共同子列，固定有限 $N\ge3$。以下全在[连续无色圈表](../coloring/limit.md)上工作，不把随格距变薄的柱代入格点极限。记 $\theta=N/2$。本页给出[排除余核](selector.md)所用的上界。下界用[树的荷与对数](prism.md)及[反射内积](mirror.md)。

## 在一枚圈上读数

取第三坐标为纵向。$0<\delta<1$，令 $l=\sqrt\delta$，$a=\log(l/\delta)$。$B_z$ 是以 $z$ 为中心、横截面边长 $\delta$、纵长 $l$ 的开直角盒。以下仅在 $a\ge1$ 使用。写

$$
  \begin{aligned}
       b_z(x)&=\delta^{-2}\mathbf1_{B_z}(x),\qquad
               t_z(L)=\frac{L(b_z)}{2\alpha a},\\
       T_{\delta,P}(L,x)&=\frac1l\int b_z(x)P(t_z(L))\,dz .
  \end{aligned}                                                     \tag{1}
$$

$L$ 是**一枚圈**的占用。$b_z(x)dz/l$ 对每个 $x$ 是概率测度。读者可把 $T_{\delta,P}$ 理解为对所有包含该点的柱子作等权平均。取

$$
          P_M(t)=\frac1{M^{-1}+t},\qquad
          c_M=\int_0^\infty P_M(t)t e^{-t}\,dt,\qquad M=1,2,\ldots .
$$

会用到 $0<c_M\uparrow1$。该密度来自一条开链穿过整棵树的积分，并未假定单圈的 $t_z$ 有已知分布。

对任意紧盒 $K$，沿用[局部乘法](../nullcone/weight.md#单圈和异圈)的有限测度，取成 $(L,x)$ 空间上的像

$$
            \lambda_K(dL,dx)=
                   \mathbb E\sum_\gamma\delta_{L_\gamma}(dL)
                          L_\gamma(K)\mathbf1_K(x)L_\gamma(dx).
$$

在一列 $\delta\downarrow0$ 上可取共同弱极限

$$
    T_{\delta,P_M}\rightharpoonup q_M
                   \quad\text{于每个 }L^2(\lambda_K).
$$

各项在 $[0,M]$ 内，用可数穷竭盒即可。嵌套盒的测度密度比在 $[0,1]$，故所得代表相容。于是 $0\le q_M\le M$，各 $M$ 单调，记极限为 $q_\infty$。权只依赖一枚圈及该点，以下写 $L_q(v)=\int v(x)q(L,x)L(dx)$。

## 两个不等式

有

$$
 \boxed{\begin{aligned}
         &\int q_1^{-1}\,d\lambda_K<\infty,\\
         &\mathbb E\sum_\gamma L_\gamma(w)(L_\gamma)_{q_\infty}(v)
                    \le \theta\alpha^2
                          \iint w(y)G(y-x)^2 v(x)\,dy\,dx .
 \end{aligned}}                                                     \tag{2}
$$

第二式用任意非负连续紧支窗 $w,v$，支撑之间有正距。

先给出细柱上的矩。定义有限测度 $\nu_{\delta,K}$ 是 $\lambda_K(dL,dx)b_z(x)\,dz/l$ 下 $t_z(L)$ 的像。对所有整数 $p\ge1$，

$$
                    \int t^p d\nu_{\delta,K}(t)
                            \le C_K^{p+1}(p!)^2 .                     \tag{3}
$$

确实在同圈上有 $p+2$ 枚位置标记，一个在 $K$ 自由积分，一个在 $x$，其余 $p$ 个受 $b_z$ 限制。每种循环次序的密度至多是其 $p+2$ 条牛顿边乘积的 $C^{p+1}p!$ 倍，见[逐图上界 (1)](../nullcone/diagram.md#指定配对)及[同圈标记的用法](../nullcone/weight.md#单圈和异圈)。自由标记的两条边用 Cauchy 和局部平方可积性消掉。余下是一条链，从两端逐步向 $x$ 积分，因

$$
          \sup_{X\in B_z}\int G(X-y)b_z(y)\,dy\le2a+C ,             \tag{4}
$$

每条边只付 $C a$，由 (1) 中的分母支付。这里纵距小于 $\delta$ 时用三维球积分，其余部分积分 $1/|\Delta x_3|$ 即得 (4)。最后至多 $(p+1)!$ 个次序。得 (3)。

由 Jensen，$1/T_{\delta,P_1}\le 1+T_{\delta,t}$，故 (3) 给一致的一次均值界。对非负函数取倒数积分有弱下半连续性，得 (2) 首式。特别 $q_1>0$ 在 $\lambda_K$ 下几乎处处。

## 细柱的能量常数

固定 $\delta$ 先在 (2) 次式左侧用 $T_{\delta,P_M}$。以 $v_\delta^+(z)=\sup_{B_z}v$，由 $tP_M(t)\le\mathbf1_{\{t>0\}}$，该量至多

$$
   \frac{2\alpha a}{l}\int v_\delta^+(z)\,
          \mathbb E\sum_\gamma L_\gamma(w)
                          \mathbf1_{\{L_\gamma(B_z)>0\}}\,dz
   \le
   \frac{2\theta\alpha^2 a}{l}
             \iint v_\delta^+(z) w(y) h_{\overline B_z}(y)\,dy\,dz .
                                                                    \tag{5}
$$

这里使用[根闭迹上界 (2)](hit.md#命中盒子的常数)。定义 $h_{\overline B_z}(y)$ 的能量最小化中，在所涉及的固定分离紧区上一致有

$$
          h_{\overline B_z}(y)\le (1+o(1))\frac l{2a}G(z-y)^2 .       \tag{6}
$$

取 $d=l/a^2$，横向距轴 $s\le\delta$ 时截断为一，$\delta<s<d$ 取 $\log(d/s)/\log(d/\delta)$，以外为零。纵向在盒长内为一，两端线性降到零，各用长度 $d$。两者相乘，按 $1/(4\pi)$ 的能量单位，横向梯度贡献至多 $(l+2d)/(2\log(d/\delta))$，纵向贡献至多 $C d$。因 $\log(d/\delta)=a-2\log a$，总计至多 $(1+o(1))l/(2a)$。再乘 $G(\cdot-y)$，截断的梯度项使用支撑上该函数的上确界，额外的梯度项范数平方为 $O(ld^2)$，按三角不等式即得 (6)。

将 (6) 代入 (5)，送 $\delta\downarrow0$。这里左侧原量对 $T_{\delta,P_M}$ 的测试在包含两窗支撑的大盒 $K$ 上相对 $\lambda_K$ 密度有界，因为 $L(w)\le C L(K)$。故弱极限给同一上界。再按 $M$ 单调收敛，完成 (2)。

## 同时用多项式逼近柱内函数

取共同子列时还可使 $\nu_{\delta,K}$ 对每个穷竭盒弱收敛，且固定阶矩收敛。由 (3)，在任意固定有限 $p\ge1$ 的 $L^p$ 中，实多项式在极限测度与 $t e^{-t}\,dt$ 的和上稠密。确实把变量取平方根再配独立公平符号，(3) 给零附近的指数矩。若有非零对偶函数消去全部多项式，按同一步得到对称有号测度，仍有小指数矩，且全部矩为零，与 Laplace 变换唯一性矛盾。故对固定 $M$ 和任意所需精度，可选同一个多项式 $P$，使

$$
       \limsup_{\delta\downarrow0}
          \|T_{\delta,P}-T_{\delta,P_M}\|_{L^p(\lambda_K)}
                 +\left|\int_0^\infty P(t)t e^{-t}dt-c_M\right|
$$

任意小。上极限沿该列，第一项用了 Jensen，固定多项式下与 $P_M$ 的差的任意固定矩可由 (3) 截尾。
