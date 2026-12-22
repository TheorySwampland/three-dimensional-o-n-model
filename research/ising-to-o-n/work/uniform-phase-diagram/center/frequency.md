# 体化学势增压的有限频率上界

三维零场最近邻单位球面铁磁，固定有限整数 $N\ge3$，$m_\beta=0$。按[低频比较](../../continuity/smooth-charge.md#结论)取单一内部平面，$g(t)$ 为对应的体化学势增压，$\mathcal K$ 为零场唯一平移不变态的相位曲率，设
$$
             f(t)=2g(t)/t^2,\qquad
             F(k)=\widehat{\mathcal K}_{11}(0,k,k),\quad 0<k<\pi .
$$
取边起点作坐标，换成中点只共轭一个对角幺正矩阵。$F$ 取离开零频率的连续代表。以下为研究证明，待复核。

## 结论

设 $0<\alpha\le1$，正场 $M_\beta(h)\le C h^\alpha$，令 $\theta=\alpha/(1+\alpha)$。任给 $0<a<2\theta/9$，存在 $\delta>0$ 使
$$
       \boxed{\qquad
                 f(t)\le F(t^a)+C_a t^\delta,\qquad 0<t\le1.
              \qquad}                                                \tag{1}
$$
特别地可用[正场幂界](../ordering/bubble.md#结论)取任意 $a<1/567$，在正紧逆温区间的所有零磁化点上一致。右端 $F$ 的系数为一。为了保留该系数，下面让谱集中在两根坐标轴附近，再用梯度零模。只用两个对角元各自的上界会损失一倍。

## 一　把频率分开

选
$$
         3a/2<p<\theta/3,\qquad
         2p>3a+70\epsilon,\quad p>a+30\epsilon,\quad \epsilon>0.
$$
取 $t$ 足够小。沿用[随机反射 (1)](../../continuity/fold-spectrum.md#结论)，在普通偶周期 $M$ 上从第一方向常表出发。第二、三方向的奇折叠与后续斜面的偶折叠依次用参数
$$
         s_2=t^{a+8\epsilon},\qquad s_3=t^{a+20\epsilon},
                       \qquad u=t^{a+30\epsilon}.
$$
即各作 $\lfloor M s_2/2\rfloor,\lfloor M s_3/2\rfloor,\lfloor M u/2\rfloor$ 次。两个正交切口的参数可分别指定，因为两次一维操作独立。最终表记为 $A$，再均匀平移，不改变配分。其第三分量恒为零。按该文 (5)，任一局部聚点的谱矩阵 $\Sigma$ 的迹都是下列 $\xi$ 的分布，总质量一，
$$
 \begin{gathered}
        \xi=(\omega'-\omega,\omega'+\omega,q),\quad
        y\sim\lambda_{s_2},\quad q\sim\lambda_{s_3},\qquad
        2\omega=y,\quad \omega'\sim\mathcal K_u(\omega,\cdot).
 \end{gathered}                                                       \tag{2}
$$
这里 $y,q$ 独立，两个圆上解等概率，$\mathcal K_u$ 专指该文的偶折叠核。下文的模长、距离都取圆上的最短距离。

从该文 (3) 的解析式在单位圆取实部。参数 $s$ 对应 $b=e^{-s}$，记 $D_b(x)=|1-be^{\mathrm i x}|^2$。两核相对于 $dx/(2\pi)$ 的连续部分密度分别为
$$
 \begin{aligned}
     &\frac{4b(1-b^2)(1-\cos x)}{D_b(x)^2}
                             \le\frac{C s}{s^2+|x|^2},\\
     &\frac{2b(1-b^2)(1-\cos\omega)(1+\cos x)}
                       {D_b(x-\omega)D_b(x+\omega)}
              \le\frac{C s}{s^2+\operatorname{dist}(x,\{\pm\omega\})^2}.
 \end{aligned}                                                       \tag{3}
$$
后一界用 $(1-\cos\omega)(1+\cos x)\le2(1-\cos\omega\cos x)$。奇折叠在 $\pi$ 的原子至多 $C s^2$，偶折叠在零的原子至多 $C s^2/(s^2+|\omega|^2)$。

只保留三次抽取的连续部分，并要求
$$
   t^{a+9\epsilon}\le |y|\le t^{a+7\epsilon},\qquad
   |q|\le t^{a+19\epsilon},\qquad
   \operatorname{dist}(\omega',\{\pm\omega\})\le t^{a+29\epsilon}.
$$
由 (3) 及 $|\omega|\ge |y|/2$，丢去的总质量至多 $C t^\epsilon$。在每个分支上，从 $(y,q,\omega')$ 到 $\xi$ 的线性映射有固定非零行列式，模周期的重数有界。因此
$$
       \operatorname{Tr}\Sigma\le B\,d\xi/(2\pi)^3+\sigma,\qquad
       B=Ct^{-3a-58\epsilon},\quad \|\sigma\|\le C t^\epsilon,\quad
       \sigma\ge0 .                                                  \tag{4}
$$
保留部分还有一条性质。$\xi_1,\xi_2$ 之一距 $\pm y$ 至多 $t^{a+29\epsilon}$，另一个距零至多该数。若将三坐标各再移动至多 $t^{a+13\epsilon}$，所得 $k$ 仍有
$$
        |k|_\infty\le t^a,\qquad
        |k_i|\ge\tfrac12 t^{a+9\epsilon},\quad
        |k_{3-i}|+|k_3|\le C t^\epsilon |k_i|
                        \quad\text{对某个 }i=1,2.                   \tag{5}
$$

## 二　内盒的曲率

取 $l=\lceil t^{-p}\rceil$，$d=\lceil l t^\epsilon\rceil$，$t$ 充分小时 $8\le d\le l/8$。依[内盒预测](predict.md)记 $A_0$ 为限制到内盒 $D_0$ 各点起始边的表。由 (4) 及该文 (4)，
$$
        l^{-3}\mathbb E (A_0,P A_0)
              \le C\left(t^{2p-3a-59\epsilon}+t^\epsilon\right).
                                                                         \tag{6}
$$
另一方面，$|D_0|^{-1}\mathbb E(A_0,\mathcal K A_0)$ 是将 $\widehat{\mathcal K}$ 与 $\Sigma$ 经三维乘积 Fejér 核卷积后的矩阵测度取迹配对。这由内盒指示函数的平方 Fourier 变换除以点数即得。每一坐标的核阶数为 $l-2d$，移动超过 $t^{a+13\epsilon}$ 的质量至多 $C/(l t^{a+13\epsilon})\le C t^\epsilon$，用一维核的 $C/(l|x|^2)$ 界。故卷积后的迹测度除去 $C t^\epsilon$ 的质量都满足 (5)，总质量仍为一，矩阵仍只用前两坐标。

由[时间系数非负和横向单调](../../infrared/decay.md#一条直线足够)，在 $|k|_\infty\le t^a$ 内几乎处处
$$
       \widehat{\mathcal K}_{jj}(k)\le F(t^a)\qquad (j=1,2,3).
$$
又 $0\preceq\widehat{\mathcal K}\preceq\beta I$，且梯度向量 $(e^{\mathrm i k_j}-1)_j$ 在核内，按 Fourier 约定也可整体取共轭。在 (5) 上，梯度的第 $i$ 个分量支配其余两个，故
$\|\widehat{\mathcal K}(k)e_i\|\le C t^\epsilon$。于是其前两坐标的压缩算子范数至多 $F(t^a)+C t^\epsilon$。对例外部分直接用 $\beta$，可得
$$
            |D_0|^{-1}\mathbb E(A_0,\mathcal K A_0)
                           \le F(t^a)+C t^\epsilon .                 \tag{7}
$$
这一步只给已经卷积的矩阵测度用几乎处处的谱估计。

## 三　合并压强

普通环面常偏移的每点对数配分下极限至少为零偏移体压强加 $g(t)$，由[正转移的幂迹保留最大本征值](../../continuity/pressure-stiffness.md)及横截面极限。普通与斜周期的零偏移每点对数配分极限相同。于是随机反射和[角积分 (1)](angle.md#结论)给出
$$
      f(t)\le \limsup_{M\to\infty} V^{-1}
                      \mathbb E\,\mu_M H_l(A,s)+C t^{\delta_0},
                     \qquad \delta_0>0 .
$$
固定 $t,l,d$ 后送 $M$ 趋于无穷。每个聚点都可按[内盒分解 (3)](predict.md#二平均边表)使用 (6)、(7)。格块数除以体积趋于 $(l+1)^{-3}$，未接触任何块的边占比至多 $C/l+o_M(1)$。用 $|D_0|\le(l+1)^3$、$F\ge0$，再加上去掉 $d$ 层的 $C\sqrt{d/l}$ 误差，得到 (1)，例如取 $\delta=\min(\delta_0,\epsilon/2)$。远离零的小参数范围可直接用 $g(t)\le\beta(\cosh t-1)$ 放大常数。
