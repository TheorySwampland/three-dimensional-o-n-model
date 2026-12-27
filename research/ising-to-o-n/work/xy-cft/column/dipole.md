# 两份无号端点给出横向方差的下斜率

**原格推导，待复核。** 继续取[四阶局部下界](deficit.md)中的临界自由 XY、$R,h,f,Q,N$ 和单位胞。由[短偶极的非线性预测](../operator/dipole.md#非线性改进)可知，两枚相反的近端点能看到长波净荷。这里改用[合并两份后的无向副本](../../continuity/cumulant.md#共同无向图)计权。可测的权只需记录邻近的无号端点数，能够用来下估真正的齐次场导数。

## 结论

记 $P_B(f)$ 为仅将 $B$ 内全部剂量乘 $e^\tau$ 后，$T(f)=\operatorname{Var}Q(f)$ 在零处对 $\tau$ 的导数。$E_B$ 为[局部平方差](deficit.md)，记
$$
    \mathcal K(x,y)=R^6 h^2 K_h(u,v),\qquad
    H(f)=\tfrac12\iint\mathcal K(x,y)[f(x)-f(y)]^4\,dx\,dy.
$$
$x,y$ 是物理位置，$u,v$ 为相应格点。则
$$
 \boxed{\begin{aligned}
     P_B(f)&\ge0,\qquad
       \|(P_B(f))_B\|_{\ell^p}\asymp
                    \|(E_B(f))_B\|_{\ell^p} &&(1\le p\le\infty),\\
      c\,T(f)&\le \partial T(f)\le (2-c)\,T(f),
                      &&\partial=h\,d/dh,\\
      c\,H(f)&\le \kappa_4(Q(f))
                       \le H(f)-c\sum_B E_B(f)^2 .
 \end{aligned}}                                                     \tag{1}
$$
常数不依赖表和支撑大小。结论传到每一磁聚点的连续正场，$\partial$ 换为对数物理剂量导数。上斜率取[齐次场比较 (1)](slope.md#结论)，四阶上界取[局部下界 (1)](deficit.md#真实端点四阶亏损的全空间局部下界)。全尺度假设只用该文已有的输入，特别保留[普通两点严格下幂](../operator/field.md#全尺度单位) $\alpha>1/2$。

## 双份的变分界

先取有限自由图，两号场端按相同强度出现。取两份独立过程，写
$$
                   S=Q_1+Q_2,\qquad U=N_1+N_2.
$$
给定合并的全部无向副本，包括每枚端点的标签位置，记所给资料为 $\mathcal M$。按[增边导数 (4)](../../continuity/cumulant.md#增边导数)的证明，有
$$
       2P_B(f)=E\sum_{c\in U|_B} J_c^2,\qquad
           J_c=E[\alpha_c S(f)\mid\mathcal M],                    \tag{2}
$$
$\alpha_c=\pm1$ 是第 $c$ 枚端点的号。具体在两份无向图上，和方向 $\alpha$ 与差方向 $\delta$ 给定 $\mathcal M$ 后独立同律。$Q_1(f)^2-Q_2(f)^2$ 是两方向读数的积，$N_1(B)-N_2(B)=\sum_{c\in U|_B}\alpha_c\delta_c$。二式相乘取期望即得 (2)。标签位置独立于给定端点格点后的两向和副本分配，故可直接给定。特别 $P_B\ge0$。

任取单位胞的有限并 $V$ 和由 $U$ 确定的实权 $g_x(U)$。用 Cauchy 得
$$
 \left| E\left[S(f)\int_V g_x(U)\,S(dx)\right]\right|^2
    \le 2\sum_{B\subset V}P_B(f)\ E\int_V g_x(U)^2\,U(dx).          \tag{3}
$$
下文权只依赖局部计数，至多一次增长。两边均由局部计数矩给出，$P_B=\operatorname{Cov}(Q(f)^2,N(B))$，故自由穷竭可直接传递。

令
$$
            l_x^2=\int\mathcal K(x,z)[f(x)-f(z)]^2\,dz,\qquad
            L_B=\int_B l_x^2\,dx .
$$
显式微分 $T(f)$ 并用横核的纵场导数非正，给
$$
       0\le P_B\le L_B,\qquad
              \sum_B P_B=\partial T(f),\qquad
           L_B\le C\sum_{B'}e^{-c|b-b'|} E_{B'}(f).               \tag{4}
$$
第二式的换序由[逐点响应 (2)、(5)](deficit.md#指定格点的响应)成立。末步是[方差上盖](deficit.md#十步的两端)的同一个按胞拆均值证明，保留首胞不求和。每条相邻链上的胞至多离首胞 $C(1+|b-b'|)$，吸收多项式倍数后仍有指数尾。

## 不同点的误差

写 $m=R^3hM$ 为总强度。定义异点的带号密度
$$
         b_f(x,y)\,dx\,dy
        =\tfrac14 E[S(f)(S(dx)U(dy)-U(dx)S(dy))] .
$$
只在 $x\ne y$ 使用。令 $\rho_{+-}$ 为一份表的正负号阶乘矩密度。则
$$
   \boxed{\quad
     |\,b_f(x,y)-2\rho_{+-}(x,y)(f(x)-f(y))\,|
                       \le C(l_x+l_y+|f(x)-f(y)|).
   \quad}                                                          \tag{5}
$$

同一份上的贡献恰为 $2E[Q(f)N_+(dx)N_-(dy)]/(dx\,dy)$。这是因可选两份，且 $Q(dx)N(dy)-N(dx)Q(dy)$ 为两种异号顺序之差的两倍，号反转后抵消负号。其中重合枚给出 (5) 的主项。不同份上的项为
$$
          \tfrac m2\left[
               \int \mathcal K(x,z)(f(x)-f(z))\,dz
                         -\int\mathcal K(y,z)(f(y)-f(z))\,dz
                    \right],
$$
由 $\int\mathcal K(x,z)\,dz=m$ 得上界 $C(l_x+l_y)$。

余项是同一份上三枚互异的贡献，为 $\int W(x,y,z) f(z)\,dz$。由[实场单腿抽取 (5)](../operator/dipole.md)有
$$
                   |W(x,y,z)|\le C(\mathcal K(x,z)+\mathcal K(y,z)).
$$
确实用[阶乘矩 (6)](../operator/cloud.md#局部全变差)，以 $w$ 为 $z$ 所在格点，$W$ 是
$\langle z_u\bar z_v(z_w-\bar z_w)\rangle_h$ 的 $R^9 h^3/4$ 倍。该期望的模至多 $2M[K_h(u,w)+K_h(v,w)]$，故系数只余有界的 $m$。关于 $u,v$ 中点反射格点再共轭，给 $\int W\,dz=0$。因此可把 $f(z)$ 换成 $f(z)-f(x)$，对两项分别用 Cauchy，得 (5)。这个误差界与两点间距无关。

## 选取相邻两小块的权

令 $0<d<1/10$ 充分小，$R$ 在它确定后取足够大。令 $V$ 是以 $B$ 为中心向各方向扩大两个单位胞的整块，取
$$
       A_B=\{(x,y)\in V^2:d/2\le|x-y|\le d\},\qquad
       F_B=\iint_{A_B}(f(x)-f(y))^2\,dx\,dy .
$$
在 $A_B$ 上，由 Ginibre 撤场及[零场严格下幂](../operator/field.md#全尺度单位)，
$$
                   \rho_{+-}(x,y)
             = (R^3 h/2)^2 E_h[z_u\bar z_v]\gtrsim d^{-2\alpha}.    \tag{6}
$$
这里用格点二点的[位置比较](../../infrared/scale.md)从轴向转回任意位移，$\alpha>1/2$。

在 (3) 取
$$
           w(x,y)=\mathbf1_{A_B}(x,y)(f(x)-f(y)),\qquad
                      g_x(U)=\int w(x,y)\,U(dy).
$$
其中 $E\int_V g_x^2\,U(dx)\le C_d F_B$。展开平方，若两枚邻端相同，因与首枚相距至少 $d/2$，二点阶乘密度至多 $C_d$。若互异，固定 $x$ 时三点阶乘密度在 $V^2$ 上有统一 $L^2$ 界，见[行估计](balance.md#固定一枚位置的行)的第一步，对两份之和按分配展开即可。用 Cauchy 积去两个邻端，费用至多 $C\int_V w(x,y)^2\,dy$，再积分 $x$。

因 $w$ 反对称，(3) 左边绝对值中的数恰为 $2\int w b_f$。代入 (5)–(6)，误差中 $|f(x)-f(y)|$ 的一项由主项吸收。其余误差用 Cauchy 和每个位置允许的邻端体积 $O(d^3)$。约去 $\sqrt{F_B}$，得到
$$
      d^{-2\alpha}\sqrt{F_B}
         \le C_d\sqrt{\sum_{B'\subset V}P_{B'}}
                         + C d^{3/2}\sqrt{\sum_{B'\subset V}L_{B'}}.
                                                                    \tag{7}
$$
$F_B=0$ 时亦成立。只有第一项的常数允许依赖 $d$。

## 物理距离到短距

有纯几何不等式
$$
                            E_B(f)\le C d^{-5} F_B.                \tag{8}
$$
对 $x,y\in B^*$，把线段等分成 $n=\lceil 100/d\rceil$ 段。相邻差的平方和乘 $n$ 控制原平方差。每段两端是 $(x,y)$ 的线性函数，六维 Jacobian 绝对值 $n^{-3}$，距离至多 $d/8$。因此积分后至多付 $n^5$ 乘 $B^*$ 内距至多 $d/8$ 的全部平方差积分。对这种点对 $u,v$，插入在 $2d/3\le |z-u|\le3d/4$ 上均匀选取的 $z$。两步距离都在 $[d/2,d]$，且 $z\in V$。用平方三角估计后，积去未用一端时体积 $O(d^3)$ 抵消 $z$ 的归一化，证明 (8)。

由 (7)–(8) 得
$$
            E_B(f)\le C_d\sum_{B'\subset V}P_{B'}
                        + C d^{4\alpha-2}\sum_{B'\subset V}L_{B'} .
$$
取任意 $\ell^p$ 范数，(4) 的卷积费用与 $p,d$ 无关。因 $4\alpha-2>0$，可一次取定 $d$ 使末项吸收。证 (1) 第一行。取 $p=1$ 接[方差行和](deficit.md)给第二行。

## 四阶和连续传递

由[温度导数的 Cauchy 比较 (6)](../../continuity/cumulant.md#增边导数)，对任何有限实表 $t_B$ 有
$$
        \Big(\sum_B t_B P_B\Big)^2
          \le\kappa_4(Q(f))\operatorname{Var}\Big(\sum_B t_B N(B)\Big)
          \le C\kappa_4(Q(f))\sum_B t_B^2 .
$$
最后用[二点阶乘式 (3)](balance.md#展开成阶乘累积量)及横核行和。于是 $\sum_B E_B(f)^2\lesssim\kappa_4(Q(f))$。由[四阶亏损上界 (1)](balance.md)，
$H(f)-\kappa_4(Q(f))\lesssim\kappa_4(Q(f))$，即证第三行。

对固定物理表送连续极限，(4) 的指数卷积尾允许传递所有 $\ell^p$ 范数；每个 $P_B$、$T$、$H$ 和四阶累积量均只需局部真实计数矩。齐次导数用[实轴正规族](slope.md#拆分和连续极限)。故 (1) 逐列成立，连续单位由该文同样的理由使斜率上下界对全正实轴一致。未将整数流四阶的正号转用于自旋磁矩。
