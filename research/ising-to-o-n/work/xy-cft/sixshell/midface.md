# 在同一只半盒上分别读出一面重抽和两面重抽的量级

**原格研究推导，待复核。** 取[同一份内外归一](occupant.md#共同单位)，用 $T$ 表近满盒的内端高度，$N$ 为远端高度。该处 (1)–(2) 的选取及下文均不需要 $N/T\to0$，但相离时最后的条件式有额外后果。采用[反射小点的一孔重抽](../extended/affinity.md#单只有限盒)。以下写 $D\asymp_{\Lambda}a$ 表示 $D/a$ 和 $a/D$ 在所引的实际概率列 $\Lambda$ 下均紧，分母为零按无穷读。所有盒的物理大小先固定。

## 几何及读数

零面上取一片合格方孔 $X$，在其中心的正负侧各放一只镜像立方盒 $C_+,C_-$，共同面 $X\cup J$ 严格盖住 $X$ 并有一圈正宽的 $J$。以 $W^\pm$ 表另外五张面，均为原格真角，$x,j$ 为两份底面记录。母区 $C_+\cup C_-$ 可为长方体。以 $P$ 表普通真格律，取
$$
 \begin{aligned}
        A_\pm&=(j,W^\pm), & A&=(j,W^+,W^-),\\
        l_\pm&=\frac{P(dx\mid A_\pm)}{P(dx\mid j)},&
        l&=\frac{P(dx\mid A)}{P(dx\mid j)} .
 \end{aligned}                                                      \tag{1}
$$
两份半盒边界记作 $S_\pm=(x,A_\pm)$。在孔心正上方小固定高度 $s>0$ 放入荷 $\chi$ 的真实正点 $Y_+$，$Y_-$ 为镜像共轭，按 $\lim E_P[Y_+Y_-]=1$ 作固定倍率归一。可令 $s$ 相对孔宽充分小，仍先固定再送原格及缩点。记
$$
              d\Lambda=Y_+Y_-\,dP/E_P[Y_+Y_-].
$$
各点可先放在自身严格内部小壁上取预测，等式只读小壁以外。则
$$
 \boxed{\begin{aligned}
           l_\pm&\asymp_\Lambda (TN)^{-1},&
                           l&\asymp_\Lambda T^{-2},\\
       \frac{P(dW^\mp\mid x,j,W^\pm)}{P(dW^\mp\mid j,W^\pm)}
              &=\frac{l}{l_\pm}\asymp_\Lambda N/T .
 \end{aligned}}                                                      \tag{2}
$$
第二行是普通真律的两个后验在**同一份**反射样本上的比。在 $N/T\to0$ 情形，后验补齐另一张半壳须再付趋零的因子。

## 两种壁预测

记 $a_\pm=E_P[Y_\pm\mid S_\pm]$，$b_\pm=E_P[Y_\mp\mid S_\pm]$。有
$$
                      a_\pm\asymp_\Lambda T,\qquad
                      b_\pm\asymp_\Lambda N .                       \tag{3}
$$
核实内点不在正中时的变化。以 $C=C_+$ 为例，记 $F_C(z)=v_C E_P[Z(z)\mid S_C]$。在 $\pi_C=F_C^\lambda G_C\,dP$ 下，$F_C^\lambda/T\to1$ 且 $G_C/N$ 紧而紧离零。在任何固定严格内点 $z$，带权 $F_C(z)G_C\,dP$ 对 $\pi_C$ 一致绝对连续。事实上可先将内点改为其小邻盒的平均，按[小位移 (4)](../pulse/cube.md#任意严格内点的混合式)只损失 $O_C(\delta)$ 的总变差，常数可依赖内点余量。平均后的密度至多为 $C_C\delta^{-3}$。先固定 $\delta$，最后令其趋零即可。

在 $F_C(z)G_C\,dP$ 下还有 $F_C(z)\asymp T$ 的两种紧性。小值端在 $F_C^\lambda\ge T/2$ 时直接把 $F_C(z)\le T/K$ 换为 $2F_C^\lambda/K$。大值端在 $F_C^\lambda\le 2T$ 时用上段邻盒平均，若 $K>4C_C\delta^{-3}$，则 $F_C(z)>KT$ 的质量至多为两倍位移误差。两种补集都由绝对连续处理。

将 $Y$ 从无穷远换到固定镜像位置，按[有限点和远点的同壁比较](destination.md#有限的外点)，比 $b_+/(v_C G_C)$ 在 $\pi_C$ 下紧且紧离零，因子可依赖固定归一。有限点对远点的一致绝对连续也可直接用 $F_C(z)$ 代替 $F_C^\lambda$，由[严格外部传递 (2)](../pairball/faithful.md#结论)。这就将所需全部紧性传到 $\Lambda$ 的 $S_+$ 边缘。镜像同时给负侧，读数和高度单位取实际反射即可。证明了 (3)。

## 将真密度除回

设 $\mathcal P=P(dA)P(dx\mid j)$，$\mathcal P_\pm=P(dA_\pm)P(dx\mid j)$。由[一孔制备的共同参照](../extended/affinity.md#单只有限盒)，
$$
                   \Lambda_{x,A}\ll_{\rm u}\mathcal P,\qquad
                   \Lambda_{S_\pm}\ll_{\rm u}\mathcal P_\pm .
$$
说明使用这一步的范围。远处可临时添一只正离的辅助方孔，所用的两只小壁在原孔的放大前半盒内，沿中间面至壳留有固定间隙，另一孔远离全部局部读数。按[同时切两枚小盒](../extended/glue.md#对两枚小盒同时删边)及[两孔的漏片比较](../extended/polyhole.md#少一孔时的双向比较)，母区改变高宽比只改固定余量。反射热向量由真实正点强实现，两小壁共同的自由一阶有界，[两点合并的外区上盖](../armmotion/outer.md#结论)仍可用，因 $s$ 先取充分小。这部分不用两向半阶的上确界，只用两份真点的各自真壁费用。第二式是第一式投掉另一半的边缘。

因此上述三份密度 $d\Lambda/d\mathcal P$ 及 $d\Lambda/d\mathcal P_\pm$ 在对应的 $\Lambda$ 下都紧且紧离零，低于 $c$ 的质量至多为 $c$。另一方面
$$
 \begin{aligned}
       \frac{d\Lambda_{x,A}}{d\mathcal P}
             &= l\,a_+a_-/E_P[Y_+Y_-],\\
       \frac{d\Lambda_{S_\pm}}{d\mathcal P_\pm}
             &= l_\pm a_\pm b_\pm/E_P[Y_+Y_-].
 \end{aligned}
$$
第一行给定两只完整真壁后，两侧内核独立。第二行给定一侧真壁后将另一点留在外部。用 (3) 得 (2) 第一行，第二行是条件密度的链式法则。

另可在[正时间半壳](../extended/switch.md#交换两组孔的一侧)上直接读取相同的 $T$。用辅助方孔的记号 $D$ 表整面，$k$ 为真密度，$K_D^\pm$ 为给定整面后每半壳相对只给余面的密度。对两只原来的半壳有
$$
                 \sqrt{k(D)}K_D^\pm(W^\pm)\asymp_\Lambda T^{-1}.
                                                                    \tag{4}
$$
确实 $u(D)=\sqrt{k(D)} E_P[Y_+\mid D]$ 的平方在条件积上正是 $\Lambda_D$ 的密度乘总归一，故 $u(D)\asymp_\Lambda1$。将 $\Lambda_{D,W^+}$ 对共同参照的密度按[插入下盖](../extended/glue.md#原条件振幅的下盖)写成 $u(D)\sqrt{k(D)}K_D^+(W^+)a_+/E_P[Y_+Y_-]$，即得正侧。负侧相同。

## 补壳时真实保留的质量

设 $E_K$ 是 (2) 两行的全部比较在 $[1/K,K]$ 的事件，$E_{+,K}$ 为其中只读 $l_+$ 的一条比较。在同一测度列有
$$
 \begin{gathered}
    \lim_{K\to\infty}\lim\Lambda(E_K)=1,\\
     P(E_{+,K})\asymp_K (TN)^{-1},\qquad P(E_K)\asymp_K T^{-2}
                                 \quad(K\text{ 固定充分大}).
 \end{gathered}                                                      \tag{5}
$$
用一致绝对连续给 $\mathcal P(E_K)$ 的正下界，在三个参照上积分相应真密度即得。取 $K$ 充分大，若在 $S_+$ 上先要求 $E_{+,K}$，再要求 $P(dW^-\mid j,W^+)$ 对 $E_K$ 的条件概率大于某个固定 $c>0$，则这批首壳在 $\mathcal P_+$ 下仍有正质量。这里后者的条件律不读 $x$，正是 $\mathcal P$ 给定 $S_+$ 的核。按 (2)，在每一这样的首壳上，用真正的 $P(dW^-\mid x,j,W^+)$ 补出 $E_K$ 的概率在 $[cN/(KT),KN/T]$。故相离时，即便补壳所需的事件在不给孔角时有固定正概率，加入孔角后也可在同一批真样本上趋零。
