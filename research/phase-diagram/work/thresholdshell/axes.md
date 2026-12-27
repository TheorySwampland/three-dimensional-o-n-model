# 有序横向桥在单条键上的正负分量

研究推导，待复核。沿用[离开两端的真实热响应](interior.md)的三维最近邻球面图、正场 $h=R^{-2}$、场轴 $T$、一根横轴 $Y$、横向核 $K$ 和实际边 $e=(z,z+\mathbf e_v)$。固定有序 $\beta$ 及任意固定有限 $N\ge2$，写
$$
   b=\nu_T(T_0 T_{\mathbf e_1}-Y_0Y_{\mathbf e_1})>0,\qquad
   b_e^X(y)=\frac{\operatorname{Cov}_h(Y_0Y_y,X_zX_{z+\mathbf e_v})}{K(y)} .
$$
这里 $X$ 取正交标架中的任一轴，标架包含 $T,Y$。$b$ 的严格正性见[局部读数的应用](../thermal/reading.md)所用同号荷搬运。令 $y=n\mathbf e_1$，$n,|z|,|z-y|$ 均在 $[cR,CR]$。不要求 $z$ 离开两端间的线段。

## 结论

有绝对 $\sigma>0$，可取 $1/50$，使
$$
 \boxed{\begin{aligned}
 b_e^X(y)&=\frac{2b}{m^2}
       (\mathbf1_{X=Y}-\mathbf1_{X=T})
                 \frac{K(z)K(y-z)}{K(y)}+O_\beta(R^{-1-\sigma}),\\
 \left|\sum_X b_e^X(y)\right|
       &\le C_{\beta,\epsilon} R^{-5/2+\epsilon}.
 \end{aligned}}                                                     \tag{1}
$$
所以在每个这样的实际位置，单独对 $Y$ 方向的键系数求横向桥导数时严格为正，单独对纵轴系数求导时严格为负，量级均为 $R^{-1}$。增加所有横轴的和与增加纵轴的效果之比为 $-1+O_{\beta,\epsilon}(R^{-3/2+\epsilon})$。此处不冻结振幅表，导数用实际自旋律。第二式直接用[扣两臂 (1)](interior.md)及 $c_e$ 的可和点态上界。它比第一式的余项更小。

## 三处平滑

取三个位置 $0,y,z$。下文每组读数分别作宽 $t=\lfloor R^{49/50}\rfloor$ 的[高阶空间平均](interior.md#用正转移去掉平均)，各组质量一、绝对和有常数上界，点权模至多 $C t^{-3}$，点位移动至多 $C t$。沿两端连线的第一坐标，至多有一个端点不能单独与另两组分开。$z$ 总能与两端分开，因为若第一坐标与某端接近，就有一枚横坐标与两端都相隔 $c'R$。按[坐标转移及切向谱锥](interior.md#用正转移去掉平均)，选能分开的两组作三个坐标的差分，它们各有 $O_l(R^{-l})$ 的 $l$ 阶同向差分。剩下一组的移动等于另两组同时反向移动。令 $A,B$ 为另两组沿指定方向的反向平移，则
$$
            (AB-I)^{2l}=\big((A-I)B+(B-I)\big)^{2l}.
$$
每项至少一组作 $l$ 阶差分，其余差分直接展开，位置只移动固定格步。以上间隙在 $O(t)$ 平移范围内保持。由此可用充分高的固定阶平均，在乘积均值及相应的协方差中，每次去平均误差均为 $O(R^{-10})$。

## 用一份平方替换实际边

写 $\zeta$ 为横向向量，$a_h=\mu_h(T_0^2-Y_0^2)$，$b_h=\mu_h(T_0T_{\mathbf e_v}-Y_0Y_{\mathbf e_v})$。在 $X$ 横向时取矩阵 $H=2b_h XX^{\mathsf T}$，$X=T$ 时取 $H=-2 b_h I$。$X_zX_{z+\mathbf e_v}$ 的共同转动均值在北极的一阶偏导为零，球面二阶矩阵是 $H$。因此在第三组取平均后，用
$$
                \frac1{2 a_h}\zeta_z^{\mathsf T}H\zeta_z
$$
替换实际键读数，中心化二阶范数的误差至多 $C t^{-3/2}\sqrt{\log(2t)}$。这是[两阶转动相消 (1)](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/rotation.md)，且 $a_h$ 在小场离开零。两枚平均的 $Y$ 各有四阶范数 $O(t^{-1/2})$。

取二次幂 $l\asymp R^{43/50}$，第三组的带号权记作 $f_i$。按[局部读数二次式 (2)](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/hessian.md)，将刚才的平均量再换为
$$
       \frac1{M^2}\sum_B\sum_{i\in B} f_i
            \overline\zeta_B^{\mathsf T}H
                     (\zeta_i-\tfrac12\overline\zeta_B),             \tag{2}
$$
$B$ 为边长 $l$ 的块，横线为块均值。中心化二阶范数的误差为 $O(t^{-1}(\sqrt{l/t}+\sqrt t/l))$。两次误差在配两枚 $Y$ 后均为 $O(R^{-2-1/50})$。式 (2) 可写成至多常数总绝对权乘若干对横向小窗，每个小窗支在边长 $O(l)$ 的块内、密度至多 $C l^{-3}$。确实逐块提出 $(l/t)^3$，所用块至多 $C(t/l)^3$。

## 去四阶连通项

两枚 $t$ 窗和两枚 $l$ 窗的四阶连通项至多
$$
                C R^{9}t^{-6}l^{-6}=O(R^{-2-1/25}).
$$
确实把各窗的 $t^{-3},l^{-3}$ 提出，其余四组表模有界、并集有 $O(R^3)$ 个点。由[锥管内的紧支场估计 (3)](../../../ising-to-o-n/work/continuity/weak-profile.md)，在固定小复多圆盘内
$$
 R^{-1}\log\mu_h\exp\left\{h\sum_{j=1}^4 u_j
                      \sum_i g_{j,i}\zeta_i^{\alpha_j}\right\}
$$
一致有界。四次 Cauchy 后付 $Rh^{-4}=R^9$，也见[两组二次乘积的证明](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/tail.md)。这给出所需的定量高斯替换，不假设任意增长支撑上的未定量极限。

最后在 (2) 与两枚外腿的配对中，内部自配由中心化消去。两条跨腿分别给 $K(z),K(y-z)$，位移 $O(t)$ 时误差相对量为 $O(t/R+R^{-1/2})$，见[横向位置核 (1)](../thermal/endpoint.md#终点)。两次交换消去 (2) 的半数扣除，留下 $H_{YY}K(z)K(y-z)/M^2$。由[固定窗撤场 (1)](../thermal/restriction.md#结论)将 $b_h,M$ 换为 $b,m$，再除 $K(y)\asymp R^{-1}$ 即得 (1)。第一式单独不能确定各轴相加后的符号。
