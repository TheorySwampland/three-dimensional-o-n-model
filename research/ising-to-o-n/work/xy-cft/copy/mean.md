# 固定向量和平均谱紧性代替单向收缩

**条件定理，研究推导待复核。** 三维零场自由 XY 于 $\beta_\chi$，取 [W](../normalization.md)、[二进压强前缀均值有界](../entropy/mean.md)及[一次项自伴核心](../modulus/sum.md#附加的算子条件)。用 $p=P_v,\ H=P_u,\ Q=P_{y^2}$，$Z_t$ 为[极限楔自同构](../modulus/criterion.md#同一个楔自同构群)，令
$$
      H_t=Z_t H Z_{-t},\quad
      \mathcal F=\{\xi: Z_t\xi=\xi\ (\forall t)\},\quad
      \mathcal A=\bigvee_{s\in\mathbb R}e^{isp}\mathcal M^Z e^{-isp}.
$$
上标为整个群的固定代数。下文不要求 $H_t$ 关于 $t$ 单调。

## 三个输入

* $\mathcal F$ 约化 $H$。
* 有实轴上的概率测度列 $\nu_j$，使
$$
     \int_{\mathbb R} e^{it\lambda}\,d\nu_j(t)\longrightarrow0
                                  \qquad(\lambda\ne0),
                                                                    \tag{1}
$$
    且对每个 $\xi$ 有平均谱紧性
$$
     \lim_{u\downarrow0}\limsup_{j\to\infty}
         \int \langle\xi,uH_t(1+uH_t)^{-1}\xi\rangle\,d\nu_j(t)=0 .
                                                                    \tag{2}
$$
* 对某个 $l\ne0$，$\operatorname{Dom}\sqrt{H_l}\cap\operatorname{Dom}\sqrt H$ 稠密。

则全部磁矩共形。第二个输入只对选定的平均作要求，允许谱在某些时刻逃逸。三个输入有[一次平均位移的充分条件](barycenter.md)，尚未从 W 取得它们。

## 得到光面位移和伸缩

各 $H_t$ 的正时平移在 $\mathcal A$ 的共轭作用都与 $H$ 相同，且保持在 $\mathcal A$ 内。确实用[固定代数上的正向作用](fixed.md#两个平移作用相同的代数)，$X\in\mathcal M^Z$ 时 $e^{irH}X\Omega$ 在 $r\ge0$ 仍是固定向量，所以相应共轭算子也固定。移过 $p$ 的平移即可。再用 $Z_t$ 共轭不改变这个等式。

要证 $U_f\in\mathcal A$，先取非负连续紧支 $f$。对 $a=1/n,\ b=n$，用[交织算子](implement.md#除掉平均及已有的位移)，有
$$
     X_n=e^{iaH}U_f Y_n e^{-iaH}
             \in\mathcal M_b=e^{ibp}\mathcal M e^{-ibp},\qquad
       Y_n\in\mathcal M',\qquad Y_n\Omega\longrightarrow\Omega ,
$$
两算子皆为收缩。固定 $n$，按 $\nu_j$ 平均 $Z_t X_n Z_{-t}$，取算子弱聚点 $B_n\in\mathcal M_b$。由 (1) 和谱定理，作用于 $\Omega$ 的向量趋于 $X_n\Omega$ 在 $\mathcal F$ 上的投影。因 $\Omega$ 对 $\mathcal M_b$ 分离，$B_n\in(\mathcal M_b)^Z\subset\mathcal A$。

对每个固定 $\xi$，有
$$
 \begin{aligned}
    \|(Z_t X_n Z_{-t}-U_f)\xi\|
       &\le \|(Z_t Y_n Z_{-t}-1)\xi\|
          + \|(e^{-iaH_t}-1)\xi\|\\
       &\qquad+\|(e^{iaH_t}-1)U_f\xi\|.
 \end{aligned}
$$
首项因 $Z_t Y_n Z_{-t}\in\mathcal M'$，在 $\mathcal M\Omega$ 上一致趋零，故在每个固定向量上一致趋零。其余两项用 $|e^{ix}-1|^2\le8x/(1+x)$ 于 $x\ge0$，再用 (2)。故 $B_n\to U_f$ 强收敛。实剖面及二次增长剖面按[固定代数的截断](fixed.md#把交织算子送回固定代数)取得。

由此 $\mathcal A$ 含全部 $Q$ 位移，并在 $H$ 的正时共轭下保持。由[伸缩群的乘积公式](remainder.md#在固定代数内产生伸缩)，
$$
                       e^{isL}=G_s Z_s\in\mathcal A .
$$
$G_s$ 是物理酉，$G_s H G_{-s}=e^{2s}H$。此处尚无 $H_t$ 的极限，乘积公式只用前述两项代数包含和所列核心。

## 正时间差的几何级数

对 $r\ge0$ 置
$$
             W_t(r)=e^{-irH}e^{irH_t}.
$$
因正时共轭作用相同，$W_t(r)\in\mathcal A'$。它与 $L$ 强交换，而 $e^{isL}H_t e^{-isL}=e^{2s} H_{s+t}$，故
$$
      e^{-irH_s}e^{irH_{t+s}}=W_t(e^{-2s}r),\qquad
 \boxed{\qquad
             W_{s+t}(r)=W_s(r)W_t(e^{-2s}r).
            \qquad}                                                 \tag{3}
$$
这里 $s,t$ 可正可负。第三个输入若给 $l<0$，将两个域同时用 $Z_{-l}$ 搬动得到 $-l>0$ 的同一输入。以下用 $l>0$。

在该共同稠密域上，
$$
     \|(W_l(u)-1)\xi\|
              \le C\sqrt u\,(\|\sqrt H\xi\|+\|\sqrt{H_l}\xi\|).
$$
由 (3)，$W_{(m+1)l}(r)-W_{ml}(r)$ 作用在 $\xi$ 上的范数就是左端取 $u=e^{-2ml}r$。对 $m$ 可求和，且在紧 $r$ 段上一致。对所有向量用酉的有界性推广。因此 $e^{irH_{ml}}=e^{irH}W_{ml}(r)$ 有强连续等距半群极限，$r\ge0$。再令 $0\le t\le l$，(3) 和
$$
       \sup_{0\le t\le l}\|(e^{iuH_t}-1)\xi\|
                    =\sup_{0\le t\le l}\|(e^{iuH}-1)Z_{-t}\xi\|
                      \longrightarrow0\quad(u\to0)
$$
把结论放到所有 $s\to+\infty$，这里用固定向量在紧时段的轨道紧性。

特别地，$(1-iH_s)^{-1}$ 由半群的 Laplace 积分强收敛，且极限无核。若该积分在 $\xi$ 上为零，对极限半群 $T(r)$，有
$$
     \int_b^\infty e^{-r}T(r)\xi\,dr
                = e^{-b}T(b)\int_0^\infty e^{-r}T(r)\xi\,dr=0 .
$$
取 $b=0$ 的右导数得 $\xi=0$。再有 $(1+H_s)^{-1}$ 也强收敛。具体地，谱变量 $x\ge0$ 时，$(1+x)/(1-ix)=i+(1-i)/(1-ix)$ 模介于一和 $\sqrt2$，辐角介于零和 $\pi/2$，故其逆可将原函数乘小正数和 $e^{-i\pi/4}$ 后取一致收敛的几何级数。两个预解式的乘积关系还说明新极限无核，因 $|(1-ix)^{-1}|\le\sqrt2(1+x)^{-1}$。由极限正收缩得到非负自伴 $H_\infty$，$H_s\to H_\infty$ 强预解收敛。因此对所有实 $r$ 有
$$
                            e^{irH_s}\to e^{irH_\infty}
                           \quad\text{强星收敛}.
$$

## 不用形式单调性取得正余项

$H_\infty$ 与 $Z_t$ 强交换，并在 $G_t$ 下有 $H$ 的缩放。其正时间给右楔内移，且在 $\mathcal A$ 上的正向共轭与 $H$ 相同，按极限即得。由[两份正平移](remainder.md#两份正平移)的第一步，$H_\infty$ 的全部酉群在 $\mathcal A$ 内，故与 $H$ 强交换。定义共同谱中的 $H_{\rm r}=H-H_\infty$，暂不知符号。其酉群在 $\mathcal A'$，从而与 $L$ 强交换，按同页最后一步有
$$
                   H_t=H_\infty+e^{-2t}H_{\rm r}.
$$
对每个负整数 $t$，左端非负，故共同谱中 $H_{\rm r}\ge0$。这也给 $H[Z_{-t}\xi]\le H[\xi]$ 于 $t\ge0$。

现在 $e^{itL}=G_t Z_t$ 的作用使 $H_\infty$ 乘相应伸缩权，$H_{\rm r}$ 不变，且两者在整个域上有上述谱表示。由[高斯分解和 Beta 混合](../weakform/beta.md)及[沿横向切开的平移比较](row.md#左侧的同一张方窗)直接得到全阶磁共形。为明确后者的输入，$H_\infty,H_{\rm r}$ 为强交换正算子，$H_{\rm r}$ 与光面读数强交换，二者各给正时楔包含（余项用[相减引理](../action/order.md#相减)），$Z_t$ 按上述比值作用。信号与逐窗计费只使用这些分裂结论、W 和压强条件。
