# 可细分的荷比决定全部跨尺度响应

**研究推导，待复核。** 取[三个尺度的逐阶相乘](cocycle.md#结论)的三维最近邻球面、任意固定有限 $N\ge3$、偶周期磁化率端点原温度周期极限及 W。记 $d_r=b_r/g_r$。本页用两端的宽二荷纪录，不要求可积。

## 同一对窗的无碰撞概率

先不取标度极限。任意两份非零非负窗 $u,w$ 满足 $G(u,w)>0$。置
$$
               l_j=\frac{\pi[z_w^j\bar z_u^j]}{j!\,G(u,w)^j},
                      \qquad l_0=l_1=1,\qquad \delta=1-l_2 .
$$
则对每个 $j\ge2$，
$$
 \begin{aligned}
  0&\le l_j-1+\tbinom j2\delta
                         \le 3\tbinom j3\delta^{3/2}
                                      +3\tbinom j4\delta^2,          \tag{1}\\
  l_j&\le j\left(\frac{l_2}{1+\sqrt{1-2 l_2}}\right)^{j-1}
                                \qquad (l_2<1/2).                    \tag{2}
 \end{aligned}
$$
确实 $\pi\exp(t z_w/G(u,w)+\bar z_u)=\sum l_j t^j/j!$，由[固定反号源](../blocktilt/distant.md#固定标记下的一个无零指数)可用非正实根、非负系数的多项式逼近。每份逼近除掉常数项，再调自变量使一次项为一。于是 $\prod(1+\gamma_i t)$ 中 $\gamma_i\ge0,\ \sum_i\gamma_i=1$，相应的 $l_j$ 即独立抽 $j$ 次互异的概率，$\delta=\sum\gamma_i^2$。对所有相等的点对用两层容斥，两个事件共一枚指标时交集概率为 $\sum\gamma_i^3\le\delta^{3/2}$，不交时为 $\delta^2$，得到 (1)。若 $l_2<1/2$，最大原子 $1-x\ge\delta>1/2$，从 $l_2\ge2x(1-x)$ 得 $x\le l_2/(1+\sqrt{1-2l_2})$。不重复须至少 $j-1$ 次避开最大原子，得 (2)。再送逼近即证。

## 细分条件

取宽纪录 $r\ll s$，内核有[向外正则半径](../blocktilt/horizon.md#结论)。取内窗 $u_r$ 为任意固定内尺度有界紧支概率密度，外窗 $w_s$ 支于 $s$ 级壳上，$G(0,w_s)=1$，高度 $O(1/(s^3g_s))$。设 $d_s/d_r\to\theta$。于是 $\theta\in[0,1]$，且[微观荷与弱腿的共同回归 (3)](../blocktilt/pairwise.md#结论)给 $\lambda_2(r,s)\to\theta$。$G(u_r,w_s)\to1$，所以 $l_j-\lambda_j(r,s)\to0$ 对所有固定阶成立。

当 $0<\theta<1$ 时，作如下附加假设。对任意 $\epsilon>0$，沿每个子列可再取子列，以及固定有限个中间宽纪录
$$
    r=R_0\ll R_1\ll\cdots\ll R_m=s,\qquad
    d_{R_j}/d_{R_{j-1}}\to\theta_j\in[1-\epsilon,1].
$$
纪录常数和指数可依赖本次细分，不需要对 $\epsilon$ 一致。则
$$
                  \boxed{\qquad
        \lambda_p(r,s)\to\theta^{p(p-1)/2}\qquad(p\ge2).
                    \qquad}                                         \tag{3}
$$
$\theta=0,1$ 时无须细分假设，直接由 (2)、(1) 得同样的绝对极限。

为证 (3)，每个中间尺度可依[内侧选取](../blocktilt/inside.md#内侧再取一份纪录)换成一份略小的宽纪录，保持 $d$ 的比值趋一，并使该处有向外正则半径。确实在选取时令所用的慢增长二进段长度小于与前一尺度对数距离的一半，固定有限多个尺度可同时取子列。各处内窗、外窗各用一份固定光滑形状，向外的窗按本处根势归一。由[三尺度 (1)](cocycle.md#结论)，
$$
            \lambda_p(r,s)=
                      \prod_{j=1}^m\lambda_p(R_{j-1},R_j)+o(1).
$$
对每段用共同回归得二阶极限 $\theta_j$。对固定 $p$ 及充分小的 $\epsilon$，由 (1)，各段第 $p$ 阶极限 $L_j$ 有正底且
$$
       |\log L_j-\tbinom p2\log\theta_j|
                                  \le C_p(1-\theta_j)^{3/2}.
$$
因 $\prod_j\theta_j=\theta>0$，误差总和至多 $C_p\sqrt\epsilon\log(1/\theta)$。送 $\epsilon$ 到零，得 (3)。

例如若区间内各二进半径都满足统一宽纪录，常数和指数不依赖区间，细分条件自动成立。由[紧倍率的比值](../frame/rigid.md#分离词)，相邻两项 $d$ 之比一致趋一。取第一次降过各个预定的 $\theta^{j/m}$ 水平的半径，末端使用 $s$ 本身。相邻两层的倍率必须趋无穷，否则仍由紧倍率比较矛盾。上面的附加假设未从只有两个端点合格时推出。

## 对微观系数的限制

仍在两端的[共同回归 (3)](../blocktilt/pairwise.md#结论)下，对 $0<\theta\le1$ 且可用 (3) 的情形，
$$
                     a_p^{\rm out}
                        =\theta^{(p-1)(p-2)/2}a_p^{\rm in} .
$$
即使不能细分，只要 $0<\theta<1/2$ 也有
$$
         a_p^{\rm out}\le
              \frac{p}{(1+\sqrt{1-2\theta})^{p-1}}\,a_p^{\rm in},
$$
由 (2) 直接得到。后一常数对 $p\ge3$ 在充分小的正 $\theta$ 时严格小于一。两式都没有把绝对误差除以趋零的荷比。
