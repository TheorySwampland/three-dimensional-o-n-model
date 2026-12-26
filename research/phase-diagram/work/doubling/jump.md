# 同址二次因子的两种跳率

研究推导，待复核。沿用[单槽表示](vacancy.md)，取完整球面，$N\ge2$，$\alpha=N/2$。固定格点 $i$，以下 $b,c$ 只编该点的二次因子，$v_b>0$ 为 $\Phi$ 的负根取反，按升序排列。高斯单轴协方差 $C$ 的非对角元始终为 $\beta J_{ij}/4$，只把 $C_{ii}$ 置为 $d$。在原高斯表示允许时这仅给配分乘以与 $y$ 无关的常数，真实自旋律不变。以下允许**全部 $d\ge0$**。

## 结论

记 $l_b(y,d),q_b(y,d)$ 为原页 (2) 的单槽磁化读数和空槽率。取两个连续时间 Markov 链，出发于 $b$ 后到 $c\ne b$ 的跳率分别为
$$
   M_{bc}=\frac{2(v_b+v_c)}{(v_b-v_c)^2},
                  \qquad
   K_{bc}=\frac{4v_c}{(v_b-v_c)^2}.
$$
对角元取负的总跳率。以列表示时，固定任意 $y>0$，
$$
 \boxed{\quad
        \partial_d l=M^{\mathsf T}l,\qquad
        \partial_d(1-q)=K^{\mathsf T}(1-q)+
                                         (2\alpha/v_b)_b .
        \quad}                                                       \tag{1}
$$
故 $\sum_b l_b$ 不变，占用总数的导数为二。不同场强的空槽率之差按第二条链传播，没有注入项，故其 $\ell^1$ 范数不增。

在实际任一 Lee–Yang 根 $-s$，取 $l_b,q_b$ 的留数 $\mu_b,c_b$。于是
$$
              \partial_d\mu=M^{\mathsf T}\mu,\qquad
              \partial_d c=K^{\mathsf T}c .
$$
更具体地，写
$$
         p_{b,\sigma}=\tfrac12\left(\mu_b+
                     \sigma\frac{c_b}{\sqrt{s v_b}}\right),
                      \qquad \sigma=\pm1 .
$$
这些数非负，和为该点关于纵向源的根权，在周期均匀图上恰为 $1/V$。它们在有符号的单球面根位置 $\sigma\sqrt{v_b}$ 上服从**同一条对称链**的前向方程，跳率为
$$
 \boxed{\quad
       R_{b\sigma,c\tau}=
       \begin{cases}
           (\sigma\sqrt{v_b}-\tau\sqrt{v_c})^{-2}, & b\ne c,\\[2pt]
            \alpha/(2v_b), & b=c,\ \sigma\ne\tau .
       \end{cases}
        \quad}                                                       \tag{2}
$$
全部速率仅依赖 $N$。由 (1) 知 $\sum_b c_b$ 不变，$\sum_b|c_b|$ 不增。根速度中该点的贡献可写成
$$
       \frac1{\sqrt s}\sum_b c_b
           =\sum_b\sqrt{v_b}\,(p_{b,+}-p_{b,-}).
$$
此式按每一对先作差求和，未要求两条单边的一阶矩分别可和。

## 任意本点方差

对 $d>0$，允许把其它点的辅助方差取得足够大。确实在每条 $ij$ 上，非对角元 $C_{ij}$ 可以由一条非负列贡献，列在 $i$ 的坐标任意小而在 $j$ 处相应增大。剩余对角可再用单点列。在任一给定 $i$ 以外所有格点放回球面自旋后，其它对角只贡献共同常数。因此该点的归一结果与其它辅助方差无关，沿用[多一根辅助轴](vacancy.md#多一根辅助轴)的锥结论。

具体说，在未归一积分中把本点的 $\Phi(u)$ 或带槽读数的整个因子记作 $A(w)$，取 $u=w\cdot w$，$w$ 是高斯变量加 $\sqrt y\,e$。积掉其余高斯，移去与 $d,y$ 无关的共同因子后，本点读取
$$
 \int e^{\text{删去 } i\text{ 后的普通作用及场}}
   \mathbb E\left[
      A\left(\sqrt y\,e+2\sum_{j\ne i} C_{ij} s_j+\sqrt d\,Z\right)
               \right]\prod_{j\ne i}ds_j ,
$$
$Z$ 为标准实高斯。未插入时 $A=\Phi$，$d$ 只给 $e^{2d}$。这也定义 $d=0$，一切实正场结论及简单根的留数不等式均可由连续性传递。

## 单球面的微分

写
$$
           f_b(u)=\frac{\Phi(u)}{u+v_b},\qquad
           \mathcal L=2u\partial_u^2+2\alpha\partial_u .
$$
$\mathcal L$ 是欧氏 $\Delta/2$ 在径向函数上的作用，$\mathcal L\Phi=2\Phi$。各根简单由该微分方程即知。根分解及在 $-v_b$ 处计算前两次导数的比值，给
$$
   \sum_{c\ne b}\frac1{v_c-v_b}=\frac{\alpha}{2v_b},\qquad
   \sum_{c\ne b}\frac1{(v_c-v_b)^2}
              =\frac1{3v_b}-\frac{\alpha(\alpha+4)}{12v_b^2}.
                                                                    \tag{3}
$$
确实第一项是 $f_b'/f_b$ 在该点的值，第二项是其负导数。用
$\Phi''/\Phi'=\alpha/v_b$ 和
$\Phi'''/\Phi'=\alpha(\alpha+1)/v_b^2-1/v_b$ 即可。由 (3)，$M,K$ 的总跳率分别为
$$
     \frac43-\frac{\alpha(\alpha+1)}{3v_b},\qquad
     \frac43-\frac{\alpha(\alpha-2)}{3v_b} ,
$$
特别一致有界，(2) 的总跳率亦然。

有两个精确公式，
$$
 \begin{aligned}
       (\mathcal L-2) f_b&=\sum_{c\ne b}
                       \frac{4 v_c(f_c-f_b)}{(v_c-v_b)^2},\\
       (\mathcal L+2\partial_u-2) f_b&=\sum_{c\ne b}
                       \frac{2(v_b+v_c)(f_c-f_b)}{(v_c-v_b)^2}.
 \end{aligned}                                                       \tag{4}
$$
事实上对 $\Phi=(u+v_b)f_b$ 用乘积法则，第一行左侧为 $-(4u f_b'+2\alpha f_b)/(u+v_b)$。代入
$$
    f_b'=\sum_{c\ne b}\frac{f_b-f_c}{v_c-v_b}
$$
并用 (3) 首式整理即得第一行。再加两倍 $f_b'$ 得第二行。式中级数均局部一致收敛。

## 对应到读数

$q_b$ 在本点用 $v_b f_b$ 替代 $\Phi$，$l_b$ 则用 $(w\cdot e) f_b/\sqrt y$。对高斯方差微分并除去本点共同的 $e^{2d}$，前者用 (4) 首行。乘以 $v_b$ 后恰为
$$
                \partial_d q_b=\sum_{c\ne b}
                         \frac{4(v_b q_c-v_c q_b)}{(v_c-v_b)^2}.
$$
将 $q$ 写成一减占用，再用 (3) 就是 (1) 第二式。后者因
$\Delta(w_1 f_b)/2=w_1(\mathcal L+2\partial_u) f_b$，
给 (1) 第一式。完整球面中 $l_b,1-q_b$ 与留数 $\mu_b,c_b$ 对固定图、$d$ 紧集均为 $O(v_b^{-1})$。这是[完整乘积的支配](vacancy.md#温度与极限)，分母在小圆上离零，故留数可逐项取。以上前向方程在 $\ell^1$ 中成立，因两生成元的总跳率有界。正半群的质量守恒及收缩也可由统一化的 Poisson 级数直接得到。

最后将 $c_b$ 除以 $\sqrt{v_b}$ 后，异点项系数变为 $4\sqrt{v_b v_c}/(v_b-v_c)^2$，对角项保持 $K_{bb}$。以此系数与 $M$ 的系数分别作半和与半差，两个异点跳率就是 (2)，同点改号项为 $(M_{bb}-K_{bb})/2=\alpha/(2v_b)$。初始非负性用[留数矩阵 (4)](vacancy.md#多一根辅助轴)。这里并未推出 $p_{b,+}\ge p_{b,-}$，因此还不能给变温中的有符号和指定方向。
