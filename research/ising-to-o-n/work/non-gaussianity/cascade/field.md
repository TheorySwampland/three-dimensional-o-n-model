# 齐次小场限制可产生厚尾的距离档

**研究推导，待复核。** 在[每个目标计数](count.md)的条件下只取 $N=3,4$ 的周期磁化率端点。对该页的稀疏读数，使用后验逐点权很小及振幅的 FKG。所需的压强是零场自旋模型的齐次二次各向异性压强。

## 齐次响应

令 $q_i=|P_A s_i|^2-d/N$，定义
$$
      P(h)=\lim_{L\to\infty}|\Lambda_L|^{-1}
               \log\mathbb E_{\Lambda_L}\exp(h\sum_{i\in\Lambda_L} q_i),
                  \qquad
      \mathcal M(h)=\max(P'_+(h),-P'_-(-h)),\quad h>0 ,
$$
用零场偶周期立方体。极限由[拼盒](../frequency/pressure.md)存在。且 $\mathcal M(h)\to0$。确实按[端点的唯一平移不变 Gibbs 态](../../continuity/endpoint.md#定理)，对趋零外场和趋大体积的任意共同列，各有限图的一点振幅均值都趋于零，因为聚点平移不变且满足原 Gibbs 条件。对固定 $h>0$ 以 $2h$ 处的割线控制右导数，在有限图用 $2h$ 处的一点均值上控该割线。负向一样。

若从端点态起只作有限多点的修正，似然为 $\prod_i\exp(f_i(q_i))$，$|f'_i|\le h$，则
$$
                  |\mathbb E_{\rm new} q_i|\le\mathcal M(h).         \tag{1}
$$
在有限图上，先后与全图 $\pm h$ 的齐次权比较，利用振幅 FKG 和逐坐标单调的密度比。将有限齐次均值用割线上控，再送体积及割线宽度即可。这里对有限点改权未要求同号。

## 稀疏读数的上界

取 $h_R=R^{-1/3}$。令 $W_B^\circ$ 来自[计数后的系数](count.md#只用每个目标的初始次数)，则对任一固定 $p\ge2$，
$$
       \boxed{\qquad
            \|W_B^\circ\|_p
               \lesssim_p n v^{2-\delta}\mathcal M(2h_R)+h_R^{-1}.
            \qquad}                                                  \tag{2}
$$
这一步只用累计绝对权至多 $n v^{2-\delta}$，每点绝对权至多一。权可以在子段末看完报告后决定。

先以真实自旋的零场律 $\mu$ 运行同一份报告规则，仍按开关实验的历史函数决定速率。每点只读一个单位时段，实际精度至多 $\tau/Y$，其中 $Y\gtrsim R^{1-2\eta}$。由指数鞅和对全部格点的并集界，除去概率比任何固定负幂都小的事件，所有报告似然在子段末均有
$$
        f_i(q)=O_i q-\tfrac12 u_i q^2,\qquad |O_i|+u_i\le h_R .
$$
这里 $u_i$ 是已用精度，$O_i$ 是报告累计值，信号部分至多 $u_i$，噪声部分二次变差至多 $\tau/Y$。在历史固定以后 $W_B=\sum_i a_i q_i$ 已有固定系数。对 $|t|\le h_R$，加入 $t W_B$ 后仍可用 (1)，所以
$$
      \left|\frac{d}{dt}\log\mathbb E_{\mu,B} e^{tW_B}\right|
                \le\mathcal M(2h_R)\sum_i |a_i| .
$$
下标 $B$ 表示给定至该段末的报告。在 $t=\pm h_R$ 应用指数尾界即得 (2) 对未中心化读数的版本，例外事件用 $|W_B|\le Cn$。开关实验相对于零场的自旋密度为 $(1+A)(1+B_{\rm mag})/Z$，有一致二阶矩，报告给定自旋后的规则未变。用零场的 $2p$ 阶上界即可传回开关实验。减去现在的后验均值最多再多一倍。

## 与厚尾合用

由[厚尾的必要条件](count.md#必须有一段厚尾)，若 $D/\tau,\tau\to0$，存在一列 $v\to0$ 满足
$$
        \boxed{\qquad
             \frac{\mathcal M(2R^{-1/3})}{b_R}
                          v^{1-\delta+\eta-\xi}\to\infty .
                  \qquad}                                           \tag{3}
$$
因为 $M v^\xi=n b_R v^{1-\eta+\xi}\gtrsim R^{1-\xi}$，(2) 的第二项可以略去。比如若另有 $\mathcal M(h)\lesssim h^\kappa$，$0<\kappa\le1$，则选 $\delta,\xi<\kappa/100$、$\eta$ 更小，(3) 强制 $vR\ge R^{\kappa/4}$。确实否则左侧至多
$C R^{1+\eta-\kappa/3+(\kappa/4-1)(1-\delta+\eta-\xi)}=o(1)$。

现在[同向普通磁场支配](power.md)已给出 $\kappa=2/125$，故上面的档位限制可无条件使用。此前[牛顿平台压强要求](../frequency/pressure.md#任意方向任意正强度)则是相反方向的下界。
