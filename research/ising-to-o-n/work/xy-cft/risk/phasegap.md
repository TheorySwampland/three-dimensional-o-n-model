# 两份增边图的相位差只由曲率增量控制

**有限图推导，待复核。** 任取紧环面上有限个整数线性形式 $d_e$，设
$$
  Z_J(a)=\int\exp\sum_e J_e\cos(d_e\cdot\theta+a_e)\,d\theta,
  \quad f_J(a)=Z_J(a)/Z_J(0),\quad
  V_J(b)=-\partial_t^2\log f_J(tb)|_{t=0} .
$$
积分为 Haar 概率。允许自由铁磁 XY 图、带固定端点的图及平行边。取 $0\le J\le J'$，任意实相位 $a,b$，置
$$
       G(a)=f_J(a)-f_{J'}(a),\qquad
       S=V_{J'}(b),\qquad L=V_{J'}(b)-V_J(b).
$$
由[相位比较](../../lee/phase/rayleigh.md#任意偏移的比较)有 $0\le G\le1$，$0\le L\le S$。下面的量化界给出
$$
 \boxed{\begin{aligned}
  G(a+b)&\le e^{C_\lambda(1+S)}(G(a)+L)^\lambda,\qquad 0<\lambda<1,\\
  G(b)&\le e^{C_\lambda(1+S)} L^\lambda .
 \end{aligned}}                                                      \tag{1}
$$
若 $b$ 是 $\pi$ 乘整数表，或更一般地 $tb$ 的相位在参数 $t$ 有一致有界的周期，则可取 $\lambda=1$，此时常数允许依赖周期上界。特别 $L=0$ 时任何实 $s$ 都有 $f_J(sb)=f_{J'}(sb)$。单用 $a=0$ 的结论，取对数时只须再乘 $e^{S/2}$，由[实相位二次上界](../../walsh/finite/opposite.md)。

## 积分后的微分不等式

记 $J(t)=J+t(J'-J)$，$f_t=f_{J(t)}$。对任意实参数 $x$ 置
$$
       d_t(x)=-\partial_t f_t(a+xb),\quad
       S_t=V_{J(t)}(b),\quad L_t=\partial_t S_t.
$$
三项均非负，$S_t\le S$。如下式成立，撇号表示关于 $x$ 的导数，
$$
       (d_t')^2\le d_t\big(d_t''+S_t d_t+L_t f_t(a+xb)\big).
                                                                    \tag{2}
$$
这是[压强缺损的正定核](transport.md#单个增压导数的正定核)在一般边相位下的形式。具体地对 $x,y$ 取
$\xi=a+(x+y)b/2$，$\eta=(x-y)b/2$，置 $m_t(c)=\partial_t\log Z_{J(t)}(c)$。则
$$
               f_t(\xi) f_t(\eta)[m_t(\eta)-m_t(\xi)]
$$
是半正定核。对每一条受增边 $e$，双角展开中将两枚因子取作
$\sin(d_e\cdot\theta+(a_e+xb_e)/2)$ 与
$\sin(d_e\cdot\theta'+(a_e+yb_e)/2)$，其两倍乘积恰给上述两个相位的余弦差。其余指数作余弦幂展开。以增量 $J'_e-J_e$ 求和，得到非负权的内积。对角上一侧导数为 $d_t'/2$，混合导数为 (2) 括号除以四，故 Cauchy 得证。

记 $g(x)=G(a+xb)=\int_0^1 d_t(x)\,dt$。对上面的正定核直接作 $t$ 积分再用导数 Cauchy，利用 $0<f_t\le1$，得
$$
              (g')^2\le g(g''+S g+L).
                                                                    \tag{3}
$$
这里 $g$ 已是两份真实归一特征函数的差，不再有原图配分或角型权重。

## 实直线与整圈

取 $u> L$，$h(x)=\log((g(x)+u)/(1+u))\le0$。由 (3) 有 $h''\ge-S-1$，$g$ 的零点由极小性单独处理。故 $h(x)+(1+S)x^2/2$ 凸。在 $0,1,1/(1-\lambda)$ 三点插值，
$$
                h(1)\le \lambda h(0)+
                                   \frac{\lambda(1+S)}{2(1-\lambda)} .
$$
让 $u\downarrow L$ 即得 (1)，其中 $(1+L)^{1-\lambda}$ 可吸收。若周期至多 $P$，从最大点积分到任意点直接得
$\sup h-\inf h\le(1+S)P^2/8$，不必插值。非周期时还有
$$
    G(a+b)+L\le (G(a)+L)
      \exp\!\left(\sqrt{2(1+S)\log\frac{1+L}{G(a)+L}}\right).
                                                                    \tag{4}
$$
因为 $h\le0$ 及二阶下界给 $|h'|^2\le -2(1+S)h$，沿单位线段对 $\sqrt{-h}$ 积分即可，零值用连续性处理。(4) 在 $G(a)+L=0$ 处按极限取值。

## 一个取等的结果

沿某个实 $b$，若 $V_J(b)=V_{J'}(b)$，则在两个无偏移的净整数流中 $b\cdot I$ 有**完全相同的分布**，由每个 $sb$ 处的 (1) 及特征函数唯一性。若相等性在一个实子空间的基上成立，则该子空间上相应的整组联合律相同，因为曲率差为半正定二次型。若沿一列图只知 $S$ 一致有界而 $L\to0$，则任意固定个如此方向的联合特征函数差在实紧集一致趋零，先对曲率差用三角不等式，再用 (1) 即可。无需各方向单独有整数周期。
