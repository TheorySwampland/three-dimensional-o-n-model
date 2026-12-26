# 后验对角块相对于梯度的局部二次型界

**条件定理，待复核。** 采用[多盒后验](many.md)的磁场、真钉扎、有限表和 $1<2\Delta<3/2$ 条件。下面对任意平方可积的光滑权取一次确定位置的估计。试验中每个自然盒可以有任意多坐标。盒与盒接触也不需删除观察。只有在估条件指数矩时暂时扩大带宽。

## 一枚精度的结论

在一张有限表中读
$$
             Y_i=X_i+Z_i,\quad Z\sim\gamma,\qquad
             \mu=\mathcal L(Y)=f\,\gamma .
$$
$\gamma$ 是标准高斯。实际信号 $X$ **已含精度的平方根**。原单位窗有界重叠，直径与振幅一致有界，精度至多 $t$，$0<t\le1$。按格心所在自然宽度 $R=t^{-1/(3-2\Delta)}$ 的立方体分块。用 $i$ 表实坐标，$v$ 表块，$X_v$ 是该块的向量。取
$$
        V_v=1+\|\mathbb E[X_v X_v^\top\mid Y]\|_{\rm op},\qquad
          g_i=\partial_i\log f=\mathbb E[X_i\mid Y] .
$$
可将算子范数改为 Hilbert–Schmidt 范数。下文不把它换成迹。

对任意确定的块集 $T$、任意 $\delta>0$ 和任意光滑紧支实函数 $u$，
$$
    \boxed{\quad
       \int |u|^2\sum_{v\in T}V_v\,d\mu
                \le \delta\int|\nabla u|^2d\mu+
                           C_\delta|T|\int|u|^2d\mu .
       \quad}                                                       \tag{1}
$$
常数不依赖于所有格点数和 $T$。梯度可限于带空间距离权的局部梯度，见证明。

## 只看指定位置的条件熵

以 $\widehat T$ 为扩大一圈的块集，圈宽取固定大数，使原窗支持到外部有统一的正比例余量。记 $Y_{T^c}$ 也包括全部更远标签。置
$$
     f_T=\frac{d\mathcal L_\mu(Y_T\mid Y_{T^c})}{d\gamma_T},\qquad
                           P_T=\sum_{v\in T} V_v .
$$
每个固定 $a>0$ 有常数 $C_a$ 使
$$
     E_\mu[e^{aP_T}\mid Y_{(\widehat T)^c}]
      + E_\mu[e^{a|\log f_T|}\mid Y_{(\widehat T)^c}]
                                      \le e^{C_a|T|}\qquad(T\ne\varnothing).
                                                                    \tag{2}
$$
第一项是[多位置条件二阶矩 (3)](many.md#一层内用真外部隔开各盒)。第二项是[局部密度对数 (4)](taper.md#任意形状的一条余量)的多盒版。具体把 $Y_T$ 暂时删去，再在 $T$ 上以固定大倍数精度增读。其条件密度的高斯二阶范数在给定扩大盒外资料下的期望至多 $e^{C|T|}$，见[多盒条件 Fock (2)](many.md#一层内用真外部隔开各盒)。用[高斯正反超收缩](pinning.md#固定更外端后的局部预测)降至实际精度，得第二项。多盒分色的间隙按各本组的一次扩大选定，不要求 $T$ 内部互离。

归一 $\int u^2d\mu=1$，置 $\pi=u^2\mu$。对 $S$ 记
$$
     d(S)= E_\pi\log\frac{u^2}{E_\mu[u^2\mid Y_{S^c}]},
                    \qquad \mathcal E(S)=\int|\nabla_S u|^2d\mu .
$$
$d(S)$ 是相对于 $\mu$ 的给定 $S$ 外部后的平均条件相对熵。把条件参考换成 $\gamma_S$，得到
$$
             d(S)+E_\pi\log f_S\le 4\mathcal E(S)+E_\pi P_S .        \tag{3}
$$
确实对每个外部先给 $u\sqrt{f_S}$ 用标准高斯对数 Sobolev 不等式，再积分外部。条件分母的梯度在 $S$ 内为零，且
$$
         \sum_{i\in S}|\partial_i\log f_S|^2
           =\sum_{v\in S}\|E[X_v\mid Y]\|^2\le P_S .
$$
这就是应当使用算子范数的原因。由 (2) 及条件熵变分，
$$
        E_\pi[P_S+|\log f_S|]\le
                  a^{-1} d(\widehat S)+ C'_a |S|                  \tag{4}
$$
对每个固定 $a>0$ 成立。两项合用时先在 (2) 中用 $2a$。

由 (3)、(4) 取 $a=2$，若 $S^{(j)}$ 表连续扩大 $j$ 次，便有
$$
        \boxed{\quad
          d(S)\le 4\sum_{j\ge0}2^{-j}\mathcal E(S^{(j)})+C |S| .
                 \quad}                                            \tag{5}
$$
这是因为 $|S^{(j)}|\le C(1+j)^3|S|$，而所有条件熵都不超过原来的全空间相对熵，固定有限表上后者有限。将 (5) 代回 (4) 并取 $a\ge4\cdot 2/\delta$ 就得 (1)。更一般，若
$$
                       E_\mu[e^H\mid Y_{(\widehat S)^c}]\le e^A
$$
则 $E_\pi H\le 8\mathcal E(\mathrm{all})+C|S|+A$，允许把 $\widehat S$ 再扩大固定倍数，只改 $C$。这里不要求 $H$ 只读 $S$。

## 固定邻域的失效

例如每个 $v$ 有事件 $E_v$，只读附近固定个自然盒的报告，其无条件概率至多 $\eta$。每个块至多属于固定多个这样的邻域。任给 $\rho>0$，若 $\eta$ 充分小，则
$$
        \boxed{\quad
       \int u^2\!\sum_{v\in T}\mathbf1_{E_v}\,d\mu
             \le \rho\!\int|\nabla u|^2d\mu+\rho |T|\!\int u^2d\mu .
          \quad}                                                    \tag{6}
$$

的确，给定充分扩大区域外的报告后，任一 $T'\subset T$ 同时失效的概率至多 $(C\eta^c)^{|T'|}$。从中取出固定比例的相互分离位置，用[带间隙的真钉扎](relay.md#原格真钉扎支付端点加权)即可，所给远报告也可先一并放在真外部。展开
$\prod_{v\in T}(1+(e^a-1)\mathbf1_{E_v})$
便得条件均值至多 $(1+C e^a\eta^c)^{|T|}$。上段应用于 $H=a\sum_{v\in T}\mathbf1_{E_v}$，先取 $a$ 足够大，再取 $\eta$ 使 $C e^a\eta^c\le1$，即得 (6)。

(1)、(5)、(6) 均允许实函数换成 Hilbert 值函数，使用模的梯度界或按分量相加。这些结论本身只用于事先固定的 $T$，尚不能在看过数据后直接取最大的连通集。
