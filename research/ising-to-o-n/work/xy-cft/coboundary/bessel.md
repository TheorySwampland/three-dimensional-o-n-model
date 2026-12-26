# 只有复返指数时截锥谱窗中的 Bessel 向量

**研究推导，待复核。** 在三维最近邻自由 XY 的 $\beta_\chi$ 取[两端严格指数的非高斯复返场](../../non-gaussianity/recurrence/strict.md)。不要求纯幂二点，不预设 $\beta_\chi$ 和有序起点相等。令两端的盒质量共同指数为 $p_*\in(1,2)$，
$$
            2\Delta=3-p_*,\qquad \alpha=2\Delta-1\in(0,1).
$$
本页只用单分量二点的正频谱及截锥中确实存在的局部磁窗。

## 共同谱

仍用 $u=t+x_1,\ v=t-x_1,\ y=x_2$，楔形 $W=\{u>0,v<0\}$，截锥
$$
             F=\{0<u<1,\quad v<-y^2/(1-u)\}.
$$
由[时间轴谱](../modular/axis.md#时间轴谱)和标量 Källén–Lehmann 表示，一次空间为
$$
   L^2(dp/p)\otimes L^2(dk)\otimes\mathcal K,\qquad
   \mathcal K=L^2(\mathbb R_+,d\rho(m)),\quad
     q=\frac{m^2+k^2}{4p},\qquad p>0 .
$$
点 $(u,v,y_0)$ 的正频指数为 $\exp(iq u+ip v+ik y_0)$，正常数收入 $\rho$。这里 $\rho$ 取质量而非质量平方的坐标，有
$$
              \rho([0,M])= M^{\alpha+o(1)}
                               \qquad (M\downarrow0,\ M\uparrow\infty).
                                                                         \tag{1}
$$
特别地，零质量无原子。聚簇排除零动量真空原子。

[截锥的共同谱](order.md)的 (1)–(5) 仍成立。该文的证明对二点只用上述正频分解、楔形的几何模作用和非空开集的复循环性，未用 $m$ 测度的具体密度。记全词正生成元为 $Q=P_v(Y^2+Z)$，在一次空间上 $P_v=p,\ Y=-i\partial_k$，将 $Z$ 的下半轴谱投影压缩所得的质量算子记为 $M([0,r])$。以下定义
$$
       \mathcal K_r=\ker(1-M([0,r]))\subset\mathcal K,\qquad r\ge0 .
$$
它递增。任意一次向量若在质量方向上只取 $\mathcal K_r$ 中的值，则嵌入全空间后实际落在 $Z\le r$ 内，因为压缩的是正交投影。

## 支撑结论

记 $J_0$ 为零阶第一类 Bessel 函数。则
$$
                m\longmapsto J_0(m\sqrt w)\ \in\ \mathcal K_r
                                 \qquad(0<w\le r).                    \tag{2}
$$
这里只用 $E(F)$ 包含一次实磁窗，不必识别任何对偶区域的代数。首先，由 $|J_0(z)|^2\lesssim(1+z)^{-1}$ 于 $z\ge0$ 成立和 (1)，只要 $0<\epsilon<\min(\alpha,1-\alpha)$，
$$
     \|J_0(m\sqrt w)\|_{\mathcal K}\le
        C_\epsilon\left(w^{-(\alpha+\epsilon)/4}
                        +w^{-(\alpha-\epsilon)/4}\right).             \tag{3}
$$
可在 $m=w^{-1/2}$ 处分割后逐档求和。向量对 $w>0$ 连续，且范数在零点附近可积。所用 Bessel 界也可对圆周指数积分在相位的两处驻点附近取宽度 $z^{-1/2}$，余处一次分部积分得到。

对支在 $F$ 的一次实磁窗 $\eta$，其[实半轴变换](real.md)满足
$$
            \mathscr R\eta(s,y,\cdot)\in\mathcal K_r
                       \quad\text{几乎处处于 }s-y^2<r .             \tag{4}
$$
事实上该变换为满实等距，楔形在此表示下是半轴实支撑；其证明中楔形只作用于 $p,k$。全词实投影平方是
$$
       \int_{s>y^2}\!
           \langle\mathscr R\eta(s,y,\cdot),
             M([0,s-y^2])\mathscr R\eta(s,y,\cdot)\rangle_{\mathcal K}
                \,ds\,dy .
$$
它等于 $\|\eta\|^2$。由正收缩性、单调性和变换的等距性得 (4)。

## 一枚内点的半轴变换

对一枚内点 $(u,v,y_0)$，令
$$
                         A=s+v-(y-y_0)^2/u .
$$
其变换是以下 $\mathcal K$ 值分布，$c>0$ 为固定常数，
$$
        c\,u^{-1/2}\partial_s
              \big[\mathbf1_{A>0}J_0(m\sqrt{uA})\big].                \tag{5}
$$
证明中先把质量限制在紧段。对 $k$ 作 Fresnel 积分，得到
$$
     \int_{\mathbb R}e^{iu k^2/(4p)+ik(y_0-y)}dk
          =e^{i\pi/4}(4\pi p/u)^{1/2} e^{-ip(y-y_0)^2/u}.
$$
相位恰与实变换中的 $e^{-i\pi/4}$ 抵消，$p^{1/2}$ 也抵消。对余下的正半轴振荡积分取实部，相当于加上负半轴后除二。用
$$
   \int_0^\infty e^{-zA}J_0(m\sqrt{uA})dA
                     =z^{-1}e^{-um^2/(4z)}\qquad (\Re z>0)
$$
即得 (5)。这里 Laplace 式先用幂级数再解析延拓，乘 $z$ 后取 $z\to ip$ 的右边值，模至多一，极限为 $e^{ium^2/(4p)}$。这也核对了分布导数在 $A=0$ 的处理。

在内点的任意紧邻域内，(3) 给 (5) 的原函数局部一致可积，且在局部 $L^1(ds\,dy;\mathcal K)$ 中随内点连续。可先按 $A$ 的小正值截去一条薄带，用 (3) 控制其误差，余处直接用连续性。因此将 (5) 先在内点变量上用实光滑窗涂抹，再放开质量限制，恰给 (4) 所用的全变换。左边由等距性过极限，右边由上述局部可积性过极限。

将实窗缩至所选内点，(4) 说明在 $s-y^2<r$ 中，(5) 投到 $\mathcal K_r^\perp$ 后为零。原函数对 $s$ 必为常数，且在足够负的 $s$ 上为零。在 $A>0$ 用连续性，得原函数在该开集内逐点属于 $\mathcal K_r$。取 $y=y_0=0$，任意 $0<w<r$ 先取 $0<u<1$ 充分靠近一，再取 $v<0$ 充分靠近零，使 $s=w/u-v<r$。这给 $uA=w$，最后用连续性得 (2)。
