# 一枚四次滤波把零端检验限到紧谱窗

**条件定理，研究推导待复核。** 取[零端复频引理](indicial.md)的 W 和[弱交换子有限相对界](../weakform/operator.md#两个结论)。记 $\kappa=\Delta-1/2\in(0,1/4)$，$\nu=1-\kappa$。仍用 $R=\widehat R$，$b=B/2$，$S_t$ 为重数空间的物理伸缩，$Z_s$ 为[楔自同构](criterion.md#同一个楔自同构群)。

## 结论

设[共轭后的磁点](../weakform/scalar.md)在指定实分量上满足标量关系
$$
                     Z_s\phi(0) Z_s^*=c_s\phi(0)
                                      \quad(s\in\mathbb R).
                                                                    \tag{1}
$$
未在这里证明 (1)。它的系数为实乘法群表示，且 $c_s>0$，因为 $c_0=1$ 和 $c_s=c_{s/2}^2$。本页实际只须在真空上有 (1)。

若一次向量没有零半径漏失且 $c_s$ 不恒为一，则必有
$$
     \boxed{\qquad
        0\le\alpha<\kappa,\quad |\tau|<\sqrt{\kappa},\qquad
         \|(b+\tau)w_n\|+
         \|(C-\tau^2-(1-\alpha)^2)w_n\|\longrightarrow0
                        \qquad}                                   \tag{2}
$$
对某列 $w_n\in\operatorname{Dom}C$ 的单位向量成立。对这列还可要求其到 $\{Z_s u(z):s\in\mathbb R,\ \Im z>0\}$ 闭线性张成的距离趋零。若保留零半径漏失，也只须再允许一个例外
$$
                              c_s=e^{-\kappa s}\quad(\forall s).    \tag{3}
$$
即不需要压强前提便有“$c_s$ 恒一，或 (2)，或 (3)”的结论。

因此只要排除一份紧谱窗内的共同近本征列，便能约束底层的响应。$C$ 的候选值严格大于 $\tau^2+\nu^2$。这里既不要求全谱有隙，也没有以未证的底层唯一性代替 (1)。这一步只限制 $c_s$，不单独断言由 $c_s=1$ 得全场共形。

## 一次半径的实际磁迹

对 $h\in\operatorname{Dom}\mathsf M$ 写 $g=\mathcal H_{2\kappa} I^* h$，其中 $I$ 是一次等距，$\mathcal H_{2\kappa}$ 是[高斯酉对合](../atlas/causal.md#标量的一次坐标)。由[一次微分式和图核心](../coboundary/collar.md#表示两个正量)，
$$
           \int_0^\infty |g'(r)|^2 r^{2\kappa-1}dr
                       =\|m I^*h\|^2\le\|\mathsf M h\|^2 .
$$
设 $\ell(h)=g(0)$。由 Cauchy，$|g(r)-g(0)|\le C r^{1-\kappa}\|\mathsf M h\|$，故零端取值存在。以权 $r^{2\kappa-1}$ 在零至 $r$ 上平均，再用[同阈值谱序](../atlas/causal.md#三种半径)，得到
$$
              |\ell(h)|\le K_1 r^{-\kappa}
                          \|\mathbf1_{[0,r]}(R) h\|
                    +K_1 r^{1-\kappa}\|\mathsf M h\| .              \tag{4}
$$
第一项使用 $\|\mathbf1_{[0,r]}(R_1) I^* h\|\le\|\mathbf1_{[0,r]}(R)h\|$。

$\ell$ 就是单磁点真空向量在质量坐标中的配对，差一固定非零常数。确实质量表示的点向量为常数。$g(0)$ 在一次质量高斯上给 $(2\beta)^{-\kappa}$，而对质量常数的配对给 $\Gamma(\kappa)\beta^{-\kappa}/2$，两者的比与 $\beta$ 无关。两份都是 $m$ 图范数上的连续泛函，质量常数用 $\int_0^\infty m^{2\kappa-1}/(1+m^2)dm<\infty$。高斯在该图范数稠密。取 $p,k$ 的固定光滑紧支波包且 $p$ 避开零，就可以把 (1) 用在此泛函上。因此
$$
              \ell(S_t h)=e^{-\kappa t}\ell(h),\qquad
              \ell(Z_s h)=c_{-s}\ell(h).                           \tag{5}
$$
后一式亦只要求 (1) 的真空向量版本，$Z_s$ 保持质量图域且在 $p,k$ 上作恒等。

先在一次半径中取 $g_0(r)$ 为 $r^2$ 的实光滑紧支函数，支在 $r\le1$，零附近为一。置 $h_0=I\mathcal H_{2\kappa}g_0$。它在质量域及物理伸缩生成元域内，$\ell(h_0)=1$，$R$ 的支撑在 $[0,1]$。若一次无零半径漏失，直接取 $h=h_0$。否则，只要 (3) 不成立，可选 $s$ 使 $c_{-s}\ne e^{\kappa s}$。因 $Z_s=S_{-s}$ 在 $R=0$ 部分成立，
$$
                    h=\frac{(Z_s-S_{-s})h_0}{c_{-s}-e^{\kappa s}}
$$
没有零半径分量，$\ell(h)=1$。这时它仍在上述两域内，因 $Z_s$ 保持质量域并与 $S_t$ 交换。它的半径支撑上端有限，故可再作一次固定物理伸缩与常数补偿，使 $0<R\le1$。两种情形都满足[零端复频引理](indicial.md)的测试条件，并由[有方向嵌入](../atlas/causal.md#有方向的嵌入)，$h(x)$ 几乎处处属于结论所取的角闭子空间。确实先对 $h_0$ 的正半径 Fourier 像看出这一点，再用 $S_t$ 的平移和 $Z_s$ 的逐点作用。

## 四次的伸缩滤波

取整多项式
$$
     p_*(z)=\frac{z^2+\kappa^2+(z^4-\kappa^4)/12}{1+\kappa},
                    \qquad m_L(z)=e^{-L p_*(z)}\quad (L\ge1).
$$
在实轴上用 $m_L(z)=\int q_L(t)e^{-izt}\,dt$ 定义 $q_L$，置
$$
                       h_L=\int q_L(t)S_t h\,dt .
$$
这是质量图域内的积分。确实在每个固定水平带内 $m_L$ 沿实方向四次指数衰减，故对每个固定 $L$，$q_L(t)$ 比任意给定指数衰减得快。$m_L(-i\kappa)=1$ 给 $\ell(h_L)=1$。又 $\mathsf M S_t=e^{-t} S_t\mathsf M$，故由 $S_t$ 的谱定理，
$$
        \|\mathsf M h_L\|\le\sup_{x\in\mathbb R}|m_L(x-i)|\,
                           \|\mathsf M h\|
             =e^{(1-\kappa-c_0)L}\|\mathsf M h\|,
                 \qquad c_0=\frac{1-\kappa^4}{12(1+\kappa)}>0.       \tag{6}
$$
等号所用的极值由
$$
     \Re p_*(x-i\alpha)=p_*(-i\alpha)
               +\frac{(1-\alpha^2/2)x^2+x^4/12}{1+\kappa}
                                                                    \tag{7}
$$
直接得到。在正半径上，$\widehat h_L(x)=m_L(x)\widehat h(x)$，此处 $x$ 暂作实频率。

若 $c_s$ 不恒为一，取 $s_0$ 使 $c=c_{-s_0}>1$。用 (4) 于 $Z_{n s_0}h_L$ 及 $r=e^{-L}$。由[质量图界 (2)](indicial.md#能量保证的右端)、(5)–(6) 和 $Z_s$ 保持半径，
$$
       c^n\le K_1 e^{\kappa L}\|\mathbf1_{[0,e^{-L}]}(R)h_L\|
                   +K_1\|\mathsf M h\| e^{K n|s_0|/2-c_0 L}.
$$
取 $n=\lfloor\delta L\rfloor$，固定 $\delta>0$ 足够小。则存在 $\epsilon>0$ 使
$$
                \|\mathbf1_{[0,e^{-L}]}(R)h_L\|
                         \ge c' e^{-(\kappa-\epsilon)L}              \tag{8}
$$
对所有充分大的 $L$ 成立。可预先使 $\epsilon<\kappa$。

## 只移动一个固定的紧频带

取 $T<\sqrt\kappa$ 充分接近 $\sqrt\kappa$，使 $p_*(T)>\kappa$。这是可行的，因为
$$
             p_*(\sqrt\kappa)=\kappa+
                  \frac{\kappa^2-\kappa^4}{12(1+\kappa)}>\kappa .
$$
若 (2) 不成立，则对每个 $0<a<\kappa$，$\widehat h$ 全纯延拓至 $|\Re z|\le T,\ -a\le\Im z\le0$ 的邻域，由[共同近本征列的必要性](indicial.md#在闭矩形上延拓)即得。取 $a>\kappa-\epsilon/2$。在实轴 $|x|>T$ 的逆变换，整个 $L^2$ 范数至多 $e^{-L p_*(T)}\|h\|$，按 (7) 即可。余下的有限段将路径下移至 $\Im z=-a$。延拓值在实轴与原来 $L^2$ Fourier 边值相合，可先从正高度趋零。

在对数半径 $y<-L$，底边被积函数的模至多
$$
              C_{a,T} e^{-L( a+p_*(-ia))} e^{a(y+L)} .
$$
因为 $0<a<\kappa$，有 $p_*(-ia)>0$。对两竖边，(7) 给
$$
       \alpha+\Re p_*(\pm T-i\alpha)\ge p_*(T)
                    \qquad(0\le\alpha\le a).
$$
确实左边对 $\alpha$ 的导数为
$1-(2\alpha+\alpha T^2-\alpha^3/3)/(1+\kappa)>0$，用 $\kappa<1/4$。故每条竖边的积分在 $y<-L$ 处至多
$$
             C_{a,T}e^{-L p_*(T)}
                    \int_0^a e^{\alpha(y+L)}d\alpha .
$$
最后一份积分是 $y+L<0$ 上的固定平方可积函数。三条边的二范数及实轴以外频段的二范数均为 $o(e^{-(\kappa-\epsilon)L})$，与 (8) 矛盾。故 (2) 必成立。

四次项同时在 (6) 与高频尾部给严格余量。整个检验不对任意高频提出统一预解式估计，也未把 $b$ 与 $C$ 看成共同谱乘子。
