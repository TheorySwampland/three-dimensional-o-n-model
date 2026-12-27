# 连续正场的长波四阶系数

**研究推导，待复核。** 取[全尺度磁聚点](../operator/field.md)中的任一零场律 $\Phi$。在连续正剂量 $t>0$ 使用[有向点表](../operator/cloud.md)，记 $m=t p_\Phi'(t)$ 为**端点总强度**，$N$ 为总计数，$Q$ 为净计数。令 $\partial=t\,d/dt$。记 $\mathcal K=t^2 K_t$ 为[横向协方差位移测度](../operator/field.md#零动量与二阶矩)乘 $t^2$，写
$$
    \rho=\tfrac12\int x_1^2\,d\mathcal K(x),\qquad
    \rho_H=\tfrac12\int x_1^4\,d\mathcal K(x).
$$
这里 $\int d\mathcal K=m$。$\rho$ 是真实刚度，$\rho_H$ 是[逐对四次差](dipole.md#结论)的长波系数。

## 结论

设 $f\in C_c^\infty(\mathbb R^3)$ 实值，$f_L(x)=f(x/L)$。存在仅依赖 $\Phi,t$ 的数 $\rho_4$ 使
$$
 \boxed{\quad
      \lim_{L\to\infty} L\,\kappa_4(Q(f_L))
                                =\rho_4\int|\nabla f|^4 .
    \quad}                                                         \tag{1}
$$
对所有这样的聚点及正剂量有一致比较
$$
 \boxed{\begin{aligned}
       &c\rho\le\partial\rho\le(2-c)\rho,\qquad
             c m\le2m-\partial m\le m,\\
       &\rho_4\asymp\rho_H-\rho_4\asymp\rho^{-1},\\
       &\rho_4\ge\frac95\frac{(\partial\rho)^2}{\partial m},
            \qquad
       \rho_H-\rho_4\ge\frac32
                         \frac{(2\rho-\partial\rho)^2}{2m-\partial m}.
 \end{aligned}}                                                     \tag{2}
$$
特别 $\rho$ 是 $(0,\infty)$ 到自身的严格递增坐标，其对数和 $\log t$ 双向 Lipschitz。没有假定伸缩不动。这些式子给单位改变时不变的 $\rho\rho_4$ 等读数，尚未证明不同聚点的数值相同。

## 四阶边际与局部化

以 $\mathcal C$ 记 $Q$ 的四阶普通累积量测度，包含各重合部分。它的任一位置积分均为零。确实对[四阶亏损的边际 (6)](balance.md#四线性式的边际)加回逐对四次差，后者在一枚腿取常数时也为零。沿连续极限保持，因为任意四个单位胞上，测试分别有界时，该测度对乘积的积分至多为
$$
                    C e^{-cA}\prod_j\|f_j\|_\infty,                 \tag{3}
$$
其中 $A$ 为胞中心直径。这由该文的[行估计 (5)](balance.md#固定一枚位置的行)及逐对横核尾界给出，重合部分按其余互异位置处理。因此
$$
        \kappa_4(Q(g))=\tfrac14
            \int(g_1-g_2)^2(g_3-g_4)^2\,d\mathcal C ,             \tag{4}
$$
$g_j=g(x_j)$，按单位胞积分再求和。除四枚各一次的乘积外均有某一腿缺失，按边际消去。此处及以下只要求乘积测试的胞和绝对收敛，不把 (3) 说成全变差界。

取 $B=[0,1)^3$，定义齐次四次式
$$
       P(v)=\tfrac14\int_{x_1\in B}
                (v\cdot(x_1-x_2))^2(v\cdot(x_3-x_4))^2\,d\mathcal C .
$$
每组胞中减去首胞的原点后展开成有限项乘积，(3) 足以求和。按四枚中第一枚所在胞 $b+B$ 分组，对 (4) 中的 $g=f_L$ 在 $b/L$ 处作一次 Taylor。每枚减去 $f(b/L)$ 后，线性项上界 $C_f(1+A)/L$，余项至多 $C_f(1+A)^2/L^2$。代入后，首项积分为 $P(\nabla f(b/L))/L^4$。误差在每个胞组上至多 $C_f e^{-c'A}/L^5$，同样按乘积展开。固定相对胞位置时只需 $O_f((L+1+A)^3)$ 个首胞。故
$$
         L\kappa_4(Q(f_L))\longrightarrow\int P(\nabla f).
$$
由于左端对旋转 $f$ 不变，右端也不变。取 $f(x)=n^{-1}\zeta(x)\sin(nv\cdot x)$，其中 $\zeta$ 实光滑紧支非零、$v\ne0$，送 $n\to\infty$。右端趋于 $\tfrac38 P(v)\int\zeta^4$，故 $P(v)=\rho_4|v|^4$，证 (1)。

## 剂量与伸缩

[二阶位移矩](../operator/dipole.md#未读量的能量)和四阶位移矩分别给
$$
           L^{-1}T(f_L)\to\rho\int|\nabla f|^2,\qquad
                 L H(f_L)\to\rho_H\int|\nabla f|^4.               \tag{5}
$$
其中 $T$ 为方差。第一式可同时取任意固定阶剂量导数，因为[统一解析方差界](slope.md#频率和剂量的统一界)对任意有限支撑保留共同圆盘，并按原方差计费。故[双份短偶极界 (1)](dipole.md#结论)给 $\partial\rho$ 两侧。$2m-\partial m$ 的下界用[近同号损失 (3)](slope.md#零频率的损失)，先在原格计算，再取导数极限；上界由 $p_\Phi''\ge0$。对单位强度 $m=1$，相应的 $t$ 位于共同正紧段，$\rho$ 和 $\rho_H$ 有共同上界，$\rho$ 亦有固定正下界。由 $\int d\mathcal K=m$ 和 Cauchy，$\rho_H\ge 2\rho^2/m$。因此 $\rho_4$ 的两侧定量界可由双份短偶极下界和 (2) 的最后一行得到。

任意 $t$ 时用[强度变换及几何伸缩](../operator/activity.md#伸缩生成元)。把空间位置除以 $\ell$，零场重新取轴值单位，$t$ 换成 $t\ell^3a(\ell)$，其中 $a(\ell)^2$ 是零场在轴距 $\ell$ 的点积二点。新读数为
$$
          (\ell^3m,\ \ell\rho,\ \rho_H/\ell,\ \rho_4/\ell).
$$
这是 (1)、(5) 中把 $L$ 换成 $\ell L$，及体积单位变化的结果。取 $\ell=m^{-1/3}$ 即归到单位强度，计算对数导数时在原剂量处固定该 $\ell$。已知[刚度与总强度](../operator/field.md#零动量与二阶矩) $\rho^3\asymp m$，$m$ 取遍正实轴，得所称全轴结论。

## 两份平方的取迹

取光滑实 $f_i$，支撑紧含于开单位立方体 $B^\circ$。记 $g_i(x)=f_i(x/L)$，$V_L$ 为整块 $L B$，以下 $L$ 取正整数。对 $T(g_i)$ 仅将 $V_L$ 中剂量乘 $e^s$，记零处导数为 $P_{V_L}(g_i)$。由[胞导数指数定位 (4)](dipole.md#双份的变分界)及固定支撑到边界有正距离，得到
$$
       P_{V_L}(g_i)=\partial T(g_i)+O_{f_i}(e^{-c_{f_i}L}).
$$
同时由[总数斜率 (4)](../operator/activity.md)有
$L^{-3}\operatorname{Var}N(V_L)\to\partial m$。

[整数流两份协方差 (2)、(6)](../../continuity/cumulant.md#四阶张量)的 Cauchy 在求和后给
$$
     \left(\sum_i P_{V_L}(g_i)\right)^2
        \le \operatorname{Var}N(V_L)
                  \sum_{i,j}\kappa(Q(g_i),Q(g_i),Q(g_j),Q(g_j)).
                                                                    \tag{6}
$$
确实在应用 Cauchy 前将该文条件量 $A_i^{\mathsf T} R A_i$ 先相加，方差的每个交叉项由四阶张量恒等式给出。这个有限图不等式经过自由穷竭和连续极限，只用有界集上的计数矩。令 $U=\sum_i\nabla f_i\otimes\nabla f_i$。两边除以 $L^2$，用 (1) 极化及 (5) 得
$$
       (\partial\rho)^2\left(\int\operatorname{tr} U\right)^2
           \le \frac{\rho_4\,\partial m}{3}
                 \int\big[(\operatorname{tr}U)^2+2\operatorname{tr}(U^2)\big].
$$
沿三条坐标轴各取 $n^{-1}\zeta(x)\cos(nx_j)$ 和 $n^{-1}\zeta(x)\sin(nx_j)$，其中 $\zeta\in C_c^\infty(B^\circ)$。送 $n\to\infty$，有 $U\to\zeta^2 I_3$，再用一致有界的 $\zeta$ 近似胞示性函数。左侧趋于 $9(\partial\rho)^2$，右侧趋于 $5\rho_4\,\partial m$，得 (2) 的首个四阶下界。

## 正号余量

在[四阶分解 (1)](fourth.md)的 $a_g$ 中取 $g$ 为 $V_L$ 内正号类的示性函数。令 $u=f_L$，$f\in C_c^\infty(B^\circ)$。由[逐点响应 (3)](deficit.md#指定格点的响应)或直接用正负对称，
$$
           a_g(u)=\tfrac14(2T(u)-\partial T(u))
                                 +O_f(e^{-c_f L}).
$$
具体地，[互补式 (4)](loewner.md#全部变量取补)中的 $b_i$ 在这组的和为 $\tfrac12\int_{V_L}l_x^2\,dx$，而对数权导数为 $\tfrac12 P_{V_L}(u)$。各自的补集误差用[指数定位 (4)](dipole.md#双份的变分界)。该分解的费用 $K(g,g)=E N_+(V_L)-\operatorname{Var}N_+(V_L)$。因 $2N_+=N+Q$，两项不相关，且 $\operatorname{Var}Q(\mathbf1_{V_L})=O(L^2)$ 由横核第一绝对矩即得，故
$$
                           L^{-3}K(g,g)\to(2m-\partial m)/4 .
$$
把 $6a_g(u)^2\le K(g,g)(H(u)-\kappa_4(Q(u)))$ 除以 $L^2$ 得
$$
       \frac{6}{16}(2\rho-\partial\rho)^2
                         \left(\int |\nabla f|^2\right)^2
          \le \frac{2m-\partial m}{4}(\rho_H-\rho_4)\int|\nabla f|^4.
$$
取胞内到边界的距离函数，胞外为零。先从此函数扣去小正数取正部，再以更小半径光滑化，得紧含胞内的函数列，梯度在二、四次范数中趋于原梯度。原梯度模在胞内几乎处处为一。代入即得 (2) 末式。
