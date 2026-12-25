# 用小盒平均平方消掉逐点测试的早期预测

**研究推导，待复核。** 这里处理[逐点配平 (12)](selection.md#确定时间还可以逐根精确配平)遗漏的混合协方差方程。结论有两面。只要求逐点配平时，一组平滑的早期线性读数可以在小 $q$ 下花很小的能量。再加上**每个固定分辨率的一条混合方程**，所有有界能量的这种线性试探都失败。下文还将此结论推到任意固定次数的多项式。若读到[公共时钟](../further/clock.md)的固定档，还可以排除任意非线性的有界能量早期试探。本页不要求试探来自某种特定的旋转算法。

## 两个不同的二次型

用[模型、态、单位和 W](../further/README.md#模型和所求结论)。假设 W，沿 $1<\kappa<3/2$ 的可积二荷纪录和磁链子列，采用[带正底的磁窗](../../elliptic/forecast/start.md#允许磁窗在盒内有正的底)。取一座固定内立方体 $D_0\Subset D$，两者均已按 $R$ 放大。真实横轴 $Y$ 及另两实轴 $X,Z$ 带 $\sqrt2$，$n=R^3$，$u_j=f_{\rm mac}(j/R)/(n\sqrt g)$，$M=X_u$。置
$$
 r_i=\mathbb E[X_iM\mid Y],\quad a_i=\mathbb E r_i,\quad
 I_i^0=\mathbb E[X_i Z_i M Z_u],\quad
 d_i=I_i^0/a_i,\quad w_i=a_i/d_i,\quad
 \mathcal B=\sum_{i\in D_0}a_i^2\asymp ng .
$$
在全格只涉及有限坐标时可直接按 $X_iM$ 对 $Y$ 的边缘和独立噪声偏置，归一后的概率记为 $\pi_i$。$a_i\asymp\sqrt g,\ d_i\asymp b/\sqrt g$。下文允许 $q=b/g\to0$，故 $w_i$ 可能很大。

按宏观边长 $\epsilon$ 将 $D_0$ 分成等大小小盒（尺度可取二进，格点取整）。令 $P_\epsilon$ 为在每盒上取平均的正交投影，延拓到 $D$ 外部及 $D\setminus D_0$ 时补零。用
$$
      H_*=\tfrac12\sum_{i\in D_0}w_iY_i^2,\qquad
      H_\epsilon=\tfrac12 Y^\top P_\epsilon Y .
$$
则
$$
 \frac{\operatorname{Cov}(M^2,H_*)}{\mathcal B}=-1/N,\qquad
 \frac{\operatorname{Cov}(M^2,H_\epsilon)}{\mathcal B}
                               \longrightarrow0\quad(\epsilon\text{ 固定}).
                                                                    \tag{1}
$$
首式为单点转角恒等式 $\operatorname{Cov}(M^2,Y_i^2/2)=-I_i^0/N$。次式将每盒的 $|B|\overline Y_B^2/(ng)$ 写成一个定标盒窗的平方，对有限多个盒用 W，因 $M,Y$ 异色。指标窗由光滑窗逼近，普通二点的盒行和及单窗四阶界给平方在二阶矩下的逼近，$ng\asymp\mathcal X_R$。这里 $\epsilon$ 随后才送零。

对任意读数向量 $c$ 写
$$
 \begin{aligned}
   \mathcal L(H,c)&=\mathcal B^{-1}
        \sum_{i\in D_0}a_i\,\mathbb E_{\pi_i}[c_i\,\partial_i H],\\
   \mathcal N(c)^2&=\mathcal B^{-1}
        \sum_{i\in D_0}a_i^2\,\mathbb E_{\pi_i} c_i^2 .
 \end{aligned}
$$
$\mathcal N(c)^2$ 至多为[逐批旋转](../../elliptic/layer.md#同时控制)接地项的固定倍数，因为 $a_i^2/\mathcal B\asymp u_i a_i\asymp1/n$。以下不对 $c$ 施加梯度或相邻边条件。

## 消去估计

读 $O(s)=sY_D/\sqrt{ng}+W(s)$，$W$ 在此式是独立标准布朗运动。固定 $T\ge1$。令 $\tau$ 为公共时钟的 $v(T)$。若各 $c_i$ 可由截至 $\tau$ 的全部历史给出，可含独立种子，则
$$
 \boxed{\quad
 \limsup_R\ \sup_{\mathcal N(c)\le1}
       |\mathcal L(H_*-H_\epsilon,c)|
                  \le C\sqrt T\,\epsilon^{(3-2\kappa)/2}.
       \quad}                                                       \tag{2}
$$
同一结论适用于确定时刻的任意仿射读数 $c_i=\alpha_i+h_i^\top O(T)$，无须停止。两类的上确界分别取。常数不依赖 $T,\epsilon$，但取上极限时两者必须固定。

因此不可能有 $\mathcal N(c)\le C_0$ 的上述试探，使 $\mathcal L(H,c)$ 对 $H_*$ 及每个固定的 $H_\epsilon$ 同时趋近相应的归一化协方差。确实由 (1)，两份输出之差应趋于 $-1/N$，与 (2) 矛盾。对每个 $C_0,T$，实际上取一个充分细但固定的划分即已足够。特别地，[逐根配平](selection.md#确定时间还可以逐根精确配平)若乘 $-1/N$，则它对某个固定的 $H_\epsilon$ 的归一化输出绝对值有正下界。这里的障碍适用于**所有**有界接地费用，不只趋零的费用。

## 线性核在一盒内的变化

设 $G_D=(\mathbb E Y_iY_j)_{i,j\in D}$，$\Gamma=G_D/(ng)$，$m^{\rm lin}(s)$ 为给定报告的原律最优线性预测，故
$$
        m^{\rm lin}(s)=\sqrt{ng}\,\Gamma(I+s\Gamma)^{-1} O(s).
$$
记 $P=P_\epsilon$。对 $i\in D_0$，有
$$
     \mathbb E\big|m_i^{\rm lin}(T)-(P m^{\rm lin}(T))_i\big|^2
                     \le C g T\epsilon^{3-2\kappa}                  \tag{3}
$$
在 $R\epsilon$ 充分大时成立。确实[线性预测的行差估计](../further/clock.md#先取尺度极限后线性预测要付多少)给
$\|((I-P)G_D)_{i,\cdot}\|^2\le C n g^2\epsilon^{3-2\kappa}$。近于 $C\epsilon R$ 用平方核积分，远处对相距至多 $C\epsilon R$ 的两点用跨镜差分后求平方和。报告协方差 $T(I+T\Gamma)$，代入后剩下 $(I+T\Gamma)^{-1}\preceq I$，即得 (3)。

## 公共时钟上的证明

只需证明给定早期历史后，以下差的条件均值在 $\pi_i$ 二阶矩范数下至多为 (2) 右端加 $o_{T,\epsilon}(1)$，一致于 $i\in D_0$，
$$
                 Z_i=Y_i/d_i-(P Y)_i/a_i.                          \tag{4}
$$
这是因为 $\mathcal L(H_*-H_\epsilon,c)$ 正是 $\mathbb E_{\pi_i} c_i Z_i$ 以 $a_i^2/\mathcal B$ 作的加权平均。

由[普通桥的定标预测 (6)](../further/clock.md#在普通桥下保留正确的振幅)，首项的条件均值在 $\pi_i$ 二阶矩下等于 $m_i^{\rm lin}(\tau)/a_i+o_T(1)$。可以把此式中的线性读数改在 $T$ 处计算，因 $\pi_i(\tau\ne T)\to0$，两处线性读数有一致高矩。停时处用所引稿的换律与线性读数上确界矩，确定时刻用[增长精度 (1)](strength.md#结论)和 Hölder。

再证
$$
   \left\|\mathbb E_{\pi_i}[(P Y)_i\mid\mathcal F_\tau]
                         -(P m^{\rm lin}(T))_i\right\|_{L^2(\pi_i)}
                      =o_{T,\epsilon}(\sqrt g).                      \tag{5}
$$
以下固定小盒，置 $L=(P Y)_i/\sqrt g$。这是 $Y_D/\sqrt{ng}$ 与范数 $\le C_\epsilon$ 的确定向量 $v$ 的内积。$L$ 在两律下都有一致任意固定阶矩。可用 (1) 的报告界（指[密度稿](strength.md#结论)），先读精度一的独立报告，对 $v$ 取内积，再减去高斯噪声。同理线性预测除以 $\sqrt g$ 也有各阶矩。因此只须证确定 $T$ 的 (5)，两条件均值在 $\{\tau=T\}$ 上相同。

将截至 $T$ 的读数和一份额外独立单位精度报告合在一起，$\pi_i$ 与原律的联合报告总变差趋零，因合成后只剩精度 $T+1$ 的充分统计量及独立噪声，用[普通桥密度的二阶收敛](../further/clock.md#在普通桥下保留正确的振幅)的证明中确定末时的 $R_i(T+1)$。将额外报告与 $v$ 内积，则对任何截至 $T$、绝对值至多一的测试 $F$，两律下 $\mathbb E[F L]$ 之差一致趋零，由一致高矩截断即可。原律后验对 $L$ 的预测在原律二阶矩趋近线性预测，由[整盒后验 (2)](../../replica/noise.md#结论)。将 $F$ 乘线性预测的期望也从原律换回 $\pi_i$，得 (5) 在 $\pi_i$ 一阶矩的版本。由高矩插值升到二阶矩。各步均对移动的根一致。

最后，(3) 除以 $a_i^2$ 后也可换到 $\pi_i$，代价为 $o_{T,\epsilon}(1)$，同样用报告总变差和高矩。合并即得 (2)。

## 确定时刻的线性试探

给定确定单位向量 $h$，无论是否依赖根，下式误差一致，
$$
 \mathbb E_{\pi_i}\left[(h^\top O(T))\,Y_i/d_i\right]
    =\mathbb E\left[(h^\top O(T))\, m_i^{\rm lin}(T)/a_i\right]+o_T(1).
                                                                    \tag{6}
$$
可直接用[三点校准](../../saturation/newton/match.md#固定阶系数的二阶收敛)的一阶报告系数，包含[接触窗补充](../further/clock.md#大窗接触根时的细节)。具体地，等号左端系数向量为
$$
      \frac T{\sqrt{ng}}\left(
        \frac{\mathbb E[X_iM Y_iY_j]}{I_i^0}
                          \right)_{j\in D},
$$
右端是 $(T/\sqrt{ng})G_D(i,\cdot)/a_i$，两向量之差的二范数趋零。这里用未除普通桥密度的校准，因左端取的是普通桥期望。

将 $Y_i/d_i$ 换成 $(P Y)_i/a_i$、右端也作相应的 $P$ 平均（仍除 $a_i$），同样成立，由上节的额外报告论证，$h^\top O(T)$ 可用高矩截断。相减后用 (3) 控制主项，且 $\mathbb E[(h^\top O(T))^2]\le\mathbb E_{\pi_i}[(h^\top O(T))^2]+o_T(1)$，仍由总变差和高矩。常数读数的贡献为零。因 $\mathbb E_{\pi_i}[(h^\top O(T))^2]\ge T$，还原任意长的系数、按行作 Cauchy 即得 (2)。此步没有使用确定 $T$ 的带分母预测强二阶收敛。

## 确定剂量与任意固定次数

实际上第二类可扩大为任意固定次数 $k$ 的报告多项式，系数可随尺度和根改变，变量数不限，结论 (2) 的常数仍不变。于是可用整个积空间的正交投影区分早期低阶与余项。

给定 $O(T)$ 后布朗桥与真实自旋独立，因此对截至 $T$ 的任意多个时刻的多项式可先对布朗桥平均，次数不增且范数不增。令 $o=O(T)/\sqrt T$，$\mathbb E_{\rm G}$ 表将 $Y_D$ 换成同协方差高斯向量 $Z$ 后的实验，$o^{\rm G}$ 是相应报告。对次数至多 $k$、在该高斯报告下二范数为一的多项式 $F$，一致有
$$
 \begin{aligned}
   \mathbb E_{\pi_i} F(o)^2&=1+o_{T,k}(1),\\
   \mathbb E_{\pi_i}[F(o)Z_i^{\rm test}]&=
       \mathbb E_{\rm G}\left[
          F(o^{\rm G})\,\frac{Z_i-(P Z)_i}{a_i}\right]
                                    +o_{T,k,\epsilon}(1),            \tag{7}
 \end{aligned}
$$
其中 $Z_i^{\rm test}$ 指 (4) 的差，右边 $Z$ 专指匹配高斯自旋。

确实对白化报告作 Hermite 展开，见[固定次数的比较 (7)](../../replica/noise.md#从定阶张量到总变差)。第一行由[带普通桥的 (2)](../../saturation/newton/match.md#固定阶系数的二阶收敛)第一行及高斯多项式的四阶界。第二行首项用同一输入的第二行。具体地，在未白化的指数生成函数内，次数 $j$ 的信号张量需比较
$$
 \frac{\mathbb E[X_i M Y_i Y_D^{\otimes j}]}
             {I_i^0 (ng)^{j/2}},\qquad
 \frac{\mathbb E_{\rm G}[Z_i Z^{\otimes j}]}
             {a_i (ng)^{j/2}} .
$$
因 $\alpha q a_i^2/I_i^0\to1$ 及所引 (2)，差的 Hilbert–Schmidt 范数趋零。右侧本身也有界，先将 $Z_i$ 与一个自由位置配对，用 $\|G_D(i,\cdot)\|\le C\sqrt n\,g$，其余配对用 $\|\Gamma\|_{\rm HS}\le C$。含 $P$ 的项只须用普通桥的第一行再收缩一条自由腿，所收缩向量为 $\sqrt{ng}\,P(i,\cdot)/a_i$，范数至多 $C_\epsilon$。乘生成函数中的 $\exp(-T h^\top\Gamma h/2)$ 不影响固定阶差的收敛，最后白化也是压缩。这证明了 (7)，没有要求 $Z_i/a_i$ 本身的方差有界。

在右端条件于报告，因是高斯，得到的恰为 (3) 那一个线性差除以 $a_i$，而二阶矩只用报告协方差。故 (7) 与加权 Cauchy 给出所称推广。

## 与全程试探的区别

把含真实 $Y$ 和报告的各行二阶空间，按 $a_i^2/\mathcal B$ 加权作直和。令 $\Pi$ 为投到公共停时以前的读数，或投到确定 $T$ 前次数至多 $k$ 的报告多项式闭包。由 (2)、(7)，对 $Z^{\rm test}$ 的这个向量有
$$
        \limsup_R\mathcal N(\Pi Z^{\rm test})
                    \le C\sqrt T\,\epsilon^{(3-2\kappa)/2}.
$$
这也给出全程向量 $c$ 的限制。若沿列 $\mathcal N(c)\le C_0$，并满足上述两类协方差方程到归一化 $o(1)$，则
$$
 \liminf_R |\mathcal L(H_*-H_\epsilon,(1-\Pi)c)|
               \ge 1/N-C C_0\sqrt T\,\epsilon^{(3-2\kappa)/2}.
$$
因此只排除了依赖早期信息的配平，没有排除含真轴或任意晚期信息的配平。若用实际趋零的接地费用，固定 $T,\epsilon$ 时右端可取 $1/N$。对无界 $T$ 还需要第二个、一致的估计。特别是 (3) 的误差随 $\epsilon$ 变小而减小，但直接估计余下的真实 $(P Y)_i/a_i$ 的二阶矩会付 $O(\epsilon^{-\kappa})$，两极限不能互换。

## 对半剂量创新的反向检验

下面用[联合积分 (13)](joint.md#三维的直接形式)检查一个可能的误读。固定分辨率虽然能消去早期预测，却不可能在 $q\to0$ 时给该积分在反设下的一致上界。这一点可以直接从有限精度上的线性投影证出，不用四阶亏损的倒数下界。

仍假设 W 且现在 $q\to0$。用磁精度 $s$，即联合积分里的 $t=s/(ng)$，令
$$
      Y_i^*(s)=\mathbb E_{\pi_i}[Y_i\mid\mathcal F_s]/d_i,
      \qquad E_i(s)=\frac{2u_i r_i(t)}{t\iota_i(t)+2u_i r_i(t)} ,
$$
右式中 $r_i(t),\iota_i(t)$ 按[联合积分](joint.md#记号)是两个后验均值。取任意 $\pi_i$ 二阶鞅 $L_i(s)$，允许随尺度及根变化，只假设所有末值的二阶矩至多为 $B<\infty$，不需要由共同矩阵给出。置 $Z_i^*=Y_i^*-L_i$。对任意固定 $S\ge1$ 和固定充分大 $T>4S$，
$$
 \boxed{\displaystyle
   \liminf_R\inf_{i\in D_0}
       \int_{2S}^{2T}
          \mathbb E_{\pi_i}\big[
            E_i(s)(Z_i^*(s)-Z_i^*(s/2))^2\big]\,\frac{ds}{s}
                   \ge c\sqrt T-C S^{\kappa/(3-\kappa)}-C B .}       \tag{8}
$$
这适用于 $L_i=0$ 及每个固定 $\epsilon$ 的小盒减项，后者 $B\le C_\epsilon$ 由 (5) 证明中的加读一份报告得到。若 (13) 的起时不超过 $S/(ng)$，所计区间也完全在起时以后。

先取 $L_i=0$。对每个固定 $s$，$E_i(s)\to1$ 依概率，因为 $t\iota_i/(u_i r_i)=O(sq)$ 乘一访与普通桥的报告密度比，两密度均趋一。由[普通桥校准](../further/clock.md#在普通桥下保留正确的振幅)，$Y_i^*(s)-m_i^{\rm lin}(s)/a_i$ 也依概率趋零。在原律下取此二点增量的线性版本，其四阶矩在 $s\in[S,2T]$ 有统一上界，故
$$
 \mathbb E_{\pi_i}\big[E_i(s)(Y_i^*(s)-Y_i^*(s/2))^2\big]
             \ge V_i(s)-V_i(s/2)-o_s(1),\qquad
 V_i(s)=\mathbb E[m_i^{\rm lin}(s)^2]/a_i^2 .
$$
确实换回原律后还有一个趋一的普通桥密度，将平方截断再放开即可。线性回归在嵌套报告的闭线性空间中是正交投影，故增量平方期望就是方差差。所需误差的负部可用 $C_T$ 支配，沿任意根列积分。右侧两个对数积分相消，只剩 $[T,2T]$ 与 $[S,2S]$ 的差。用[小盒的线性下界](selection.md#小盒上不可省去的线性成分)及[线性上界](../further/clock.md#先取尺度极限后线性预测要付多少)，得到 (8) 的前两项。最后 $(a-b)^2\ge a^2/2-b^2$，而 $L_i$ 的无权增量平方积分也按鞅方差差相消，至多 $B\log 2$，即得 (8)。

因此若要用混合测试压低这笔尾款，减项的预测二阶矩必须允许随尺度增长，或者要直接利用[对称修正 (7)](joint.md#带适应修正的试验)舍去的相关。上面的负结论只针对 (13) 的费用，不是模型非高斯性的反例。
