# 一枚 Laplace 预测乘镜面磁多项式的体积表示

**研究推导，待复核。** 采用[预测乘积](product.md)的三维最近邻、固定有限整数 $N\ge2$、[偶周期磁化率端点](../../continuity/endpoint.md)的平移不变零场和实磁单位。在[相对四阶修正](../plateau/self.md)的假设下，给一枚 Laplace 磁腿乘在真镜面上的任意光滑磁多项式，在四阶亏损单位下仍可换成普通体积窗。这里使用最近邻 Markov 性，镜面必须是格点坐标整面。

## 一个只用普通体积窗的方差式

先固定 $R=2^j$，记 $m=\nabla M_j/M_j$。给定一张整面 $\Pi$ 上全部真实自旋的条件均值记为帽。取同一开侧内的实读数
$$
               D=X(f),\qquad U=\widehat D,\qquad
               T=\sqrt{R/M_j}\sum_i w_i s_i^c ,
$$
其中 $D$ 是[单枚 Laplace 窗](trace.md#结论)，$T$ 为普通体积窗，颜色 $c$ 任意，允许贴近镜面。写 $b$ 为 $T$ 的[线性镜面读数](product.md#镜面上的线性读数)，$r=T-b$。记 $\Theta$ 为镜射。冒号按所用格点的真实二点作高斯 Wick 扣项，$V$ 表格点二点，$\kappa$ 表四阶累积量。无需 W，有
$$
 \boxed{\qquad
         \left\|\widehat{{:}D r{:}}\right\|_2^2
                = \kappa(D,\Theta D,T,\Theta T-T)
                                      +O(m^{1+\sigma})
      \qquad}                                                       \tag{1}
$$
其中 $\sigma>0$ 固定。左侧还可将 $\widehat{{:}D r{:}}$ 换为
$\widehat{{:}D T{:}}-bU$。这特别给出右侧体积累积量的单边下界。

记
$$
        A=\widehat{{:}D T{:}},\qquad C=\widehat{{:}D T^2{:}},
        \qquad h=V(T,T)-V(r,r),\qquad d=V(D,b).
$$
对原体积窗，[乘积 (5)](product.md#余项的三次及以上)给 $A,C$ 二阶范数 $O(\sqrt m)$。而 $d=O(m)$ 且 $h=V(T,\Theta T)+O(m)$，因为换 $T$ 为 $b$ 时对侧的二点只差 $O(m)$，包括对侧读数也在镜面的情形。由该页 (4) 及直接展开，
$$
    C-2 b A+b^2 U+2d\widehat r+h U
              =\widehat{{:}D r^2{:}}
              =O_{L^2}(m^{3/4-\epsilon}) .
$$
于是取内积于 $U$ 后
$$
        \|A-b U\|_2^2
             =\|A\|_2^2-\mathbb E[CU]-h\mathbb E U^2
                              +O(m^{5/4-\epsilon}).
$$
在右侧把两份预测的内积换成物理反射内积，得
$$
 \begin{aligned}
      \|A\|_2^2
           &=\kappa(D,\Theta D,T,\Theta T)
               +V(D,\Theta D)V(T,\Theta T)+O(m^2),\\
      \mathbb E[CU]&=\kappa(D,\Theta D,T,T).
 \end{aligned}
$$
这给出 (1)，可取 $\sigma=1/8$。注意 $A-b U=\widehat{{:}D r{:}}-d$。从 $R=2^j$ 换成 $2^j\le t<2^{j+1}$、所有格子取 $t$ 的单位而保留 $M_j,m$ 时，证明逐字适用。

## 指定镜面测试

现在镜面为 $x_1=0$，给定实光滑紧支二维窗 $\beta$，在 $t$ 的单位下取
$$
              b=\frac{1}{\sqrt{M_j}\,t^{3/2}}
                       \sum_{i_1=0}\beta(i'/t)s_i^c .
$$
选实光滑 $\chi$ 在 $[0,\infty)$ 靠近零时为 $\chi(s)=s$，支在第一轴上一小段 $[0,a]$。将
$$
           \psi(x)=\chi(x_1)\beta(x')\mathbf1_{\{x_1>0\}}
$$
作零延拓，取
$$
              T=b+\frac1{\sqrt{M_j}\,t^{1/2}}
                            \sum_i (L[\psi(\cdot/t)])(i)\,s_i^c .
$$
这里 $L=-\Delta_{\rm lat}$，当 $t$ 足够大时，镜面项精确抵消。$T$ 只在正侧，体积母窗一致逼近
$$
                p(x)=-\big(\chi''(x_1)\beta(x')
                      +\chi(x_1)\Delta'\beta(x')\big)
                                               \mathbf1_{\{x_1>0\}} .
$$
$p$ 是连续紧支窗。$b$ 正好是 $T$ 的线性镜面读数，因为把 $L$ 移到每一份以镜面为边界的调和延拓，$\psi$ 在面上为零。连续上记 $P(x)=(4\pi|x|)^{-1}$，则
$$
              P*p=P*(\delta_{\{x_1=0\}}\beta)+\psi .              \tag{2}
$$
确实 $-\Delta\psi=p-\delta_{\{x_1=0\}}\beta$。可使所需有限多个 $D$ 的势支在 $x_1>2a$。

## 磁四阶尺度平均

取[四阶修正与权](../plateau/self.md#平滑选择尺度)中的 W、相对亏损条件、$I,w_j,J$ 与共同子列。令
$$
        \mathcal I[F]=\frac1J\sum_{j\in I}w_j
                    \int_{2^j}^{2^{j+1}} F\,\frac{dt}t .
$$
在保留的尺度上 $\sup m_j\to0$，$\mathcal I[m_j]\lesssim1$。本页中 $D=X_t^a(f)^*$ 按 $t$ 的定标，星号用格点 Laplace，相应支撑有上述间隙。在此记号下有
$$
 \boxed{\qquad
     \mathcal I\!\left[
             \left\|\widehat{{:}D T^k{:}}-
                       U\,{:}b^k{:}\right\|_2^2\right]\longrightarrow0
                   \qquad(k\ge0).
       \qquad}                                                       \tag{3}
$$
选用多枚不同颜色、不同窗的镜面磁读数时，逐个按上节构造体积窗再作极化，(3) 仍成立。

先证 $k=1$。对 (1) 的右侧用[四阶全式](../arrival/nonzero.md#结论)。两枚带星的势是 $f,\Theta f$，彼此支撑不交。因此将这两枚配在同一组的项为零。余下各项在其中一枚带星的势支撑上乘有
$$
                    P*(\Theta p-p)=\Theta\psi-\psi ,
$$
也为零，见 (2)。连续紧支母窗 $p$ 可用一致逼近，因为四阶累积量按[相对磁振幅](../arrival/radial.md#结论)与[体积窗的上界](../summable/average.md#两对变量的正性)，在 $m_j$ 单位下对窗的一致范数有统一界。连续核一侧同样可直接取极限，所需两处支撑有正距。由 (1) 即得
$$
                 \mathcal I[\mathbb E |\widehat{{:}D r{:}}|^2]\to0 .
$$

用[相邻次数的恒等式](product.md#相邻次数相消)，对任一固定 $k\ge1$，
$$
       \widehat{{:}D T^k{:}}
            =P_k(b)U+k P_{k-1}(b)\widehat{{:}D r{:}}
                                +O_{L^2}(m^{1/2+\sigma_k}),
$$
其中 $P_k$ 是 $\exp(z b-hz^2/2)$ 对应的多项式，$\sigma_k>0$。因 (4) 对三次及以上有固定余量，乘固定次 $b$ 时在有界高矩和 (4) 间略作插值，仍可保留正的 $\sigma_k$。$h=V(b,b)+O(m)$，故 $P_k$ 可换成 $ {:}b^k{:}$。另由该页
$$
           \mathbb E |b^l\widehat{{:}D r{:}}|^2\lesssim_l m
$$
对所有固定 $l$ 成立。把次数 $0$ 与 $2l$ 的界在 $\mathcal I$ 积分下作 Cauchy，得次数 $l$ 的积分也趋零。这就证明 (3)。多窗的极化允许直接取不同颜色的普通磁窗之和，所有估计中的实线性组合按固定有限项处理。

## 平面上的所有阶

在 $\mathcal I$ 下，给镜面读数 $b$ 的实际零场二点扣项，则
$$
 \begin{aligned}
    \lim\mathcal I\big[\mathbb E(U^2{:}b^2{:})\big]
         &=\lim\mathcal I[\kappa(D,\Theta D,T,T)],\\
    \lim\mathcal I\big[\mathbb E(U^2{:}b^k{:})\big]
         &=0 \qquad(k\ge1,\ k\ne2).
 \end{aligned}                                                       \tag{4}
$$
事实上由 (3) 与 Cauchy，只需把 $U\,{:}b^k{:}$ 换成 $\widehat{{:}D T^k{:}}$，然后作反射。另一侧只有一枚 $D$。奇数由换号，$k=2$ 由 Wick 扣项直接得到。$k\ge4$ 偶数时，纯同侧二点均已扣掉，反射对面的单枚标签最多留下一个跨侧二点块。若是二点块，其大小由[普通与带星窗的跨面比较 (2)](product.md#镜面上的线性读数)为 $O(m)$，其余至少一份四阶累积量。若没有跨侧二点块，则至少六枚标签都进入四阶或更大的块，贡献至多 $C_k m^{3/2}$。两种都在积分下消失。

例如 $D$ 用颜色 $a$，$b$ 用颜色 $c$，令 $K(x)=\tfrac12\Delta |x|^{-2}$，$C_{ac,ac}$ 为[颜色系数](../plateau/self.md#结论)，$H=P*(\delta_{\{x_1=0\}}\beta)$。则 (4) 的第一式为
$$
         2 C_{ac,ac}\iint f(x)(\Theta f)(y)
                         H(x) K(x-y) H(y)\,dx\,dy .
$$
此处 $K$ 只用离零的正函数 $|x-y|^{-4}$。由 (2) 及四阶全式即得。最后对 $c$ 求和，在镜面将 $\beta$ 缩到一点，所得系数如[对角跳跃](../plateau/jump.md)。本页的替换仍要求先固定平滑宽度取尺度平均，未将真正格点的平方和换成连续极限。
