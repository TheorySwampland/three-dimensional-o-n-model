# 混合场的 Gram 估计与磁化五次方上界

考虑三维最近邻铁磁单位圆自旋，取自由立方盒的热力学极限。指数中加入齐次纵向场 $h\ge0$。记
$$
 G(x)=\langle s_0\cdot s_x\rangle_{\beta,0},\qquad
 F(x)=\langle s_0\cdot s_x\rangle_{\beta,h},\qquad
 M=M_\beta(h)=\langle X_0\rangle_{\beta,h},\qquad
 X_r(\beta)=\sum_{|x|_\infty\le r}G(x).
$$
写 $P_\beta(h)$ 为单位体积从零场到 $h$ 的增压，$\Delta=F(e_1)-G(e_1)$。本文为研究推导，尚待复核。

## 结论

对每个 $0<\beta<\beta_m$，
$$
 \boxed{\quad
 \sum_{n\ge1}\left(\frac{M_\beta(2^{-n})^5}{2^{-n}}\right)^{1/2}<\infty,
 \qquad
 M_\beta(h)=o\!\left(\frac{h^{1/5}}{\log^{2/5}(1/h)}\right).
 \quad}                                                              \tag{1}
$$
若 $\beta_\chi<\beta_m$，则 (1) 包括磁化率端点 $\beta_\chi$。没有在 $\beta=\beta_m$ 直接得到 (1)，也不据此断言两阈值相同。

较精确地，给定正紧区间 $[a,b]\subset(0,\beta_m)$，小场下令 $r$ 为 $G(re_1)\le M^2$ 的首个正整数。则在整个区间上一致有
$$
 \boxed{\qquad
 \Delta\ge c_a M^4\frac{r}{X_r(\beta)} .
 \qquad}                                                           \tag{2}
$$
下界把温度响应与零场磁关联降到 $M^2$ 时的长度相连。证明无需假设零场的幂律、正场相关体积有界或协方差迹随场按矩阵序减小。

## 两个不同场的 Gram 矩阵

在任意有限铁磁 XY 图中，$C_h(k)$ 表示整数荷 $k$ 在场 $h$ 下的归一化 Fourier 矩，$C_0$ 表示零场读数。对总荷为零并且逐坐标模二相同的一组 $u$，有一族实向量
$$
 \langle v_u,v_v\rangle
   =C_h((u+v)/2)\,C_0((u-v)/2).                                    \tag{3}
$$
事实上，在[一份正场一份零场的双角展开](../lee/pressure.md#成对展开)中取
$$
 v_u(n,q)=\int e^{\mathrm i(q+u)\cdot\alpha}
              \prod_e\cos(\nabla_e\alpha)^{n_e}\,d\alpha .
$$
对非负整边数 $n$ 和整数向量 $q$ 的内积权为
$$
 (Z_hZ_0)^{-1}\prod_e\frac{(2J_e)^{n_e}}{n_e!}\prod_x I_{q_x}(h).
$$
$I_k$ 是 $e^{h\cos\theta}$ 的第 $k$ 个 Fourier 系数。用第二角 $\alpha'$ 写另一份积分，求和后令 $\theta=\alpha+\alpha'$、$\theta'=\alpha-\alpha'$，第一份得场 $h$，第二份为零场。插入的两荷正好是 (3) 中的一对整数向量。任何有限组向量的 Gram 半正定性可直接送自由极限。

固定 $i=0,j=e_1$，格点同时代表单位荷，$d=i-j$。令 $w=v_d-v_{-d},\ u_x=2x-i-j$。由 (3)，
$$
 \|w\|^2=2\Delta,\qquad
 \langle w,v_{u_x}\rangle=F(x-j)G(x-i)-F(x-i)G(x-j).
$$
并且
$$
 \begin{aligned}
 0\le \langle v_{u_x},v_{u_y}\rangle
  &= C_h(x+y-i-j)G(x-y)\\
  &\le [F(x-i)F(y-j)+F(x-j)F(y-i)]G(x-y).
 \end{aligned}                                                       \tag{4}
$$
最后一式把场接到共同鬼点后用[同号四腿配对](../switch/identity.md)，允许重复端点。这里 (4) 的最后一个因子用的是零场二点。

## 沿一束线求和

有
$$
 M^2\le F(x)\le M^2+G(x).
$$
事实上纵向截断与横向二点非负且均不超过零场单分量二点，见[正场响应](../lee/response.md#正场与分离源)。另外令 $g(t)=G(te_1)$。由[位置比较与单步下界](../infrared/scale.md)，
$$
 g(|x|_1)\le G(x)\le g(|x|_\infty),\qquad G(x+e_1)\ge c_a G(x),
$$
后式也可用[三角乘积](../infrared/charged.md)及单边正下界。取 $c_a\le1$。因为 $M_b(0+)=0$ 且 $M_\beta(h)\le M_b(h)$，小场时上述 $r$ 在 $[a,b]$ 上一致趋于无穷，存在性由零场无磁化保证。由[逐点的预测比较](../continuity/prediction.md#逐点的尺度比较)取固定充分大整数 $D$，使 $g(Dr)\le c_a g(r)/8$。

对 $z_1=0,\ |z|_1\le r/2$，令 $s(z)$ 是 $t\ge0$ 中首个满足 $G(te_1+z)\le M^2$ 的整数。由 $r$ 的定义与位置比较，$1\le s(z)\le r$ 且 $G(s(z)e_1+z)\ge c_a M^2$。在 $s(z)\le t\le Dr$ 上，零场二点随 $t$ 不增，所以正场二点在 $[M^2,2M^2]$。写 $U(x)=G(x)/F(x)$，则
$$
 U(s(z)e_1+z)\ge c_a/2,\qquad U(Dr e_1+z)\le c_a/8.
$$
取 $S$ 为这些直线上的 $x=te_1+z$，其中 $s(z)<t\le Dr$。对
$$
 V=\sum_{x\in S}\frac{v_{u_x}}{F(x)F(x-e_1)}
$$
有 $-\langle w,V\rangle\ge c r^2$。每条线恰好望远镜为首尾两个 $U$ 之差，不要求比值本身单调。另一方面 (4) 给
$$
 \|V\|^2\le C M^{-4}\sum_{x,y\in S}G(x-y)
          \le C M^{-4} r^3 X_r(\beta).
$$
最后用 $S$ 的直径为 $O_D(r)$，且对固定 $D'$ 有 $X_{D'r}\le C_{D'}X_r$，由位置比较或滑动界即可。Cauchy–Schwarz 证明 (2)。

## 先积分再选尺度

写 $d_k=2^{-2k}X_{2^k}(b)$。由[滑动红外界](../infrared/sharpness/extension.md)与[内壳和](../os/temperature.md)，
$$
 \sum_k d_k<\infty,\qquad d_l\le C d_k\quad(l\ge k).
$$
于是当 $r\ge 2^k$，上一节 $g(r)\ge c_a M^2$ 与轴向上界给
$$
 X_r(\beta)\le C d_k r^2,\qquad r\le C_a d_k/M^2 .
$$
代入 (2)，得到 $\Delta\ge c_a M^6/d_k^2$。先只取 $k=0$。由[压强的温度积分](../lee/pressure.md#压强预算)，$P_s(h)$ 在 $s\in[a,b]$ 上绝对连续，几乎处处有
$$
 \partial_s P_s(h)=3\Delta_s(h)\ge c_a (P_s(h)/h)^6.
$$
这里 $hM_s(h)/2\le P_s(h)\le hM_s(h)$，因为 $M_s(h)$ 递增且 $M_s(h)/h$ 不增。对 $-P_s(h)^{-5}$ 积分，在每个 $a\le s\le b'<b$ 上得到 $M_s(h)\le C_{a,b,b'} h^{1/5}$。

现固定 $\beta_\chi\le a<b'<b<\beta_m$。在 $[a,b']$ 上，首次越界给 $g(r)\ge c_b r^{-2}$，故按 $g(r)\le M^2$ 有 $r\ge c_b/M\ge c h^{-1/5}$。于是对 $h=2^{-n}$ 取 $k=\lfloor n/6\rfloor$，在整个 $[a,b']$ 上都可用刚才保留 $d_k$ 的下界。再对 $-P_s(h)^{-5}$ 从 $a$ 积分到 $b'$，得
$$
 M_a(2^{-n})^5\le C_{a,b,b'} 2^{-n} d_{\lfloor n/6\rfloor}^2 .         \tag{5}
$$
由于 $k d_k\to0$，这给 (1) 的两条结论，非二进场用单调性填补。若 $0<\beta<\beta_\chi$，有限零场磁化率与横向响应给 $M_\beta(h)=O_\beta(h)$，所以 (1) 亦成立。

## 有幂次输入时

若某个 $s\in(\beta,\beta_m)$ 满足 $G_s(x)\le C(1+|x|)^{-p}$，其中 $1\le p<3$，则在 $[\beta,s]$ 一致有 $X_r\lesssim r^{3-p}$，$r\lesssim M^{-2/p}$。当 $p\le2$，由 (2) 得 $\Delta\gtrsim M^{2+4/p}$，相同的压强积分给
$$
 M_\beta(h)\lesssim h^{p/(p+4)}.                                    \tag{6}
$$
特别地，$1<p\le3/2$ 时这个上界严格强于五次方关系。它仍允许中间相。举例而言，若 $G_s$ 在整个候选带的轴向幂指数恒为 $p$，盒涨落给出的场下界对应 $\delta\ge6/p-1$，而 (6) 只给 $\delta\le 1+4/p$，两界在 $p>1$ 时有间隔。这里 $M(h)=h^{1/\delta+o(1)}$，盒涨落下界可直接将正场限制到同点积的一个盒子，用四阶 Wick 上界后在场强约 $[R^3 X_R]^{-1/2}$ 处读取响应。
