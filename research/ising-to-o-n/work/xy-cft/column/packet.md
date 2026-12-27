# 保留整段正剂量的实际割线

**原格坐标与插值，待复核。** 在[根端点的环形试验](mellin.md)上保留全部对数强度，尤其不删去任何频率。与[低频切向内积](tangent.md)相比，这里能恢复**未作带限平均**的整段读数和实际定标增益，代价是频带不再任意窄。用同一对数强度窗的真割线作分母。紧性仍是所有动步与固定目标的共同内积紧性，未消去无穷维正交分量。

## 一段读数

记 $c=3\log b$，$b>1$，$U_i(u)\in H$ 为[可数判别族](tangent.md#实测曲线)的原始曲线。纳入 $X_R$。取任意整数 $s\ge1$，将
$$
       x_i(\tau)=U_i(-c\tau),\qquad 0\le\tau\le1,\qquad
         \mathcal H=H^s([0,1];H)
$$
按真实参数存为一枚 Hilbert 读数。所有 $x_i$ 落在一个固定紧集中。确实各坐标在稍大复带有一致界，较小区域内任意阶导数由 Cauchy 控制，尾项由[共同复带](mellin.md#共同的复带)中的可和权上盖。沿 $i\to\infty$ 的任一磁收敛列都有 $\mathcal H$ 内的强收敛，相应极限记为 $x(P)$。由端点值的连续性及[单强度判等](mellin.md#单一强度已能判等)，这次可以分开任意两份聚点，包含只有离散倍率固定的场。

若还需环形表在给定位置的有限阶参数导数，沿有界紧支测试取方向，固定每个所需混合导数作为新曲线。它们由 Cauchy 有同样的共同带，只需相应缩小各自的权。可一次加入可数多个。下文使用
$$
      v_i=x_{i+1}-x_i,\qquad d_i=\|v_i\|_{\mathcal H},\qquad
        a_i=\sup_{l\in\mathbb Z}(1+|l-i|)^{-M}d_l,\quad M>1.       \tag{1}
$$
特别 $v_i$ 中 $X$ 的积分直接读出相邻两份 $\log\lambda$ 的差，其中 $\lambda_R=h_{bR}(0)/h_R(0)$。

## 同一更新的全部频带

取实偶 Schwartz 函数 $\chi$，其 Fourier 变换非负，支在 $[-\Omega,\Omega]$，$\pi<\Omega<2\pi$，满足
$$
              \sum_{l\in\mathbb Z}\widehat\chi(\xi+2\pi l)=1.
$$
可从该频带内部支撑、在 $[-\pi,\pi]$ 正的光滑函数除以自身周期化得到。因此 $\chi(n)=\mathbf1_{\{n=0\}}$，$\sum_{j\in\mathbb Z}\chi(z-j)=1$。用
$$
       Z_i(z)=\sum_{j\in\mathbb Z}\chi(z-j)x_{i+j},\qquad
                    z\in\mathbb C .
$$
这是 $\mathcal H$ 值整函数。由[实际换元 (2)](mellin.md#自主平移)有
$x_{i+j}(\tau)=U_i(-c(j+\tau))$，故所有频带均可从同一条曲线得到。

为说明频率的作用，置 $f_i(y)=U_i(-cy)$，对实 $z$ 由 Fourier 级数，
$$
 \begin{aligned}
 B_i(z,\tau)
   &:=\sum_{j\in\mathbb Z}\chi(z-\tau-j)f_i(\tau+j)
       = Z_i(z-\tau)(\tau),\\
 \widehat B_i(z,n)
   &=\int_{\mathbb R} \chi(z-y)e^{-2\pi\mathrm i n y}f_i(y)\,dy .
 \end{aligned}                                                       \tag{2}
$$
左边的 Fourier 系数对 $\tau\in[0,1]$ 取。原曲线中 $2\pi n$ 附近的频率被移回 $[-\Omega,\Omega]$。换尺度时 $f_{i+1}(y)=f_i(y+1)$，调制因子在该平移下不变。于是每个 $n$ 都有 $\widehat B_{i+1}(z,n)=\widehat B_i(z+1,n)$。在一段上的取值可由 $B_i(\tau,\tau)$ 恢复。以下直接保留 $Z_i$，其整数值就是实际整段，因而内积也不需要从对角限制猜测。

## 紧的双向实际比较

写
$$
       A_i(z)=Z_i(z)-x_i,\qquad K_i(z,w)=[A_i(z),A_i(w)]_{\mathcal H},
                        \qquad D F(z)=F(z+1)-F(1).
$$
则
$$
 \boxed{\begin{aligned}
       A_i(1)&=v_i,\qquad
       A_{i+1}=D A_i,\qquad K_{i+1}=D_zD_w K_i ,\\
       \|A_i(z)\|_{\mathcal H}
           &\le C_M a_i(1+|z|)^{M+1} e^{\Omega|\Im z|}.
 \end{aligned}}                                                     \tag{3}
$$
前三式由插值定义。末式只需 $\|x_{i+j}-x_i\|\le |j|(1+|j|)^M a_i$，将它乘 $|\chi(z-j)|$ 求和。减常数的逆算子是 $F(z-1)-F(-1)$。若沿任一列 $d_i\ge\epsilon a_i>0$，则按[共同的等距实现](tangent.md#共同的等距实现)，可同时得到
$$
 \begin{aligned}
    a_i^{-2}K_i(z,w)&\longrightarrow [A(z),A(w)],&
                                 \|A(1)\|&\ge\epsilon,\\
     a_i^{-1}[A_i(z),S]&\longrightarrow[A(z),S].
 \end{aligned}                                                       \tag{4}
$$
第二行对同一紧集中的全部目标一致，包括 $x_i$ 及全部 $x(P)$。每变量乘权 $(1+|z|)^{-M-2}e^{-\Omega|\Im z|}$ 后在全平面一致。因而所有固定整数偏移处的未滤波步长、与固定目标的配对以及各步之间的内积都直接保留。若 $a_i$ 非零但 $d_i/a_i$ 很小，不由该式在当前步给出非零性。

也可不经等距旋转，直接对**原始**正剂量表取得局部切向。事实上对任意固定原始坐标 $j$，在格距 $b^i$ 上记
$$
       W_{i,j}(u)=\frac{Y_{b^{i+1},j}(u)-Y_{b^i,j}(u)}{a_i}.
$$
由 (1) 及平移公式，
$$
     \|W_{i,j}(-c(\ell+\cdot))\|_{H^s[0,1]}
                         \le w_j^{-1}(1+|\ell|)^M                  \tag{5}
$$
对所有整数 $\ell$ 成立。故在全部固定坐标、所有实剂量紧段上可取 $C^{s-1}$ 的共同切向极限。确实一维 $H^1$ 的函数在公共范数球内有 $1/2$ 次 Hölder 上界，对每阶导数用此估计即可。固定坐标的极限若全部消失，(4) 的非零能量就会转移到读数指标或段内频率的高阶部分。这里没有从等距旋转后的强收敛推出未旋转各坐标的非零性。

## 解析剂量版本

若需在正剂量点上同时保留所有阶的普通导数，可直接把 $\mathcal H$ 换为矩形
$$
       -\eta<\Re\tau<1+\eta,\qquad|\Im\tau|<\eta
$$
上的平方可积全纯函数实 Hilbert 空间，要求共轭对称，范数按面积积分，$\eta$ 充分小。由共同带及更大矩形上的界仍有强紧的 $x_i$。式 (1)、(3)、(4) 逐字适用。式 (5) 的左端换成矩形范数，故在全部固定坐标及稍小的水平带上，原始实际割线的归一族局部全纯紧。相邻矩形的重叠用精确平移识别，不需对低剂量另作圆盘延拓。非零能量仍可能在复域外侧集中。使用这一版时，实际步长也按矩形取，未宣称与实轴步长等价。

## 空间均值到低剂量的尾

在任一上述步长的单位中，令
$$
       \mathcal J_{R,j}(u)= e^{(1-\gamma_j/3)u}Y_{R,j}(u)
$$
为去掉 (1) 中强度归一的原始根 Mellin 响应，$j$ 取环形试验坐标。由 (5) 或矩形内的 Cauchy 界，对 $u\le0$ 有
$$
    \frac{|\mathcal J_{b^{i+1},j}(u)-\mathcal J_{b^i,j}(u)|}{a_i}
              \le C_{c,M} w_j^{-1}(1+|u|)^M e^{(1-\gamma_j/3)u}.
$$
若要求相对根密度而不保留总强度，则乘 $e^{-\gamma_j u/3}$ 而非 $e^{(1-\gamma_j/3)u}$，仍严格衰减。此处 $\gamma_j<0$。这是固定坐标的低剂量相对尾，尚非[正源全表](../relative/inside.md)上对每个可测空间背景的相对范数比较。
