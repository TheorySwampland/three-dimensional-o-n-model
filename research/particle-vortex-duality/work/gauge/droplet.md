# 双质量柱内的点荷阵列与实磁源

**研究推导，待复核。** 取[带荷局部平衡](../convex/equilibrium.md#联合大偏差)的原 GG 参数和极限次序。外部是任一 $t$ 端，柱内改到 $s>t$。$D_W$ 为边长 $W$ 的中心正方形，$\tau>0$，$Q=[0,\tau]\times D_1$。在 $WQ$ 的底、顶面各放一份相反点阵，允许往外各退固定正距。用不同 $d$ 盒中心上的有界整数荷。两端表缩小到单位正方形后除以 $W^2$，弱收敛到常量 $B,-B$ 乘面积。记 $p_W$ 为合表，可取 $\tau W$ 为最接近的允许值，特别可把两面放在 $-d/2,\tau W+d/2$。端总量为 $b_W$，$b_W/W^2\to B$。记
$$
        g_r(H)=G(r,H e_0),\qquad a_r(B)=A(r,B e_0),
                \qquad h_r=h_*(r)
$$
为[齐次恒源、磁通密度及平台](../current/width.md#结论)的轴向值，$r=t,s$。$J$ 是真实单位磁通。$T$ 按零增量扣中心。$\Xi$ 表在 $t$ 侧的[逐枚定标的实际点积分](../current/array.md#条件与结论)，分母仍为 $t$ 的无荷配分。

## 柱内改权

设 $H\in\mathbb R$，则
$$
 \begin{aligned}
 &\lim_{W\to\infty}\frac1{W^3}
        \log\Xi\exp\!\left\{-\frac{s-t}{2e}T(\mathbf1_{WQ})
                           + H J(e_0\mathbf1_{WQ})\right\}\\
 &\hspace{38mm}=\tau(P(s)-P(t))-\mathcal C_\tau(B,H),\\
 &\mathcal C_\tau(B,H)=
      \min_{\operatorname{div}v=f_B}
          \left\{\int_Q[A(s,v)-H v_0]\,dx
                                  +\int_{Q^c} A(t,v)\,dx\right\},\\
 &\hspace{22mm} f_B=B(\delta_0-\delta_\tau)\otimes
                                       \mathbf1_{D_1}\,d^2y .
 \end{aligned}                                                       \tag{1}
$$
$P$ 是共同热压强。若用起点 $t\sigma$ 的真空热中心，第一项改为 $\tau \Delta$，$\Delta=P(s)-P(t)-(s-t)P'_\sigma(t)$。保持 $\tau$ 固定，先取每层共同容许周期热力学极限，随后 $W,N\to\infty$ 相对速度任意，或先取任一指定端的连续点词再送 $W$。

这由[带荷热磁作用的公式 (3)](../convex/equilibrium.md#磁窗倾斜下的固定物理读数)用于平滑近似得到。取固定非负积分一的光滑窗 $\phi$。对
$U(X)=-\delta T(\phi)/(2e)+H J(e_0\phi)$，
指定密度 $v$ 的局部压强为
$$
            q(t,v,U)=P(t+\delta)-A(t+\delta,v)+H v_0
$$
由[整格平移和周期约束](../convex/slice.md#结论)。因此也可全用局部插入。把整体热源、磁源的边界变为指标时，差的体积至多 $\eta W^3+O(W^2)$，幅度统一有界。对任意固定倍数，[真实线性源上界 (2)](../convex/bulk.md#一份统一实源界)给差的体积对数矩至多 $C_\alpha\eta+o(1)$，因点数为 $O(W^2)$。Hölder 两向比较，先送 $\eta$ 再缩 Hölder 指数到一。变分式一侧可同样用双向凸插值。具体将一个目标写为 $1/p$ 倍另一目标的 $p$ 倍加 $1/p'$ 倍差的 $p'$ 倍，取上确界。差的上界舍去磁通约束，用 $G$ 的二次上界与紧质量上的压强界。原目标的倍数在一附近有连续变分值，因为有紧支有界散度解且整个压强有限凸。故得到 (1)。相同处理也可用[两面之间的板界](chamber.md#带端点的板界)。

## 校准与截面内磁通

有
$$
 \boxed{\begin{aligned}
  \sup_{|p|\le h_t}\{pB-g_s(H+p)\}
      &\ \le\ \mathcal C_\tau(B,H)/\tau
                       \ \le\ a_s(B)-HB,\\
  \lim_{\tau\to\infty}\mathcal C_\tau(B,H)/\tau
      &=\inf_C\{a_s(C)-HC+h_t|B-C|\}\\
      &=\sup_{|p|\le h_t}\{pB-g_s(H+p)\}.
 \end{aligned}}                                                     \tag{2}
$$
特别，若
$$
                  \partial a_s(B)\cap[H-h_t,H+h_t]\ne\varnothing,
                                                                    \tag{3}
$$
则对每个 $\tau>0$，首行各项全部取等。最优场唯一，恰为 $B e_0\mathbf1_Q$。

**证明。** 上界用直柱场试探。给 $|p|\le h_t$。若 $h_t>0$，有限费用保证 $v\in L^1$，因 $A(t,v)\ge h_t|v|$ 在柱外成立。在散度中用截断坐标函数 $-x_0$，其梯度一致有界，得 $\int v_0=\tau B$。于是逐点用
$$
         A(s,v)-H v_0\ge p v_0-g_s(H+p)
               \quad(x\in Q),\qquad
         A(t,v)\ge p v_0\quad(x\notin Q).
$$
$h_t=0$ 时只取 $p=0$，不需要一阶可积。得首行下界。在 (3) 中选 $H+p\in\partial a_s(B)$ 就同时达到两界。取等时，柱外若 $p=0$ 就有 $v=0$。若 $p\ne0$，逐点取等迫使柱外场沿时间轴。柱内若 $H+p=0$ 则 $v=0$，其余同样沿时间轴。理由是 $A$ 为径向函数，正半轴严格递增，由二次下界和凸性即知。故整个场只沿时间轴，散度要求及平方可积性唯一给出直柱。这里没有假设磁源在支撑斜率处可微。

为取长柱极限，给定任一实 $C$，让中央 $D_1$ 内贯穿 $C e_0$，在 $D_K\setminus D_1$ 中另放密度 $(B-C)/(K^2-1)$ 的轴向场，$K>2$ 固定。首尾各在长度一内将横向剖面从 $B\mathbf1_{D_1}$ 变到这一剖面。具体在 $D_K$ 上令 $g$ 为新减旧的剖面，$\int g=0$。选有界切向量场 $w$，$\operatorname{div}_y w=-g$，边上法通量为零。可先沿第一坐标积分 $-g$ 减去逐行均值的部分，再沿第二坐标积分负的逐行均值。令 $v_0$ 用光滑比例 $\xi(x_0)$ 插值，切向分量取 $\xi'(x_0)w$。这样散度准确，首尾只付 $O_{B,C,K,H}(1)$。先送 $\tau\to\infty$，再送 $K\to\infty$，外层每长代价趋于 $h_t|B-C|$。最后对 $C$ 取下确界。共轭等号由凸最小点条件 $H+p\in\partial a_s(C)$ 及 $p\in h_t\,\partial|\cdot|(B-C)$ 得到。

## 稀释与偏置

若 $h_t>h_s$，则 $H=0$、$|B|$ 充分小时，(3) 一定成立，因 $a_s'(0+)=h_s$。这时对每个固定的 $\tau$，扣掉同一热改权真空后，点阵每单位体积的费用等于 $a_s(B)$。真实磁通在宏观上集中到 $B e_0\mathbf1_Q$，而柱内进一步的局部平衡律属于 $s$ 下[密度 $B e_0$ 的切态](../convex/equilibrium.md#各处的局部切态)，柱外属于 $t$ 下的零密度切态。确实在[联合大偏差 (1)](../convex/equilibrium.md#联合大偏差)中加入上述两份实权，热增量把固定磁密度条件下的余率改为 $s$ 对应的余率，未受改权的部分不变。边界可用同一实线性源界作指数逼近，唯一最优场使其它宏观场严格失去费用。这里集中是有限个宏观窗上的结论，未假设每个局部切态唯一。

任意 $s,t,H$ 下若 $B\in\partial g_s(H)$，则 (3) 可以取 $p=0$。此时 (1) 的右端恰为 $\tau(P(s)-P(t)+g_s(H))$。这个取等没有使用起点的正平台或正电荷隙。
