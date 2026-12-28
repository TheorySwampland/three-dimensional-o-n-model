# 把磁输出余项移到坐标的一份二次修正

**原格研究推导，待复核。** C197 在 [C196](second.md#结论) 的同一低速窗口，$x=x^\sharp$，$D_{\rm m}$ 是实际对称矩阵 $D$ 的磁压缩，$\Lambda=A_{\rm m}^{-1}D\Phi(x)$。记 $\Theta(z)=\ell R_\ell(z)^{-1}$，它在零附近全纯，$\Theta(0)=1$。$h=h(Z_t^0)$ 为 [C183](detector.md#结论) 的活动读数。

## 结论

取 [C196](second.md#结论) 的实际读数 $Y_{\rm m}$，令
$$
          \widehat x=x+\Lambda^{-1}Y_{\rm m},
            \qquad
          p_{\rm m}=\ell^{-1}\Theta(D_{\rm m})
                                      \Lambda\,\widetilde F(\widehat x).
$$
在每个报告步 $[t_i,t_{i+1}]$ 内，包括端点及一切中间时刻，有某 $\delta>0$ 使
$$
 \boxed{\begin{aligned}
       |\widehat x-x|&=O(a^2),\qquad
              \Lambda\widehat x'= V_{\rm m}+O(a^\delta w)+\mathrm{tail},\\
       p_{\rm m}&=V_{\rm m}-\tfrac12P_{\rm m}\mathcal T(h,h)
                                    +O(a^{2+\delta})+\mathrm{tail}.
 \end{aligned}}                                                     \tag{1}
$$
首行微分处几乎处处。存在一份局部 Lipschitz 原函数 $U_\ell$，只由驻定磁数据及步长确定，满足
$$
 \boxed{\begin{aligned}
       |U_\ell(y)|&\le C|f(y)|^{1+\delta},\\
       \frac1\ell\Delta U_\ell(\widehat x)
          &=\int_{t_i}^{t_{i+1}}
              \left(|V_{\rm m}|^2-\tfrac12\mathcal T(V_{\rm m},h,h)\right)dt
                         +O(a^{2+\delta}w)+\mathrm{tail}_i .
 \end{aligned}}                                                     \tag{2}
$$
若磁层为空，各式省去且 $U_\ell=0$。一步的势取 $1/\ell$，因为 $\widetilde F$ 是一步的位移，时间导数用每单位对数尺度的速度。

## 求一次导数相容式

[磁块与导数 (1)](jacobian.md#两种导数精度) 在 $t_i$ 处给
$$
       \Lambda D\widetilde F(x)\Lambda^{-1}
                        =e^{-\ell D_{\rm m}}-1+O(a^\delta)
                        =-R_\ell(D_{\rm m})D_{\rm m}+O(a^\delta).
                                                                    \tag{3}
$$
这里 $L_t$ 换为 $\Lambda$ 用 [C192 (1)](match.md#结论) 的正幂，$d^{\delta_0}$ 可统一改为较小的 $a^\delta$。因 $x',\Lambda',D'=O(w)$，$D^2\widetilde F$ 有界，同一步内 (3) 保持。$\widehat x-x$ 为 $O(a^2)$ 由端点及 $Y_{\rm m}'$ 的上盖给出，故导数式也可在 $\widehat x$ 使用。首行的速度由 C192、C196 及乘积微分给出。

在 $t_i$ 处作普通 Taylor。把 $\Lambda^{-1}Y_{\rm m}$ 代入 (3)，乘 $R_\ell^{-1}$，恰给 $-D_{\rm m}Y_{\rm m}$ 至 $O(a^{2+\delta})$，与 C196 的正项相消。得 (1) 第二行在步首的结论。步内 $\widetilde F(\widehat x)=O(a^2)$，用 (3) 对 $p_{\rm m}$ 微分，得
$$
         p_{\rm m}'=-D_{\rm m} V_{\rm m}+
                                           O(a^\delta w)+\mathrm{tail}.
$$
其余矩阵的导数均为 $O(w)$。由 $\|[P_{\rm m},D]\|=O(a)$、$V'=-D V+O(w^2)$，相同的式子也适用于 $V_{\rm m}$。$\mathcal T(h,h)$ 的导数为 $O(a w)+\mathrm{tail}$，故 (1) 沿步成立。只选择一个固定 $\delta$，不按速度大小重新选择。

## 原函数用相同步长的配对

在 [C189](metric.md#结论) 的构造中取
$$
     \mathcal G_\ell(y)=\widetilde K(y)^\mathsf T
        \operatorname{sym}\left(
           H_0(y)\,g_0(D_F(y))^{-1}\Theta(D_F(y))\right)
                                                  \widetilde K(y).
$$
这里 $D_F$ 是 [C188](twopoint.md#结论) 的解析矩阵。由该页横向弧等式和 [C189 的主化相除](metric.md#对主化的不同重数同时相除)，$\alpha_\ell=\langle\mathcal G_\ell\widetilde F,dy\rangle$ 满足 $|\alpha_\ell|+|\mathrm d\alpha_\ell|\le C |f|$。取 [C186 (2)](curl.md#结论) 对此一形式的 $U_\ell$。按 [C190 (1)](window.md#结论) 的同一代入，在步首有
$$
         \mathcal G_\ell(\widehat x)=
               \Lambda^\mathsf T\Theta(D_{\rm m})\Lambda + O(a^\delta).
$$
从 $z$ 到 $\widehat x$ 的位移为 $O(d^{1-o(1)}+a^2)$，$\mathcal G_\ell$ 有界 Lipschitz。所有矩阵在一步内的增量至多 $O(w)+\mathrm{tail}$，故配对式在全步使用。又 $|f(\widehat x)|\lesssim|\widetilde F(\widehat x)|=O(a^2)$，原函数的积分误差至多 $C a^{2+2\delta}w$ 加尾。因此
$$
       \frac1\ell\Delta U_\ell(\widehat x)
                 =\int_{t_i}^{t_{i+1}}\langle p_{\rm m},
                           \Lambda\widehat x'\rangle\,dt
                              +O(a^{2+\delta}w)+\mathrm{tail}_i .
$$
用 (1) 即得 (2)。不须逐点要求 $U_\ell$ 在这条曲线上可微。
