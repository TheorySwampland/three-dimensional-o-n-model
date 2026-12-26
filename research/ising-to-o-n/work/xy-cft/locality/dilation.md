# 整段体磁窗的时间伸缩与局部转角响应

**条件定理，研究推导待复核。** 取[面磁窗检验](angular.md)的三维临界自由 XY、标准柱曲率假设及同一组正下密度尺度 $L$。取固定个光滑紧支实向量窗 $f_i(s,x)$，其中 $s$ 在 $(0,\infty)$，$x\in\mathbb R^2$。要求其时间积分
$$
                    \bar f_i(x)=\int f_i(s,x)\,ds
$$
线性独立。以 $X_j$ 表实整层，写
$$
   U_{i,L}(s,X_j)=(L X_L^{\rm vol})^{-1/2}
                       \sum_z f_i(s,z/L)\cdot s_{(j,z)}
$$
其中 $X_L^{\rm vol}$ 是[磁纪录](../../ward/density.md#磁纪录)的三维二点盒和。取
$$
    V_{i,L}(r)=L^{-1}\sum_{k\ge1} U_{i,L}(k/L,X_{\lfloor r k\rfloor}),
       \qquad
    R_L(r)=E[h(V_L(r))\mid X_0],\qquad r>0 .
$$
$r=1$ 即普通体积磁窗。$h$ 为实非恒定、模至多一的函数，允许光滑紧支函数或任意满足
$$
     h(v)=\int e^{i\lambda\cdot v}\,d\mu(\lambda),\qquad
                 \int(1+|\lambda|)\,d|\mu|(\lambda)<\infty
$$
的有限测度表示。

存在固定形状的面内磁窗 $0\le G\le1$ 和局部角速度 $\phi_z=\xi(z/L)$，使任意 $0<a<b<\infty$ 下，有 $C,\lambda_0>0$ 满足
$$
   \boxed{\quad
       \big|\{r\in[a,b]: |E[G D_\phi R_L(r)]|\le u\}\big|
                           \le C(u+L^{-1/20})^{\lambda_0}
                         \quad (0<u<1).
    \quad}                                                          \tag{1}
$$
因此几乎每个固定 $r$ 在这些尺度上均有[逐次报告的秩下界](placement.md#逐次观察的秩)，与有限张平面读数有相同的下幂次。这里不能从几乎处处直接指定 $r=1$。

## 所有时间槽使用一条随机时钟

记 $H_z=e^{z(P-1)}$，$P$ 为实际正转移。取 $K=\lceil CL\rceil$ 使各窗的时间支撑包含在 $(0,K/L)$，以 $M_k$ 表时间零层的乘子
$$
      M_k(X)=\exp\big(i L^{-1}\lambda\cdot U_L(k/L,X)\big) .
$$
沿用[复时间四阶收缩](propagation.md#复时间的四阶控制)的同一扇区，置
$$
        Q_L(z;\lambda)=H_z M_1 H_z M_2\cdots H_z M_K\,1 ,
           \qquad Q_L(z)=\int Q_L(z;\lambda)\,d\mu(\lambda).
$$
这里有 $O(L)$ 次传播，因每一步的四阶范数不超过一，仍有 $\|Q_L(z;\lambda)\|_4\le1$。对实 $r\ge0$，令 $(N_k)$ 为 $N_0=0$、独立 Poisson 增量且每步均值 $r$ 的时钟，独立于自旋。$Q_L(r)$ 正是先以 $X_{N_k}$ 代替所有 $X_{\lfloor r k\rfloor}$，再给定 $X_0$ 的预测。这条共同的时钟不要求逐个短间隙有良好的算子范数逼近。

由[好尺度上的单磁窗差分](../../ward/density.md#单层接触)，对 $s=k/L$ 一致有
$$
       \|U_L(s,X_j)-U_L(s,X_0)\|_2\le C (j/L)^{1/8}
                          \qquad(j\ge0),
$$
$j>L$ 用单窗二阶矩即可。于是对实 $r\in[0,b]$，以三角不等式逐层估计，使用 $E|N_k-r k|^2=r k$ 及 $h$ 的有界一阶导数得到
$$
          \|Q_L(r)-R_L(r)\|_2
                  \le C_b L^{-1/16}.                                \tag{2}
$$
设 $\bar U$ 为只用时间零的 $\bar f_i$ 所给的平面读数。同样直接比较 $X_{\lfloor rk\rfloor}$ 与 $X_0$ 及 Riemann 和，得
$$
          \|R_L(r)-h(\bar U)\|_2\le C(r^{1/8}+L^{-1}).               \tag{3}
$$

## 一致的解析估计和实下界

按[面内检验](angular.md#乘上一枚面内检验)对 $h(\bar U)$ 选择 $G,\phi$，令 $D=D_\phi$、$S$ 为真实得分，取
$$
                     f_L(z)=-E[(D G+G S)Q_L(z)] .
$$
则 $f_L$ 在固定扇区内一致有界且全纯。确实，由[四阶收缩及差分乘积](propagation.md#角响应的正规族)，每次乘以 $M_k$ 所增加的 $\mathcal N_j$ 至多为
$$
       \|M_k(X_j)-M_k(X_0)\|_4
            \le C L^{-1}|\lambda|(j/L)^{3/64}
                               \qquad(1\le j\le L) .
$$
这里把单窗差分的二阶界与单窗十阶矩界插值，四阶范数中二阶界的权为 $3/8$，故得到 $3/64$。求和并对 $\mu$ 积分，得
$$
                \mathcal N_j(G Q_L(z))\le C(j/L)^{3/64}.
$$
由于 $3/64>1/32$，对 $S$ 作[得分分尺度配对](angular.md#得分分尺度配对)仍然一致有界。全纯性由各阶有限乘积的全纯性和在 $\lambda$ 上的可积上盖得到。

对真实时刻的 $R_L(r)$ 也有同一差分界，因为只须将各次 $H_z$ 换成非负整数次的 $P$，包括零次。由 (3)，令 $W=G(R_L(r)-h(\bar U))$，有
$$
          \|(1-P^j)W\|_2\le C\min\{(j/L)^{3/64},
                                                   r^{1/8}+L^{-1}\}.
$$
故 $\lim_{d\downarrow0}\limsup_L\sup_{0\le r\le d}|E[S W]|=0$。确实分尺度求和中的 $j\le\delta L$ 部分至多 $C\delta^{1/64}+o(1)$，余下固定多项直接用 (3)。与 $D G$ 的配对由 (3) 直接处理。因此对固定充分小的 $r_0>0$，$E[G D R_L(r_0)]$ 有固定正下界。

由 (2) 及 $\|S\|_2\le C\sqrt{\log(2L)}$，任意实紧区间上 $f_L(r)$ 与 $E[G D R_L(r)]$ 相差 $O_b(L^{-1/20})$。故正规族在 $r_0$ 的正下界保留，按[小值集估计](propagation.md#实轴上的小值集)得 (1)。

对固定正 $r$ 也可将 $V_{i,L}(r)$ 换成通常的光滑体窗格点和
$$
         (L^3 X_L^{\rm vol})^{-1/2}
           \sum_{j,z} r^{-1} f_i(j/(Lr),z/L)\cdot s_{(j,z)} .
$$
事实上将 $k/L$ 和 $j/(Lr)$ 两个网格的和都与
$\int U_{i,L}(s,X_{\lfloor L r s\rfloor})\,ds$ 比较，窗变化花 $O_{a,b}(L^{-1})$，层数至多相差 $O_b(1)$，故二阶误差 $O_{a,b}(L^{-1/8})$。同一得分配对保留 (1)。
