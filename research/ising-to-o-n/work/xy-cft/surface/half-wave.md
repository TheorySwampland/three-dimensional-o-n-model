# 局部能量在光锥边缘的算子范数极限

**条件定理，研究推导待复核。** 沿用[高频磁波包](ballistic.md)的 $\beta_\chi$ 真自由 XY 和磁空间，并保留其标准柱曲率界。以下证明仅需该页的 (4)、(9) 和严格内外的强磁酉实现，磁侧只需幂律二点与相应局域代数。可以去掉对角轮廓的固定要求，允许高频输入附任意参考。取格距极限在前，物理频率增大在后。

## 频带

仍用物理动量 $p\in\mathbb R^2$，$\rho=|p|$。设
$$
            \gamma=3/2-h\in(1/2,1),\qquad d=\gamma/2<1/2 .
$$
在单磁腿空间中，谱密度为
$c_h(E^2-\rho^2)^{-\gamma}\,dE\,d^2p$，$E>\rho$。取 $b$ 为正半轴紧支光滑函数，更一般可取
$$
                  \int_0^\infty(1+l)^2 |b(l)|^2
                                         l^{-\gamma}\,dl<\infty .
$$
定义从物理平面到磁空间的有界映射
$$
        (W_b u)(E,p)=c_h^{-1/2}(2\rho)^d b(E-\rho)\widehat u(p),
        \qquad u\in L^2(\mathbb R^2) .
$$
空间 Fourier 变换用酉约定。直接有
$$
          \|W_b u\|^2=\int |\widehat u(p)|^2
             \int_0^\infty |b(l)|^2 l^{-\gamma}
                              (1+l/(2\rho))^{-\gamma}dl\,d^2p .
                                                                    \tag{1}
$$
令 $D=-i\nabla$，$\mathfrak d=(|D|,D)$，$\chi$ 为支在正半轴内的光滑紧支函数。对固定嵌套矩形 $U\Subset W$，记内外局部能量动量为 $\widehat A,\widehat B$，磁嵌入为 $j$。设 $\psi$ 是任一光滑紧支空间函数。当 $\tau\downarrow0$，有以下**算子范数**极限，
$$
 \boxed{\begin{split}
   &\big\|\tau\widehat A j W_b\,\chi(\tau|D|)\psi
              -jW_b\,\tau\mathfrak d\,\chi(\tau|D|)\psi\big\|
                          \ \longrightarrow0
                                   &&(\operatorname{supp}\psi\subset U),\\
   &\big\|\tau\widehat A j W_b\,\chi(\tau|D|)\psi\big\|
                          \ \longrightarrow0
                              &&(\operatorname{supp}\psi\subset\overline W^c).
 \end{split}}                                                       \tag{2}
$$
$\psi$ 在式内表示乘子。两式的输入为整个 $L^2(\mathbb R^2)$，输出为全部物理能带的极限空间。因而张量任意恒等算子仍成立。两份固定窗的顺序可互换，相关误差在最后一节说明。$b$ 也可在上述带权范数的任意紧集中变化。

能量方向的厚度 $E-\rho$ 固定，空间频率各向任意，空间振幅允许随 $\tau$ 改变。特别可以在同一局部能量上测同时穿过不同位置、各有自身方向和空间相位的波。证明用实时间上任意短的紧支测试逼近 $b$，而空间上传递的是半波群。

## 时间零面上的单侧能量界

对支在固定有界空间盒的测试 $f$，在磁空间记 $Y(f)=\phi(0,f)$。有
$$
            \|Y(f)\mathbf1_{H\le L}\|
                        \le C(1+L)^{1/2}\|f\|_2,\qquad L\ge0.        \tag{3}
$$
这里只在一侧作能量截止。先对光滑实 $f$ 证明，给 $0<\delta<u\le1$，用[磁点有热隙的构造](../modular/local.md#两端留白)取
$$
                 S=e^{-uH} Y(f)e^{-2\delta H} Y(f)e^{-uH}.
$$
只涉及严格正热隙，$S$ 是正有界算子。在 $S^n$ 中，成对的磁插入组成 $n$ 个单元。单元内部的绝对配对费至多
$$
                  \int |f(x)f(y)|\,|x-y|^{-2h}\,dx\,dy
                                  \le C\|f\|_2^2
$$
因为 $h<1$。相隔 $j\ge1$ 个单元的费至多
$C\|f\|_2^2\min(1,(ju)^{-2h})$。故每根到所有在后根的费用之和至多 $C u^{-1}\|f\|_2^2$，这里用 $h>1/2$。

对固定有限个正欧氏时间分离词的向量 $v$，用 Wick 界估计 $\langle v,S^n v\rangle$，先配两端有限词，只付固定次幂的 $1+n$ 和依赖 $v,f,u$ 的常数。其余每次对最早根求和，得到
$\limsup_n\langle v,S^n v\rangle^{1/n}\le C u^{-1}\|f\|_2^2$。由稠密和正谱得同一算子上界，常数与 $\delta$ 无关。于是
$\| e^{-\delta H}Y(f)e^{-uH}\|\le C u^{-1/2}\|f\|_2$。在每一固定输出带上先令 $\delta\downarrow0$，所得向量相容且范数有界，放开输出带即得单侧算子。取 $u=(1+L)^{-1}$，在输入带撤去热隙得到 (3)。

按二进能带求和，$Y(f)$ 是从 $\operatorname{Dom}H$ 的图范数到磁空间的有界映射。实 $f$ 时在该域上对称。共轭时间平移再积分，给出
$$
             \|\phi(g)v\|\le C\|(1+H)v\|
                              \int\|g(t,\cdot)\|_2\,dt             \tag{4}
$$
对任意支在所取空间盒内的光滑紧支时空测试成立。它在光滑能量域上就是已重构的磁场，因为两端有限能带的点型相同。

## 与另一侧真空向量相乘

在 (2) 的第一种情形取 $C=\widehat B^0$，在第二种情形取 $C=\widehat A^0$。它是局部正能量的**另一侧**。取 $\psi$ 支撑的固定小邻域和时间零的充分小固定邻域。若 $g$ 紧支于它们的积，则
$$
               j^* C j\phi(g)\Omega=\phi(g)j^* C j\Omega .          \tag{5}
$$
确实，在此区域用磁酉的强实现，对有界的磁酉及伴随得到[实支撑交换](ballistic.md#内外局部作用)。$j^*Cj\Omega$ 在所有能量域中，由单位能带间的伸缩指数衰减得到。对实 Gevrey 测试用 $(e^{is\phi(g)}-1)/(is)$，真空一侧按[联合整向量](../modular/local.md#联合整向量)在能量图范数上趋于 $\phi(g)\Omega$，另一侧用场的定义域即得 (5)。若需将支撑分成多个小窗，先在小窗上证明再相加。一般光滑紧支测试靠 Gevrey 卷积逼近，左侧由单磁真空谱密度在图范数上收敛，右侧用 (4)。

给 $F_g=j\phi(g)\Omega$，有
$$
          0\le\langle F_g,C F_g\rangle
                 \le C_0\|F_g\|\int\|g(t,\cdot)\|_2\,dt .           \tag{6}
$$
尽管 (5) 中间用了磁压缩，下面用 (6) 的正性去掉输出端的压缩。

## 实现任意紧时间窗

先取
$$
           b(l)=\int \beta(t)e^{itl}\,dt ,
$$
其中 $\beta$ 为时间零附近任意指定小开区间内的光滑紧支函数。对 $v$ 为任意单位空间向量，令 $u=\chi(\tau|D|)\psi v$。则 $W_bu=\phi(g_\tau)\Omega$，其中 Fourier 常数配合上述约定，
$$
          g_\tau(t,\cdot)=c\,\beta(t)e^{-it|D|}
                                 (2|D|)^d\,\chi(\tau|D|)\psi v .    \tag{7}
$$
有 $\int\|g_\tau(t,\cdot)\|_2dt\le C_\beta \tau^{-d}$。可将支撑截在 (5) 的固定空间邻域，误差在任意 Schwartz 半范数中都是 $\tau$ 的任意高次幂，且对 $v$ 一致。事实上从 $\operatorname{supp}\psi$ 到所删区域的距离大于两倍最大 $|t|$。将频率换成 $q=\tau p$，半波核的相位为
$$
                  ((x-y)\cdot q-t|q|)/\tau .
$$
$q$ 在离开零的固定紧带，梯度模至少为 $c(1+|x|)/\tau$，可以任意次分部积分。固定阶 $t,x$ 导数只损失固定幂。输入 $\psi v$ 的一阶积分有界。由真空谱密度，这也给全部固定能量图范数中的任意幂误差。

对 $u$ 按 (6) 估计，得
$$
      \sup_{\|v\|\le1}
             \tau\langle jW_bu,C jW_bu\rangle
                           \le C_{\beta,U,W}\tau^{1-d}.             \tag{8}
$$
由于 $d<1/2$，右侧趋于零。对于一般 $b$，上述固定小时间窗的限制仍稠密于定义所用的带权 $L^2$。若一个正半轴带权平方可积函数与它们正交，乘权后补零至负半轴给正谱温和分布，逆变换在一实开段消失。由单变量解析边值唯一性它恒零。按 (1) 和
$$
  \|(1+\tau H) W_b\chi(\tau|D|)\|
             \le C_\chi\|(1+l)b(l)\|_{L^2(l^{-\gamma}dl)}
$$
即可用 (4) 的内外能量型上界传递 (8) 的趋零结论。此处所指内外能量界为[前页 (4)](ballistic.md#内外局部作用)。传递对任意固定紧集一致。

## 去掉磁压缩

先设 $b$ 有界支撑。所测 $\xi=jW_bu$ 在 $\tau\widehat H\le M$，$M$ 固定。取 $Q=\mathbf1_{\tau\widehat H\le M+1}$。对同一侧的三分量 $C^0=C,C^1,C^2$ 有
$$
   \begin{aligned}
       \| \tau Q C^i Q\,\xi\|^2
                &\le C_M\langle \xi,\tau C\xi\rangle,\qquad i=0,1,2,\\
       \|(1-Q)\tau C^i \mathbf1_{\tau\widehat H\le M}\|&=o(1).
   \end{aligned}
$$
第一行由 $-2Q C Q\le Q C^i Q\le2Q C Q$ 及 $0\le \tau Q C Q\le (M+1+O(\tau))Q$，在 $i\ne0$ 时写成正平方根夹一个有界算子。第二行是[跨带余项 (9)](ballistic.md#缩回矩形)。故 (8) 的趋零给三分量整个输出范数趋零。去掉 $b$ 的支撑限制仍可用同一能量图范数。最后由
$$
      (\widehat A+\widehat B)j=(\widehat G+(c,0,0))j,\qquad
      \|\tau(\widehat G j W_b-jW_b\mathfrak d)\|
                                \le\tau\|l b\|_{L^2(l^{-\gamma}dl)}
$$
得到 (2)。

## 任意固定时间的传递

可以在 (2) 中将 $\chi(\tau|D|)\psi$ 替为 $\psi\chi(\tau|D|)$。事实上 Fourier 表示下交换子的核含
$\widehat\psi(p-p')(\chi(\tau|p|)-\chi(\tau|p'|))$。另乘 $1+\tau |p|$ 后，两侧行和都是 $O(\tau)$，用光滑性、紧支和 $\widehat\psi$ 的快降即可。与 (1) 合用，这一置换在 $1+\tau H$ 的图范数中也只付 $O(\tau)$。

又有严格等式
$$
             e^{-iTH} W_b = W_{e^{-iTl}b}\,e^{-iT|D|}.
$$
所以给定任意频带中的输入，时刻 $T$ 在何处被内份或外份测到，完全由普通半波 $e^{-iT|D|}$ 的空间位置决定。具体地，取一组 $\|u_\tau\|_2\le1$，频率限制在 $c\le\tau|p|\le C$。若 $e^{-iT|D|}u_\tau$ 在某个内紧集以外的 $L^2$ 质量趋零，则
$$
       \left\|\tau\widehat A j e^{-iTH} W_b u_\tau
                  - j e^{-iTH} W_b \tau\mathfrak d u_\tau\right\|
                                           \longrightarrow0 .
$$
落在外紧集时第一项本身趋零。证明可取 $\psi$ 在所给紧集上恒一，再用原次序 $\chi(\tau|D|)\psi$，$\chi$ 在频带上恒一。这里允许 $u_\tau$ 任意振荡。$T$ 在紧区间内时 $e^{-iTl}b$ 构成紧集，故误差对该区间的定位条件一致。

以上算子范数是格距极限之后在单磁腿的固定剩余能量轮廓上取得。若允许 $b$ 在全单位球变化，任意短时间窗的稠密性不提供一致逼近。也没有据此在整个物理低能空间上得到可加能量密度。
