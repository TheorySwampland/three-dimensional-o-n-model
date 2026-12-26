# 临界二荷比对真实磁化率倒数的控制

研究推导，待复核。三维最近邻，任意固定 $N\ge2$。用[真实邻温](../fieldpower/thermal.md)的 $\Theta(t)$，只在临界零场计算二荷和普通二点。适当减小其中的 $c'$。设
$$
     S_h(\beta)=M_\beta(h)/h,\qquad S(\beta)=\chi(\beta)/N,
               \qquad f(\beta)=1/S(\beta),
$$
无穷取倒数为零。这里两次试验都用相应逆温度下的真实球面模型。

## 全分量的局部界

在 $|\beta-\beta_*|\le t$、$0<h\le t$，$t$ 充分小时，有
$$
 \boxed{\begin{aligned}
     0\le S_h(\beta)^{-11/5}-f(\beta)^{11/5}
                       &\le C h^{6/5}\Theta(t)^{11/5},\\
     |f(\beta_1)^{11/6}-f(\beta_2)^{11/6}|
                       &\le C|\beta_1-\beta_2|\Theta(t)^{11/6}.
 \end{aligned}}                                                     \tag{1}
$$
第二行取同一邻域内任意两点。特别
$$
 \boxed{\begin{aligned}
       M_{\beta_*}(h)&\ge c h^{5/11}/\Theta(h),\\
       S_h(\beta)&\ge c t^{-6/11}/\Theta(t).
 \end{aligned}}                                                     \tag{2}
$$
第一行把[先用最终弱场下界的版本](../fieldpower/thermal.md#真实温度的结论)中 $\Theta$ 的收益幂从 $6/11$ 提至一。第二行还可令 $h\downarrow0$，同样对左右邻温有效。二至四分量的零场另有更强的一次倒数界。

在边长 $L$ 充分大使 $L^{-1}\le t$ 的有限偶周期上，记 $s=S_{h,L}$、$l_2(h)=\langle z_0^2\rangle_{\beta,h,L}/(h M_{\beta,L})$。由[共同鬼点的估计 (2)](../fieldpower/outer.md#真实正场与真实零场)，
$$
                  l_2(h)/s\le C\Theta(t).
$$
同一式在 $h=0$ 的极限成立。按[实际步数微分式 (3)](../disorder/duration.md#从磁化率下降到平均步数)，
$$
      0\le-h\partial_h s\le C h^{6/5}s\, l_2(h)^{11/5}.
$$
乘 $s^{-16/5}$ 后在 $[0,h]$ 积分即得 (1) 首行。在零场取 $s=S_{0,L}$，由[可和处热导数的有限图式 (1)](../disorder/slope.md#结论)，$|\partial_\beta s|\le C s\,l_2(0)^{11/6}$。因此 $|\partial_\beta(s^{-11/6})|\le C\Theta(t)^{11/6}$。在温度上积分后送体积极限即得次行，未在不可和点交换热导数和极限。用 $f(\beta_*)=0$，两式合并得到 (2)。

## 同一温差下的另一项收益

令 $p(\beta)$ 为零场压强，$P_*(h)=P_{\beta_*}(h)$，$b_*(u)$ 为 $P_*$ 的小正值反函数。取
$$
   0<|\beta-\beta_*|\le t,\quad
   Q=p(\beta_*+2t)+p(\beta_*-2t)-2p(\beta_*),\qquad
   U=\min\{P_*(t),\, 16 Q\},\qquad H=b_*(U).
$$
当 $H\le h\le1$ 时，
$$
         P_\beta(h)\asymp P_*(h),\qquad
                           M_\beta(h)\asymp M_{\beta_*}(h).
                                                                    \tag{3}
$$
有如下只用临界数据的两侧邻温界，$X$ 按[外腿](../fieldpower/outer.md)的复二点归一，
$$
 \boxed{\begin{aligned}
       S(\beta)&\gtrsim U/H^2
             \gtrsim\max\big\{U^{-3/8}\Theta(H)^{-11/8},
                              X_{\lceil U^{-1/3}\rceil}\big\},\\
           m_*(\beta)&\lesssim U/H .
 \end{aligned}}                                                     \tag{4}
$$
在 $Q=0$ 时对所有正场用 (3)，(4) 用 $U\downarrow0$ 理解。若 $Q=O(t^2)$，例如该点零场二阶差商有界，就有 $S(\beta)\gtrsim t^{-3/4}\Theta(t)^{-11/8}$ 及 $S(\beta)\gtrsim X_{\lceil t^{-2/3}\rceil}$。这里没有预设端点满足此曲率条件。

先以 $P_*(h)\ge16Q$ 为条件。用[压强凸比较 (3)](fold.md#一次跨越)令 $\beta_*$ 为中点，另一次以 $\beta$ 为中点，两个零场 Jensen 差均不超过 $Q$，减去 $\beta_*$ 的支撑直线即可。于是
$$
      2P_*(h/2)-2Q\le P_\beta(h)\le P_*(2h)/2+Q .
$$
结合 $P_*(2h)\le4P_*(h)$ 及 $P_\beta(h)\le h M_\beta(h)\le2P_\beta(h)$ 证得 (3)。若 $h\ge t$，直接用[对数比较 (4)](../disorder/thermal.md#第一项和可和处的邻域)，二分量也可用[齐次倒数微分界](../fieldpower/thermal.md#证明)及 $M\le1$。两种条件取并正是所需范围。

在 (3) 取 $h=H$，用 $S\ge S_H$、$m_*\le M_\beta(H)$ 得 (4) 的首项和末行。按 (2)，$U\gtrsim H^{16/11}/\Theta(H)$，解出 $H$ 即得第一行括号内的第一项。最后，[零场窗比较](../response/ratio.md#三个同尺度量)给 $X_{\lceil U^{-1/3}\rceil}\lesssim U/H^2$。具体地，取 $l=\lceil U^{-1/3}\rceil$，实窗棋盘给
$
   1+c H^2 l^3 X_l\le\pi\exp(H\sum_{Q_{2l}}X_i)\le e^{C l^3 U}
$
且 $l^3 U$ 有界。此处 $X_i$ 在指数中为单点实分量。

(3) 在非零场给的是倍数比较，允许 $H$ 随温差趋零。它不能把有序点与无序点在撤场后的磁化作同样比较。
