# 每个外点共用同一段活跃期，外体积分逐步损失一份两点核

**原格研究推导，待复核。** 用[一枚实际位置](occupant.md#一枚实际位置)和[真角放大后的鞅](occupancy.md#给定第一只盒)。以下用 $\bar Z(y)$ 表 $y$ 处的共轭正点制备，归一使 $Z(x)$ 与之配对为 $|x-y|^{-6}$，$Y$ 仍是该共轭点送到无穷远的归一。取有理立方盒 $C$。沿用 $v_C=|C|/8,\ g_C=G_C/N,\ U_C=v_Cg_C$。

## 有限的外点

对任一 $y\notin\overline C$，先逐格取
$$
                      V_C(y)=N^{-1}E_P[\bar Z(y)\mid S_C] .
$$
可先在可数稠密位置集上将 $V_C(y)$ 加入同一批记录，以 $[0,\infty]$ 作值域。对 $A\Subset C$ 或 $A=C$，在 $H_A$ 上 $\nu$ 几乎处处有
$$
 \boxed{\begin{gathered}
            V_C(y)<\infty,\qquad \{V_C(y)>0\}=H_C,\\
     \int_{H_A} f V_C(y)\,d\nu=\int_{H_A} f V_A(y)\,d\nu
                    \qquad (f\in L^\infty(\mathcal F_A)),\\
     \int_{H_A} V_C(y)\,d\nu=\frac18\int_A |x-y|^{-6}\,d^3x .
 \end{gathered}}                                                    \tag{1}
$$
这里 $\mathcal F_A$ 只读盒内和真壁。$V_A(y)$ 用条件预测，故为真壁读数。与 $U_C$ 相同，若沿递增链向外看，在初端 $H_A$ 上取 $g_A\,d\nu$，则 $V_C(y)/g_A$ 为真鞅，直到盒的闭包接触 $y$ 以前。

先核实同壁的两向绝对连续。两份有限测度在真壁上分别为
$$
         F_C^\lambda G_C\,dP,\qquad
        F_C^\lambda E_P[\bar Z(y)\mid S_C]\,dP .
$$
一份测度下一列壁事件质量趋零，另一份下也趋零。由远点推有限点正是[严格外测 (2)](../pairball/faithful.md#结论)，用 $W=F_C^\lambda\mathbf1_E$，共同常数只多固定体积因子。

反过来，取一张坐标平面把 $C$ 和 $y$ 以正距分开。先将同一 $W$ 投到该平面，记非负向量为 $w$。它由 $F_C^\lambda$ 的投影 $a$ 上盖。后者只在单荷，是真实点热向量的平均，因可在真壁给定后还原内点。即使 $\lambda\uparrow1$，该向量也在二阶下强实现，内点热距共同为正，故按紧位置连续性由有限和逼近。有限点的投影 $b$ 是同荷上严格正的向量，见[保球正底 (1)–(2)](../fixed/weight.md#积分与保测变换)及[正热步下的点](../pulse/lower.md#结论)。若 $E_P[W\bar Z(y)]\to0$，则 $w$ 的二阶极限范数为零。具体地，在真实面上用 $0\le w\le a$ 及
$$
                   \|w\|_2^2\le K\langle w,b\rangle
                                    +\|w\|_2\|(a-Kb)_+\|_2 .
$$
最后一项先取极限再放开 $K$，由[正部相容](../cofinal/polar.md#实正锥与乘法)及严格正性消失。不需要预知 $w$ 自己属于物理空间。故在这张平面另一侧的任一固定远点都给零配对。再用[任意方向的远点 (2)](../pairball/exterior.md#结论)送远，误差由[母盒近边时的真壁一阶 (3)](../pairball/faithful.md#把远点收回到全部物理荷的外测)共同控制。即使测试随最初的 $Y$ 变化也可如此做。这就得到反向。

于是对 $h_C(y)=V_C(y)/U_C$，两份测度的密度比正是 $v_C h_C(y)$。它在 $\pi_C$ 下紧且紧离零，并一致可积。此处的一致性沿既定迭代极限读。若大值截尾失效，逐次选阈值增大的事件，分子质量不会消失而分母质量趋零，违反刚证的方向。小值同理。由[活跃测度 (3)](occupant.md#真律放大与活跃事件)知 $0<V_C(y)<\infty$ 在 $H_C$ 上几乎处处，且
$$
            \mathbf1_{H_C}V_C(y)\,d\nu
                 =\lim F_C^\lambda E_P[\bar Z(y)\mid S_C]\,dP .    \tag{2}
$$
这里可在全样本上使用右侧权，并只按有限记录的弱极限读取。确实两份权的比只读壁；在 $U_C$ 与比值都取正紧截断后，可用弱极限，最后按上述一致可积性去掉截断。可加入 $h_C(y)$ 的紧化值作坐标。

对 $A\Subset C$，在 (2) 的极限中 $H_A$ 与 $D_A$ 相同。只须按 $\bar\pi_C$ 的[子盒识别 (4)](occupant.md#已有一只母盒)和同壁测度等价。故
$$
 \begin{split}
    \int_{H_A\cap H_C} V_C(y)\,d\nu
       &=\lim E_P[F_C^\lambda D_A E_P[\bar Z(y)\mid S_C]]\\
       &=\lim E_P[T D_C D_A E_P[\bar Z(y)\mid S_C]]\\
       &=\lim E_P[F_A^\lambda D_C D_A E_P[\bar Z(y)\mid S_C]]\\
       &=\frac18\int_A |x-y|^{-6}\,d^3x .
 \end{split}                                                        \tag{3}
$$
第二行用 $F_C^\lambda/T$ 在有限点权下仍趋一，并按[近满盒两端集中](occupant.md#共同单位)在 $D_C$ 上取倒数。第三行去 $D_C$ 后估误差，$A$ 上只剩同类的有限点权。末行先去 $D_A$，再由内点平均及 $A_\lambda\subset C_\lambda$ 去 $D_C$，正如原来无穷远的计算。最后用 $v_A/|A|=1/8$。对 $A=C$，直接在 (2) 算总质量。

在 $TN P$ 下把 $V_C(y)$ 截到常数，初端用 $D_A$ 和 $g_A$ 的正紧截断。由真壁分隔，极限给
$$
            \int_{H_A} f V_C(y)\,d\nu
                    \le\int_{H_A} f V_A(y)\,d\nu
                          \qquad (0\le f\le1,\ f\in\mathcal F_A).
$$
右侧若要去掉 $V_A(y)$ 的上截断，用前述 $h_A(y)$ 的一致可积性即可。由 (3) 已在 $H_C$ 内取得全额，故无损失，在 $H_A\setminus H_C$ 上有 $V_C(y)=0$。按[给定第一盒后的换权](occupancy.md#给定第一只盒)即得 (1)。

## 外体积

以上核可按 $y$ 的 Lebesgue 测度取联合可测版本。具体地，对 $H_C$ 上的 $\nu$ 取 $L^1$ 值，$V_C(y)$ 在 $\mathbb R^3\setminus\overline C$ 的每个紧集内局部 Lipschitz。先取有理点，对两个距离充分小的位置 $y,y'$ 用 (2) 和截断，
$$
 \begin{split}
       \int_{H_C}|V_C(y)-V_C(y')|\,d\nu
          &\le \lim E_P[F_C^\lambda
                     |E_P[\bar Z(y)-\bar Z(y')\mid S_C]|]\\
          &\le C_{C,K}|y-y'| .
 \end{split}
$$
第二行给两个位置一只共同小壁，在该壁用[正点的位移 (5)](../pairball/wall.md#移动一个端点)。取外面略放大的 $C$ 与小壁的四倍盒互离，按真投影和同时切盒估计，第一份的一阶仍用[近边共同上盖 (3)](../pairball/faithful.md#把远点收回到全部物理荷的外测)。可把核在 $H_C^c$ 上置零。取可数稠密点的逐级近似，误差在每个紧集可和，得到可测版本；(1) 的积分式从 $L^1$ 连续性延伸，严格正性也可逐点按同壁证明，或以该点的附加记录与近似列比较。仅在可数族盒上使用，故可同步取版本。

定义
$$
                    J_C=\int_{\mathbb R^3\setminus\overline C}
                                                   V_C(y)\,d^3y .
$$
则在 $H_C$ 上 $0<J_C<\infty$ 几乎处处，且对 $A\Subset C$ 有
$$
 \boxed{\begin{aligned}
        \int_{H_A}J_C\,d\nu
                &=\frac18\int_A\int_{C^c}|x-y|^{-6}\,d^3y\,d^3x,\\
        \int_{H_A} f J_C\,d\nu
                &=\int_{H_A} f \int_{C^c} V_A(y)\,d^3y\,d\nu
                          &&(f\in L^\infty(\mathcal F_A)).
 \end{aligned}}                                                     \tag{4}
$$
第一行有限。由 (6) 的[已活跃母盒中的唯一点](occupant.md#一枚实际位置)，$H_C$ 包含于各有理 $A\Subset C$ 的 $H_A$ 的可数并，故 $J_C$ 几乎处处有限。正性直接由同壁结果。没有对整块 $H_C$ 上的 $J_C$ 假定可积；事实上 $\int_{H_C} J_C\,d\nu$ 由两点核在公共面的奇性为无穷。可在一块面片上取内点距面 $r\downarrow0$，外侧距内点 $O(r)$ 的球带体积至少 $cr^3$，余项下界为 $cr^{-3}$ 再沿法向积分。

特别从 $A$ 起，在 $\bar\pi_A$ 下对 $A\Subset B\Subset C$，
$$
  \boxed{\qquad
     \frac{J_B}{g_A}
           -E_{\bar\pi_A}\!\left[\frac{J_C}{g_A}
                                      \,\middle|\,\mathcal F_B\right]
         =\frac1{g_A}\int_{C\setminus\overline B} V_B(y)\,d^3y .
         \qquad}                                                    \tag{5}
$$
在 $H_B$ 上用 (4) 后乘 $H_A$ 的指标，退出后两边都为零。取 $A\Subset C_1\Subset C_2\Subset\cdots$ 穷竭全空间，在各步使用 (5) 得
$$
        E_{\bar\pi_A}\sum_{i\ge1}
            \frac{1}{g_A}\int_{C_{i+1}\setminus\overline{C_i}}
                          V_{C_i}(y)\,d^3y
                =\frac18\int_A\int_{C_1^c}|x-y|^{-6}\,d^3y\,d^3x .
$$
因此外积分沿此链为可积的正超鞅，几乎处处及一阶下趋零。其损失正好是每次新纳入的体积；这是条件权的损失，不是退出事件的概率。实际样本中未恢复第二只互离的活跃盒，后者在 $\nu$ 下反而为零事件。
