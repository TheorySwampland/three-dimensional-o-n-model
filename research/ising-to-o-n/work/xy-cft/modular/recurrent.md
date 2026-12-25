# 从单侧角均值到同一复返场的纯幂二点

**条件推导，待复核。** 取三维最近邻自由 XY 在 $\beta_\chi$ 的[非高斯复返场及两向振幅返回](../recurrent/convex.md#两向同时控制振幅和整个历史)。由已有格点选择，可在这种表上取 $1<p<2$，令 $q=3-p=2\Delta$。不假设 $\beta_\chi$ 与有序起点相等，不假设任何非平凡倍率的精确尺度律。下面的结论保留原来的**同一非高斯子列**。额外输入只有角均值的单侧上界，尚未在临界格点上取得。

## 输入与结论

记 $O(a,b)$ 为实时间两尖 $(-a,0),(b,0)$ 的开双锥，$E_1(a,b)$ 为支在其中的第一分量实一次词向量的实闭包，$E(a,b)$ 为两分量全部形式自伴磁词向量的实闭包。对标准实空间 $E$ 用 $k_E(x)=-\langle x,\log\delta_E x\rangle/(2\pi)$。两种空间各在自身复张成的闭包中取模算子，见[强局域磁代数](local.md)。一次空间标准性也由谱条件、局域性和非空类空补直接得到。

对实光滑偶时间窗 $g$ 和一列趋于空间点质量的非负实光滑空间窗 $\rho_\eta$，写 $\xi_\eta=X_\eta(g)$，见[时间轴谱](axis.md#时间轴谱)。若测试支在 $O(R,R)$ 内，要求有某个固定 $Y>R$ 和一列 $a\to\infty$，令 $L=a+Y$，有
$$
 \boxed{\quad
 \int_Y^\infty k_{E_1(a,b)}(\xi_\eta)
           \frac{\sqrt L\,db}{\pi(a+b)\sqrt{b-Y}}
      \le \frac L2\langle\xi_\eta,H\xi_\eta\rangle+o(1).
       \quad}                                                        \tag{A}
$$
每个固定窗可分别选 $Y$、序列和误差。此处 $o(1)$ 已足够，不要求 $o(L^{-1/2})$。时间窗可只取一列逼近时间高斯的紧支偶窗及其伸缩。由[仿射角排序与切楔 (5)](../equality/angle.md#任意正能二点的上下界)可在相应格点输入下得到零误差。

**结论一。** (A) 推出原场的协方差恰为 $C\delta_{ij}|x-y|^{-2\Delta}$，$C>0$，无接触质量。

**结论二。** 若对全部实光滑紧支时空测试的第一分量一次向量，用 $E(a,b)$ 代替 $E_1(a,b)$ 且误差为 $o(L^{-1/2})$，则这份场的所有磁矩共形。较强的假设先由实图投影单调性推出 (A)，结论一之后直接用[单向角均值的取等](../equality/mean.md)，无需再选第二份格距极限。

## 用时轴几何比较真实模能量

固定 $g,\eta$，空间窗支在半径 $\eta$ 内，令
$$
                A=a-\eta,\qquad B=b-\eta,\qquad c=A/(A+B).
$$
按[复时间试轨道 (2)](axis.md#试轨道)取 $x_\eta(\zeta)$，其底边只在 $(-A,B)$ 中移动时间。它在 $\zeta=0$ 的向量是 $\xi_\eta$，实底边全在 $E_1(a,b)$ 中。把[带下界 (1)](strip.md#命题)用于这条曲线，记两个修正积分之和为 $J(A,B;\eta)$。因
$$
       \partial_t m_{e^t}(u)|_{0}
               =\frac{AB+(B-A)u-u^2}{A+B},
$$
有
$$
 k_{E_1(a,b)}(\xi_\eta)\ge
         \frac{AB}{A+B}\mathcal E_\eta
             -\frac{C_\eta}{A+B}+J(A,B;\eta),
     \qquad \mathcal E_\eta=\langle\xi_\eta,H\xi_\eta\rangle .          \tag{1}
$$
其中 $C_\eta$ 为一次配对的虚部，第二槽用
$\int g(u)(iE u^2+2\Delta u)e^{iEu}du$。系数 $(B-A)/(A+B)$ 的项为零，因为 $\widehat g(E)$ 和 $\int g(u)(iE u+\Delta)e^{iEu}du$ 均实。所有常数在 $\eta\downarrow0$ 时有界，由[轴谱上界 (1)](axis.md#时间轴谱)即可。

(A) 的角权是概率测度，$c'=(a+Y)/(a+b)$ 的分布是 $dc'/(\pi\sqrt{c'(1-c')})$。有
$$
 0\le\frac{ab}{a+b}-\frac{AB}{A+B}\le\eta,\qquad
 \int\frac{ab}{a+b}\frac{\sqrt L\,db}{\pi(a+b)\sqrt{b-Y}}
               =\frac L2-\frac{Y^2}{2L}.
$$
代入 (A) 与 (1)，先对固定 $\eta$ 送 $a\to\infty$，给
$$
      \limsup_a\int J(A,B;\eta)\,
         \frac{\sqrt L\,db}{\pi(a+b)\sqrt{b-Y}}\le\eta\mathcal E_\eta.
                                                                         \tag{2}
$$
几乎每个固定 $0<c'<1$ 下，$A,B$ 同时趋于无穷，$c\to c'$。用[两边积分的一致控制](axis.md#大双锥的边界极限)，可在 (2) 中直接传入边界范数的极限。最后送 $\eta\downarrow0$。缩小空间窗前已经送完该窗的 $a$，所以这里不需要随窗一致的角比较。

## 两个边界合成零漂移的正核

记 $N(v)=e^{2\Delta v}\int |\widehat g(e^v E)|^2d\sigma_0(E)$。固定极限角参量 $c=c'$。底边的 $z=e^t$ 与顶边的 $z=-e^t$ 分别给实轴的正负半段，两个积分合成
$$
  \frac1{2\pi}\operatorname{pv}\int_{\mathbb R}
       \left[N(0)-N\left(\log\frac{|z|}{(1-c+cz)^2}\right)\right]
                 \frac{dz}{(z-1)^2} .
$$
换元 $w=(z-1)/(1-c+cz)$ 后，权为 $dw/w^2$，对数的真数为
$|(1+(1-c)w)(1-cw)|$。主值不变，因为在有限简单奇点处两边的截断长度之比趋一。记 $d\rho(v)$ 为[角核 (5)](../recurrent/convex.md#一个角平均产生的具体核)，即上述 $dw/w^2$ 和 $c$ 的反正弦分布按此对数的推前。它有指数控制的二阶矩、支撑不在离散子群上，并且对每个 $c$ 对数的主值平均为零。因此 (2) 变成
$$
       \int [N(v)-N(0)-vN'(0)]\,d\rho(v)\ge0 .
$$
将 $g(u)$ 改为 $e^{(\Delta-1)s}g(e^{-s}u)$，正好把 $N$ 换成 $N(\cdot+s)$。故对每个实 $s$ 成立
$$
          \int [N(s+v)-N(s)-vN'(s)]\,d\rho(v)\ge0 .                   \tag{3}
$$
此处的正核来自两边范数的负号。若只用真实幺正轨道，或者把上边先当作已知对称而删去，就不会得到这个式子。

## 回到真实样本

为应用[复返与凸性 (4)](../recurrent/convex.md#无漂移的正核)，还需对时间轴测试验证 $N(s)\le C_g w_\omega(s)$。在每个归一化样本中，轴谱到能量 $L$ 为止的质量至多为 $e\,k_{\rm norm}(1/L)$。由[固定尺度盒和及二点比较](../../infrared/scale.md)传到极限，$k_{\rm norm}(r)\le C(1+r^{-3})$ 对所有这些归一化样本一致。也可只用径向密度递减和单位盒质量有界，前者由轴谱表示，后者由高斯窗归一与二点非负。于是所有归一化样本的轴谱对同一 $|\widehat g|^2$ 有统一积分上界，乘回振幅即得。$N$ 的固定阶导数同样受控。

(3) 与两向返回于是强迫 $N$ 恒定。取逼近高斯的时间窗，按 (1) 的轴谱上界在 Schwartz 拓扑中过极限，得
$$
            \int e^{-r^2 E^2}d\sigma_0(E)=C_1 r^{-2\Delta}
                        \qquad(r>0).
$$
Laplace 唯一性给 $d\sigma_0(E)=C_2 E^{2\Delta-1}dE$，再用 $e^{-rE}$ 复原欧氏轴值并旋转得到结论一。整个证明只在原样本上比较各时间窗，不用沿伸缩轨道作改变样本权重的概率极限。这保留了已选择的非高斯性。
