# 降能的单极板与中性低能尾

**研究推导，待复核。** 固定一份[实齐次质量的 GG 连续律](../current/unique.md#结论)，可取任一指定单侧真空。只取单一非零荷 $b$，假定 $m=m_b>0$。使用[各质量下的能量域及类空交换](../lattice/fullmass.md#结论)、[谱底与尖锥](addition.md#结论)。下文不假定中性扇区有隙，也不假定任何质量面孤立。

## 结论

选 $0<\lambda<m/8$。记 $P_\pm$ 为荷 $\pm b$ 上 $H\le m+\lambda$ 的投影，$P^0_I$ 为中性扇区在能量集 $I$ 上的投影。$B$ 为固定的一张 Euclidean 板，从 $-b$ 到零，允许整数点单极及固定个数的线性磁通，时间严格分离，两侧各留正余量。线性槽可在各自的开时间带内用紧支光滑体积窗。$B(x)$ 为板的空间平移。以 $\Lambda=L_0\mathbb Z^2$ 为固定空间网格。则
$$
       \boxed{\quad
        \sum_{x\in\Lambda}\|P^0_{[0,\lambda]} B(x)P_-\xi\|^2
                                         \le C_B\|\xi\|^2 .
              \quad}                                               \tag{1}
$$
对另一荷号亦同，常数可依赖 $L_0$。取[单点扩散向量](middle-charge.md#单点与另一荷扇区)
$$
                 v_L=\sqrt L\,e^{-L(H-m)}
                                   \mathcal M_{-b}(0)\Omega .
$$
则对任意 $L,d\to\infty$，
$$
    \boxed{\quad
      \sup_{z\in\mathbb R^2}
       \sum_{x\in\Lambda}
       \|e^{-dH}P^0_{(0,\lambda]} B(x)P_- U(0,z)v_L\|^2
                                                 \longrightarrow0 .
              \quad}                                               \tag{2}
$$

还有[两倍荷的中段估计](middle-charge.md#加上有限实磁通源) (5) 的改进。只需
$$
                       \ker (H|_{\mathcal H_{2b}})=0               \tag{3}
$$
即可使其在 $L_\pm\asymp T\to\infty$ 时成立。这里 (3) 允许 $m_{2b}=0$。按[不变向量的检出](../lattice/invariant.md#零能量的可见性)，它等价于 $2b$ 单极没有正平台。

## 将分时 Euclidean 板变成近局域降能算子

先在两端 $H\le E_*$ 的固定能带之间考虑任意分时板 $B$，要求其能量转移落在一给定紧区间 $I$，即只在一对差集包含于 $I$ 的外部能带之间恢复原矩阵元。给定稍大的开区间 $I'$，可构造 $A$，使
$$
 \begin{gathered}
   \operatorname{supp}\widehat{\alpha_t(A)}
                                      \ \subset\ I',\qquad
   P_{\rm out} A e^{-sH}P_{\rm in}=P_{\rm out} B P_{\rm in}.
 \end{gathered}                                                    \tag{4}
$$
$s$ 是板的全宽，转移约定为输出能量减输入能量。$A$ 及其形式伴随保持[共同能量域](../lattice/fullmass.md#结论)，在每一输出半范数下可用局域于时空半径 $r$ 的实时间平滑场词逼近，误差 $O_N(r^{-N})$ 乘一份固定输入半范数。对于保持各时间隙和两外余量有正下界、点及测试支撑在固定紧集的族，可在固定词长、测试有界时取共同常数。

具体写板为
$$
         e^{-s_0H} B_1 e^{-s_1H} B_2\cdots B_n e^{-s_nH},
             \qquad s_i>0,\quad s=\sum s_i.
$$
先固定点和各槽的时间。记中间能量为 $E_0,\ldots,E_n$，$E_n$ 为输入。令 $\omega_j=E_{j-1}-E_j$，$z_l=\sum_{j>l}\omega_j=E_l-E_n$。选择 $\rho\in C^\infty$ 在 $[-E_*,\infty)$ 恒一，在 $(-\infty,-E_*-1]$ 为零。取 $\chi$ 光滑紧支于 $I'$ 且在 $I$ 的邻域为一。对各槽实时间平移乘积用联合测试，其 Fourier 乘子为
$$
                  \chi(z_0)\prod_{l=0}^{n-1}
                             \rho(z_l)e^{-s_l z_l}.
$$
它在全部 $\omega$ 上指数下降，任意固定阶导数也有共同指数下降，因各 $z_l$ 独立且在支撑上有共同下界。由 $E_n\le E_*$ 和 $\omega_1+\cdots+\omega_n\in I$，乘回 $e^{-sE_n}$ 即得原板全部传播，给 (4)。有开时间窗时最后逐槽积分，板的总宽不变。

为核对近局域性，逆变换是窄复条带内的解析函数，在稍窄条带按所有实坐标任意幂快降。以阶数 $1<\beta<2$ 的紧支 Gevrey 单位分割在实时间各坐标分成边长固定的整数盒。每盒的至 $k$ 阶导数上界为 $C_N(1+|a|)^{-N}C^k(k!)^\beta$，$a$ 为盒中心。取稍大的盒作 Fourier 级数，并给每槽乘在原支撑恒一、支在大盒内的同阶平顶窗。频率 $j\in\mathbb Z^n$ 的系数至多
$$
                  C_N(1+|a|)^{-N}e^{-c |j|^{1/\beta}} .
$$
各槽因此是普通实时间紧支场，带一份额外频移。按[逐带分部积分 (6)](../lattice/real.md#共同的实时间测试域)，带差下降改为 $e^{-c'(1+|\Delta E+\nu_j|)^{1/\beta}}$ 乘原有次指数能带增长，$\nu_j$ 为相应的固定倍频率。与上述系数相乘后仍保留原带差下降及频率下降，常数缩小即可。由此按共同域半范数可绝对求和，截去远盒的误差任意幂小，反序伴随亦然。紧能带间的乘子计算可先截断中间谱，再用此支配和正时间板的能量尾分别撤去，未对裸点型使用通常的 Schwartz 场假设。

## 降能和平方和

将 (4) 用在 $P_-$ 到 $P^0_{[0,\lambda]}$，使 $I'$ 全在 $(-\infty,-m/2)$ 内。写 $P_0=P^0_{[0,\lambda]}$。则 $A(x)P_0=0$，因而
$$
       P_0 A(x) A(y)^* P_0=P_0[A(x),A(y)^*]P_0 .
$$
右边范数至多 $C_N(1+|x-y|)^{-N}$。确实在远处将两份近局域近似的支撑都限到间距的八分之一，主项由类空交换消失，余项用有限能量输入及上节估计。按矩阵 Schur 界，任意有限 $F\subset\Lambda$ 上的行列算子 $(P_0 A(x) A(y)^* P_0)_{x,y\in F}$ 有共同范数上界。这里 $A(y)^*P_0$ 输出在共同有界能带，后续 $A(x)$ 都有意义。故
$$
                   \sum_{x\in\Lambda}\|P_0 A(x)\xi\|^2
                                                 \le C\|\xi\|^2 .
                                                                    \tag{5}
$$
再作用于 $e^{-sH}P_-\xi$ 即得 (1)。同理对任意固定的严格正能量转移近局域算子 $Y$，用 $Y^*$ 代替 $A$，$\mathbf1_{H\le\lambda}$ 代替 $P_0$，只要转移下界超过 $\lambda$，就有
$$
       \left\|\int u(y)Y(y)\mathbf1_{H\le\lambda}\,d^2y\right\|
                                              \le C_Y\|u\|_2.       \tag{6}
$$
这是连续版本的同一估计取伴随，亦见[散射包的统一范数](../lattice/scattering.md#紧能量转移及统一范数)。只用能量转移的严格符号和近局域误差。

## 非真空的尾

因为 $e^{-sH}v_L=e^{-ms}\sqrt{L/(L+s)}\, v_{L+s}$，在 (5) 里只须使用原来的单点扩散向量。记
$$
             g_L(p)=\sqrt L\,e^{-L(E_m(p)-m)},\qquad
                     E_m(p)=\sqrt{m^2+|p|^2}.
$$
按[不孤立时的空间滤波](middle-charge.md#不孤立时的空间滤波)，$P_- v_L$ 在先 $L\to\infty$、再 $\epsilon\downarrow0$ 时，可用 $g_L(\mathbf P)Y_\epsilon\Omega$ 作范数逼近，$Y_\epsilon$ 的转移在 $(m-\epsilon,m+\epsilon)$，$\epsilon<\lambda$。这里仅用 (2) 型单点谱上盖，不需两倍荷的隙。误差由 (5) 控制整个平方和。

固定 $\epsilon$，$A\Omega=0$。令
$$
       w_d(r)=\|e^{-dH}P^0_{(0,\lambda]}
                          [A(0),Y_\epsilon(r)]\Omega\|.
$$
由近局域性，$w_d(r)\le C_{\epsilon,N}(1+|r|)^{-N}$，每个固定 $r$ 由谱定理又有 $w_d(r)\to0$。对平移 $z$ 后的近似向量，(2) 中每一项在开根后至多
$$
                         \int w_d(y-x)|\check g_L(y-z)|\,d^2y .
$$
从 $L^2(d^2y)$ 到 $\ell^2(\Lambda)$ 的这个正核，范数平方至多
$\|w_d\|_1\sup_y\sum_{x\in\Lambda}w_d(y-x)$。
第一因子趋零，第二因子一致有界，且 $\|\check g_L\|_2\le C$。这就证明了 (2)，没有假设全体低能向量都满足相同的小量。

## 两倍荷只须没有零能量原子

现在左右端均为任意远处的点表，右端仍只用一枚净荷 $b$ 的点。先不带磁通源。在[固定中段的式 (5)](middle-charge.md#加上有限实磁通源)中把传播后的左端乘 $\sqrt{L_-}e^{mL_-}$，称为 $\xi$。它有界，且对每个固定 $\epsilon>0$，
$$
                          \|\mathbf1_{H>m+\epsilon}\xi\|\to0 .
$$
在固定两外能带 $H\le m+\lambda$，由 (4) 可把中间 $-2b$ 板换成近局域 $C$，并将右端固定一段时间吸入 $L_+$。严格正时隙即可，不要求 $C$ 降能。只须证明
$$
                        (\xi,C U(0,z)v_L)\longrightarrow0
$$
其中左端已截带，右端也可截带，各外端横移任意。

取固定 $Y=Y_{\lambda/2}$ 如上。为缩窄壳宽又不损失算子常数，取 $h$ 为 Schwartz 时间函数，$\widehat h(0)=1$，$\widehat h$ 支在 $[-1,1]$。用
$$
  D_{\epsilon,L,z}=
       \int\epsilon h(\epsilon t)
         \int u_{L,t,z}(y)\,\alpha_{(t,y)}Y\,d^2y\,dt,\qquad
       \widehat u_{L,t,z}(p)
           = e^{iz\cdot p}g_L(p)e^{-itE_m(p)} .
$$
这里 $\widehat u$ 的符号取作空间平移作用真空后读出的乘子。整体能量转移至少为 $m-\epsilon$，且因原 $Y$ 的窄能带，动用任何紧能量带输入时输出仍有固定上界。由 (6) 和 $\|u_{L,t,z}\|_2\le C$，
$$
             \|D_{\epsilon,L,z}\mathbf1_{H\le\lambda}\|\le C         \tag{7}
$$
与 $\epsilon,L,z$ 无关。

$D_{\epsilon,L,z}\Omega$ 是原先固定滤波的单点向量再乘
$\widehat h((H-E_m(\mathbf P))/\epsilon)$。该乘子在质量 $m$ 上为一，在所用有界能带只保留 $m\le\mu\le m+C\epsilon$。按[同一空间滤波的证明](middle-charge.md#不孤立时的空间滤波)，它在先 $L\to\infty$ 再 $\epsilon\to0$ 下逼近 $U(0,z)v_L$，误差在固定带上用 $C$ 的有界性支付。

对固定 $\epsilon$ 将 $D_{\epsilon,L,z}$ 换到 $C$ 左侧。交换子矩阵元趋于零，因为 $\|u_{L,t,z}\|_\infty\le C' L^{-1/2}$，且
$$
                    \int \|[C,\alpha_{(t,y)}Y]\Omega\|\,d^2y
                                  \le C'(1+|t|)^2 .
$$
在 $|y|\le 2|t|+10$ 用共同域连续性，在其外按近局域快降。若先将 $\xi$ 截到 $H\le m+\epsilon$，余下项满足
$$
        |(\xi,D_{\epsilon,L,z} C\Omega)|
          \le C' \|\mathbf1_{H\le2\epsilon} C\Omega\|.
$$
确实能量转移下界排除其余输入，取 $2\epsilon<\lambda$ 后可用 (7)。$C\Omega$ 在 $2b$ 扇区，故 (3) 使右边随 $\epsilon\downarrow0$ 消失。截去的左端尾在固定 $\epsilon$ 已消失。由此得到所需小量。带实源仍按原页 Cauchy，用无源小量乘双倍实源的共同上界。若有两倍荷平台，最后一步可能留下零能投影，不能直接删去。
