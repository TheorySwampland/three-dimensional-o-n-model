# 表面压强控制体根数和有限窗的首根

**研究推导，待复核。** 三维最近邻单位球面，$N\ge2$ 固定。记 $B_L=[1,L]^3\cap\mathbb Z^3$。取[互补单荷的表面增压](../rootwave/surface.md) $\Sigma$ 及[实窗](stripe.md) $p_L$，令
$$
      \sigma_L=L^{-3}\sum_j\delta_{r_{j,L}},\qquad
      r_{j,L}>0,\quad
      \pi\exp\left(\mathrm i r_{j,L}\sum_{B_L}X_i\right)=0 .
$$
取所有正根、计重数。这里 $\pi$ 是零场偶周期极限，$L$ 是加场窗口的边长。记 $\sigma$ 为齐次体压强 $P$ 的 Lee–Yang 根测度，按体积归一。它与[接缝根的面积测度](../rootwave/area.md)不同。

## 结论

有绝对常数 $c,C>0$ 使
$$
 \boxed{\qquad
     L^2\Sigma(h/2)\le c,\quad 0<h\le c
        \quad\Longrightarrow\quad r_{1,L}>h,
        \qquad
     \sigma([0,h])\le C\,\Sigma(h/2)^{3/2}\quad(0<h\le c).
       \qquad}                                                       \tag{1}
$$
不要求无磁化、临界性或任何指数存在。估计首根时，即使一个窗内的总二阶矩很大，也只需控制各次分割的表面项。这一论证还允许 $B_L$ 上任意 $0\le v_i\le1$，将首根换成 $\pi\exp(\mathrm i r\sum_{B_L}v_i X_i)$ 的首正根，无正根时取无穷。

更精确地，任一 $0<\epsilon\le1/2$，所有 $h>0$、$L\ge1$ 均有
$$
 \boxed{\begin{aligned}
     \sigma_L([0,h])&\le \sigma([0,(1+\epsilon)h])
                              + C\epsilon^{-2}\Sigma(h/2)/L,\\
     \sigma([0,h])&\le \sigma_L([0,(1+\epsilon)h])
                              + C\epsilon^{-2}\Sigma(h/2)/L.
 \end{aligned}}                                                     \tag{2}
$$
(2) 比较的是同一体积归一化下的两份计数，未要求各根分别有序。

## 分割时的计数误差

沿用[同号分割的迹估计 (6)](stripe.md#任意图上的复参数)中的测试 $f$ 和 $C(f)$。先取 $f$ 在零点的邻域恒为零，充分大处恒定。对 $B_L$ 上场表 $v$ 记
$$
      S_v(f,h)=\sum_j f(h^2/r_j(v)^2),
$$
其中 $r_j(v)$ 取该表的实轴振幅的正虚根。以 $u=w=hv/2$ 为正负两表时，$S_v(f,h)=F^{[f]}(u,w)$，因平方变量 $z$ 的根是 $-r_j(v)^2/h^2$。把立方盒沿三个坐标各切一次，将 $v$ 分成八份 $v_a$。由迹估计与[交叉代价 (4)](stripe.md#一个平切的交叉代价)，
$$
        \left|S_v(f,h)-\sum_a S_{v_a}(f,h)\right|
                          \le C C(f)L^2\Sigma(h/2) .
                                                                    \tag{3}
$$
允许只占用其中若干子盒。

在 $v=\mathbf1_{B_L}$ 时，对更大立方盒作等分，以 $2L,4L,\ldots$ 逐级用 (3) 除体积求和，得
$$
      \left|\int f(h^2/t^2)\,d(\sigma_L-\sigma)(t)\right|
                         \le C C(f)\Sigma(h/2)/L .                   \tag{4}
$$
说明极限。所有有限窗均由实轴上 $p_L'(b)\le1$ 和 Lee–Yang 乘积给出
$$
     \int\frac{2b}{b^2+t^2}\,d\sigma_L(t)=p_L'(b),\qquad
                         \sigma_L([0,b])\le b .
$$
同样适用于齐次场的周期盒。两类实场增压在正轴均收敛至 $P$，故由凸性及正场可微性，导数收敛至 $M=P'$。局部弱极限的变换可用上述线性质量界截去无穷端，唯一性由 Stieltjes 变换给出，亦见[体根的变换](../rootwave/rank.md)。所以两类测度有共同极限 $\sigma$，并且 $\sigma([0,b])\le b$。本节的 $f(h^2/t^2)$ 在 $t=0$ 连续延拓且紧支，故可取极限。用 $0\le f\le1$，在 $[1,\infty)$ 取一、在 $[0,(1+\epsilon)^{-2}]$ 取零，中间用统一光滑截断缩放，$C(f)\le C\epsilon^{-2}$，即得 (2)。

## 用整数根数阻止逐层出现首根

先令 $L=2^k$，$v$ 是该盒内任意上述权。设顶层有根模长至多 $h$。第 $j$ 次切割前，盒边长 $L_j=L2^{-j}$，允许的根模长为 $h_j$，置
$$
      h_0=h,\qquad \epsilon_j=c_1\,2^{-j/2},
          \qquad h_{j+1}=h_j(1+\epsilon_j).
$$
取固定小 $c_1>0$，使 $h_j\le2h$。在 (3) 用刚才的截断、基准 $h_j$ 及宽度 $\epsilon_j$。父盒的左边测试和至少为一，而误差至多
$$
     C\epsilon_j^{-2}L_j^2\Sigma(h_j/2)
           \le C' 2^{-j} L^2\Sigma(h/2).
$$
因谱表示中 $\Sigma(h)\le4\Sigma(h/2)$。故只要 $L^2\Sigma(h/2)$ 足够小，便有某一子盒至少一枚根模长小于 $h_{j+1}$。逐层取这个子盒，最后在单点有模长至多 $2h$ 的根。$2h<1$ 时不可能，因为单点变量模至多一，特征函数的实部严格正。一般 $L$ 补零扩到下一二次幂，调整常数即得 (1) 前式。

若 $\Sigma(h/2)$ 充分小，取 $L\asymp \Sigma(h/2)^{-1/2}$、比例常数充分小，使 $r_{1,L}>2h$。在 (2) 取 $\epsilon=1/2$，得到 (1) 后式。若 $\Sigma(h/2)$ 不小，用 $\sigma([0,h])\le h$ 即可。

## 对数尺度上的后果

设 $h_0$ 为充分小的绝对常数。有
$$
   \boxed{\qquad
       \chi(h)=M(h)/h
           \lesssim 1+\int_h^{h_0}\frac{\Sigma(t)^{3/2}}{t^2}\,
                                              \frac{dt}{t}
          \qquad(0<h<h_0/2).
          \qquad}                                                    \tag{5}
$$
在 $\chi=\int 2/(h^2+t^2)\,d\sigma(t)$ 中，将 $t\le h$ 合计，把 $h<t\le h_0$ 按二进段相加，余下用线性质量界。各段用 (1) 和 $\Sigma(2t)\le4\Sigma(t)$ 即可。

若 $\beta\in\mathcal D_N$，对 $N\ge3$ 有 $\chi(h)\gtrsim h^{-6/11}$，由[同号荷的弱场幂](../disorder/average.md)。故
$$
              \limsup_{h\downarrow0}\frac{\Sigma(h)}{h^{32/33}}>0 .
                                                                    \tag{6}
$$
否则 (5) 右端为 $o(h^{-6/11})$。XY 用[接缝方盒](face.md#两分量的根计数)或有序首项可得更强的逐场下界。

还可只看 $\Sigma$ 的 Mellin 积分。对 $0<a<2$，若 $\int_0^{h_0}h^{-a}\,d\sigma(h)=\infty$，则 $\int_0^{h_0}\Sigma(h)^{3/2}h^{-a}\,dh/h=\infty$，由 (1) 和非负积分。特别在发散集上，后一积分在 $a=16/11$ 已经发散。事实上把 $h^{2-a}\chi(h)$ 按 $dh/h$ 积至 $h_0$，由弱场下界得发散，另由 Stieltjes 变换可知有限的负 $a$ 阶根矩会使该积分有限。以上限制仍允许 $\Sigma(h)/\sqrt h\to0$，不推出体磁化为正。
