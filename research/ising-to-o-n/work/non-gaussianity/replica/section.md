# 固定低频报告时的似然和一访负矩

**研究推导，待复核。** 采用[中等实场](moderate.md)的绝对可和选列 $d_R\log R\to0$ 和 $R g_R\ge c_0>0$，再取[一访报告](visitnoise.md)的三维周期磁化率端点、可积二荷纪录和[有底的大窗](low.md#与低频报告截断合用)。$f$ 用小写磁单位，在 $D$ 上 $f_j\ge c_f/\sqrt n$，$n=R^3$。不要求 $b_R/g_R$ 的下界。只读 $y_D$，报告为 $O(t)=t y_D+W(t)$，$0\le t\le T$。

## 固定一个低频值

取 $P$ 为边长与 $\epsilon R$ 可比的块平均投影，$Q=I-P$。在本页固定 $P O(t)=u$，取 $\|u\|\le M\sqrt{\log R}$。以 $\gamma$ 表 $QO(t)$ 的**纯噪声律**。$L_t(u)$ 为包括这两部分的真实联合报告密度，相对两份标准布朗噪声在时刻 $t$ 的乘积律，故仍依赖高频报告。$L_t(u;F)$ 表在自旋积分中插入 $F$ 的同一密度。用[实场比较 (3)](moderate.md#完成低频的平方)的 $\psi=\psi_t(u)$。写
$$
       Z_t(u;F)=e^{-\psi} L_t(u;F),\qquad Z_t(u)=Z_t(u;1).
$$
下面选取
$$
              k=\lceil\epsilon^{-7/12}\rceil,\qquad
              \sigma=\epsilon^{2/3}.
$$
于是 $\epsilon^2 k^2/\sigma\to0$，$k\sigma\to0$，$\epsilon^{1/2} k\to\infty$。$\epsilon$ 在取 $R$ 极限之前选定。各个 $C_\epsilon$ 可以依赖 $M,T$ 及其他固定参数。各个 $C$ 都不依赖 $\epsilon$。

对所有充分小的 $\epsilon>0$ 及 $1\le r\le k$，
$$
 \boxed{\quad
       \mathbb E_\gamma Z_t(u;F)^r+
              \mathbb E_\gamma Z_t(u)^{-r}
                   \le C_\epsilon \exp(C k\sigma\|u\|^2).
         \quad}                                                      \tag{1}
$$
$F$ 可取 $1$ 或[实场比较](moderate.md#完成低频的平方)中的 $\exp(c(a\cdot x)^2)$。对 $t=0$ 只需 $u=0$。

对正矩只须证明 $k$ 阶。写 $U=P y_D$，
$W_u=\exp(u\cdot U-t\|U\|^2/2)$。展开为 $k$ 份独立自旋后，未除 $e^{k\psi}$ 的期望为
$$
       \mathbb E\left[\prod_{j=1}^k (W_u F)^{(j)}
             \exp\!\left(t\sum_{j<l}(y_D^{(j)})^{\mathsf T}
                                              Q y_D^{(l)}\right)\right].
$$
用 $1+\sigma$ 和 $(1+\sigma)/\sigma$ 作 Hölder。第一项由[实场比较 (3)](moderate.md#完成低频的平方)取 $\delta=\sigma$ 得
$C_\epsilon\exp(k\psi+Ck\sigma\|u\|^2)$。第二项再按副本对作 Hölder，所需的两份高通重叠强度最多为 $C T k^2/\sigma$。[高通两次支配](high.md#删去块均值的报告)在小写坐标上的算子范数代价为 $C\epsilon^2$，Hilbert–Schmidt 范数一致有界。故高通部分至多 $C_\epsilon$。

对负矩，保持 $W_u$ 不动，只给 $Q y_D$ 增强到精度 $s=2(k+1)t$，所得归一化密度记作 $\widetilde Z$，仍除 $e^\psi$。则
$$
      \mathbb E_{\gamma_s}\widetilde Z
                  \ge C_\epsilon^{-1} e^{-\sigma\|u\|^2},\qquad
      \mathbb E_{\gamma_s}\widetilde Z^2
                  \le C_\epsilon e^{C\sigma\|u\|^2}.
$$
首项用实场比较下界，次项仍用两个副本，此时所需强度至多 $C T k/\sigma$。插值得 $\mathbb E_{\gamma_s}\sqrt{\widetilde Z}$ 也有 $C_\epsilon^{-1}e^{-C\sigma\|u\|^2}$ 下界。两份高通报告分别除以各自噪声标准差后，从 $s$ 到 $t$ 是相关系数 $\sqrt{t/s}$ 的高斯噪声算子。用[反向超收缩](../transport/density.md#把分母从匹配高斯换成真报告)即得 (1)。

## 从零低频值出发

在固定报告处置
$$
        \rho_t(u)=\frac{L_{i,t}(u)}{L_t(u)}
             =\frac{\widehat{x_i w_i x_f w_f}}{\mathbb E[x_i w_i x_f w_f]} .
$$
$L_{i,t}$ 为[一访偏置密度](visitnoise.md#结论)。任给 $\beta>0,\ p<\infty$，可在一开始选足够小的 $\epsilon$，使
$$
              \boxed{\quad
     \mathbb E_\gamma\rho_t(u)^{-p}\le C_\epsilon e^{\beta\|u\|^2}.
                     \quad}                                         \tag{2}
$$
先证 $u=0$。分子 $L_{i,t}(0)$ 在高通噪声下有任意指定的负矩。确实把高通精度改为充分大的固定倍数，低频权仍取 $e^{-t\|P y_D\|^2/2}$。此正读数的一阶积分有正下界，因一访下 $\mathbb E_{\mu_i}\|P y_D\|^2\le C_\epsilon$，可用[带根固定阶](../saturation/newton/moment.md#含一条普通桥的高阶系数)。它还逐份至多为不带低频权的一访高通报告密度，后者由[一访对数似然](visitnoise.md#结论)经边缘化得到一致可积性。因此该正读数的平方根积分有正下界，反向超收缩即得。再对 $L_t(0)$ 用 (1)，可将 $\rho_t(0)^{-1}$ 控制到 $2p$ 阶。

## 低频导数中的体积因子

从 $0$ 到 $u$ 移动，保持 $Q O(t)$ 不变。设 $d=u/\|u\|$，若 $u=0$ 已经完成。按[对数梯度 (2)](perron.md#在最优方向及其附近)，
$$
       |\partial_l\log\rho_t|^2\le p_l(G f)_l,\qquad
            p_l=\partial_{f_l}\log A_t(f)\ge0,\qquad
                           \sum_l f_l p_l=2 .
$$
$G=\widehat{zz^*}$，$z=x+\mathrm i w$。每个 $G$ 均在所用的低频值上计算。将 $|d|$ 拆成 $h_j$，第零层为 $|d_l|\le1/\sqrt n$，其余层为
$2^{j-1}<\sqrt n |d_l|\le 2^j$。置 $v_j=2^{-2j}$。故
$$
           |\operatorname{supp} h_j|\le C n v_j,\qquad
           \|h_j\|_\infty\le(n v_j)^{-1/2},\qquad
           v_j\ge c\epsilon^3
$$
对非空层成立，因 $d$ 在块上常数。令 $a_j=v_j^{-1/3}h_j$。在归一红外格林矩阵下，$a_j$ 的二次型一致有界。确实任一体积至多 $C n v_j$ 的位置集上，$(1+|x-y|)^{-1}$ 的行和至多 $C(n v_j)^{2/3}$，再用 $ng\gtrsim R^2$。因此 $a_j$ 和 $f$ 都可以用 (1) 的平方指数，其中指数系数不依赖 $\epsilon$。此处可将磁窗 $f$ 用逐项支配它的正大盒常数窗 $f_*$ 代替，后者取 $C/\sqrt n$；所有对 $f$ 的二次型都用 $G$ 逐项非负。

对每个 $j$，用底 $f_l\ge c_f/\sqrt n$ 以及 $G$ 半正定，
$$
 \begin{aligned}
       \sum_l (h_j)_l |\partial_l\log\rho_t|
         &\le\Big(\sum_l(h_j)_l p_l\Big)^{1/2}
                                 (h_j^{\mathsf T}G f)^{1/2}\\
         &\le C v_j^{-1/12}
                \left(a_j^{\mathsf T}G a_j+
                             f_*^{\mathsf T}G f_*\right)^{1/2}.
 \end{aligned}                                                       \tag{3}
$$
关键是先保留 $v_j^{1/3}$ 的红外增益。只取 $d$ 的最大坐标会使以下幂次不闭合。

按 (1) 的正负矩和 Jensen，
$$
        \mathbb E_\gamma\exp\big(c_1 k\,a^{\mathsf T}G a\big)
                  \le C_\epsilon\exp(C k\sigma\|u\|^2)
                   \qquad(a=a_j\text{ 或 } f_*),
$$
其中 $c_1>0$ 固定。确实 $G=2\widehat{xx^{\mathsf T}}$，将 (1) 用于 $F=\exp(c(a\cdot x)^2)$ 与分母再作 Cauchy。沿 $s u$，$0\le s\le1$，同样可用这个上界。由于 $\sum_j v_j^{-1/12}\le C\epsilon^{-1/4}$，按这些系数归一并对 $s$ 作 Jensen，(3) 给
$$
      \mathbb E_\gamma\exp\left(
           c_2 k\epsilon^{1/2}
            \left|\int_0^1 \partial_d\log\rho_t(su)\,ds\right|^2
                        \right)
               \le C_\epsilon e^{C k\sigma\|u\|^2}.
$$
乘回 $p\|u\|$ 后用 Young，付出额外指数系数至多 $C p^2/(k\epsilon^{1/2})$。用 $u=0$ 的负矩作 Cauchy，所得总系数随 $\epsilon\downarrow0$ 趋零，证明 (2)。
