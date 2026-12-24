# 易轴量趋于零时的横向和

研究推导，待复核。取三维最近邻铁磁 XY，自旋写成 $(X_i,Y_i)$，边上为 $s(X_iX_j+Y_iY_j)$，单点项为 $uX_i^2+hX_i$，$0<u\le1$，$0\le h\le1$。记 $m(s,u,h)$ 为自由极限纵向均值，$m(s,u)=m(s,u,0+)$。对固定 $u$，$m(s,u)$ 等于平移不变 Gibbs 态中的最大纵向均值。确实有限盒中心处均值随扩盒递增，故自由极限均值等于盒平均均值的极限。对 $h$ 积分后取零点右导数，再用[压强与最大均值的对应](../axis/comparison.md#斜向有序)即可。

## 含零场二点因子的指数界

写 $K_{s,u,h}(x)=\langle Y_0Y_x\rangle$，允许 $h=0+$。极限存在，因为给定振幅 $|X|$ 后两组符号为独立铁磁 Ising，自由盒的 $X$ 单项式均值由 Ginibre 随扩盒及加场递增，而 $Y_0Y_x$ 可写为 $X_0X_x-\cos(\theta_0+\theta_x)$，两项均有极限。记 $g_s(n)$ 为 $u=h=0$ 全格轴向点积。对 $s\in[a,b]\subset(0,\infty)$，有
$$
 \boxed{\quad
 0\le K_{s,u,h}(x)
    \le \tfrac12 e^{-cu|x|_\infty/2}\,
                  g_s(2\lfloor |x|_\infty/4\rfloor) .
 \quad}                                                           \tag{1}
$$
其中 $c>0$ 不依赖于 $s,u,h$。

确实在有限图上，给定振幅 $|X|$ 的 $Y_0Y_x$ 条件均值非负递减。由[振幅 FKG](../axis/comparison.md#两次投影)，加 $u$ 和 $h$ 均使 $Y$ 二点不增。先在横截面有限的自由无限长柱上取时间转移，时间为 $|x|_\infty$ 对应的轴向。转移算子除以首值后是正自伴压缩，正性由跨层键的幂级数展开得到，场及层内作用各分一半在核的左右两端。首向量 $\psi$ 正且唯一。由[弱轴全矩界](../axis/transverse.md#有限图)，每个截面点 $i$ 上的向量 $Y_i\psi$ 有 $n$ 步自内积至多 $C e^{-cun}$，故其谱支撑在 $[0,e^{-cu}]$。令 $r=|x|_\infty$，在左右各保留 $\lfloor r/4\rfloor$ 步，中间用该支撑的算子范数。两端向量的平方范数由上面的振幅比较及各向同性模型的增边单调性，至多为 $g_s(2\lfloor r/4\rfloor)/2$。按自由穷竭送横截面至全平面，得到 (1)。

## 易轴参数上的可积性

现在固定 $0<a<b<\beta_c$，取
$$
 d_j=2^{-2j}\sum_{x\in[-2^j,2^j]^3\cap\mathbb Z^3} G_b(x),\qquad
 H_k=d_{\lfloor k/2\rfloor}+2^{-k/2},
$$
其中 $G_b$ 仍为零场各向同性点积。由[内壳和与滑动界](../../../ising-to-o-n/work/os/temperature.md#结论)，$\sum H_k<\infty$，$kH_k\to0$，且 $d_l\le C d_j$ 对所有 $l\ge j$ 成立。设
$$
 \chi_Y=\sum_x K_{s,u,h}(x),\qquad
 B_Y=\sum_x K_{s,u,h}(x)^2 .
$$
在 $2^{-k-1}<u\le2^{-k}$ 上有一致界
$$
                \chi_Y\le C 2^{2k}H_k,\qquad
                B_Y\le C 2^k H_k^2+C 2^{k/2}.                     \tag{2}
$$
事实上对 $r\ge C_0 2^{k/2}$，(1) 右边至多 $C H_k e^{-cur/2}/r$。对较小的 $r$ 则用 $C/(1+r)$。分开求和即得 (2)。于是
$$
 \boxed{\qquad
   \int_0^1 u\chi_Y\,du
        +\int_0^1 (1+|\log u|) B_Y\,du\le C_{a,b}.
 \qquad}                                                          \tag{3}
$$
第二项用 $\sum k H_k^2<\infty$。这里两项均可先对 $s,h$ 取上确界。若再知 $g_b(r)\le C(1+r)^{-p}$，$1<p<3/2$，则直接由 (1) 有 $\chi_Y\lesssim u^{p-3}$，$B_Y\lesssim u^{2p-3}$。

## 与纵向响应的量级比较

以下假定 $\beta_\chi<a<b<\beta_c$。由[单向增键定理](../disorder/axis.md)及各向同性模型的[小场上界](../../../ising-to-o-n/work/xy-threshold/field.md#结论)，
$$
                   c u\le m(s,u)\le C u^{1/6}.                    \tag{4}
$$
下界常数可在 $a$ 取，由 Ginibre 沿 $s$ 推广。[双层增压界](tilt.md#结论)将右边改进到 $o(u^{1/4}/\sqrt{\log(1/u)})$。这里的较粗上界仅用压强 $p$ 的割线
$$
 m(s,u)\le \frac{p(s,u,h)-p(s,u,0)}h
         \le m(s,0,h)+\frac{u}{h},
$$
取 $h=u^{5/6}$ 即可。另一方面有横向 Ward 关系
$$
         m(s,u)=2u\sum_x\langle Y_0X_xY_x\rangle_{s,u,0+},
       \qquad \chi_Y(s,u,0+)\ge (2u)^{-1}.                        \tag{5}
$$
确实有限盒在所有角同时转动时对 $Y_0$ 分部积分，另有一项 $h\sum_x K_{s,u,h}(x)$。按振幅条件化，$\langle Y_0X_xY_x\rangle$ 为非负递减的横向条件二点与非负递增的纵向条件均值在振幅律下的乘积平均，由 FKG 至多为 $K_{s,u,h}(x)\langle X_x\rangle$。因弱轴指数界，此处可先送体积再送 $h\downarrow0$。局部矩存在亦可用 $Y_0 X_x Y_x=(\cos(2\theta_x-\theta_0)-\cos(2\theta_x+\theta_0))/4$。

记 $L(s,u)=\log m(s,u)$，其两个偏导先按单调函数的正测度理解。由 (4) 得
$$
 \int_{(a,b)}d_s L(s,u)\le C(1+|\log u|),\qquad
 \int_{(t,1)}d_u L(s,u)\ge \tfrac16|\log t|-C.                   \tag{6}
$$
令 $D=ds\,du+du\,d_s L(s,u)$，$E=ds\,d_u L(s,u)$。结合 (2) 有
$$
 \int_{(a,b)\times(0,1)} (1+B_Y)\,dD<\infty.
$$
这里可将 $B_Y$ 换为 (2) 的统一上界，因而在 $s$ 向导数的奇异部分也没有取值问题。由此可见，若能证明 $E\le C(1+B_Y)D$，就排除了候选开区间。另一个充分条件只要求对所有 $k$ 在 $I_k=(a,b)\times[2^{-k-1},2^{-k})$ 上有
$$
                   E(I_k)^2\le C D(I_k)\int_{I_k}\chi_Y\,ds\,du.   \tag{7}
$$
确实右边至多 $C(1+k)H_k=o(1)$，对 $k$ 求和与 (6) 冲突。这里的两个纵横响应比较均未证。特别地，(5) 使用 $Y_0X_xY_x$ 的带符号响应，不能由 $\chi_Y$ 的上界直接估出 $d_sL$ 的下界。
