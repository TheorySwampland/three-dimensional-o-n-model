# 把回归内盒与无穷远外腿接在同一份样本上

**研究推导，待复核。** 取[零漂移内盒](origin.md#结论)与[无穷远的强极限](end.md#结论)的同一模型、端点及假设。记 $S=\widehat S_\omega$，$M_\infty,T_\infty$ 为这份样本上取得的极限。以下是先在连续极限中作的接合。

## 结论

对几乎每份 $h_0>0$ 的典型样本，可在[内盒回归](origin.md#结论)取到
$$
               \boxed{\qquad M=M_\infty,\qquad T=T_\infty .\qquad} \tag{1}
$$
特别有
$$
 \begin{aligned}
 &M(g,g)>0 \qquad(g\ge0,\quad g\ne0),\\
 &\lim_{R\to\infty}T(a_R;g,h)=M(g,h),\qquad
   T(b;b,b)>0\quad\text{对某份非负光滑内支窗 }b .
 \end{aligned}                                                       \tag{2}
$$
$a_R$ 遍取[任意单位势窗 (1)](end.md#结论)。对任一固定实窗 $g$，$T(\cdot;g,g)$ 是正测度，记为 $N_g$。有
$$
 \boxed{\quad
      \frac1{p(R)}
          \left\|N_g-M(g,g)\,G(x)\,dx\right\|_{\rm TV(B_{C R})}
                        \longrightarrow0
          \quad (R=2^j\to\infty,\ h_j>0)
     \quad}                                                         \tag{3}
$$
对每个固定 $C>0$ 成立。没有在内尺度、外尺度和原格距同时变动时断言此界。

## 先移动样本

按[平稳化的换算 (3)](mean.md#先将平稳化中的倍率因子移走)，$r=2^{-k}$，$\omega'=\tau^{-k}\omega$。取原点为内盒中心。固定光滑非负紧支窗 $a$，在 $Q_1$ 上为一，$A_\omega=(G_\omega a)(0)$ 有统一正底。这里只把 $A_\omega$ 用于本窗的势。置
$$
        a^\leftarrow(y)
             =\frac{r^3 C_r}{A_\omega}a(ry),\qquad
        C_r=r^{-3}\int_{Q_r}G_\omega,\qquad \delta_r=C_r^{-1}.
$$
则 $G_{\omega'}a^\leftarrow(0)=1$。它在移动后的样本上是尺度 $R=1/r$ 的 (1) 型外窗，常数统一，因为 $p_{\omega'}(R)=p_\omega(1)/(r^3 C_r)$。在 $h_0(\omega)>0$ 时有 $h_k(\omega')>0$。直接在同一份缩放上读
$$
 \begin{aligned}
  \frac{S_\omega(a,a;g_r,h_r)}{\delta_r A_\omega^2}
                   &=S_{\omega'}(a^\leftarrow,a^\leftarrow;g,h),\\
  \frac{S_\omega(a,f_r;g_r,h_r)}{\delta_r A_\omega}
                   &=S_{\omega'}(a^\leftarrow,f;g,h).
 \end{aligned}                                                       \tag{4}
$$
$g_r$ 等均按[小盒坐标](origin.md#结论)取样。

对**固定**样本 $\omega'$，若 $h_k(\omega')>0$，由[无穷远的强极限](end.md#结论)得 (4) 右边与 $M_\infty^{\omega'}(g,h),T_\infty^{\omega'}(f;g,h)$ 的差趋零。这里按 $\omega=\tau^k\omega'$ 回读 $a^\leftarrow$，它的形状变动不影响结论。两份极限均可测，因为先沿 $h_j>0$ 用一份固定形状的窗按中心势归一即可读到。以 $h_k(\omega')>0$ 作指示，将两份绝对误差截在一，取遍历分量的期望。由有界收敛趋零。对每个 $k$ 依平稳性把所得概率式换回 $\omega$，此时指示换回 $h_0(\omega)>0$。因此对该事件，(4) 左边与**位移后**两份极限的截断误差按样本平均趋零。

## 选同一列

将 $M_\infty,T_\infty$ 的可数稠密测试加入回访坐标。在上述截断误差的前缀平均中同时带入[秩一选取](mean.md#返回单个小窗)所用的绝对误差，后者包含[覆盖任意内盒](origin.md#先把外腿的零势部分去掉)所需的各个固定形状。每一种前缀平均在期望下趋零，故可取共同的前缀子列使它们几乎处处趋零。在 $h_0>0$ 的典型样本上，每个指定的开邻域的回访有正下密度。因此可沿回访令所有这些误差趋零，且移动后的两个极限也回到原来的值。

(4) 和[收缩内盒的公式 (1)](origin.md#结论)遂在同一列给 (1)。全部连续紧支窗由逐紧集一致界恢复。对任意固定球心只须同时平移，窗族在球心紧集上紧，仍可用同一列。这一步没有从每个固定倍率上已知的回归，直接推断对移动的外窗也有一致误差。

## 三腿有非零的一项

由[无穷远极限 (2)–(4)](end.md#结论)，对 $g=h$，$T(f;g,g)=\langle v_f,W_g\rangle$ 先在非负 $g$ 上成立。$f=a_R$ 时趋于 $\|W_g\|^2=M(g,g)$，再极化给 (2) 中的极限。一般有号 $g$ 下，$T(f;g,g)$ 对 $f\ge0$ 非负，因在 $S(a_R,f;g,g)$ 中一对非负。因此确实为正测度。

取非负非零光滑窗 $g$，可取一份足够远的光滑非负 $a_R$ 使 $T(a_R;g,g)>0$。对 $b=g+t a_R$，$t>0$，有
$$
                 T(b;b,b)\ge t T(a_R;b,b)>0
$$
只须 $t$ 足够小，得 (2) 末项。

最后对 $B_{CR}$ 中任意 $0\le w_R\le1$ 的连续紧支窗，将 $w_R/p(R)$ 加上一份固定形状、中心势为一的外窗。所得中心势在 $[1,C']$，按它归一后仍是允许的窗。由 (2) 减去固定形状的项，就有
$$
       p(R)^{-1}\left[N_g(w_R)-M(g,g)(G w_R)(0)\right]\to0 .
$$
如一致性不成立，取一列违反的窗就会违反 (2)。拆正负，再从连续测试恢复全变差，得到 (3)。
