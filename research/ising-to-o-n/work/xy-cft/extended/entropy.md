# 两时刻相对熵中的非负余项在任意共同处理下近于单调

**研究推导，待复核。** 取[高阶相对割线](secant.md#结论)，$q_i=q_j^i$ 为两实际端在同一相对层的律，$p$ 为这次比较共用的正驻定律。沿用 $d,\delta,\rho,m_0$，特别 $d^{m_0}\le\delta\le d$，$1<\rho<\infty$。$Y$ 是由 $B_n$ 字母经任一相同的有限私有实验给出的记录，$Y'$ 由 $Y$ 再作任一相同处理。实验、输出数及后处理可随 $d$ 变化。记 $Q_i=\mathcal Q_z^{[K]}(y_j^i)$，固定整数 $K>\rho+1$。以下 $Q_{i,Y}$ 表按同一实验读取的有限有号测度，各次直接在输入盒读取。不假定截断多项式有正性。

## 结论

记 $\operatorname{KL}(a\Vert b)=\sum(a\log(a/b)-a+b)$，允许非归一的量。只在共同支撑上读。以 $Z_{i,Y}=(Q_{i,Y}-p_Y)/p_Y$ 定义形式磁项
$$
       {\cal K}_Y=
            p_Y\!\left[\,
             (1+Z_{1,Y})\log\frac{1+Z_{1,Y}}{1+Z_{2,Y}}
                            -Z_{1,Y}+Z_{2,Y}\,\right]_{\le K}.
$$
截断按两份检测位移的总次数。设
$$
     {\cal E}_Y=\operatorname{KL}(q_{1,Y}\Vert q_{2,Y})-{\cal K}_Y,
     \qquad E=C_\epsilon (1+n)^C\delta^2 d^{\rho-1-\epsilon}.
$$
对任意预定 $\epsilon>0$ 有
$$
 \boxed{\qquad
        -E\le {\cal E}_{Y'}\le {\cal E}_Y+E .
       \qquad}                                                      \tag{1}
$$
特别取 $Y$ 为本身、$Y'$ 为一层或多层共同报告，或一次观测前后的记录，均可。还可将第二端换为正驻定律自身，$\delta=d$。此时误差只有 $d^{\rho+1-\epsilon}$ 乘半宽多项式。条件相对熵是两项相对熵之差，故 (1) 也给[逐档补读](../joining/order.md#同一个补读顺序)中**任一整段**扣去上述形式条件熵后的下界。普通相对熵的方向可以整组互换。

## 以正的截断模板计费

充分小的 $\sigma>0$ 及足够高的有限矩稍后按 $\epsilon$ 选。略去记录下标。由[单端有限阶](model.md#结论)、[相对割线](secant.md#结论)、[密度矩](homolog.md#归一到固定柱)及共同处理，
$$
 \begin{aligned}
    \|q_i-Q_i\|_1&\le C(1+n)^C d^{\rho-\sigma},&
    \|\Delta(q-Q)\|_1&\le C(1+n)^C\delta d^{\rho-1-\sigma},\\
    \|Z_i\|_{v,p}&\le C_v(1+n)^C d^{1-\sigma},&
    \|\Delta Z\|_{v,p}&\le C_v(1+n)^C\delta d^{-\sigma}.
 \end{aligned}                                                       \tag{2}
$$
这些密度只用 $p$ 下的普通过滤，$v$ 可预定任意大。末两式对各齐次项有对应的更强上盖，第 $k$ 次各多 $d^{(k-1)(1-\sigma)}$。取 $\gamma>0$ 充分小，$\sigma\ll\gamma$。在
$$
     \max |Z_i|>d^{1-\gamma}
                 \quad\text{或}\quad |\Delta Z|>\delta d^{-\gamma}
$$
处，把两个 $Z_i$ 一起置零，记改后 $\bar Z_i$。在 $p$ 下该集质量及所舍读数的任一预定有限矩至多 $C(1+n)^C d^A$，$A$ 可取任意预定大数，因在 (2) 中取足够高的固定 $v$ 即可。下文取 $A>4m_0+4\rho+10$。置
$$
           \bar Q_i=p(1+\bar Z_i),\qquad
                 T_Y=\frac{\bar Q_{1,Y}}{\bar Q_{2,Y}} .
$$
$\bar Q_i$ 是正测度，$|T_Y-1|\le C\delta d^{-\gamma}$。它不必准确归一。各记录分别截断，故不把 $\bar Q_{i,Y'}$ 认成 $\bar Q_{i,Y}$ 的准确推前。

有
$$
   \operatorname{KL}(\bar Q_{1,Y}\Vert\bar Q_{2,Y})
                 ={\cal K}_Y+O\big((1+n)^C\delta^2 d^{\rho-1-\epsilon}\big).
$$
确实对 $a,b$ 近零，
$$
 (1+a)\log((1+a)/(1+b))-a+b
    =(a-b)^2\int_0^1\frac{1-t}{1+b+t(a-b)}\,dt .
$$
几何展开后，原次数超过 $K$ 的每一单项都有两份差及至少 $K-1$ 份额外检测位移。用 (2) 及其齐次版给 $C(1+n)^C\delta^2 d^{(K-1)(1-\sigma)-2\sigma}$，几何尾直接用模界及 (2)。去掉共同截断用所选 $A$。因此
$$
 \boxed{\quad
   {\cal E}_Y=\operatorname{KL}(q_{1,Y}\Vert T_Y q_{2,Y})
                  +O\big((1+n)^C\delta^2 d^{\rho-1-\epsilon}\big).
       \quad}                                                       \tag{3}
$$
两者相减后，除上段误差恰余
$$
      \Delta(q-\bar Q)\log T_Y+
            (q_2-\bar Q_2)\big(\log T_Y-(T_Y-1)\big).
$$
这里测度乘函数表示积分。第一项是**两份误差的差**乘一份检测差，第二项只有检测差的平方。按 (2) 给所需上盖，$\sigma+2\gamma<\epsilon$ 即可。若只使用单份的 $d^{\rho-\epsilon}$ 余项，第一项将少一次互距。

## 在新记录上重选模板

对 $Y\to Y'$ 的核记为 $M$，以测度右乘表示边缘。先用对数和不等式得
$$
  \operatorname{KL}(q_{1,Y}\Vert T_Yq_{2,Y})
         \ \ge\ \operatorname{KL}(q_{1,Y'}\Vert (T_Y q_{2,Y})M).
$$
令 $P=q_{1,Y'}$，$R=q_{2,Y'}$，$T'=T_{Y'}$，$T''=((T_Yq_{2,Y})M)/R$，$b=T''-T'$。则
$$
     \|b\|_\infty\le C\delta d^{-\gamma},\qquad
           R|b|\le C(1+n)^C \delta d^{\rho-\sigma-\gamma}.         \tag{4}
$$
第二式须用 $Q_{i,Y}M=Q_{i,Y'}$ 的准确相容性。确实
$$
      R b=((T_Y-T') (q_{2,Y}-\bar Q_{2,Y}))M
                 +\bar Q_{1,Y}M-T'(\bar Q_{2,Y}M),
$$
右端第一项按联合记录理解，第二项组因 $\bar Q_{1,Y'}=T'\bar Q_{2,Y'}$ 至多 $C(1+n)^C d^A$。代入 (2) 即得。

在 $P\le2R$ 的部分，可将 (4) 的一阶估计换到 $P+R$。另一部分有 $(P+R)$ 质量至多 $C(1+n)^C\delta^\rho d^{-\sigma}$，用[互距输入](polar.md)及标签预测。故仍有
$$
      (P+R)|b|\le C(1+n)^C\delta d^{\rho-\sigma-\gamma}.
$$
从而
$$
      |(P-R)|\,|b|
           \le C(1+n)^C\delta^2 d^{\rho-1-2\sigma-\gamma},
$$
左侧按总变差测度积分。确实在 $P+R$ 下对混合标签用 $\rho$ 阶，对 $b$ 用 (4) 的模界与新一阶插值得 $\rho'$ 阶。比较两个相对熵的差，只需估
$$
        |P\log(T''/T')-R b|
              \le |P-R|\,|b|+ C\delta d^{-\gamma} P|b| ,
$$
由上述估计即达 (1) 的精度。最后对两端用 (3) 得 (1)。证法在有大似然的那一侧也只按自身概率收费，没有用输出表的最小原子概率。

## 余项的上盖

若 $\rho>2$，另有
$$
                 {\cal E}_Y\le C(1+n)^C \delta^2 d^{\rho-2-\epsilon}.
                                                                    \tag{5}
$$
由共同正底，$|\log(q_{1,Y}/q_{2,Y})|\le C(1+n)^3$，只需在完整输入上核对。令 $\nu=(q_1+q_2)/2$，$G=(q_1-T_Y q_2)/(q_1+q_2)$，则 (3) 主项至多 $C(1+n)^3\nu(G^2)$，逐原子用 $a\log(a/b)-a+b\le C(1+|\log(a/b)|)(a-b)^2/(a+b)$ 即可。由 $G$ 的定义及 (2)，
$$
      \nu |G|\le C(1+n)^C\delta d^{\rho-1-\sigma-\gamma},\qquad
              \|G\|_{\rho,\nu}\le C(1+n)^C\delta d^{-\sigma-\gamma}.
$$
前式把 $q_1-T_Y q_2$ 写成 $\Delta(q-\bar Q)-(T_Y-1)(q_2-\bar Q_2)$，后式用互距。插值即得 (5)。$1<\rho\le2$ 时用模界只得相应 $O((1+n)^C\delta^\rho d^{-\epsilon})$。即使 $Y$ 是粗层所得的一份记录，(1) 也只说明扣掉磁项后的余量在共同处理下近于单调，尚未给它一个严格小于一的乘子。
