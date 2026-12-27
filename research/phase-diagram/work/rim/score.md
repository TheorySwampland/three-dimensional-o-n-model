# 有统一 Hessian 预算的可见位移遇到未报告的一根实轴

**研究推导，待复核。** 用[一根强轴的记录平方式](../turn/mass.md)、[有限柱上的端角流](../oneaxis/radial.md)和[整排带的预算](sieve.md#整排带的预测预算)。沿一根强轴 $X$ 另加均匀弱场，端部的角流取在它的正交补里。先不报告 $X$，在这份普通高斯密度上求一个线性方程。再补读 $X$ 时，这个解不变。结论只需在一张实际有限柱上检验补读前后的一次条件均值变化。

## 柱和两套记录

若 $N\ge5$、$m_*(\beta)=0$ 而普通自由盒固定中心有某轴平移异常，沿[四图选样 (1)](../oneaxis/radial.md#有限延伸和齐次场)，取五根正交轴 $X,T,U,Y,Z$，实场为
$$
       w X+L(a X+b T)+R(a X+b U),
       \quad a=b=1/\sqrt2,\quad
       w=n^{-2+2\theta}\log^{-2\theta}(2n).
$$
$L,R$ 分别是两端的非负常数场表，原端距 $n$，截面边长同阶，延伸至多 $n$ 步。$\theta$ 如[整柱小场](../oneaxis/shell.md#整柱求和)，可取上述 $w$，因只需在零端场时对整柱小场应用压强界。记 $K_{ij}=E Y_iY_j$，则 $\Gamma=L^{\mathsf T}KR\gtrsim n/\log(2n)$。本页不用端场强度有界，只需为固定多项式上界。

令 $f$ 在左端及延伸为一，于左侧四分之一线性降到零。记 $J_L$ 为在 $T,Y$ 平面按 $f$ 逐点转动的边作用导数，取转动 $D T_i=-f_i Y_i$、$D Y_i=f_i T_i$。镜像的 $g$ 及 $U,Y$ 转动给 $J_R$。于是
$$
   E J_L^2+E J_R^2\lesssim n,\qquad
                 E[J_L J_R]= b^2\Gamma .                             \tag{1}
$$
方差用[两实方向的分部 (2)](../oneaxis/radial.md#两个只用可见方向的信号)。在另一端角流上分部两次，因两条变化带互离，得到右式。各项是 $\beta(f_i-f_j)(T_i Y_j-Y_i T_j)$ 或其对应式，逐边系数为 $O(1/n)$。

令 $0\le\delta<2\theta$，$\lambda=n^{-\delta}$。在中间三分之一取[白报告的互离带](sieve.md#实验) $D_j$，$1\le j\le M_*$，宽度 $m=\lceil C_0\lambda^{-1}\log(2n)\rceil$，$M_*\asymp n/m$。$D$ 表这些带与左角流支撑的并。取逐点精度 $q_i$，左角流支撑上取一，各带内分别取一个 $q_j^*\in[\lambda,2\lambda]$，稍后选择。读数不乘精度开方，即
$$
                  r_i^A=A_i+q_i^{-1/2}\xi_i^A
$$
用于各所读轴，噪声全部独立标准高斯。记 $\mathcal V$ 为 $D$ 上**除 $X$ 外**全部轴的读数，$\mathcal V_j^+$ 再加 $D_j$ 上 $X$ 读数，$\mathcal V^+$ 在所有 $D_j$ 上同时加。用 $J$ 表 $J_L$ 里每个因子换成对应 $r$ 的结果。因各项在两异点且噪声独立，
$$
             E[J\mid s]=J_L,\qquad E J^2\lesssim n .
$$
后式将噪声项按边展开，给定真自旋后每一项只同有共同端点的有界多项相关。给出 $\mathcal V$ 中所有非 $Y$ 读数，$J$ 对剩余报告条件均值为零，由 $Y$ 的同时反号即得。

## 只需解一次的方程

写 $\partial_i$ 为 $r_i^Y$ 导数。令 $\rho$ 为 $Y$ 读数给定以上非 $Y$ 读数后的条件密度。$h_i=w+a(L_i+R_i)$ 是 $X$ 场表。按[单强轴后验](../turn/slot.md)给出 $\mathcal V$，置
$$
 \begin{aligned}
    \mu_i&=E[X_i\mid\mathcal V],\qquad k_i=w/q_i,\qquad c_i=\mu_i+k_i,\\
    D_{ij}^{(2)}
       &=E[X_i X_j\mid\mathcal V]-K^\circ_{ij}(\mathcal V)
                                 +k_i\mu_j+k_j\mu_i+k_i k_j,\\
     \mathcal L\psi&=-\rho^{-1}\sum_{i\in D}\partial_i(\rho c_i\partial_i\psi).
 \end{aligned}
$$
这里 $\mu_i$ 非负，$K^\circ$ 是后验指定路核。未给定任何 $X$ 噪声。各 $i$ 的非 $Y$ 记录只给 $X$ 的正交补加入凹二次和线性势，仍满足强轴条件。取
$$
                    \mathcal L\psi=J,\qquad v_i=c_i\partial_i\psi .
$$
按像的闭包求解即可。得到
$$
 \boxed{\quad
      w E\sum_i v_i^2/c_i\lesssim n,\qquad
      E\sum_{i,j} D_{ij}^{(2)}|\partial_i\partial_j\psi|^2
                    +E\sum_i q_i k_i^2|\partial_i\psi|^2\lesssim n .
       \quad}                                                        \tag{2}
$$
第二项组由[记录平方 (2)](../turn/mass.md#记录上的平方)及 $k_i\le h_i/q_i$。第一项用[可见投影与高斯各一次的 Poincaré 界](../turn/leave.md#记录上的两项费用)，即在给出非 $Y$ 的条件下
$$
 \operatorname{Var}(\psi\mid r^{A\ne X,Y})
      \le E\Big[\sum_i (q_i^{-1}+\mu_i/h_i)
                     |\partial_i\psi|^2\ \Big|\ r^{A\ne X,Y}\Big]
      \le w^{-1} E\Big[\sum_i c_i |\partial_i\psi|^2\ \Big|\ r^{A\ne X,Y}\Big].
$$
这给 $E(\mathcal L\psi)^2\ge w E\sum_i c_i|\partial_i\psi|^2$。固定有限图下，可先用紧支光滑测试使 $\mathcal L\psi_l\to J$ 于二阶均方。这里还可容许非 $Y$ 记录的有界可测系数：若正交于所有此类像，逐份取可数稠密的测试族，由条件像稠密得到只依赖非 $Y$ 的函数。用两条估计于差值，故 $v$ 和加权 Hessian 在二阶均方下有极限，给出 (2) 的意义。

## 补一条带后的得分

对 $\mathcal A=\mathcal V_j^+$ 或 $\mathcal V^+$，定义
$$
       H(\mathcal A)=
           \sum_{i\in D}q_i v_i\big(E[Y_i\mid\mathcal A]-\mu_i^Y\big),
                \qquad \mu_i^Y=E[Y_i\mid\mathcal V].
$$
这是补读记录给定原报告的条件密度，在原报告 $Y$ 向量沿 $v$ 移动时的对数导数。对某些前述精度 $q_j^*$，有
$$
   \boxed{\qquad
          E H(\mathcal V^+)^2\ge c\,n/\log^2(2n),\qquad
          E H(\mathcal V_j^+)^2\ge c\,n/\log^2(2n)
                       \quad\text{除去 }o(M_*)\text{ 条带外}.
          \qquad}                                                    \tag{3}
$$
所以在绝大多数带上只补读这一条带，便各自要有同样量级的条件得分。$v$ 在所有这些试验中共用。把 (2) 右端都换成一，相应下界为 $c/\log^2(2n)$。

为证，令 $Q_j$ 为 $J_R$ 给定 $D_j$ 上**全部**自旋报告后的预测，只读此带。按[整排带的预测预算](sieve.md#整排带的预测预算)可选带内精度，使
$$
   E[J Q_j]= b^2\Gamma+O(n^{-6}),\qquad E Q_j^2\lesssim n,\qquad
   \sum_j E|\nabla Q_j|^2\lesssim \lambda n .                         \tag{4}
$$
具体而言，报告后的互信息界适用于外场在 $X,T,U$ 的非负锥内且留有 $Y$，由[弱记录的实场开路 (2)](../../../ising-to-o-n/work/longitudinal-zero/score.md#标记路)。$J_L,J_R$ 支撑在每一测量带两侧且有 $O(n^2)$ 的逐点上界，左报告的噪声与中带独立。故 (4) 第一式用 (1) 及条件 Pinsker。最后一式的积分证明只把被预测量换为 $J_R$，仍有 $E J_R^2\le Cn$。用标准化报告时一整排的积分至多 $C n$，本页的 $r$ 比标准化报告多乘 $q^{-1/2}$，因而梯度平方多出 $q$。每带分别取对数平均以下的精度。

对任何仅通过 $\mathcal A$ 读出、光滑有界的 $Q$，给定 $\mathcal V$ 先在 $\mathcal L$ 上分部，再对补读变量微分其条件密度，得到
$$
                E[J Q]
        = E\sum_i v_i \partial_i Q+E[Q H(\mathcal A)] .               \tag{5}
$$
第一项的导数冻结补读变量。密度微分中高斯项 $-q_i r_i^Y$ 消掉，留下 $H$。可对 $\psi_l$ 先算再取极限，$Q_j$ 及其导数在有限图上都有界。$c_i\le 1+w/\lambda\le2$，且 $Q_j$ 只读其中一带，故
$$
 \begin{aligned}
    \sum_j\left|E\sum_i v_i\partial_i Q_j\right|
        &\lesssim \sqrt{(n/w)(\lambda n)},\\
    \frac{1}{M_*\Gamma}\sqrt{(n/w)(\lambda n)}
        &\lesssim n^{-\theta+\delta/2}\log^{2+\theta}(2n)=o(1).
 \end{aligned}
$$
由 (5)，除去 $o(M_*)$ 条带外
$E[Q_j H(\mathcal V_j^+)]\ge c\Gamma$，Cauchy 给 (3) 的单带式。再给其它带时，$H(\mathcal V_j^+)$ 是 $H(\mathcal V^+)$ 给定 $\mathcal V_j^+$ 的条件均值，故后者的平方均值至少一样大。

最后，(3) 的每个单带式均有逐步读出的形式。只在 $D_j$ 上增长 $X$ 的白报告精度，$0\le t\le q_j^*$，记给出原 $\mathcal V$ 和当前报告的条件期望为 $E_t$，相应协方差为 $\operatorname{Cov}_t$。按[精度微分 (9)](../../../ising-to-o-n/work/longitudinal-zero/score.md#信噪比的变化)，给定 $\mathcal V$ 后把 $v$ 冻结，
$$
           E H(\mathcal V_j^+)^2
            =\int_0^{q_j^*}\sum_{a\in D_j}
              E\left(\sum_{i\in D} q_i v_i
                       \operatorname{Cov}_t(Y_i,X_a)\right)^2 dt .    \tag{6}
$$
这一式中 $i$ **不限定在当前带**。后验协方差读到了 $X$ 的弱报告，不能再把 (2) 当作该后验本身的平方式。尚未取得 (3) 所需的反向小量。
