# 按连通分量的边界消去大角，提升级别一致的线张力

**研究推导，待复核。** 取[最粗整数流](winding.md#结论)的原齐次 GG 深 Higgs 族。在零增量记 $E=e\sqrt d=e^{-\ell}$，$M$ 是最粗环面边长，$K$ 是真实曲率的整数周期。对角度大的粗键，把经过它的所有面加进同一个区域，在区域中求和后这条键完全消去。只需估计小角边界及区域内的**带符号**真实磁通。

## 结论

存在 $c>0$，固定 $\kappa,d$ 后 $\ell$ 充分大，有
$$
        \boxed{\quad
         \mathbb E\left[
           \mathbf1_{\{K\ne0\}}
                \exp\left(\frac{c\ell^5}{E}\, M\|K\|_1\right)\right]
                               \le \exp(-c\ell^{13}M).
        \quad}                                                      \tag{1}
$$
对 $N\ge1$ 和每层所有充分大的共同容许环面成立，整除条件同[棋盘](winding.md#真实增广律的大角键)。右边只记一份余量，故亦有
$$
              \mathbb P(\|K\|_1\ge a)
                  \le \exp(-c\ell^{13}M-c\ell^5 M a/E)
                    \qquad(a\ge1).
$$
按[常源反射](tension.md#只需一条方向的绕数尾)，原格和连续定标点源的物理质量均满足 $m_b\ge c\,|b|\ell^5/(d E)$。这里 $\ell$ 不随 $N$ 改变。

## 两类异常面

以 $a_l,\widetilde a_l$ 表[真实和理想的末层键主角](winding.md#真实粗曲率的整数部分)，用同一实际末层标量相位规范。定义
$$
            \delta=C_0 E\ell^8,\qquad
            \mathcal L=\{l:|a_l|>\delta
                                 \text{ 或 }\widetilde a_l\ne a_l\}.
$$
固定 $C_0$ 足够大，再令 $\ell$ 充分大使 $\delta<1/4$。设 $\mathcal B$ 是满足以下任一条件的最粗定向面集，每个正向面只计一次。

* 边界含 $\mathcal L$ 的一条键。
* 真实粗面弧度满足 $|F_0(p)|>1/100$。

对任一确定面集 $A$，有
$$
                   \mathbb P(A\subset\mathcal B)
                                      \le e^{-c_0\ell^{13}|A|}.     \tag{2}
$$
确实[大角估计](winding.md#真实增广律的大角键)的证明在每个不碰移除站的键上已经给出 $|a_l|\le C_d E\ell_1^8$，故把其中的 $1/4$ 换成 $\delta$ 后，(6)–(7) 原样成立。理想键与实际键不等需要相邻固定扩大盒中某高度 $j\ge1$ 的真实粗面弧度超过 $1/100$。连同第二类异常，按[同时真面尾](winding.md#真实粗曲率的整数部分)，对任意 $k$ 只充分分离的盒出现这类异常的上界为 $\exp(-c k/E^2)$。从 $A$ 挑出固定正比例个互离盒，枚举每盒所用异常的类别及四边，取较多的一类，即得 (2)。

## 在同一块内作 Stokes 求和

设
$$
             n_0=(F_0-d_{\rm lat}\widetilde a)/(2\pi).
$$
这是闭的整数二上链，周期恰为 $K$。在 $\mathcal B$ 之外，$|2\pi n_0(p)|\le1/100+4\delta<2\pi$，所以 $n_0$ 只支在 $\mathcal B$ 中。把最粗面作图，若两面同属一个基本三胞，或含同一条键，就令它们相邻。这是度数一致有界的图。取 $\mathcal B$ 在此图中的连通分量。每个分量上的 $n_0$ 单独闭合，因为一只三胞中的所有异常面都在同一分量。每个周期非零的分量仍至少有 $M$ 个面。

现在 $A$ 表全部周期非零的分量的并。令 $\sigma\in\{-1,1\}^3$，在正向面上写 $\sigma_p$ 表按 Hodge 星取相应的带号分量。则
$$
       2\pi M\,\sigma\cdot K
        =\sum_{p\in A}\sigma_p F_0(p)
            -\sum_l \big(d_{\rm lat}^*(\mathbf1_A\sigma)\big)_l
                                                        \widetilde a_l.
                                                                    \tag{3}
$$
若 $l\in\mathcal L$，含这条键的每个面都在 $\mathcal B$ 内并且都连通，故或全在 $A$、或全不在 $A$。常系数 $\sigma$ 在整个周期格上满足 $d_{\rm lat}^*\sigma=0$，因而这种 $l$ 在第二项系数为零。其余键 $|\widetilde a_l|\le\delta$。每面只出四项，故
$$
            2\pi M \|K\|_1
                 \le \max_\sigma \sum_{p\in A}\sigma_p F_0(p)
                                            +4\delta |A| .        \tag{4}
$$
这一界用的是完整异常分量。若先只保留非零的整数面，则会漏掉含同一大角键而 $n_0=0$ 的面，第二项未必可消。

## 指数估计

取 $u=\eta\ell^5/E$。对固定的非空候选 $A$，限制在上述随机并集恰等于 $A$ 的事件上，先用 (4) 上盖指数，再将指示放宽到 $A\subset\mathcal B$。对每个 $\sigma$ 用 Cauchy–Schwarz、(2) 和真实粗面平均的 Maxwell 次高斯界，即得
$$
 \begin{aligned}
   \mathbb E\!\left[\mathbf1_{\{\text{并集为 }A\}}
                                      e^{uM\|K\|_1}\right]
    &\le 8\exp\!\left[\left(-c_0\ell^{13}/2+
                     C u\delta+C u^2 E^2\right)|A|\right]\\
    &\le 8\exp(-c_1\ell^{13}|A|).
 \end{aligned}
$$
最后一步先固定 $\eta>0$ 小，因 $u\delta=C_0\eta\ell^{13}$ 且 $u^2 E^2=\eta^2\ell^{10}$。按[有界度图的连通集求和](winding.md#非零周期分量)，对每分量至少 $M$ 个面的全部候选非空并集求和，得 (1)。估计没有条件于 $\mathcal B$ 后仍使用无条件的高斯支配。

## 物理质量

同样取[深窗的最粗尺度](winding.md#更换末层物理单位)，$t\le t_+<4\kappa$，$\lambda=\sqrt{1-t/(4\kappa)}$，$i=\max(0,\lceil\log_5\lambda\rceil)$，$d_i=d5^{-i}$，$E_i=e\sqrt{d_i}=\exp(-\ell_i)$。对 $N>i$，(1) 用 $5^iM,E_i,\ell_i$ 代入。在[格步假设 (3)](tension.md#只需一条方向的绕数尾)取 $h_*=c\epsilon\ell_i^5/(d_i E_i)$，因此
$$
       \boxed{\qquad
              m_b(t)\ge\frac{c\,\ell_i^5}{e d_i^{3/2}}\,|b| ,
                \qquad
              \frac{m_J(t)}{\inf_{b\ne0}m_b(t)}
                      \le C\, E_i/\ell_i^5 .
       \qquad}                                                      \tag{5}
$$
原格物理质量同样有第一项下界。恒实源压强在 $|H|_\infty\le c\ell_i^5/(e d_i^{3/2})$ 为零。此范围内有限环面配分生成函数对复源的实部也有一致估计；这里用固定层的共同容许倍数，不改全环面的反项。结果仍未将 $e^{-1}$ 乘对数幂改为有固定系数的 $e^{-2}$ 代价，其中 $e$ 指物理电荷。
