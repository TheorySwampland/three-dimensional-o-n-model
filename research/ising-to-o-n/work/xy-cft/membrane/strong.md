# 完整模生成元对光滑向量的强导数

**研究推导，待复核。** 用[模群的二次展开](flow.md)的三维最近邻自由 XY、$\beta_\chi$、任一磁聚点与完整物理网。保留 $P=P_f^v,\ Q=P_f^q,\ L_f=P+Q,\ H=P_1^v+P_1^q$ 和 $K_h=-\log\Delta_{M(hf)}$。$f$ 可随 $h$ 改变，只需共同的上确界与 Lipschitz 界。以下使用一次带权热核，仍无须伸缩律。

## 结论

设 $\xi$ 属于 $H$ 的二次域以及 $K_h,K_0$ 的二十四次域，写
$$
            N_j(\xi)=\|(1+H)^j\xi\|,\qquad
      M_h(\xi)=N_2(\xi)+\|K_h^{24}\xi\|+\|K_0^{24}\xi\| .
$$
则
$$
 \boxed{\qquad
       \|(K_h-K_0)\xi-2\pi h L_f\xi\|
                           \le C |h|^{5/4} M_h(\xi).
          \qquad}                                                   \tag{1}
$$
因而另一槽可取范数有界但能量任意高的向量。对固定直径的有界局部制备作用于真空，只要其对实时间平移光滑，右边有一致上盖。确实[模矩 (1)–(3)](../armmotion/heat.md#两张实开片)所需的两张实平移开片可以统一选在图的上下两端，所用全部 $M(hf)$ 只需夹在两份固定水平面之间。

## 光向生成元的半阶能量

先在完整物理空间证明
$$
                 \|(1+H)^{1/2}L_f\xi\|\le C N_2(\xi).              \tag{2}
$$
这是[光面运输](../action/cost.md#一个二次代价)中的热核估计的一种应用。说明对物理网的证明。记 $p=P_1^v,\ D=P_1^q$，取 $P=P_f^v$，$L$ 为 Lipschitz 上界。对有界连续剖面 $b$ 记 $A(b)=\mathcal F(\Gamma_+(b))$，并置
$$
                    b_a(y)=\inf_z(b(z)+(y-z)^2/a)\qquad(a>0).
$$
则 $e^{-iaD}$ 将 $A(b)$ 共轭进 $A(b_a)$。事实上对原来 $q>0$ 的点，$b(z)<v+(x-z)^2/q$。在加上 $(y-z)^2/a$ 后取二次式极小点，得 $b_a(y)<v+(x-y)^2/(q+a)$，原有开集余量亦保留。所以下式第一行的酉将 $A(0)$ 共轭到自身以内并保真空，
$$
 \begin{aligned}
        U&=e^{-iP_{b_a}^v}e^{-iaD}e^{iP_b^v},\\
          \|e^{P_{b_a}^v} e^{-aD}e^{-P_b^v}\|&\le1
                                 \quad\text{在 }p\le m\text{ 上}.
 \end{aligned}                                                       \tag{3}
$$
第二行用[楔带中点](../action/radial.md#楔带中点)。具体以 $V(r)=\Delta_{A(0)}^{ir/(2\pi)}$ 共轭 $U$，在 $-\pi\le\operatorname{Im}r\le0$ 内弱解析延拓的范数至多一。上边用 $U$，下边用 $S U=U S$ 在 Tomita 域上的等式及模共轭。实轴上两个光向生成元分别乘 $e^{-r},e^r$，在 $p\le m$ 谱带上外两项均为有界算子，中央因子在带内收缩，故在 $r=-i\pi/2$ 得 (3)。所需群律及强对易见[任意背景的搬动 (10)](../pulserow/profile.md#任意背景上的平移)和[物理光面群 (1)](../fixed/sector.md#结论)。

取 $b=\lambda f$，$\lambda$ 实，$b_a\ge\lambda f-a\lambda^2L^2/4$。利用同一光面生成元的强对易和序，得
$$
          \|e^{\lambda P}e^{-aD}e^{-\lambda P}\|
                               \le e^{a\lambda^2 L^2m/4}.
$$
$\lambda$ 改为复数时右端用其实部，因虚部只给酉共轭。在 $p\le m$ 上 $P$ 有界，可取半径 $(am)^{-1/2}$ 用 Cauchy 估计二阶，得
$$
                    \|[P,[P,e^{-aD}]]\|\le C a m.
$$
对该带中 $\xi\in\operatorname{Dom}D$，
$$
 \begin{aligned}
   \langle P\xi,(1-e^{-aD})P\xi\rangle
       &\le \|P^2\xi\|\|(1-e^{-aD})\xi\|+C a m\|\xi\|^2,\\
       \|D^{1/2}P\xi\|^2
       &\le \|P^2\xi\|\|D\xi\|+C m\|\xi\|^2 .
 \end{aligned}
$$
第二行除以 $a$ 送零。以 $m$ 遍历 $1,2,4,\ldots$，按 $p\le1$ 及 $m/2<p\le m$ 分档。各档均被 $P,D$ 保持。Cauchy 求和后末项至多 $C N_{1/2}^2$，前项至多 $C N_2 N_1$。同向 $p^{1/2}P$ 直接有界于 $C N_{3/2}$。时间反演给 $Q$ 的结果，证明 (2)。

## 在模时间上插值

令
$$
    F_h(\tau)=\Re\langle\xi,(1-V_h(\tau)V_0(-\tau))\xi\rangle,
                     \qquad V_h(\tau)=e^{i\tau K_h/(2\pi)} .
$$
[相对模群 (1)](flow.md#两个酉)对 $|\tau|\le1$ 给
$$
      F_h(\tau)=\tfrac12 h^2\|
         [(1-e^{-\tau})P+(e^\tau-1)Q]\xi\|^2
                                +O(|h|^{3/4+2}N_2(\xi)^2).
$$
另一方面 $F_h$ 的前二十四阶导数至多 $C M_h(\xi)^2$，只须将两酉分别作用在两槽上。误差项本身的二十四阶导数也有同一上界。取步长 $c|h|^{(2+3/4)/24}$ 用二十四点 Taylor 插值，二阶误差至多 $C|h|^{(2+3/4)(1-2/24)} M_h(\xi)^2$，次数大于 $5/2$。而 $F_h$ 正是两份模群反向作用于 $\xi$ 后向量差的平方范数之半，故
$$
      \left|\left\|\frac{K_h-K_0}{2\pi h}\xi\right\|^2
                      -\|L_f\xi\|^2\right|
                    \le C |h|^{1/2} M_h(\xi)^2 .                    \tag{4}
$$
只用了模时间的光滑性，不对形状参数取更高阶导数。

## 切去高能部分

置 $B_h=(K_h-K_0)/(2\pi h)$。由[二次项 (1)](second.md#结论)连同 $\operatorname{Dom}H$ 上的统一上盖，极化得
$$
           |\langle\eta,(B_h-L_f)\xi\rangle|
                           \le C|h| N_1(\eta)N_1(\xi).
$$
对任意 $\eta\in\operatorname{Dom}H$ 都可用，因为第二槽已有实际向量，先在共同形式域读取，再在图范数下稠密逼近。令 $\eta=L_f\xi$，将其在 $H=1/|h|$ 处截断。低段的 $N_1$ 至多 $C|h|^{-1/2}N_2(\xi)$，高段的原范数至多 $C|h|^{1/2}N_2(\xi)$，均由 (2)。后段直接对 (4) 给出的有界向量配对。因此
$$
            |\langle L_f\xi,(B_h-L_f)\xi\rangle|
                               \le C|h|^{1/2} M_h(\xi)^2 .
$$
和 (4) 一起展开差的平方范数，得 (1)。

同一计算对[相对模群和模共轭](flow.md#两个酉)的两个强一阶极限也给差商误差 $O_\tau(|h|^{1/4}N_2(\xi))$。这时 (4) 只需对相应酉取实部，不需在模时间上插值，因而无需 $K_h$ 的高矩。目标向量的半阶能量界直接用 (2) 中分别对 $P,Q$ 的估计。
