# 正距量子互信息的端点一阶律

**研究推导，待复核。** [中点一阶式](midpoint.md)在两态都可能有核时给出二次余项。此处改在单个场的实际输出上取一阶。对两块正离区域，估计仍与测量阶数无关，可在精度改变时使用同一条界。

## 一份共同纯化中的梯度

给同一二槽矩阵代数上的两态 $\rho,\sigma$，设有产品态 $a\otimes b$ 及 $K\ge1$ 满足
$$
                        \rho,\sigma\le K\,a\otimes b .
$$
若起初各有一份产品上盖，则每边的两个参考态各取算术平均，$K$ 只多四倍。取任意共同纯化空间中的单位向量 $\xi,\zeta$，分别给 $\rho,\sigma$，记 $0<d=\|\zeta-\xi\|\le1$。定义
$$
  H_\rho=\log\rho-\log\rho_A\otimes1-1\otimes\log\rho_B,\qquad
  G_\rho(\xi)=(H_\rho-I_\rho)\xi,\quad
  I_\rho=I_\rho(A:B).
$$
对数在相应支撑上取值，补角取零，向量上均隐含辅助槽恒等。则
$$
 \boxed{\begin{aligned}
   \|G_\rho(\xi)\|&\le C(1+\log K),\\
   \|G_\sigma(\zeta)-G_\rho(\xi)\|
                  &\le C d\,[1+\log(K/d)],\\
   |I_\sigma-I_\rho-2\operatorname{Re}
                  \langle G_\rho(\xi),\zeta-\xi\rangle|
                  &\le C d^2[1+\log(K/d)] .
 \end{aligned}}                                                      \tag{1}
$$
特别可取实现 Bures 距离的纯化。未把 $\rho$ 的梯度同一个对称混合参考的梯度混用。

## 两侧谱尾

设 $r$ 为 $\xi$ 在一组槽上的边缘，$r\le K w$，$w$ 是该组槽的固定参考态。在 $w$ 的支撑上取 $r,w$ 的两份正谱投影 $p_\lambda,q_\mu$，不把零本征值列入。则 $q_\mu p_\lambda\xi$ 两两正交，因
$$
  \langle q_\mu p_\lambda \xi,q_{\mu'}p_{\lambda'}\xi\rangle
                  =\delta_{\mu\mu'}\delta_{\lambda\lambda'}\,
                                      \lambda\operatorname{Tr}(p_\lambda q_\mu).
$$
相应平方范数给出总量一的联合测度。对 $x=\log(\lambda/\mu)$，
$$
    E e^{-x}\le1,\qquad E e^{x}=\operatorname{Tr}(r^2 w^{-1})\le K .
                                                                    \tag{2}
$$
第二项由 $r^{1/2}w^{-1}r^{1/2}\le K$。于是
$\|(\log r-\log w)\xi\|\le C(1+\log K)$。在联合槽及两边分别用 $w=a\otimes b,a,b$，参考对数相消，得 (1) 第一式。

## 统一截去相对频率

对两份纯化，记另一边缘为 $s$，仍有 $s\le K w$。实数 $u$ 的幂 $r^{iu}$ 在核上补为一。令
$$
              V_r(u)\xi=w^{-iu}r^{iu}\xi .
$$
有
$$
               \|V_r(u)\xi-V_s(u)\zeta\|\le C(1+|u|)d .              \tag{3}
$$
事实上 $\|(r^{iu}-s^{iu})\xi\|^2$ 在 $r,s$ 的两份谱投影上依次展开，得到
$\sum_{\lambda,\nu}\lambda|\lambda^{iu}-\nu^{iu}|^2
                         \operatorname{Tr}(p_\lambda p'_\nu)$。
这里包括 $s$ 的核。每项的数值系数至多
$C(1+|u|)^2(\sqrt\lambda-\sqrt\nu)^2$，只要分开两数相差两倍以内和以外。又
$$
                   \|\sqrt r-\sqrt s\|_2^2
                       \le 2d_{\rm B}(r,s)^2\le 2d^2 .
$$
给出第一步。取酉 $U$ 使 $\operatorname{Tr}\sqrt r\sqrt s U=
\operatorname{Tr}|\sqrt r\sqrt s|$，按
$(r^{1/4}s^{1/4})(s^{1/4}U r^{1/4})$ 用二范 Cauchy，第二因子二范平方至多一，得到
$(\operatorname{Tr}|\sqrt r\sqrt s|)^2\le\operatorname{Tr}\sqrt r\sqrt s$。
合并并使用幂的酉性即证 (3)。

取光滑紧支函数 $\chi$ 在 $[-1,1]$ 上等于一，以 Schwartz 核 $k_L$ 使
$$
        \int k_L(u)e^{iux}du=x\chi(x/L),\qquad
        \int |k_L(u)|(1+|u|)\,du\le C L\quad(L\ge1).
$$
后一项由 $k_L(u)=L^2 k_1(Lu)$ 得出。用 (2) 的向量分解，$\int k_L(u)V_r(u)\xi\,du$ 与 $(\log r-\log w)\xi$ 的平方误差至多
$C E[x^2\mathbf1_{|x|>L}]\le C K e^{-L/2}$。选
$L=C_0(1+\log(K/d))$，再用 (3) 得
$$
      \|(\log r-\log w)\xi-(\log s-\log w)\zeta\|
                        \le C d[1+\log(K/d)] .                       \tag{4}
$$
三次相加即得 $H_\rho\xi$ 的版本。取各自与真空向量的内积，再减去相应的标量投影，得到 (1) 第二式。

## 真正的端点余项

置 $\xi_t=((1-t)\xi+t\zeta)/\|(1-t)\xi+t\zeta\|$，$r_t$ 为其联合边缘。分母平方为 $1-t(1-t)d^2\ge3/4$。纯态投影的凸性给 $r_t\le 2K a\otimes b$，且
$\|\dot\xi_t\|\le C d,\ \|\xi_t-\xi\|\le Ctd$。在 $td$ 不小时可直接用 (1) 首项。各边缘的有限熵沿纯化路径连续可微，给
$$
                \frac{d}{dt}I_{r_t}
                          =2\operatorname{Re}
                                \langle G_{r_t}(\xi_t),\dot\xi_t\rangle .
$$
在核发生变化时也成立。将边缘的纯化矩阵 $X$ 放到自伴块矩阵的两条非对角上，熵是该块矩阵的 $-x^2\log x^2$ 函数的迹的一半。该函数在零也连续可微，按一阶一致多项式逼近求迹导数即可。去中心项因路径为单位向量而消去。对上式积分并用已证第二式，即得 (1) 末项。

## 正离物理片给出统一产品上盖

对[每个磁聚点的物理网](intrinsic.md)，取 $\mathcal A$ 在同一有界时空框内，$\mathcal B$ 可以无界，只要
$$
      [\alpha_u(\mathcal A),\mathcal B]=0\qquad(|u|<r,\quad0<r\le1).
$$
对这两个代数上的任意两份有限矩阵输出，真空联合态都有上述产品上盖，且任给 $\epsilon>0$，
$$
                         \log K\le C_\epsilon r^{-2-\epsilon} .     \tag{5}
$$
常数还依赖固定有界框，与磁场及输出维数无关。这里给出在整个物理空间使用[实时间空档公式](../equality/phase.md#只要求实时间有一个空档)的细节。

按[带上有限秩逼近 (5)](../modular/transport.md#从单次压缩到单位球)，在全部局部物理向量上，
$$
     X\longmapsto\Pi_L X\Omega
$$
有秩 $n$ 的正规线性逼近，误差至多 $C e^{C(1+L)^\delta} n^{-10}$，其中 $\delta=(2+\alpha)/(3+\alpha)$。具体用引文中在 (5) 后的 Auerbach 逼近，将右输入取为真空。空间框只须用包住整个时空框的一只固定坐标矩形，按[水平投影](../armmotion/boost.md#水平投影与物理网)及正规商的中央支撑提升即可。$\alpha$ 取充分小正数，由[全部尺度的压强](bound.md)允许。

将上式在能带 $L/2<E\le L$ 上左乘[空档函数 (5)](../equality/phase.md#只要求实时间有一个空档) $h_r(H)$，$L=2,4,8,\ldots$，再用一次 $0\le E\le1$。在各带用 $n=1,2,4,\ldots$ 的相邻秩近似相减，在差的值域中取正交基。由差的秩至多 $3n$，每个 $n$ 的系数范数平方根和至多
$$
                   C n^{-4}\exp\{C(1+L)^\delta-c(rL)^\beta\},
                         \qquad \delta<\beta<1 .
$$
初项直接用同一个上盖。与另一侧的向量相乘，在空档公式的两项都这样做。先取 $\alpha$ 小再取 $\beta$ 近一，$\beta\delta/(\beta-\delta)<2+\epsilon$。按 $n,L$ 求和，真空联合泛函得到正规张量分解，系数两侧范数乘积的平方根和至多 $\exp(C_\epsilon r^{-2-\epsilon})$。按[正乘积支配 (6)](../equality/phase.md#互信息和有限测量)将每项分解为正负部分，两侧分别按系数的平方根平均即得 (5)，经任意保幺完全正读取后保持。

特别对[跨聚点的联合矩阵态集](experiment.md#试验和结论)，每份固定正距试验都有 (1)，适用于任意两场的两份实际输出。不同输出若有不同产品参考，先如第一节所述合并。没有对相接区域的全部互信息声称 (5)。
