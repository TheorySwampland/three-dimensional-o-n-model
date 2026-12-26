# 临界流没有独立零能量部分时，真实单磁原子不会消失

**条件定理，研究推导待复核。** 采用[中心化磁偶极乘流](mixed.md)的实际升温输入。三维最近邻自由 XY，临界标准柱曲率一致有界，同列磁矩共形，$1/2<\Delta<1$，磁应力四点 $B>0$。要求[原流伸缩](../radial/extension.md#质量轴和一份四点检验)满足 $Dj=2j$，允许在纯磁空间外还有按几何变换的维二初级。取热预测上指数 $d_0<2$、磁上指数 $\Delta_*<1$，
$$
      0\le(\beta_\chi-b_R)T_R\le L_0,\qquad
       0<c_0\le Rm_{\rm ax}(b_R)\le C_0 .
$$
则在临界盒和单位 $v_R^2=X_R/R^3$ 下，
$$
             \boxed{\qquad
                 a(b_R)\asymp R^2v_R^2,\qquad
                 \chi(b_R)\asymp X_R.
                     \qquad}                                       \tag{1}
$$
$a(b_R)$ 是**原格**零横动量单磁层原子。由此在 $Rm_{\rm ax}\to\mu>0$ 时 $M=\mu$，且极限有正原子。与[有限横宽的相邻荷](jump.md)分开，本页先在每一格距送时间到无穷。比[单流磁近似](../mass/pinned.md)少用一次流两点的磁投影取等。

主要困难是锁死一片角后有一项额外的磁二点，经过锁角绕行。让角流在离锁角很远的大盒界上测试，使这项指数小。对流近似的误差，须在两端保留完整的原格质量指数。

## 两个归一泛函

写 $b=b_R$，$m=m_{\rm ax}(b)$，$a=a(b)$，$z_x=e^{\mathrm i\theta_x}$，$H_n=\sum_{y\in\mathbb Z^2}G_b(n,y)$。令 $A=Q_R$，将其接为一枚自由角 $\alpha$，记此图为 $*$，零场期望为 $E_*$。也可先用任意强度星边再取硬接线。定义
$$
   \ell(F)=E_* F,\qquad
   B_n(F)=\frac{e^{mn}}{R\sqrt a}
               \sum_{y\in\mathbb Z^2}
                       E_*[ e^{\mathrm i\alpha}\bar z_{(n,y)} F ] .
$$
只在 $F$ 支撑离 $A$ 有余量时使用，$F$ 内部转动不变。对固定格距的有限角函数和足够大 $n$，横向和绝对收敛，由[原格各轴转移隙](../mass/threshold.md#谱的下限)在插入局部钉扎密度后得到。记 $M_A(i)=E_*[e^{\mathrm i\alpha}\bar z_i]$。由[平面命中 (4) 和全对齐 (5)](../mass/fixed.md#一个固定向量同时控制所有时间)，
$$
            c\le\liminf_n B_n(1)\le\limsup_n B_n(1)\le C .          \tag{2}
$$
下界把 $A$ 缩成时间零的方片，上界用 $A$ 本身的局部钉扎密度及 $Rm$ 的双边紧性。

取大整数 $L\ge100$。对 $\partial Q_{LR}$ 或距它不超过 $R$ 的任意格点 $x$，取 $\mathcal N(F)$ 为以 $x$ 为中心、半径 $R$ 的四倍自由盒预测一阶范数，温度 $b$。要求 $F$ 支在 $x+Q_{\lfloor R/2\rfloor}$。则
$$
       |\ell(F)|\le C\mathcal N(F),\qquad
          \limsup_{n\to\infty}|B_n(F)|
                         \le C(1+L)\mathcal N(F).                   \tag{3}
$$
这里 $C$ 不依赖 $L,R$，亦不依赖 $F$ 的微观上确界。

## 相隔很远的两枚自由角

在无接线全格取 $Y=\partial Q_{5R}$，写
$$
       V_j=\int e^{\mathrm i j\alpha}
            \frac{p_{A\mid Y}(\alpha)}{p_A(0)}
                       \frac{d\alpha}{2\pi}.
$$
$|V_j|\le V_0\le C$，见[局部钉扎密度](../thermal/strip.md#两个小接线块穿过自由柱)。$\ell$ 用 $V_0$ 插入，无其它角源的 $B_n$ 用 $V_1$ 插入。故 $\ell$ 的 (3) 直接由切出四倍盒得到。

记 $t=x_1$，$k=\max(30R,t+10R)$，$\vartheta$ 为关于时间 $k$ 的反射，$\tau_y$ 为横向平移。取 $U=V_1F$，按[横向大方片与反射 Cauchy](../mass/pinned.md#一阶壳误差在横向求和后仍小)，
$$
   |B_n(F)|^2
      \le \frac{e^{2mn}H_{2n-2k}}{R^2a}
                \sum_{y\in\mathbb Z^2}
                      |E_0[U\,\tau_y\vartheta\bar U]| .              \tag{4}
$$
这里 $E_0$ 是未接线的同温全格自由态。对 $|y|_\infty\le 20(L+1)R$，每项满足
$$
                 |E_0[U\,\tau_y\vartheta\bar U]|
                        \le C e^{-2mk}\mathcal N(F)^2 .             \tag{5}
$$
当 $t\le20R$，用有界的两枚 $V$ 和两处[分盒预测](../thermal/pair.md#用自由盒一阶范数预测多个标签)即可，因 $k=30R$。以下设 $t>20R$。先给出两枚 $F$ 盒的半径 $R$ 的壳角，记其并为 $S$。换成各自条件预测后，只须证明
$$
       |E_0[V_1 \tau_y\vartheta\bar V_1\mid S]|
                                      \le C e^{-2mk}.
$$

把第二片和其角记为 $A',\alpha'$。条件式为两片均接线的图中 $e^{\mathrm i(\alpha-\alpha')}$ 的条件均值，乘 $E_0[V_0\tau_y\vartheta V_0\mid S]\le C$。由[两明腿的全正比较 (1)](../../../ising-to-o-n/work/xy-cft/separated/outer.md#首次到达共同外点)，该均值的模至多为无外角时的两端点积上盖 $\tau(A,A')$ 加上 $S$ 全正时的两端磁化乘积。前者至多 $C e^{-2mk}$，由[两块的指数上盖 (2)](slab.md#一个自由角)。第一枚磁化再将 $A'$ 固定为零角，只会增大。将 $S$ 分成两张壳，分别扩大至半径 $R$ 的盒，用硬端次可加，这枚磁化至多为
$$
          \tau(A,A')+\tau(A,x+A)+\tau(A,\tau_y\vartheta(x+A))
                                  \le C e^{-mk} .
$$
各项的时间距离至少 $k-10R$。另一端相同。这就给出 (5)。此时仍有两份 $\mathcal N$，因为上界对给出的壳角逐点成立，可随后切出两份四倍盒。

对 $|y|_\infty>20(L+1)R$，沿实现该距离的横轴转移，$U$ 有荷一。在两端各离原支撑足够远处作反射范数，由同样的分盒及 $V$ 有界性，每项至多
$$
                C e^{-m(|y|_\infty-6(L+1)R)}\mathcal N(F)^2 .
$$
尾和至多 $C R^2 e^{-2mk}\mathcal N(F)^2$。代 (4)，用 $e^{2mn}H_{2n-2k}\to a e^{2mk}$，即得 (3)。

## 在同一相位下交换

反设 $\lambda_R=\sqrt a/(R v_R)\to0$。$x$ 仍在上述大壳。取 $0<h<1/100$，先固定。$i,i'$ 是 $x+Q_{hR}$ 中的两枚磁点，令 $P=\Phi_R(i)\cdot\Phi_R(i')$，用[混合制备](mixed.md#结论)中的磁单位，故只比 $s_i\cdot s_{i'}/v_R^2$ 多一个有界常数。$T(z)$ 是在同一小盒的真实相位 $z A_0$ 所给的[未归一角响应](../insertion/limit.md#背景场与碰撞处方)，$T(0)=1$。对所有实 $z$，有
$$
 \begin{split}
   D_n(z)&=B_n(P T(z))\,\ell(T(z))
                                  -B_n(T(z))\,\ell(P T(z)),\\
   \limsup_{n\to\infty}|D_n(z)|
               &\le C\left[\lambda_R+e^{-2mLR}\right].              \tag{6}
 \end{split}
$$
上界在实段一致。事实上[共同相位切换 (2)](jump.md#保留相同的实相位)直接作用于 $*$ 图的两份流，差源是 $\alpha-(n,y)$，一份额外偶极是 $i-i'$ 或其反向。取模后，未归一误差至多为
$$
            C v_R^{-2}\, M_A(i)\, G_*((n,y),i')
                                  +(i\leftrightarrow i') .
$$
先在有限图用星形增边作切换，随后取硬极限；相位仅在未改动的内区。由[接线图的上盖](slab.md#一个自由角)及 (2)，
$$
 \begin{aligned}
      M_A(i)&\le C v_R e^{-mLR},\\
      G_*((n,y),i')&\le G_b((n,y)-i')+M_A(n,y)M_A(i'),\\
      \lim_n e^{mn}\sum_y G_b((n,y)-i')&=a e^{m i'_1}.
 \end{aligned}
$$
这三项恰给 (6)。第二行的第二项是必须保留的绕行费用。

取 $A_0$ 为格步 $hR$ 上标准化的光滑流窗，距两磁点至少 $c h R$，两磁点间也有这样的余量。可把窗分成固定多个小窗，使每份窗的支持盒与两枚点的预测盒分离。此处 $c>0$ 固定，只依赖所选混合核。则对 $|z|\le2$，
$$
         \mathcal N(T(z))+\mathcal N(P T(z))\le C h^{-3}.
$$
两枚磁腿各在半径 $c' hR$ 上预测，费用 $C v_{\lfloor c' hR\rfloor}/v_R\le C h^{-3/2}$，流窗的复指数在自己壳上的预测一阶范数由[条件 Gram 界 (4)](../shell/gram.md#各阶接触项)上盖。再在 $\mathcal N$ 所用自由盒内联合分盒即可。此步固定 $h$ 后取充分大 $R$。由 (3) 在固定格距先送 $n$，得到 $\limsup_n\sup_{|z|\le 2}|D_n(z)|\le C(1+L) h^{-6}$；(4) 的估计对 $z$ 一致，固定格距横向和亦局部正常收敛。用实段一次差商与复盘二阶余项，有
$$
           \limsup_n |D_n'(0)|
             \le C(1+L)h^{-6}\left(\sqrt{\lambda_R}+e^{-mLR}\right).
                                                                    \tag{7}
$$
例如取步长 $\sqrt{\lambda_R}+e^{-mLR}$，只在此数充分小时使用。$\ell(T'(0))=\ell(P T'(0))=0$，因为 $P$ 在角共轭下为偶。故 (7) 左侧正是 $|B_n((P-\ell(P)) T'(0))|$ 的上极限。

## 在一张大壳上量电荷

取[混合制备 (2)](mixed.md#结论)的 $L_{h,i}$。由 (7)，对磁偶极先按 $\ell$ 中心化的那部分，有
$$
 \limsup_R\limsup_n |B_n(L^{\rm cen}_{h,i}(x))|
                       \le C(1+L)h^{-8} e^{-c_0L}.
$$
确实先固定两磁位置，再把流槽作为尺度 $hR$ 的光滑窗。物理流点的概率平均比该标准流窗多 $h^{-2}$，而磁对前有 $h^{2\Delta}\le1$。磁点对按归一体元求和只有固定体积费用。

把中心化改回 (2) 的临界值，额外代价至多
$$
                  C(1+L)(h^p+h^{2\Delta})                          \tag{8}
$$
对某个 $p>1$。流槽逐点用 (3) 和[单流壳预测](../mass/sharp.md#单端在临界时的整壳预测)，费用只有 $C(1+L)$。锁角图 $\ell(P)$ 与当温全格均值差至多 $C$，由 $G_b\le G_*\le G_b+M_A(i)M_A(i')$。乘回 $h^{2\Delta}$ 后即有第二项。实际全格与临界全格的点积差有定号，故取绝对值后仍可用两枚非负光滑窗上盖磁位置积分。按[局部温差 (1)](../radial/thermal.md#局部误差严格优于一次)在 $h$ 单位至多 $C h^p$。临界均值在每个固定 $h$ 的分离点紧集给出公式中原来的常量项。所有上界对 $x$ 一致。

使用[混合制备 (3)](mixed.md#结论)时可保留一个严格幂 $\zeta>0$，即 $\limsup_R\mathcal N(j_i-L_{h,i})\le C h^\zeta$。确实该页最后使用的[升温壳证明 (2)–(3)](../thermal/warmplate.md#反射误差传到所有固定壳)在 $h=s^{1+\epsilon}$ 时，大镜距项的平方为 $O(s^{a_*-1-3\kappa})$ 加指数尾，$a_*>1$ 且 $3\kappa<a_*-1$。小镜距项取任意大固定传递幂，也有正幂上盖。用 (3) 于是对距离 $LR$ 的每一枚外向原格键 $e$ 都有
$$
       \limsup_R\limsup_n |B_n(R^2 j_e)|
          \le C(1+L)\left[h^\zeta+h^p+h^{2\Delta}
                                         +h^{-8} e^{-c_0 L}\right]. \tag{9}
$$
这里 $j_e=b\sin\nabla_e\theta$ 没有乘格距因子，移动键及反向键可用同一上界。

对 $Q_{LR}$ 内全部角及 $\alpha$ 同时旋转，固定 $n>LR+1$。由单位荷 Ward 恒等式，
$$
            |B_n(1)|\le R^{-2}\sum_{e\ {\rm 出边}}|B_n(R^2j_e)|.
$$
右侧至多付 $C L^2$ 倍 (9)。对每个小 $h$ 先取 $L=\lceil (10/c_0)\log(2/h)\rceil$，仍是先送 $n$ 再送 $R$ 的固定数。最后送 $h\downarrow0$，与 (2) 的严格正下界矛盾。故 $\liminf_R\lambda_R>0$。反向及磁化率结论用 $a\coth(m/2)\le\chi\lesssim X_R$，完成 (1)。
