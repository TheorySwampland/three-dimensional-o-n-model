# 一枚全格流窗在有限盒中的重建

**原格定理，研究推导待复核。** 取三维零场最近邻铁磁 XY，固定正逆温。按[逐键净流](fold.md#记号)，令
$$
       X_R(A)=\sum_e I_e\int_{e/R} A,\qquad
        L_R(A;s)=\log\mathbb E_{\rm free}\exp(sX_R(A)),\qquad R=2^j .
$$
这里 $\mathbb E_{\rm free}$ 表全格自由态。测试 $A$ 实光滑紧支。允许对 $A$ 作有符号坐标置换和固定的二幂伸缩，实际需要两份像 $A_1,A_2$。伸缩 $\rho>0$ 按 $\rho^{-1}A(\cdot/\rho)$ 理解。设
$$
        Q(\xi)=\det\big(\mathrm i\xi,\widehat A_1(\xi),\widehat A_2(\xi)\big)
                              \not\equiv0.                             \tag{1}
$$
等价于在某个非零实频率上这两份像的横向投影独立。可以完全不用伸缩，例子见[横向秩条件](rank.md)。特别是任意非零标量窗乘固定非零实向量，或取该窗的旋度，均适用。

## 结论

存在只依赖 $A$ 和模型的固定有限数 $s_*>0$，使
$$
 \boxed{\qquad
         \sup_{r\ge1}\mathcal T_r<\infty
       \quad\Longleftrightarrow\quad
                    \sup_{j\ge0} L_{2^j}(A;s_*)<\infty ,
                      \qquad}                                         \tag{2}
$$
其中 $\mathcal T_r$ 是[标准柱的两端曲率](period.md)。正向由[体积窗指数矩](torus.md)立即得到，给全部固定剂量。反向把下面的定量式用于[固定自由盒脉冲 (1)–(2)](../shell/pulse.md#试验)。要求一枚充分大的剂量；未由某个任意小的剂量推出 (2)。

更一般地，取一个固定盒 $B$、一枚任意实光滑向量测试 $f$ 于该盒邻域。对任何包含在 $RB$ 的自由子图 $G$ 都有
$$
   \boxed{\quad
   \log\mathbb E_G e^{s X_R(f)}
           \le C_{s,f,B}R^{-1}
             +\tfrac12\sum_{k=0}^{j-j_0} c_k
                       \sum_{\nu=1}^2
                            L_{\rho_\nu 2^{j-k}}(A;C_{f,B}s) ,
        \quad}                                                        \tag{3}
$$
这里 $j_0$ 固定使 $\rho_\nu 2^{j_0}$ 均为不小于一的整数，$\rho_\nu$ 是 $A_\nu$ 的伸缩倍数。$c_k\ge0$ 可取 $C 2^{-K k}$，$K$ 为事先任意给定的大整数。常数均可依赖 (1) 和 $K$。增大 $C_{f,B}$ 后 $c_k$ 甚至可按 $2\sum_k c_k\le1$ 选。此式还允许子图中边强度任意降低。所需 $f$ 的控制只用固定有限阶导数。式 (3) 不要求先有流方差界，也未假设真空有旋转极限。

## 先使目标的 Fourier 变换有一个多项式因子

取 $\widehat f(\xi)=\int e^{-\mathrm i x\cdot\xi}f(x)\,dx$，把目标先乘光滑切口延拓到紧支，仍记 $f$。令 $P$ 是 (1) 在零点的最低非零齐次 Taylor 多项式，次数为 $d$。由实性 $P(-\xi)=\overline{P(\xi)}$。取任意大的整数 $M$。可以选实光滑紧支向量 $g$ 使
$$
           U=P(-\mathrm i\nabla)^M g=f
                                     \quad\text{于 }B\text{ 邻域}.   \tag{4}
$$
这里写的是符号 $P(\xi)^M$ 的常系数微分算子，实系数由上述实性可知。

给出一个直接的局部解法。取实单位向量 $e$ 使 $P(e)\ne0$。每个 $\xi$ 上，$P(\xi+z e)$ 是关于 $z$ 的 $d$ 次多项式，首项系数 $P(e)$。在 $[1,2]$ 内预取 $d+1$ 个等距半径，按序选择第一个与所有根的模相隔至少 $1/(4d)$ 的半径 $r(\xi)$。每个根最多排除一个，选择可测，所选圆周上分母 $|P|$ 一致离零。定义
$$
 g_0(x)=\int_{\mathbb R^3}\frac{d\xi}{(2\pi)^3}\,\widehat f(\xi)
       \frac{1}{2\pi\mathrm i}\oint_{|z|=r(\xi)}
             \frac{e^{\mathrm i(\xi+ze)\cdot x}}{P(\xi+ze)^M}
                           \frac{dz}{z}.
$$
每个固定紧盒上可任意微分，因 $|z|\le2$ 且 $\widehat f$ 快速下降。作用 $P(-\mathrm i\nabla)^M$ 后，分母消去，圆周积分取出 $e^{\mathrm i\xi\cdot x}$。于是取实部并乘一个在 $B$ 邻域为一的紧支切口即可得到 (4)。此步允许改变盒外的测试，正是结论先在有限子图成立的原因。

## 在每个频率上选择伸缩

写 $\delta_k=2^{-k}$、$\langle\xi\rangle=(1+|\xi|^2)^{1/2}$。在 $P(\xi)\ne0$ 处按
$$
         \frac{|P(\xi)|}{\langle\xi\rangle^{d+1}}\asymp C_0 \delta_k
$$
作非负光滑二进单位分解 $\omega_k(\xi)$。具体对左边除以 $C_0\delta_k$ 的量用一枚支在 $(1/2,2)$ 的母函数，全部整数伸缩之和为一。$C_0$ 固定充分大，只有 $k\ge0$ 出现。$P$ 在实轴上为固定相位乘实多项式，故 $\omega_k$ 可在 $P=0$ 处取零，保持光滑且为偶函数。该支撑上
$$
        \delta_k|\xi|\le C/C_0,\qquad
        |Q(\delta_k\xi)|\ge\tfrac12\delta_k^d|P(\xi)|
                  \ge c \delta_k^{d+1}\langle\xi\rangle^{d+1}.         \tag{5}
$$
第一式来自 $|P|\le C\langle\xi\rangle^d$。第二式由 Taylor 余项 $C\delta_k^{d+1}|\xi|^{d+1}$ 和 $C_0$ 的选择给出。

在每一片写 $\delta=\delta_k$，用 Cramer 公式求
$$
 \omega_k P^M\widehat g
       = \mathrm i\delta\xi\, v_k
           +\delta^2\sum_{\nu=1}^2
                          \widehat A_\nu(\delta\xi)\widehat h_{\nu,k}(\xi).
                                                                         \tag{6}
$$
例如
$$
 \widehat h_{1,k}
     =\delta^{-2}\omega_k P^M
          \frac{\det(\mathrm i\delta\xi,\widehat g(\xi),
                                         \widehat A_2(\delta\xi))}
               {Q(\delta\xi)} .
$$
支撑外延拓为零。这是实核的 Fourier 变换。取 $M$ 充分大，有
$$
                       \|h_{\nu,k}\|_1\le C_K\delta_k^K .             \tag{7}
$$
确实到四阶为止，$\omega_k$ 的导数至多 $C\delta^{-4}$，$1/Q(\delta\xi)$ 的各导数由 (5) 至多 $C\delta^{-5(d+1)}$。在这些支撑上 $P^M$ 的各导数至多 $C\delta^{M-4}\langle\xi\rangle^{(d+1)M}$。用 $\widehat g$ 的有限阶快速下降，选 $M>K+20+5(d+1)$ 即得 $\widehat h_{\nu,k}$ 及四阶以内各导数的 $L^1$ 界 $C_K\delta_k^K$。逆 Fourier 与分部求和得到 (7)。所有测试常数只需固定支撑、有限个光滑半范数。

## 只差一个梯度

令 $A_{\nu,\delta}=\delta^{-1} A_\nu(\cdot/\delta)$。由 (7)，
$$
                 V=\sum_{\nu=1}^2\sum_{k\ge0}
                                 h_{\nu,k}* A_{\nu,\delta_k}
$$
在 $L^1$ 与 $C^1$ 均绝对收敛，取 $K>4$ 即可。对 $P\ne0$，(6) 使 $\widehat V-\widehat U$ 平行于 $\xi$。$P$ 非零集稠密，两边 Fourier 连续，故 $V-U$ 处处无旋。对 $RB$ 内任一守恒净流，线积分只读到 $V$ 和 $f$ 的同一数值。这一步也适用于不单连通的自由子图，因为 $V-U$ 在整个空间是梯度。

在 $V$ 中只留 $k\le j-j_0$，其余项的上确界至多 $C R^{1-K}$。对留下的每个卷积，在格距 $1/R$ 的格胞上先积分 $h_{\nu,k}$，把平移量取成该胞对应的格点。因 $\|\nabla A_{\nu,\delta}\|_\infty\le C\delta^{-2}$，总误差上确界至多
$$
                     C R^{-1}\sum_k \delta_k^{K-2}\le C' R^{-1}.
$$
记离散和为 $V_R$。每边的误差线积分至多 $C R^{-2}$，至多 $C_B R^3$ 条边，故对每个固定 $s$ 以角积分取模，$\log\mathbb E_G\exp(2sX_R(V-V_R))\le C_s/R$。在 $G$ 上每个固定 $k$ 只有有限个平移项非零。

每个离散平移的 $X_R(A_{\nu,\delta})$ 在全格正是原 $A$ 在格距倒数 $\rho_\nu \delta R$ 的读数，经格点平移及有符号置换。由[带偏移增边](../../../ising-to-o-n/work/lee/potential.md#纯虚偏移的单调性)和反号对称，子图的对数矩受全格对应项支配。先以 Cauchy 分开上述误差和 $V_R$，再在 $2sX_R(V_R)$ 上按离散权绝对值用凸性，补足到共同固定总量。由 (7) 便是 (3)。

## 从盒内重建到标准柱

取 $B$ 为[单枚自由盒脉冲](../shell/pulse.md#试验)使用的固定大盒，选
$$
             f_z(z,x,y)=\phi(z)\phi(x)\phi(y),\qquad f_x=f_y=0 .
$$
该检验的中点取值与本页精确线积分每边相差 $O(R^{-3})$，以角积分取模再用一次 Cauchy 即可吸收。故 (3) 在全尺度假设下给出该脉冲的固定大剂量界，只需先将 (2) 的 $s_*$ 选得足够大。由该检验即有二进标准柱曲率有界，夹在相邻二幂间的柱用[端面分片](../../../ising-to-o-n/work/lee/spectrum.md#较短柱体与纪录半径)取一个较小的固定倍数二幂即可。反向已由体积窗指数矩给出。
