# 用末图二荷测真实首达与当前图的一访极点

**研究推导，待复核。** 在[三阶有序公式](../frame/ordered.md#同一批矩阵)中去掉一份标量矩阵，可用同一条桥读完后留下的二荷，控制它在任意有号钟上的二次矩。给出前缀后，此式可以从两侧用。对当前另开桥，它给真实首达的下界。对固定非负钟，它把一访的磁窗响应送到一份正半定不等式，可接上原桥余路的格点终点预报。这里只控制到达概率，没有给出到达时的磁响应下界。

## 有限图的两个方向

任意有限零场铁磁球面图，固定整数 $N\ge3$，允许各点平方半径 $q_i\ge0$。实色含实际半径及 $\sqrt2$，$z=(X_1+\mathrm i X_2)/\sqrt2$。对任意实窗 $u,v$，记普通桥的质量为 $V(u,v)$，$p=q-T$ 为读完这条桥后的图。以 $t$ 表实钟，写
$$
 \begin{aligned}
       L_t&=\sum_i t_i T_i,\qquad Q_t=\sum_i t_i z_i^2,\\
       B_t(u,v)&=\int L_t\,d\mu^q_{uv}
                     =\tfrac12\langle z_u z_v\overline{Q_t}\rangle_q,\\
       E_t(u,v)&=\int L_t^2\,d\mu^q_{uv},\\
       C_t(u,v)&=\int\langle |Q_t|^2\rangle_p\,d\mu^q_{uv}
                      =\langle (X_3)_u(X_3)_v |Q_t|^2\rangle_q .
 \end{aligned}
$$
这里 $Q_t$ 在各自的图上读数，最后一个等号因第三色的两腿必互接。$C_t$ 不等于一访分类中的 $C_x$，此处留在末图的是横向二荷的**平方**。

若 $h\ge0$，则对任意实 $t$，
$$
                     0\le E_t(h,h)\le C_t(h,h).
                                                                  \tag{1}
$$
若 $t\ge0$，则对任意实 $u$，
$$
       -\tfrac12 C_t(u,u)\le E_t(u,u)\le C_t(u,u),\qquad
       \boxed{\quad \tfrac43 B_t V^\dagger B_t\preceq C_t .\quad}   \tag{2}
$$
$\dagger$ 表对值域取逆。在固定 $h\ge0$ 时不要求 $t$ 非负，仍有
$$
                       4 B_t(a,h)^2\le 3 V(a,a) C_t(h,h)
                                     \qquad(a\text{ 任意实窗}).     \tag{3}
$$

证明时用[三阶有序公式 (1)](../frame/ordered.md#同一批矩阵)，总窗任取严格正表，$H$ 为其六阶矩，$U$ 为 $u$ 的矩阵，$X=\sum_i t_i X_i$。各点正半径可先吸收到耦合和磁端权里，时钟另乘 $q_i$，再用[绝对时间](../traceaxis/active.md#普通链的绝对时间)换回。零半径可连续取限。两个次序合计给
$$
       C_t(u,u)=H\mathbb E\operatorname{tr}(XUXU),\qquad
       2E_t(u,u)+C_t(u,u)=H\mathbb E(\operatorname{tr}XU)^2 .
$$
$u\ge0$ 时 $U\succeq0$，取 $A=U^{1/2}XU^{1/2}$。$t\ge0$ 时 $X\succeq0$，改取 $A=X^{1/2}UX^{1/2}$。两种情形均有
$$
          C_t(u,u)-E_t(u,u)
                 =\tfrac32 H\mathbb E
                        \|A-\tfrac13(\operatorname{tr}A)I\|_{\rm HS}^2 .
                                                                  \tag{4}
$$
四元数取实迹。由此得两份上界和所述下界。再用物理图 Cauchy 及三阶公式首行，
$$
       4B_t(a,u)^2\le V(a,a)\langle |z_u|^2 |Q_t|^2\rangle_q
                   = V(a,a)\{2E_t(u,u)+C_t(u,u)\}.
$$
在所说两个范围内，括号至多为 $3C_t(u,u)$，这也使 $B_t$ 的列落在 $V$ 的值域，得到 (2)–(3)。

## 一个真实首达试验

对非负窗 $u,v$，令 $D$ 是任意格点集，$\tau_D$ 为从 $u$ 读起的普通桥第一次真入 $D$ 的时刻，含起点。在 $\mu^q_{uv}$ 下命中等价于在 $D$ 有正的未定标时间，至多差零测集。对支在 $D$ 上的任意**有号**钟 $t$，
$$
 \boxed{\quad
 \mu^q_{uv}(\tau_D<\zeta)
    \ \ge\
       \frac{B_t(u,v)^2}
            {C_t(u,v)+\sqrt{[C_t(u,u)-E_t(u,u)]
                               [C_t(v,v)-E_t(v,v)]}} .
       \quad}                                                      \tag{5}
$$
分母分子同时为零时记下界为零。事实上 (1) 对 $u+s v,\ s\ge0$ 成立，取二次式的负交叉项界，再在命中事件上对 $L_t$ 作 Cauchy。对 $u=v=h$ 定义
$$
      b_i=B_{\delta_i}(h,h),\qquad
      R_{ij}=\int \langle z_i^2\bar z_j^2\rangle_p\,d\mu^q_{hh}.
$$
由 (5) 得
$$
           \mu^q_{hh}(\tau_D<\zeta)\ge b_D^\top R_{DD}^{\dagger} b_D .
                                                                  \tag{6}
$$
$R$ 是一份 Gram 阵。零方向与 $b_D$ 正交已由 (5) 得到。若两端不同，也可将 (5) 中平方根内的两项 $E_t$ 略去，只用三份末图二荷。这适用于先停在真实点 $i$ 再用 $u=\delta_i$、$v=F$，给定此前资料后可任意选择 $D$ 和 $t$。要得条件概率须除以 $V_q(i,F)$。

## 在原切口上读出极点

取三维最近邻零场单位球面，固定有限整数 $N\ge3$，在偶周期磁化率端点先取该温度的周期热力学极限。假设 W，沿 $3/2<\rho<2$ 宽二荷纪录及磁链共同子列。按[逐点自选窗 (1)](selected.md#结论)，主桥 $w\to F$ 给出任一真实停法的未读完报告，当前图 $q$，主桥末图记为 $p_0$，$G(F,F)=1$。$L(a)$ 为主桥终点的 $a/F$ 预报，$d=(V_q(F,F)-1)_+$。用 $0\le h,a\le F$ 的固定光滑体窗，取
$$
        t_i=\frac{v_i}{m_R},\qquad |v_i|\le1,\qquad m_R=R^3b_R,
$$
$v_i$ 支在固定定标紧区，可依报告选择。令 $m_i$ 是主桥余路在 $i$ 的未定标时间条件期望，$\ell_i(a)=(G*a)(i/R)/(G*F)(i/R)$。写
$$
       J_t(a,h)=\mathbb E_\omega
                             \int L_t\,d\mu^{p_0}_{ah}.
$$
在 (3)、(5) 和 (6) 中都可以用下式读当前另开桥的一访，
$$
   B_t(a,h)=J_t(a,h)+d\sum_i t_i m_i
                   \{L(a)\ell_i(h)+L(h)\ell_i(a)\}
                                +o_{\Pr}(1).                       \tag{7}
$$
这是[真实时间点的终窗极点](../returnpath/pole.md#真时间抽点)和逐点自选窗等号的合用，误差在上述时钟上一致。对分母可能趋零的情形，只在交叉相乘后代入，或先给分母下界。这里 $C_t$ 用的是在 $q$ 上**另开一条桥再扣掉它**的末图。没有把它改为在 $p_0$ 上直接读取的二荷。

举出正根对这份新桥提出的局部要求。固定 $F$ 有正底的一座内盒，$0<r<1$，$D$ 为其中任意半径 $r$ 定标球，$t\ge0$ 支在 $D$。记 $D_G(r)=r^{-3}\int_{|x|\le r}G(x)\,dx$。若 $\xi$ 为球心，用在该球的两倍球上为 $F$、支在三倍球的 $a$。本节各式可先固定 $r$，用有限个稍移的候选球统一覆盖这些选择。则
$$
     \ell_i(a)\gtrsim r^3 D_G(r)\quad(i/R\in D),\qquad
              G(a,a)\lesssim r^6 D_G(r).
$$
由[正额外根的小球界](../largefield/jump.md#任意停法)及[秩一方向](../spur/direction.md#结论)，$d\ge\delta>0$ 时 $V_q(a,a)\lesssim_\delta r^6 D_G(r)+o_{\Pr}(1)$。球平均对固定倍率的比较只需正 Yukawa 混合。故取 $h=F$，在 (7) 只留最后的非负极点项，由 (3) 得
$$
       \boxed{\qquad
            C_t(F,F)\ge c_\delta D_G(r)
                           \left(\sum_i t_i m_i\right)^2
                                     -o_{\Pr,r}(1).
          \qquad}                                                 \tag{8}
$$
这是按原报告对**任意后选内球和球内时钟**的要求，先固定半径再取格距。球内主桥余路时间若相对某种终端筛选集中，当前图另开桥后的真空二荷也必须承担相应能量。尚无小于右侧的上界，因而 (8) 仍允许可见跳跃中的正额外根。
