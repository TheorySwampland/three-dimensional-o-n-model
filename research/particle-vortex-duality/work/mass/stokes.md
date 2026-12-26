# 用带权 Stokes 公式控制单位磁荷的线张力

**研究推导，待复核。** 在[横向容量](capacity.md#结论)的原格模型上，令 $k=\min(\kappa,1)$，现允许 $\kappa>1$。只使用 $t=0$。固定 $\kappa$，按原次序选 $d$ 和充分小的 $e$。结论中的数值常数 $c$ 不依赖这三项，允许 $e$ 的门槛依赖前两项。

## 结论

在物理单位下，
$$
   \boxed{\quad
       m_b(0)\ge \frac{c}{e^2}
          \max\left\{\sqrt k\,|b|,\frac1{1+|\log k|}\right\},
                        \qquad b\in\mathbb Z\setminus\{0\}.
   \quad}                                                          \tag{1}
$$
各固定层的物理点源率也有该界，充分大共同容许环面还满足
$$
    \mathbb E\left[\mathbf1_{\{K\ne0\}}
              \exp(c\sqrt k\, n\epsilon\|K\|_1/e^2)\right]
                                 \le \exp(-ck\,n\epsilon/e^2).
                                                                    \tag{2}
$$
(1) 第二项用[单线下界](capacity.md#结论)，$\kappa>1$ 时由第一项即足。结合[大荷试探](tube.md#结论)，对 $0<\kappa\le1$，
$$
 \begin{aligned}
       c\sqrt\kappa
          &\le \liminf_{e\downarrow0}e^2\inf_{b\ge1}m_b/b\\
          &\le\limsup_{e\downarrow0}e^2\inf_{b\ge1}m_b/b
                     \le 2\pi\sqrt{2\kappa}.
 \end{aligned}                                                       \tag{3}
$$
由[荷的次可加性](addition.md#结论)，每个 $e$ 下的下确界也等于 $b\to\infty$ 的极限。将 $m_b$ 换成[各层的物理恒源压强平台半宽](../current/chemical.md#物理单位)时，对该半宽取 $N\to\infty$ 下极限或上极限，同样落在 (3) 两界之间。此处对平台不用再除以 $b$，因为其定义已读每单位磁荷。未得 (3) 的精确系数。

## 局部平方读数

如[固定物理宽度的块](capacity.md#读出一个固定物理宽度的块)，取 $1\le D<5$，新边长 $P$，$DP=n\epsilon$。用 $w^D$ 的相位将站标量转为非负，记 $s_x=|w^D_x|$，实际粗键主角为 $\alpha_l$。取
$$
       q_x=\min(1,\max(0,4s_x-1)),\qquad
       Y_l=(q_x-q_y)^2
             +\min(q_x,q_y)^2\alpha_l^2
             +k\sum_{z=x,y}\mathbf1_{\{s_z\le1/2\}}
                       \qquad(l=xy).
$$
则对任一组不同键 $\mathcal L$，任意预先给定 $\delta>0$，$e$ 充分小后，
$$
         \log\mathbb E\exp\left(\frac{c_0}{e^2}
                                   \sum_{l\in\mathcal L}Y_l\right)
                        \le \delta\,|\mathcal L|/e^2                \tag{4}
$$
有绝对 $c_0>0$。$\delta$ 可以小于 $k$ 的任意预定倍数。

先在有符号展开上控制全部键。记 $\mathcal F_l$、$r_x$ 为[两块论证](capacity.md#读出一个固定物理宽度的块)中的确定性塔数据，则逐键
$$
                       Y_l\le C\mathcal F_l+o_{\kappa,d}(1).        \tag{5}
$$
这里 $C$ 绝对，余项在固定 $\kappa,d$ 下随 $e\downarrow0$ 一致趋零。若 $\mathcal F_l\ge c_1$，取绝对小常数 $c_1>0$，只用 $Y_l$ 有界。否则令 $r=(r_x+r_y)/2$。若 $r\ge1/8$，用相同的[闭圆盘投影](coercive.md#一个共同站相位)及数据传递，得到
$$
        |s_x/r-1|+|s_y/r-1|+|\alpha_l|
                         \le C\sqrt{\mathcal F_l}+o_{\kappa,d}(1).
$$
确实该处只用了 $1/r$ 的固定上界，正如[容量证明的 (3)](capacity.md#读出一个固定物理宽度的块)。若 $r\ge 3/4$，取 $c_1$ 足够小，两端 $q=1$ 且指示消失。若 $1/8\le r<3/4$，起伏可按绝对差估计，两块势能至少 $c' k$，给 (5)。若 $r<1/8$，单块软钉误差的均方根收缩直接给每端
$$
           s_x\le r+C\sqrt{\mathcal F_l}+o_{\kappa,d}(1).
$$
这是因为两块内最细模长与 $r$ 的均方根差由模长 Poincaré 控制，角运输取绝对值，额外 $s$ 层只作平均，实际与延拓误差仍在小圈余量内传递。因此两端 $q=0$，势能同样控制指示项。空族所有 $Y_l=o_{\kappa,d}(1)$。

按[保留塔能量后的积分](rigid.md#钉扎积分)，在指数中可支付 $\mathcal E_\sigma/4$，故
$$
     \log\mathbb E\exp\left(\frac{c_1'}{e^2}\sum_l Y_l\right)
        \le C_{\kappa,d} M^3+o_{\kappa,d}(1)P^3/e^2 .
$$
$M$ 为原最粗边长，$M/P=5^s$ 固定，$c_1'$ 是绝对常数。用[大角键的棋盘](winding.md#真实增广律的大角键)，以 $D$ 格上边长八的胞把指定键按位置和方向分为固定数目类。每类复制八方向先作 Hölder，按同一方向可补齐所有非负项。所损因子都是绝对常数。取 $e$ 充分小即有 (4)。

## 理想角和真实曲率

改用理想粗键主角 $\tilde\alpha_l$，仍沿实际站相位，定义 $\tilde Y_l$ 同上。记 $F_p^D$ 为真面角的实平均。对任一面 $p$，置
$$
       X_p=(F_p^D)^2+\sum_{l:\ d(l,p)\le 3}\tilde Y_l .
$$
距离以 $D$ 格最大范数计，半径只需包含所有本面及共边面上的键。对任一组不同面 $\mathcal S$，仍有
$$
      \log\mathbb E\exp\left(\frac{c_2}{e^2}\sum_{p\in\mathcal S}X_p\right)
                             \le\delta\,|\mathcal S|/e^2            \tag{6}
$$
其中 $c_2>0$ 绝对，$\delta>0$ 可预定。确实 $\tilde Y_l\le Y_l+\pi^2\mathbf1_{E_l}$，$E_l$ 是该键附近固定扩大内某一步的真实面超过 $1/100$ 弧度。对充分分离键同时发生的概率至多 $\exp(-c j/e^2)$，$j$ 是所选键数，见[同时真面尾的尺度换算](capacity.md#反射后每层取一处)。任意键集先取固定正比例的分离子集，故该指数只需另缩小绝对倍数。展开指标指数乘积得其在小常数倍 $e^{-2}$ 下的对数矩至多 $C|\mathcal S|e^{-c/e^2}$。对真面平方，向量 $F^D/(e\sqrt D)$ 的每个线性组合有共同 Maxwell 次高斯界，用独立标准高斯线性化平方，得小常数倍 $e^{-2}$ 下的对数矩至多 $C|\mathcal S|$。区域重叠有界，再合并 (4) 即得 (6)。

## 每个贯穿分量的恒等式

写
$$
       n_p=(F_p^D-(d_{\rm lat}\tilde\alpha)_p)/(2\pi),\qquad
       \phi_p=\min\{1,\,2(1-\min_{x\in p}q_x)\}.
$$
按[理想面恒等式](winding.md#真实粗曲率的整数部分)，$n_p$ 是闭整数表，周期为 $K$。考虑 $n_p\ne0$ 或 $\phi_p>0$ 的面，按共顶点连通且另将对偶边有共端点的面连通。每个连通分量 $A$ 自身的 $n$ 仍闭，记周期为 $K_A$。逐面有
$$
                              p\in A\ \Longrightarrow\ X_p\ge c_3 k .
                                                                    \tag{7}
$$
若 $\phi_p>0$，有一端 $s_x<1/2$。否则四周 $q_x=1$，$n_p\ne0$ 强迫真面或键角有一个为绝对大值。

固定一个轴 $i$，按面取向用 $\omega^i$ 表该方向的单位常二上链。逐分量有
$$
 \begin{aligned}
    2\pi P(K_A)_i
       ={}&2\pi\sum_{p\in A}\omega^i_p(1-\phi_p)n_p
                   +\sum_{p\in A}\omega^i_p\phi_p F_p^D\\
          &-\sum_l \tilde\alpha_l
                    \big(d_{\rm lat}^*(\omega^i\phi\mathbf1_A)\big)_l .
 \end{aligned}                                                       \tag{8}
$$
第一项中 $\phi_p<1$ 时四周 $q_x>1/2$，非零整数的绝对值被自身平方控制，故至多 $C\sum_A X_p$。第二项按 (7) 和 Cauchy–Schwarz 至多 $C k^{-1/2}\sum_A X_p$。第三项逐键取该轴的两张相邻平行面的 $\phi$ 差。若差非零，至少一侧 $\phi<1$，因此该键两端的 $q$ 均大于 $1/2$。这里即使有一张面在 $A$ 外，其 $\phi$ 亦必为零，因两面共边。两处最小值的差由两面上的相邻 $q$ 差之和控制，平方后合并 $\tilde\alpha_l^2$，至多 $C\sum_A X_p$。因此
$$
                          \sqrt k\,P\|K_A\|_1\le C\sum_{p\in A}X_p .
$$
此式用的是真实面与同一站相位的角差，未从一张面的绝对整数直接支付 $\sqrt k$ 的代价。

## 求和

只保留 $K_A\ne0$ 的分量，其大小至少为 $P$。对给定的这些分量支撑，设并为 $\mathcal S$。由 (7)、(8)，取足够小的绝对 $c>0$，其在 (2) 左端的贡献至多
$$
     \exp\left(-\frac{c_2 c_3 k}{2e^2}|\mathcal S|\right)
           \mathbb E\exp\left(\frac{c_2}{e^2}
                                       \sum_{p\in\mathcal S}X_p\right).
$$
选 (6) 的 $\delta<c_2c_3 k/4$。按[连通集计数](winding.md#非零周期分量)求和，$e$ 充分小后有 $\exp(-c' k P/e^2)$ 的上界，故得 (2)。用[真实常源的时间反射](tension.md#只需一条方向的绕数尾)立刻给出 (1) 的首项。
