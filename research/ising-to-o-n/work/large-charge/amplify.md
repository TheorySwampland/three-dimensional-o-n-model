# 用虚角放大实场及对数尺度的慢谱下界

取题设三维最近邻铁磁 XY，$\beta=\beta_\chi$，$T=\mathcal T_R=\max_{1\le j\le R}\mathcal T_j$。在全格自由穷竭的齐次正场 $h$ 中写
$$
 K_h(x)=\langle\sin\theta_0\sin\theta_x\rangle_h,\qquad
 \chi_h=\sum_x K_h(x),\qquad V_h(t)=h^2\sum_x K_h(x)(1-\cos(tx_1)).
$$
用[正场的平面谱表示](../lee/goldstone.md)定义概率 $\pi_h$，
$$
 \frac1{\chi_h}\sum_{x_1=j}K_h(x)
 =\int \frac{1-e^{-E}}{1+e^{-E}} e^{-E|j|}\,d\pi_h(E).
$$
允许 $E=\infty$ 对应零点质量。$E$ 的本性下确界为轴向横向指数质量 $m_T(h)$。场谱先固定 $h$ 取全格极限。

## 结论

置
$$
 h_*=\sqrt T/R^2,\qquad L=1+\log_+(h_*/h).
$$
存在只依赖模型的 $c,C>0$，在每个充分大的纪录半径上，对任意 $0<h\le h_*$ 以及**任意** $a\ge1$，下列两项至少一项成立，
$$
 \boxed{\quad R^3V_h(1/R)\ge c T\,\frac{a^2}{(a+L)^2}
 \qquad\text{或}\qquad
 \chi_h\,\pi_h\{E\le C(a+L)/R\}\ge c R a^2 e^{-C a} .\quad}            \tag{1}
$$
特别是有两个取法。

* 取 $a=1$，若单频率响应小于 $cT/L^2$，则质量至多 $CL/R$ 的部分要独自承担至少 $cR$ 的横向磁化率。
* 取 $a=L$，若单频率响应小于 $cT$，则同一量级的质量窗中必须至少有 $cR L^2 e^{-C L}$ 的磁化率。特别地，若 $R m_T(h)>CL$，则 $R^3V_h(1/R)\ge cT$。

后一条关于质量隙的推论只用到了谱支撑。(1) 还限制了极小但非零的慢谱权重。相比[平方根尺度的二择一](plateau.md)，频率窗从 $\sqrt{h_*/h}/R$ 减到 $(1+\log(h_*/h))/R$，取 $a=1$ 时慢谱支路中关于场比的指数损失也消去了。对 $h\ge h_*$ 已有[单频率估计](frequency.md)给出 $R^3V_h(1/R)\ge cT$。

## 任意有限图的放大不等式

对任意非负场组 $u,v$，记 $Z(u,v;z)$ 为第一组角 $\mathrm i z$、第二组角零的配分函数。令 $Z(u)$ 为只放第一组时的配分函数，$Z_0$ 为两组均无时的配分函数。普通边固定铁磁。写
$$
 B(u,v;z)=\log\frac{Z(u,v;z)Z_0}{Z(u)Z(v)},\qquad
 F(u,v;z)=B(u,v;z)-B(u,v;0).
$$
对任意 $z,s,t\ge0$，
$$
 \boxed{\quad
 B(u,v;z+s+t)\ge B(u\cosh s,v\cosh t;z).
 \quad}                                                              \tag{2}
$$
这里保留单组归一化。若去掉它，单独放大一个场的代价可能与所求的两组相互作用完全不同。

先证 $t=0$。将第二组放在角 $-\mathrm i z$，第一组在指数中的项沿 $0\le r\le1$ 取为
$$
 \sum_i u_i(\cosh s\,X_i+\mathrm i r\sinh s\,Y_i),
 \qquad X_i=\cos\theta_i,\quad Y_i=\sin\theta_i .
$$
这相当于非负强度 $u_i\sqrt{\cosh^2 s-r^2\sinh^2 s}$ 及非负虚角参数 $\operatorname{artanh}(r\tanh s)$。计算有无第二组时的对数配分之差，对 $r$ 的导数是
$$
 -\sinh s\sum_i u_i
 \left(\left\langle Y_i/\mathrm i\right\rangle_{\text{有第二组}}
           -\left\langle Y_i/\mathrm i\right\rangle_{\text{无第二组}}\right)
 \ \ge\ 0 .
$$
符号来自[虚角端场比较 (3)](terminal.md)，新增的第二组参数 $-z$ 不大于零及第一组参数。单独一组时虚角不影响配分，由总荷守恒可见。比较 $r=0,1$ 后消去第二组的单场配分，便得 $t=0$ 的情形。再交换两组，利用 $B(u,v;z)=B(v,u;z)$ 即得 (2)。这个论证允许支撑重叠。

记 $T(u,v)=\partial_z^2 F(u,v;0)$。由[角因子界与二倍偏移](arm.md)有
$$
 0\le B(u,v;0)\le2\log(2)\,T(u,v),\qquad
 F(u,v;y)\ge y^2 T(u,v)/2.
$$
故 $y\ge1$ 时 $B(u,v;y)\le (1+4\log 2) F(u,v;y)$。由 (2)，对 $z\ge1$，
$$
 F(u,v;z+2s)\ge c z^2 T(u\cosh s,v\cosh s).                           \tag{3}
$$

## 把纪录曲率交给两条软带

令 $n=2R+2$。先允许把自由横截面换为 $B_r$，$M=|B_r|$，并在该截面的平稳零场柱中计算局部源。这里 $r$ 可以任意大。写 $t_j(B_r)$ 为相距 $j$ 的两全固定层的曲率，
$$
 s_j=\lim_{r\to\infty}t_j(B_r)/M,\qquad
 S=n^{-2}\max_{2\le j\le n} j^2 s_j .
$$
有 $T/(8R+1)^2\le s_n\le S\le C T/n^2$。第一步是自由柱平铺。最后一步对每个充分大的 $j\le n$，将底面分成半径 $l=\lfloor j/16\rfloor$ 的贴片。每片到另一整面的曲率至多 $6\mathcal T_l$，由[贴片与固定盒](rim.md)的两标签次可加性及盒外增场成立。取横向极限给 $j^2s_j\le C T$。有界 $j$ 用角均摊 $s_j\le\beta_\chi/j$ 及 $T\ge\mathcal T_1>0$。

取 $k=\lfloor n/32\rfloor$，$u_H,v_H$ 是 $[2k,4k]$ 及 $[n-4k,n-2k]$ 两条带每点等强 $H$ 的场。存在固定大常数 $C_0\ge1$，使 $H=C_0 h_*$ 时
$$
 \liminf_{r\to\infty} M^{-1}T(u_H,v_H)\ge c T/R^2 .                    \tag{4}
$$
为说明这里曲率的下界，记 $L_0,L_n$ 为两固定层，$A(U,V\mid W)=U^\mathsf T K_{U+V+W}V$。先按有限端场计算，再令其趋于无穷。用两标签相位单调性增场，拆开后用横向核随纵场下降，得
$$
 \begin{aligned}
 t_n(B_r)&\le T(L_0,v_H)+A(L_0,L_n\mid v_H)\\
 &\le T(u_H,v_H)+A(L_0,v_H\mid u_H)+A(L_0,L_n\mid v_H).
 \end{aligned}
$$
右端两个指定贯穿项正是[软带替代](casimir.md)式 (3) 后的两项。该文式 (4)–(6) 和侧壁比较给它们之和的上界
$$
 C M S\left[\left(\frac{\sqrt S}{n H}\right)^{2/3}+\frac nr\right]
 \le C' M(T/R^2)(C_0^{-2/3}+n/r).
$$
取 $C_0$ 足够大再取极限得到 (4)。还可直接在 $r\ge C n$ 的有限自由柱上使用，因平铺原来的 $B_R$ 可覆盖至少固定比例的面积。

## 保留大角读数

取 $s=\operatorname{arcosh}(H/h)$，$y=a+2s$，由 (3)–(4)，
$$
 c a^2 T/R^2\le\liminf_{r\to\infty} M^{-1}F(u_h,v_h;y).
$$
取轴向函数 $f(j)=(1-\operatorname{dist}(j,[2k,4k])/k)_+$，置
$f_r(x)=f(x_1)\mathbf1_{B_r}(x_\perp)$。在原来两组场上它分别为 $1,0$。由[纯虚偏移单调性](../lee/potential.md)，先在有限柱中扩图、补齐场 $h$，给角参数 $y f_r(x)$。由[正场开路上界 (1)](../lee/screen.md)，在全格极限得到
$$
 F(u_h,v_h;y)\le \frac{h^2}{2}
 \sum_{x,v}K_h(v)\big(\cosh(y[f_r(x+v)-f_r(x)])-1\big).
$$
左边取平稳柱可先在任意长的有限自由柱内比较，右边取全格极限后再令左边外侧时间趋于无穷。固定 $R,h,y$，对每个 $v$，关于 $x$ 的括号和除以 $M$ 至多为 $C R(\cosh y-1)$。送 $r\to\infty$ 后，横向边缘消失，剩下的轴向和至多
$C R[\cosh(y\min(1,C_1 |v_1|/R))-1]$。由 $\chi_h<\infty$ 可用控制收敛。合并得到
$$
 c a^2 T\le R^3 h^2 \sum_v K_h(v)
       [\cosh(y\min(1,C_1 |v_1|/R))-1].                               \tag{5}
$$
特别注意大位移项的最大角恰为 $a+2s$，这里没有再多乘一个几何常数。

## 分开慢谱

令 $u=C_1 y/R$。对 $E\ge 2u$ 的几何分量，记 $p=e^{-E}$，$\lambda=p/(1-p)^2$，$J$ 是双侧几何变量。去掉截断后有
$$
 \mathbb E[\cosh(u J)-1]
 =\frac{2p(\cosh u-1)}{(1-pe^u)(1-pe^{-u})}.
$$
先设 $u\le1$。两个分母因子均不小于 $(1-p)/2$，且 $\lambda\le E^{-2}$，故此项至多
$$
 C u^2\lambda\le C' y^2
 \frac{4\sin^2(1/(2R))\lambda}{1+4\sin^2(1/(2R))\lambda}
 =C' y^2\mathbb E[1-\cos(J/R)] .
$$
对其余分量只用 $e^y$，于是
$$
 c a^2 T\le C R^3 y^2 V_h(1/R)
   + R^3 h^2 e^{a+2s}\chi_h\,\pi_h\{E\le 2u\}.
$$
因 $e^s\le2H/h$，$R^3H^2=C_0^2 T/R$，$y\le C(a+L)$，若第一项不足左边一半，第二项就给出 (1) 的慢谱下界。

当 $u>1$，角均摊给 $T\le CR$，故 $h\le h_*\le C R^{-3/2}$。在 $\beta_\chi$ 由[横向削弱 (2)](../lee/transverse.md)与 Ward 恒等式，
$\chi_h=M(h)/h\ge c h^{-2/3}\ge c'R$，这里 $M(h)$ 是全格磁化。另一方面[正场横向红外界](../lee/goldstone.md#纵向下界的系数)与几何表示给
$$
 C\ge\widehat K_h(\pi,0,0)
 =\chi_h\int\left(\frac{1-e^{-E}}{1+e^{-E}}\right)^2\,d\pi_h(E)
 \ge c\,\chi_h\pi_h\{E>2\}.
$$
故质量至多 $2u$ 的部分承担至少 $cR$，足以推出 (1)。这一步具体使用了临界点。其余有限图比较不排除有序相。

## 还差什么

例如 $h=h_* R^{-\alpha}$，$\alpha>0$ 固定。过去的二择一中，慢谱分支在 $O(R^{-1+\alpha/2})$ 的窗内只给一个可能指数小的下界。现在只要 (1) 第一支在 $a=1$ 失效，在 $O_\alpha(\log R/R)$ 内就至少有 $cR$ 的磁化率。但这仍容许该窗只占总磁化率的一小部分。未证临界模型中这种谱权必与同尺度的快速部分矛盾，也未由 (1) 推出 $T$ 有界。
