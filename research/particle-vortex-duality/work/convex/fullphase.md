# 粗糙虚磁源的严格热效应

**研究定理，推导待复核。** 在[实磁源](thermalsource.md)的同一 GG 联合律和局部热改权下，对非零光滑紧支 $u\ge0$ 和任意实 $h\in L^2(\mathbb R^3;\mathbb R^3)$，
$$
            \boxed{\quad
                  \operatorname{Cov}(T(u),\cos Y(h))>0
                                  \quad\Longleftrightarrow\quad
                            P_T h\ne0 .
                        \quad}                                      \tag{1}
$$
仍有相同的紧集一致性。这里 $Y=J/c_e$。本页去掉[平移的半阶条件](thermalsource.md#一份虚磁源)，使用二阶磁响应的质量平均在高动量多出两阶的衰减。

## 混合导数

以下取实质量 $s$ 的齐次右真空。置
$$
       M_s(k)=E_s e^{iY(k)},\qquad
       m_s(k)=E_s[T(u_0)e^{iY(k)}]/M_s(k),
       \qquad
       A_s(p,p)=-\operatorname{Cov}_s(T(u_0),Y(p)^2),
$$
其中 $u_0$ 是任意固定非零非负光滑紧支窗。$p,k$ 均为实 $L^2$ 磁窗。固定质量段 $[a,b]$ 和 $L^2$ 半径 $R$。对任意 $\|k\|_2\le R$ 有
$$
   |D m_s(k)[p]| \le C_R A_s(p,p)^{1/2},\qquad
   |D^2 m_s(k)[p,v]| \le C_R A_s(p,p)^{1/2}\|v\|_2 .
                                                                    \tag{2}
$$

按[热差正核 (2)](localresponse.md#乘对称热权仍有正核)取 $L=1$ 并作 Hermitian 延拓。直接展开独立两份，利用反号对称，得
$$
          K_{u_0}(Y(p),e^{iY(k)})
                            =2i M_s(k)^2 Dm_s(k)[p] .
$$
第一行的平方范数为 $2 A_s(p,p)$。第二行的范数和它沿 $v$ 的导数的范数分别至多 $C$ 和 $C\|v\|_2$，因为取对角元后，两个相位模均为一，再由 Hölder 和固定热窗二阶、磁窗四阶的界即可。核微分亦可在原期望中作。$M_s(k)\ge e^{-R^2/2}$ 且 $|DM_s(k)[v]|\le \|v\|_2$。故对上式及其沿 $v$ 的一阶导数用 Cauchy 即得 (2)。

由[热导数正测度](../gauge/thermal.md#导数作为正测度)和[高动量质量差 (1)](../gauge/ultraviolet.md#结论)，
$$
 \begin{aligned}
  \int_a^b A_s(p,p)\,ds
    &\le 2e\|u_0\|_\infty
        \big[E_{b-}Y(p)^2-E_{a+}Y(p)^2\big]\\
    &\le C_{a,b}\int
        \frac{|P_T(\xi)\widehat p(\xi)|^2}{1+|\xi|^2}
                   \frac{d^3\xi}{(2\pi)^3}
       = C_{a,b}\|P_T p\|_{H^{-1}}^2 .
 \end{aligned}                                                      \tag{3}
$$
第一步也见[同时比较所有区间](../current/response.md#同时比较所有区间)。热窗非负且由常数上控即可把固定窗的导数换成全空间的上界。结合 (2) 后，磁 Hessian 在质量平均下从 $L^2$ 延至一槽 $H^{-1}$。

## 共同周期

若 (1) 左端为零，按[虚源周期的证明](thermalsource.md#一份虚磁源)，等号在一切同步紧支实热改权下仍成立。按[齐次质量耗尽](../gauge/unique.md#结论)传递至任一其它可微点真空。取 $u_0$ 非零非负，支集严格包含于 $\{u>0\}$。平移 $u_0$ 和应用同一核，存在 $\delta>0$ 使每个 $|z|<\delta$ 的 $\tau_z h$ 都是同一函数 $m_s$ 的周期，对几乎每个 $s\in(a,b)$ 同时成立。

固定 $0<|y|<\delta$，取
$$
               p_j=\tau_{jy/n}h-\tau_{(j-1)y/n}h,
                      \qquad j=1,\ldots,n .
$$
仍然每个 $p_j$ 是周期。沿一个周期作 Taylor 积分，再按 (2)–(3) 估计，得到
$$
    \int_a^b |D m_s(k)[p_j]|\,ds
              \le C_{a,b,k,h}\|P_T p_j\|_{H^{-1}}\|p_j\|_2 .
$$
这里沿途 $\|k+\theta p_j\|_2\le \|k\|_2+2\|h\|_2$。由 Fourier 变换和强平移连续性，
$$
        \|P_T p_j\|_{H^{-1}}\le |y|\,\|h\|_2/n,\qquad
                \|p_j\|_2=\|\tau_{y/n}h-h\|_2=o(1).
$$
求和并令 $n\to\infty$，得 $D m_s(k)[p]=0$ 对几乎每个 $s$ 成立，其中 $p=\tau_y h-h$。只取可数个 $k=\theta p$、$\theta$ 有理，可选一枚共同可微质量 $s$，由连续性得 $m_s(\theta p)$ 是实轴上的常数。于是
$$
                     A_s(p,p)=D^2m_s(0)[p,p]=0 .
$$
由[每窗严格响应](localresponse.md)有 $P_T p=0$。这使 $P_T h$ 在一枚非零平移下不变，平方可积性迫使它为零，证明严格性。纯梯度和紧集一致性同该页。
