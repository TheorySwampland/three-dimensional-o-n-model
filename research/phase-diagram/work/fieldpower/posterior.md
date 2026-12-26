# 给闭圈背景另加很弱的访问记录

研究推导，待复核。沿用[共用闭圈](background.md)。本页用高斯记录选出一类点。在原幂同阶的情形下，一条真实通场路必须以统一正概率在这类点上累积至少对数级的条件平均访问量。但在这些点，固定记录再改变场强的相对导数很小。

## 条件气体

保留闭圈 $\mathcal C$，写 $U_i=\sum_{\gamma\in\Xi}v_i(\gamma)$，$K=|\Xi|$。独立取标准布朗运动 $W_i$，读出
$$
     Y_i(t)=t U_i+W_i(t),\qquad
     \mathcal H_t=\sigma(\mathcal C,Y(r):0\le r\le t).
$$
令 $P_i(t)=\mathbb E[U_i\mid\mathcal H_t]$，
$C_i(t)=\operatorname{Cov}(K,U_i\mid\mathcal H_t)$。给定 $\mathcal H_t$ 的真通场路步列强度写为 $p_\gamma(t)$。后验在[给定闭圈的条件气体](background.md#相同闭圈下的插入率)上多乘
$$
       \exp\left(\sum_i Y_i(t) U_i-\frac t2\sum_i U_i^2\right).
$$
因而给定记录后插入 $\gamma$ 的强度仍可写成 $\zeta_\gamma(t)R_\gamma(t,\Xi)$。只须在原 $\zeta_\gamma$ 上乘 $\exp(\sum_i Y_i(t) v_i-t\sum_i v_i^2/2)$，原 $R_\gamma$ 上乘 $\exp(-t\sum_i v_i U_i)$。其中 $v_i=v_i(\gamma)$。在 $0\le t\le1$ 时
$$
       0\le-\log R_\gamma(t,\Xi)
          \le (1+2/N)\sum_i v_i U_i .                               \tag{1}
$$
两路的联合插入相对单路乘积的对数损失也有 (1)，把 $U$ 换成另一条路的访问表即可。重数求和时只需保留原来上升阶乘的收敛性。

记录不含 $h$ 时，后验对 $h$ 的全部依赖在 $h^{2K}$ 中，所以
$$
            h\partial_h P_i(t)=2 C_i(t)                              \tag{2}
$$
是**固定观测值**的微分。另有
$$
        \int_0^\infty\sum_i\mathbb E C_i(t)^2\,dt
                     \le\operatorname{Var} K
                     \le\mathbb E K=\frac{VhM}2 .                   \tag{3}
$$
第一项是估计 $K$ 的条件均值鞅之二次变差。具体地，按[连续观测](../resample/noise.md#证明)的方法对归一似然求导，鞅差为 $\sum_i C_i(t)(dY_i(t)-P_i(t)dt)$。有限图上真实次数有任意阶矩，亦可先对 $K$ 的有界截断计算并在每个有限时间区间取极限。末处由 (1) 的[场腿总数公式](matching.md#配对路径与插入)及 $M-hM'\ge0$。

## 任意自选位置的删项

给定 $0\le t\le1$，取任意依赖 $\mathcal H_t$ 的点集 $A$。取 $L>0,\ \epsilon>0$。对候选步列定义
$$
       J_A(\gamma)=\sum_{i\in A}v_i(\gamma)P_i(t).
$$
则
$$
 \boxed{\begin{aligned}
      \Delta\le{}& C e^L V M^4+
          \frac C L\mathbb E\sum_{i\notin A}P_i(t)^2
          +C\epsilon\,\mathbb E K\\
       &+\mathbb E\sum_{\gamma\in\Xi}
                    \mathbf1_{\{J_A(\gamma)>\epsilon L\}} .
 \end{aligned}}                                                       \tag{4}
$$
最后一项按同一份真实图及从它产生的记录一起平均，不是用另一次独立取样形成记录。

先给定 $\mathcal H_t$。对条件气体使用[散度上界 (7)](background.md#有界选择与分档)，取
$$
      \phi_\gamma=
         \Pr(U|_{V(\gamma)}=0\mid\mathcal H_t)
                         \,\mathbf1_{\{J_A(\gamma)\le\epsilon L\}}.
$$
测试只看步列及已固定的资料，在条件气体内插入任何别路都不改变它。仍有 $\zeta_\gamma(t)\phi_\gamma\le p_\gamma(t)$。未通过 $J_A$ 的路径在第一项按 $p_\gamma(t)$ 付费。余下的第一项用接触概率，按 (1) 的对数损失是否大于 $L$ 分开。至多 $L$ 的部分用条件气体中碰到别路的实际路数乘 $e^L$；大于 $L$ 的部分用 (1)，至多
$$
       \frac{C}{L}\sum_{\gamma:J_A\le\epsilon L}p_\gamma(t)
                       \left[J_A(\gamma)+
                        \sum_{i\notin A}v_i(\gamma)P_i(t)\right].
$$
第二项在两候选路之间作同样分档。对数损失至多 $L$ 时仍付同图实际相交路对数乘 $e^L$，其余由 $\zeta_\gamma(t)\phi_\gamma\le p_\gamma(t)$ 给上面同一个界。

现在去掉条件。两个同图实际相交数都由[四条真场腿 (6)](matching.md#真图上的两个标记)控制。对 $J_A$ 的和用阈值，另一和直接按 $P_i(t)$ 定义计算。条件的 $\Delta_t=\mathbb E[K\mid\mathcal H_t]-\operatorname{Var}(K\mid\mathcal H_t)$ 满足
$\Delta=\mathbb E\Delta_t-\operatorname{Var}(\mathbb E[K\mid\mathcal H_t])\le\mathbb E\Delta_t$，故得 (4)。

## 高占据而场导数小的部分

在[同阶序列](bridge.md#按实际导数选择访问)上取 $0<\lambda<4$，$L=\lambda\log(1/u)$，其中 $M=u^5,\ h\asymp u^{11}$。取 $\alpha,\beta>0$，满足 $\alpha+2\beta<1$。从 $[0,L^{-\alpha}]$ 独立均匀选择时间 $t$，用
$$
        A_t=\{i: |C_i(t)|\le L^{-\beta}P_i(t)\}.
$$
由 (3)，(4) 右边第二项不超过 $C L^{\alpha+2\beta-1}\mathbb E K$。第一项是 $o(\mathbb E K)$。因 $\Delta\gtrsim\mathbb E K$，取固定 $\epsilon$ 充分小，就有
$$
      \frac1{\mathbb E K}
          \mathbb E\sum_{\gamma\in\Xi}
                    \mathbf1_{\{\sum_{i\in A_t}
                       v_i(\gamma)P_i(t)>\epsilon L\}}
                              \ge c>0 .                             \tag{5}
$$
尤其这部分点按 (2) 对场强的相对导数绝对值至多 $2L^{-\beta}$。还可同时要求 $P_i(t)\ge c_1 L\,h/M$，其中 $c_1>0$ 固定充分小。确实舍去更小的 $P_i(t)$ 后，(5) 中被比较的和在带标记概率下平均只少至多 $C c_1 L$，因为[真路径访问界](matching.md#真图上的两个标记)给平均访问总数至多 $C M/h$。将 $\epsilon$ 减半后仍有固定正下界。

这个结论限制的是后验中固定资料再调场的响应。条件律本身可能已经集中在经过某些位置的路径上，所以尚不能由很小的相对导数排除 (5)。
