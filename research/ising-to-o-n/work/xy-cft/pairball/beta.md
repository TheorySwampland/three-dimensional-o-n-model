# 一族消去相邻自旋的 Beta 权与类时相位

**条件定理，研究推导待复核。** 沿用[原点的平移通量](../pairsector/origin.md)，尤其在 $B=0$ 分支，$Q=2q/\pi,\ 1<q=2\Delta<3/2$。用[双余弦](diamond.md)的频率
$$
      \nu_d=d-3/2,\quad k_j=j+1/2,\quad
      p_j=P_j''(0),\qquad \alpha_{dj}=w_{dj}C_d.
$$
$j$ 和下文的自旋指标均为至少二的偶数。$\alpha$ 是有号实系数。令
$$
 \begin{aligned}
      \Phi_s(\nu)&=
         \frac1{\Gamma((s-\nu)/2)\Gamma((s+\nu)/2)},\\
      G_s(\nu,k)&=(s+5/2)(\nu^2-1/4)
                             +(3/2-s)(k^2-25/4),\\
                         s_*&=q+1/2 .
 \end{aligned}
$$

## 一份精确和式

在 $\Re s>s_*$，下式左侧绝对收敛，且
$$
    \boxed{\quad
        \sum_{d,j}\alpha_{dj} p_j\,
                 \Phi_s(\nu_d)G_s(\nu_d,k_j)
                         =-Q(s+5/2)\Phi_s(3/2) .
         \quad}                                                     \tag{1}
$$
这里每一个 $s$ 都同时消去了[开三角形上的仿射等式 (2)](../pairsector/origin.md#逆积分)中的全部 $U_j$。在 $s=s_*$，以正数 $\eta$ 趋零，有
$$
 \boxed{\begin{aligned}
   &\lim_{\eta\downarrow0}
          \sum_{d,j}(d/2)^{-\eta}\,
                    \alpha_{dj}p_j\, G_{s_*}(\nu_d,k_j)
             \frac{\Gamma((d-q)/2)}{\Gamma((d+q-1)/2)}
                         \sin\!\frac{\pi(d-q)}2\\
   &\hspace{38mm}= \pi Q(q+3)\Phi_{s_*}(3/2)>0 .
 \end{aligned}}                                                     \tag{2}
$$
这次不再是未调整的 $\sin(\pi d/2)$。正弦恰与[交叉正积分中的三维相位](reduction.md#三维初级的扭率相位与垂直后裔)一致，差的符号可按 $j$ 单独吸收。式 (2) 只用指定的 Abel 极限，未得该级数在端点绝对收敛。

## 低阶的双余弦

记 $U_j=\sum_{\ell\ge j,d}\alpha_{d\ell}$。以 $a=\cos\tau,\ c=\sin y$，对开三角形内的仿射等式应用[两次从零点起的反解](diamond.md)。径向一侧改用[普通 Legendre 核 (4) 后的积分式](../pairsector/origin.md#低正则的另一端)，即
$$
      P_{d-2}(\cos\tau)=
               \frac{\sqrt2}\pi\int_0^\tau
               \frac{\cos(\nu_d t)}{\sqrt{\cos t-\cos\tau}}\,dt .
$$
角侧仍用[赤道上的 Volterra 算子](diamond.md#从赤道反解)。得到在 $|\tau|+|y|<\pi/2$ 的恒等式
$$
 \begin{aligned}
    \sum_{d,j}\alpha_{dj}p_j\cos(\nu_d\tau)\cos(k_j y)
       &=\sum_{j\ge4} U_j\big[
              p_j\cos(k_{j-2}\tau)\cos(k_j y)
               -p_{j-2}\cos(k_j\tau)\cos(k_{j-2}y)\big]\\
       &\quad+\left[
          (3U_2+Q/2)\cos(\tau/2)-\tfrac Q2\cos(3\tau/2)
                                         \right]\cos(5y/2).
 \end{aligned}                                                       \tag{3}
$$
确实常数与 $a$ 在径向上对应 $P_0,P_1$，而角常数等于 $P_2''/3$。这一步也可避免边界分布。左侧有
$\sum |\alpha_{dj}p_j|<\infty$，右侧有 $\sum_j |U_j p_j|<\infty$，由[单位窗 (5)](../pairsector/origin.md#低正则的另一端)及 $U_j=O(j^{q-4})$ 即知。两侧余弦和连续，角变量靠赤道时 $|P_j''(c)|\lesssim j^{3/2}$，径向变量在闭内段由所写积分式有一致界。故可先逐项做两份正向积分，再以连续函数的 Volterra 与 Abel 单射性得到 (3)，包括两条坐标轴。

## 同一测试杀掉全部补项

先取充分大的实 $s$。对 (3) 作用
$$
       (s+5/2)(-\partial_\tau^2-1/4)
                   +(3/2-s)(-\partial_y^2-25/4)
$$
后在 $y=0$ 读数，并以归一化的 $(\cos\tau)^{s-2}$ 在 $(-\pi/2,\pi/2)$ 积分。具体的 Fourier 公式为
$$
        \Phi_s(\nu)=
             \frac{2^{s-2}}{\pi\,\Gamma(s-1)}
                       \int_{-\pi/2}^{\pi/2}
                            (\cos\tau)^{s-2}\cos(\nu\tau)\,d\tau .
                                                                    \tag{4}
$$
可用 $x=\tan\tau$ 将指数形式的积分换成
$\int_{\mathbb R}(1+ix)^{-(s-\nu)/2}(1-ix)^{-(s+\nu)/2}dx$。
先取两指数实部大于 $1/2$，分别用 Gamma 密度的 Fourier 变换并取二阶配对，得到 (4)，其余 $\nu$ 由解析延拓。微分与测试的次序可先取紧支于角段内部的径向测试。由于 $\nu_d\ge j-1/2$，径向 Fourier 尾保证角级数任意阶可微，故可在赤道取值。再使径向测试按任意事先固定的充分高阶范数逼近 (4) 中延零的权，取 $s$ 足够大即可。

对于 $j\ge4$，有两个比值
$$
    \frac{p_j}{p_{j-2}}=-\frac{j+1}{j-2},\qquad
    \frac{\Phi_s(k_j)}{\Phi_s(k_{j-2})}
                 =-\frac{j+1/2-s}{j-3/2+s}.
$$
第一式用 $p_j=-j(j+1)P_j(0)$ 及 Legendre 递推，第二式用 Gamma 递推。将 $k_j=j+1/2,\ k_{j-2}=j-3/2$ 代入，恰有
$$
       p_j\Phi_s(k_{j-2})G_s(k_{j-2},k_j)=
             p_{j-2}\Phi_s(k_j)G_s(k_j,k_{j-2}).
$$
例如令 $x=j-1/2$，则 $G_s(x-1,x+1)=4(x-3/2)(x+1-s)$，交换两项改为 $4(x+3/2)(x-1+s)$。可能遇到的零因子按整函数连续性处理。于是右侧每一对相邻自旋**各自**消去。又 $G_s(1/2,5/2)=0$，$G_s(3/2,5/2)=2(s+5/2)$。所以只剩 (1) 右端。

## 端点费用

由 Gamma 反射公式，
$$
   \Phi_s(\nu)=\frac1\pi
      \frac{\Gamma(1+(\nu-s)/2)}{\Gamma((\nu+s)/2)}
                                \sin\frac{\pi(s-\nu)}2 .
$$
在任意 $s$ 的复紧集上，$\nu$ 充分大时，上界为 $C(1+\nu)^{1-\Re s}$。对 $E\le d<E+1$，令 $L=1+E-j$，以 $r_{E,j}$ 表[物理螺旋度](polar.md#结论)在这一单位窗的平方和开根。采用[单位窗 (5)](../pairsector/origin.md#低正则的另一端)，得到
$$
 \begin{aligned}
    \sum_{E\le d<E+1}
       |\alpha_{dj}p_j\Phi_s(\nu_d)G_s(\nu_d,k_j)|
              &\lesssim E^{\Delta+1/2-\Re s} L^{\Delta-1} r_{E,j},\\
       \sum_{E,j} r_{E,j}^2&<\infty .
 \end{aligned}                                                       \tag{5}
$$
另一份平方和在 $E$ 上只需 $\sum_E E^{2q-2\Re s}$，用到了 $\sum_{j\le E} L^{q-2}\lesssim E^{q-1}$。故 $\Re s>s_*$ 时局部绝对一致收敛，(1) 由解析延拓成立。

在实数 $s=s_*+\eta$ 时，(5) 的 Cauchy 费用是 $O(\eta^{-1/2})$。这在去掉正弦只保留 Gamma 比及 $G$ 的多项式上盖时也成立。固定充分小的 $\eta_0>0$，对于 $0<\eta<\eta_0$，所有 $\nu_d$ 的 Gamma 参数都离开极点，原因是 $d>3$。将 $G_s$ 换成 $G_{s_*}$，正弦换成 $-\sin(\pi(d-q)/2)$，各自误差比原来的多项式上盖多付 $C\eta$。Gamma 比换成
$$
           (d/2)^{-\eta}\,
                \frac{\Gamma((d-q)/2)}{\Gamma((d+q-1)/2)}
$$
亦只需同一相对费用。事实上大 $d$ 时对该比的对数在 $s$ 上求导为 $-\log(d/2)+O(d^{-1})$，由 Stirling 公式即得，小 $d$ 用紧性。所有误差的总和至多 $O(\sqrt\eta)$。取 (1) 的极限得到 (2)。在 $s=s_*$ 处 $\Phi_{s_*}(3/2)>0$ 用 $q>1$。

因此若 (2) 在任意一列上述实 $\eta\downarrow0$ 下为零即可推出 $B>0$。特别是把所有三维家族取成严格的 $d-q\in2\mathbb Z$ 不可能给所需的平移通量。一般临界场的有号和仍须控制。
