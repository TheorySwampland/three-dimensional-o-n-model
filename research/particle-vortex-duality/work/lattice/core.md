# 从真空扇区提升局部场词的平方

**研究定理，推导待复核。** 取普通 GG 的有隙配平点。下面用到[全部中性点词由线性场生成 (2)](../radial/rotation.md#结论)，保留其直管估计等待复核条件。只要有这项真空等式、[中性真空楔对偶](wedge.md#结论)、[外部忠实正规性](localization.md#整个外部)、[开集循环性](cyclic.md#任意实时间开集)及下列域与局域性输入，论证本身不涉及额外的格距估计。

工作在全体整数扇区的直和 $\mathcal H=\bigoplus_b\mathcal H_b$。取 $1<\beta<2$、$1/2<\alpha<1/\beta$，写 $\mathcal E=\mathscr E_\alpha$，$\mathcal E_b=\mathcal E\cap\mathcal H_b$。按[共同实时间域](real.md#共同的实时间测试域)，时间 Gevrey 阶 $\beta$ 的热场、磁流和真实点单极的涂抹及其有限多项式均在 $\mathcal E$ 连续，形式伴随记为 $B^\natural$。有限时间平移与对时间平移作任意固定阶微分在该域可用。取[完整类空交换](spacelike.md#结论)。$\mathfrak A(W)$ 表楔 $W$ 中的实线性磁流和热场酉群生成的 von Neumann 代数，作用在整个 $\mathcal H$，$\mathfrak A_v(W)$ 是其真空限制。

## 结论

设 $B$ 是支撑紧含于 $W$ 的齐荷场多项式，净荷 $d$ 任意。令 $B_b:\mathcal H_b\to\mathcal H_{b+d}$ 为 $B$ 在 $\mathcal E_b$ 上的闭包，
$$
                  S_b=(1+B_b^*B_b)^{1/2}.
$$
全空间闭包 $\bar B$ 是这些算子的直和，因为有限扇区截断在 $\mathcal E$ 收敛。记 $\mathcal V=\mathcal H_0$，以 $\pi_b$ 表 $\mathfrak A_v(W)$ 在 $\mathcal H_b$ 上的忠实正规表示，下式也对从属的自伴算子按谱投影读。则
$$
  \boxed{\quad S_0\ \text{从属于 }\mathfrak A_v(W),\qquad
            S_b=\pi_b(S_0)\ \ (b\in\mathbb Z),\qquad
           (1+\bar B^*\bar B)^{-1/2}\in\mathfrak A(W).
        \quad}                                                       \tag{1}
$$
尤其有界变换和极部分也能在稍后[强交换](strong.md)的论证中使用。若支撑在直立双锥 $D$，右端中性算子还属于[对偶网](dhr.md#结论)在全空间的像 $\pi(\mathfrak B(D))$。这里不要求原线性场网在双锥上已有 Haag 对偶。

## 小开集在图范数中稠密

任取非空开集 $O$。支在 $O$ 中、荷 $b$ 的场多项式 $C$ 所成的 $C\Omega$ 在 $\mathcal E_b$ 的 Fréchet 拓扑中稠密。

确实先在 $O$ 内留有正余量的小开集上用[开集循环性](cyclic.md#任意实时间开集)取 Hilbert 稠密性，再按荷分量截取。令 $U(s)=e^{isH}$，$\phi_\epsilon$ 为支在 $|s|<\epsilon$ 的时间 Gevrey 近似单位，非负且积分一。固定 $\epsilon$，
$$
              \int\phi_\epsilon(s) U(s)\,ds:
                              \mathcal H\to\mathcal E
$$
连续，因为其 Fourier 衰减指数 $1/\beta>\alpha$。因 $U(s)\Omega=\Omega$，作用在 $C\Omega$ 上的结果可在 $\mathcal E$ 中用 $O$ 内的平移词有限和逼近。对目标 $u\in\mathcal E_b$ 最后送 $\epsilon\downarrow0$。特别这些 $C\Omega$ 是 $B_b$ 的图核心，也是 $S_b$ 的图核心。

另记 $\alpha_s(X)=U(s)XU(-s)$。对任何有界 $X$，有
$$
             X_\epsilon=\int \phi_\epsilon(s)\alpha_s(X)\,ds
                   \quad\text{保持 }\mathcal E .                    \tag{2}
$$
在两个单位能带 $j,k$ 间提出相位 $e^{i(j-k)s}$，余下生成元均在单位区间，故矩阵块至多
$C_\epsilon\|X\|e^{-c_\epsilon |j-k|^{1/\beta}}$，同[带差快降 (6)](real.md#共同的实时间测试域)。不要求 $X$ 本身保持 $\mathcal E$。

## 真空的平方与其提升

选酉变换 $L_b:\mathcal H_0\to\mathcal H_b$，令 $\pi_b(X)=L_b X L_b^*$，$X\in\mathfrak A_v(W)$。这由[外部等价](localization.md#整个外部)取定位盒在相反楔 $W'$ 内即得。特别 $\pi_b$ 在任意严格内置的有界局部子代数上就是原来的扇区表示。对紧含于 $W$ 的支撑作小时间平移，只要仍在楔内，原网和真空限制的平移相容。

$B_0$ 的图投影与 $\mathfrak A(W')$ 在源和像扇区上的直和交换。确实各生成酉及逆保持共同域，逐因子穿过后再取图闭包和强闭包。故 $S_0$ 的谱投影与 $\mathfrak A_v(W')$ 交换。由 $\mathcal H_0=\mathcal V$ 和真空楔对偶，$S_0$ 从属于 $\mathfrak A_v(W)$。若支撑紧含于双锥 $D$，同样与 $\mathfrak A_v(D')$ 交换，所以从属于 $\mathfrak B(D)$。对一般紧支场词，真空平方在每个容纳其支撑的楔中都有上述归属。

置 $\widetilde S_b=\pi_b(S_0)$。取任一紧支在 $W'$ 内的齐荷 $b$ 场词 $C$，写 $C_0$ 为源在 $\mathcal H_0$ 的闭包。则
$$
                    X_C=L_b^* C_0
             \quad\text{从属于 }\mathfrak A_v(W)' .
$$
确实同一图交织应用到 $W$ 内线性场酉，$L_b$ 则交织 $W$ 内全部观测。

因此 $X_C$ 与 $S_0$ 强交换。对 $v\in\mathcal E_0$ 有 $S_0^2v=(1+B^\natural B)v\in\mathcal E_0$，从而
$$
    \widetilde S_b^2 C v=C S_0^2 v
                   =(1+B^\natural B)C v=S_b^2 C v .                 \tag{3}
$$
首式的域只需 $v,S_0^2v\in\operatorname{Dom} X_C$，将 $X_C$ 用自身模长截断，再用 $S_0^2$ 的闭性即可。中间在共同域用弱局域性。取 $v=\Omega$，用上一节的核心及取内积，得到
$$
     \operatorname{Dom} S_b\subset\operatorname{Dom}\widetilde S_b,
         \qquad \|S_b u\|=\|\widetilde S_b u\|
                              \quad(u\in\operatorname{Dom} S_b).     \tag{4}
$$
此时只得到闭二次型限制。由共同域上的平方等式直接认同两份正自伴算子会漏掉反向包含。

## 用短时间区间取得反向包含

取略小的平移楔 $W_1$，使 $\operatorname{supp} B$ 严格在其内，且 $W_1+s e_0\subset W$ 对 $|s|\le 4a$ 成立，$a>0$。记 $B(s)=\alpha_s(B)$，$\dot B(s)$ 为对平移参数微分的场多项式。减小 $a$ 使两族在 $|s|\le2a$ 时均紧支于 $W_1$。下标 $0$ 仍指从真空扇区出发的闭包。

在 $\mathcal H_0$ 上定义
$$
 \begin{aligned}
    q(u)&=\int_{-2a}^{2a}
                 \left(\|B(s)_0 u\|^2+\|\dot B(s)_0 u\|^2\right)ds,\\
    a_n(u)&=\|S_0u\|^2+n^{-1}q(u),\\
    R_n&=A_n^{-1/2},\qquad A_n\ \text{为 }a_n\text{ 对应的正自伴算子}.
 \end{aligned}
$$
第一行在几乎处处属于两算子的域且积分有限时定义。算子族是固定闭算子的酉平移，因而可测，可先截断模长。$q$ 是闭二次型，由图范数 Cauchy 列取几乎处处收敛的子列再用逐点闭性即可。它和 $a_n$ 的域均包含 $\mathcal E_0$。每份被积平方由上节从属于 $\mathfrak A_v(W_1)$，故与此代数的交换子中的任一酉元共同保持型域和型值，得到 $R_n\in\mathfrak A_v(W_1)$。另有
$$
     \|S_0 R_n\|\le1,\qquad
                     R_n\ \longrightarrow\ S_0^{-1}\quad\text{强}. \tag{5}
$$
为见后式，$a_n(u)-2\operatorname{Re}(f,u)$ 的极小值趋于去掉 $q$ 后的极小值，因为 $\mathcal E_0$ 是 $S_0$ 的图核心，可先取其上任意竞争向量。对极小向量 $A_n^{-1}f$ 在无 $q$ 的式子中配方，得 $A_n^{-1}f\to S_0^{-2}f$。在 $[0,1]$ 上取连续平方根即得 (5)。

若 $u\in\operatorname{Dom}q$，向量函数 $s\mapsto B(s)_0u$ 属于时间区间的 $H^1$，弱导数就是 $\dot B(s)_0u$。确实对固定 $\mathcal E_d$ 中向量，移到形式伴随即可在该侧微分，随后用该域在 $\mathcal H_d$ 的稠密性。取连续代表。由 $B(s)_0=U(s)B_0U(-s)$ 的图随平移强连续，对任何 $|s|\le a$ 都有 $u\in\operatorname{Dom}B(s)_0$ 且值就是该代表。具体从满足原式的 $s_j\to s$ 取列，作反向酉平移后使用 $B_0$ 的闭性。因而
$$
    \sup_{|s|\le a}\|B(s)_0R_n\|\le C_a\sqrt n,\qquad
    s\longmapsto S_0\,\alpha_s(R_n)
             \ \text{在 }[-a,a]\text{ 上强连续}.                    \tag{6}
$$
最后一项因为 $B_0\alpha_s(R_n)=U(s)B(-s)_0 R_n U(-s)$ 强连续，且 $\|S_0v\|^2=\|v\|^2+\|B_0v\|^2$。

取 $\widehat R_n$ 为 $R_n$ 在全空间的提升，$\widetilde S=\bigoplus_b\widetilde S_b$。在 $|s|\le a$ 有
$$
       \widetilde S_b\alpha_s(\widehat R_n)|_{\mathcal H_b}
                      =L_b S_0\alpha_s(R_n)L_b^*.                   \tag{7}
$$
这是因为 $W_1+s e_0\subset W$，两边都提升同一楔代数内的平移。故 (6) 在全空间传递，强连续性先逐扇区使用，共同范数界容许取直和。

对 $\widehat R_n$ 用 (2) 平滑，记 $\widehat R_{n,\epsilon}$。固定 $n$ 时，由 (7) 及在闭图中积分，
$$
         \widehat R_{n,\epsilon}u\to \widehat R_nu
                                  \quad\text{于 }\widetilde S\text{ 图范数}.
                                                                    \tag{8}
$$
若 $u\in\mathcal E_b$，左端在 $\mathcal E_b$。由 (4)，它在 $S_b$ 图范数也是 Cauchy，故 $\widehat R_n u\in\operatorname{Dom} S_b$，且
$\|S_b\widehat R_nu\|=\|\widetilde S_b\widehat R_nu\|\le\|u\|$。取稠密延拓得到全部 $u\in\mathcal H_b$ 的同一结论。

现在送 $n\to\infty$，由 (5) 及 $S_b$ 的闭图弱闭，$\widetilde S_b^{-1}u\in\operatorname{Dom} S_b$。即有反向包含。两份闭型相等，证明 (1)。对于双锥归属，用 $D'$ 内一只小锥定位 $L_b$，可特取在 $W'$，见[外部定义 (4)](dhr.md#由外部等价延到对偶网)。最后记下
$$
      \widehat R_n\to S^{-1},\qquad
      S\widehat R_n\to1 \quad\text{强},\qquad
                 S=(1+\bar B^*\bar B)^{1/2}.                       \tag{9}
$$
第二式因范数至多一，第一式及弱闭图给弱趋恒等，收缩弱趋恒等即强趋。这些 $\widehat R_n$ 在 $W_1$ 内线性场酉代数中。
