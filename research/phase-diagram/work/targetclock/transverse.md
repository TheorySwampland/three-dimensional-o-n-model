# 正场两根空轴的温度与场联合平方和

研究推导，待复核。三维最近邻球面，任意固定有限整数 $N\ge3$，场 $hX$，另留两根空轴 $Y,Z$。记
$$
 T_h(x)=\langle Y_0Y_x\rangle,\quad
 C_h(x)=\operatorname{Cov}(X_0,X_x),\quad
 \chi=M/h=\sum_x T_h(x),\quad
 c_2=\langle X_0^2-Y_0^2\rangle,\quad L=c_2/(hM).
$$
先在偶周期立方图上用每点压强 $p$。对任意两实数 $u,v$ 写
$$
      \partial=u\partial_\beta+v\partial_h,\qquad
      \mathcal H=u^2p_{\beta\beta}+2uv p_{\beta h}+v^2p_{hh}.
$$
则
$$
 \boxed{\qquad
       \sum_x|\partial T_h(x)|^2\le (5\chi^2-3\chi L)\mathcal H .
       \qquad}                                                       \tag{1}
$$
在体极限中 $h>0$ 仍成立。特别沿任一正场分段光滑曲线，可用 $\sqrt5\int\chi\sqrt{\mathcal H}\,dt$ 控制两端横向核的 $\ell^2$ 距离，这里取实际参数速度 $(u,v)$。曲线的端点可以落到无磁化的零场点，只需在正场内部积分后取极限。

## 同号亏损谱

用空轴 $Y,Z$ 写[三种收缩](quadratic.md#三种收缩)中的 $S$。在任一固定 $h$ 下，所用的实配对和正交亏损二次型仍然成立。实配对中另有沿 $X$ 的场腿，不能与两根空轴相接。对正交亏损，按[两荷源稳定逼近 (2)–(3)](../../../ising-to-o-n/work/continuity/cone-source.md#两个独立荷源及定向作用)，$hX$ 只是两根空轴外的实均值。各个逼近仍在两类源上配平。

照[带号二次型 (1)](../../../ising-to-o-n/work/non-gaussianity/traceaxis/exchange.md#正交亏损的符号)的证明，反演负源、齐次化后，任意实方向 $g$ 的两枚正源微分再接一枚非负方向 $b$ 的负源微分，所得对数三阶导非正。正源为零、负源为 $t f$（$f\ge0$）时取 $t$ 的一次系数，得
$$
   \operatorname{cum}(z_g,z_g,\bar z_b,\bar z_f)
            =-8S(g,g;b,f)\le0,\qquad z=Y+\mathrm i Z .
$$
上式只用 $Y,Z$ 平面反号、转动和两类源的稳定性。故[四频率估计 (3)](quadratic.md#频率保留同号亏损)保持，且
$$
                 D(i,j):=S(i,j;\mathbf1,\mathbf1)
                   =\frac{T_h(i-j)-C_h(i-j)}{h^2}.                  \tag{2}
$$
事实上给 $Y$ 再加均匀场 $t$。此时 $Z$ 二点减 $Y$ 的截断二点的 $t^2$ 项正是 $D(i,j)$。把合场旋回 $X$ 轴，整个差等于
$$
        \frac{t^2}{h^2+t^2}(T_{\sqrt{h^2+t^2}}-C_{\sqrt{h^2+t^2}}).
$$
因此 $\int\widehat D=\chi^2-\chi L$，积分在有限频率上取归一计数。

## 任意频带

对实偶频率乘子 $b$ 有
$$
 \boxed{\quad
 \left|\int b\,\partial\widehat T_h\right|^2
   \le \mathcal H\left\{2\int b^2\widehat T_h^2
        +\frac3{h^2}\left(\int |b|\sqrt{\widehat T_h-\widehat C_h}\right)^2
                         \right\}.
 \quad}                                                            \tag{3}
$$
这是[频带方差 (4)](quadratic.md#频率保留同号亏损)的同一磁二次型与
$u\sum_e s_i\cdot s_j+v\sum_x X_x$ 的协方差 Cauchy。两项分别用 $\widehat T_h\le\chi$、(2) 和 Cauchy，取二范数对偶后用 Parseval 得 (1)。

正场取体极限只需对 (1) 的有限个位置先作极限，(3) 可先用三角多项式乘子。固定正场的[内盒指数比较](../response/reach.md#正场应用)使坐标二点、截断二点及插入一个温度或场读数的截断和收敛。确实先将插入与固定端点拉开，条件于离插入半段处的外界时，插入的条件均值与无条件值之差已指数小，周期图中可用最短距离。同理压强二阶量收敛。也可以对曲线直接在有限图上积分，在任意紧正场弧上先过极限，再取开弧的端点。零场端点的使用只牵涉无磁化点的平移不变态识别。
