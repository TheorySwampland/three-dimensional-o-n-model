# 磁二点在单格步以下的旋转误差

**研究推导，待复核。** 三维最近邻零场自由 XY 在 $\beta_\chi$。记
$$
 G(x)=\langle s_0\cdot s_x\rangle,\qquad
 g(t)=\int e^{-t E}\,d\nu(E,p_2,p_3),\quad t>0,
$$
其中 $\nu$ 是一枚自旋沿第一轴的反射谱测度，取两实分量之和，$g(n)=G(ne_1)$。下文 $|x|$ 为欧氏模长，$\Delta_{v}$ 是固定格向 $v$ 的前差分。

## 结论

有 $\delta>0$，当 $R=|x|\to\infty$ 时，
$$
 \boxed{\qquad
     G(x)=g(R)+O(R^{-5/2-\delta})
                 =g(R)\big[1+O(R^{-1-\delta})\big].
        \qquad}                                                      \tag{1}
$$
可缩小同一个 $\delta>0$ 使任意固定的格向和阶数 $l$ 满足
$$
 \left|\Delta_{v_1}\cdots\Delta_{v_l}
                       \big(G(x)-g(|x|)\big)\right|
                   \le C_{v_1,\ldots,v_l} R^{-5/2-\delta-l}.         \tag{2}
$$
例如一格径向展开的首项为
$$
               G(x+v)-G(x)
                     = \frac{x\cdot v}{|x|}\,g'(R)+o(g(R)/R)
$$
在全部方向一致。不要求普通二点的固定倍率比有极限。

证明的分离估计对 Ising 或其它满足[切口圆柱的谱锥](cylinder.md)和同样格对称性的单点标量也适用。若只知 $g(t)\lesssim t^{-s},\ 0<s<4$，则对每个 $\epsilon>0$ 有
$$
           |G(x)-g(|x|)|\le C_\epsilon R^{-2-s/2+\epsilon}.         \tag{3}
$$
关键是把同一角轨道推进到略小于 $\tfrac12\log R$ 的虚高。相邻读法的交域精度也随高度逐步更新。

## 两个格轴的转角

在任一坐标面旋转，记平面半径 $r\ge2$，第三坐标 $h\in\mathbb Z$ 任意。取 $0<\sigma<1/2$，再定
$$
      2<\kappa<1/\sigma,\qquad 0<\alpha<\pi/8,\qquad
        \theta_*=\frac{\pi}{\pi/2-2\alpha}<\kappa .
$$
可先取 $\kappa$ 再把 $\alpha$ 缩小。取常数 $H>1$ 使
$\sinh(\theta_* H)/\sinh(\theta_*(H+1))\ge e^{-\kappa}$。令
$$
   b_j=c_*e^{-j-H},\qquad
   F_j(z)=\int_{E\le b_j} e^{-r E\cos z+i r p_2\sin z+i h p_3}
                                                     \,d\nu ,
                       \quad j=0,1,2,\ldots .
$$
由[二次相对误差](cylinder.md#谱下界)，可选 $c_*>0$ 充分小，使 $E\le b_j$ 且 $|y|\le j+H$ 时
$$
        E\cosh y-|p_2\sinh y|\ge E e^{-|y|}/2.
$$
所以在 $z=a+iy,\ \cos a>0$ 上
$$
                      |F_j(z)|\le g(r\cos(a)e^{-|y|}/2).            \tag{4}
$$
把两根轴同时转 $90^\circ$，同一读数用 $F_j(z-\pi/2)$ 逼近，第三轴不动。

设 $I=[\alpha,\pi/2-\alpha]$，$s(a)=\sin(\theta_*(a-\alpha))$，
$D_j(z)=F_j(z)-F_j(z-\pi/2)$。在实角上有
$$
                        \sup_{a\in I}|D_0(a)|\le C e^{-c r}.        \tag{5}
$$
为此在两位置变量 $(t,x)$ 上分别读 $e^{-rtE+irx p_2}$ 和 $e^{-rxE-irt p_2}$，保留共同的 $e^{ih p_3}$ 和截止 $b_0$。当 $rt,rx$ 都为整数、$(t,x)$ 在上述实弧的小邻域内，撤掉截止后两种读法相等，撤去代价为 $O(e^{-c r})$。在固定小复邻域二者一致有界。按[实网格上的张量插值](../modular/tilt.md#交域估计)，于每个坐标选 $\lfloor c' r\rfloor$ 个近等距实节点，取 $c'>0$ 充分小，即把指数精度传到该实弧。这里轴相差 $90^\circ$，两张实网格本就相同，且常数都不依赖 $h$。

## 保留每个高度的精度

固定 $a\in I$，对于 $j\ge1$，从 $j-1$ 的两份读数同时换至下一截止，在 $|\Im z|=j-1$ 由 (4) 的指数估计至多付
$$
                  C\exp(-c_1 r e^{-2j}).
$$
据此证明有 $a_*>0$ 使
$$
   |D_j(a+iy)|\le C_j\exp(-a_* r e^{-\kappa j}s(a)),
          \qquad j-1\le |y|\le j, \qquad C_j\le C(j+1).             \tag{6}
$$
取 $a_*$ 足够小，使 (5) 给出初值，并使
$c_1 e^{-2j}\ge a_*e^{-\kappa(j-1)}$ 对所有 $j\ge1$ 成立。由前一次估计和换截止，在 $y=j-1$ 上可保留指数 $a_* r e^{-\kappa(j-1)}s(a)$，前因子只增加固定常数。在 $I\times[j-1,j+H]$ 的其余三边用两函数的共同常数上界。对 $\log|D_j|$ 用次调和比较，底边的 $s(a)$ 在矩形内的零侧边延拓为
$$
              s(a)\frac{\sinh(\theta_*(j+H-y))}
                           {\sinh(\theta_*(H+1))}.
$$
在 $j-1\le y\le j$ 内至少为 $s(a)e^{-\kappa}$，故得 (6)。下半同样。

最后统一只用 $M=\lceil\sigma\log r\rceil+2$ 的截止。在 (6) 各高度上从 $b_j$ 换到 $b_M$ 总共至多付 $C e^{-c r e^{-2M}}$，用 (4) 对被去掉的能带直接积分即可。因为 $\sigma\kappa<1$，在任何 $I$ 内缩区间、$|y|\le M$，$D_M$ 均小于 $r$ 的任意固定负幂。在再内缩的区间及 $|y|\le M-1$，其任意固定阶导数也如此，由 Cauchy 估计即可。

## 非零角频率

用实角上一组光滑单位分解，把
$F_M(z-l\pi/2)$ 按 $l\in\mathbb Z$ 拼成 $\pi/2$ 周期的函数 $\Psi(a,y)$。具体地，取支在 $|a|<\pi/4+\epsilon_0$ 的一份权及其各次 $\pi/2$ 平移，$\epsilon_0$ 固定充分小使相邻重合处均落在前节内缩区间内。权只依赖 $a$。于是 $|y|\le Y=\sigma\log r$ 内
$$
     |\Psi(a,y)|\le g(c r^{1-\sigma}),\qquad
     |\bar\partial\Psi|+|\partial_a\bar\partial\Psi|
                                   \le C_N r^{-N}
$$
对每个 $N$ 成立，后一项只在不同权相交时有贡献，且只读相邻两函数之差及其导数。写 $q_l(y)$ 为 $\Psi$ 的 $e^{4ila}$ 系数，得
$$
          q_l'(y)+4l q_l(y)=O_N\big(r^{-N}/(1+|l|)\big).
$$
由 $l$ 的正负分别从 $-Y,Y$ 向实轴积分，得
$$
      |q_l(0)|\le g(c r^{1-\sigma})\,r^{-4|l|\sigma}
                       + C_N r^{-N}/l^2,\qquad l\ne0 .
$$
求和后，在实角上所有读数至多相差
$$
                      C r^{-4\sigma} g(c r^{1-\sigma})
                                  + C_N r^{-N}.                     \tag{7}
$$
在各格点恢复原读数时，所用图的时间投影都至少为 $c r$，因此去截止只损失 $O(e^{-c r b_M})$。在第一根轴上也可读任意实长度 $r>0$ 的正转移。更一般，若实角位于某一图的有效范围内并有固定正余量，也可以直接用这张图，重合处只损失前节的误差。

设三个坐标已取绝对值并递减排列。先在前两个坐标的平面内旋至第一轴，得到第一坐标为实数 $r=\sqrt{x_1^2+x_2^2}$ 的转移读数，第三坐标为原来的整数。再在第一及第三轴内旋转，起点已经处在第一轴有效范围内，两次所用第一轴转移的谱完全相同。所用两个平面半径都与 $R=|x|$ 可比。故 (7) 给
$$
      |G(x)-g(R)|\le C R^{-4\sigma}g(cR^{1-\sigma})+C_N R^{-N}.
                                                                    \tag{8}
$$
取 $\sigma$ 充分接近 $1/2$ 即得 (3)。

## 逐步差分

XY 在 $\beta_\chi$ 由[磁二点严格上幂](../../large-charge/magneticpower.md)可取 $s=1+\eta,\eta>0$，每个实时间用整数部分上界。由 (3) 和[逐点严格下界](../axis/strict.md)得 (1)。为证 (2)，令 $D(x)=G(x)-g(|x|)$，已知在半径 $R$ 的固定比例邻域内有 $|D|\lesssim R^{-5/2-\delta_0}$，某个 $\delta_0>0$。由[有间隔解析图](../../ward/flux/chart.md#用于高阶位移)及 $g$ 的 Laplace 表示，对任意固定 $m$ 的同轴 $m$ 阶前差分还有 $|\Delta^m D|\lesssim_m R^{-m}$。

说明怎样保留一个对所有阶数相同的 $\delta$。给定 $l\ge1$，取固定 $\epsilon>0$ 使 $l\epsilon<\delta_0/4$，再取 $m>l$ 使 $m\epsilon>5/2+\delta_0$。在边长 $s_0=\lfloor R^{1-\epsilon}\rfloor$ 的格盒内，每轴用 $m$ 个近等距格点作次数 $m-1$ 的插值。单轴插值误差在全盒格点上至多 $C_m s_0^m R^{-m}$，因为从盒端点用前差分 Newton 展开有同样的余项界，而插值再现其多项式部分且算子范数有界。逐轴作张量插值，同一误差界仍成立。若要取 $l$ 阶差分，可在这一步选取 $m$ 更大，使 $m\epsilon>5/2+\delta_0+l$。盒心附近固定模板上，多项式的 $l$ 阶差分由插值基的导数界至多为 $C_{m,l}s_0^{-l} R^{-5/2-\delta_0}$。相加即得 (2)，可取 $\delta=\delta_0/2$。末尾的一阶展开用 $|g''(R)|+|g'(R)|/R\lesssim R^{-2-s}$ 及逐点下界即可。
