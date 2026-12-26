# 两侧原格闭空间只剩内部剖分的边

**研究推导，待复核。** 在[原格支撑投影](contig.md#原格支撑投影)与[剖分边界](../intersect/skeleton.md)的设定中，仍取 $\beta_\chi$ 的自由 XY、[带权压强有界](../action/direct.md#几何与参数)。以下将同一向量直接压到所选区域**内部**的边界带。没有另外放在无穷远处的读数，也不用原区域同远端的互信息假设。

## 挖去矩形

取整个 Hilbert 超积和其中的[真空生成部分](reset.md#真空生成的部分) $\mathcal K_{\rm loc}$。以 $p$ 为到后者的投影，记复闭空间
$$
  E(I)=\overline{\{[A]\Omega:A\text{ 一致有界，支在 }I\}},\qquad
  S(I)=\overline{\operatorname{span}}\{[A]\mathcal K_{\rm loc}:
                 A\text{ 一致有界，支在 }I\}.
$$
区域取实际格点因子，边界按互补约定。任给物理有界的 $I$，设 $H$ 是有限个开坐标矩形的并，各矩形两两正距且与 $I^c$ 正距。则
$$
 \boxed{\qquad
     S(I)\cap S(I^c)= S(I\setminus H)\cap S(I^c).
         \qquad}                                                     \tag{1}
$$
也可同时从 $I^c$ 删去任意有限个两两正距、与 $I$ 正距的有界开坐标矩形。只在这类分离下作断言。

### 有界区域的支配

任给有界区域 $Z$ 与另一份这样的有限矩形并 $H$ 有正距。记 $\omega_G$ 为真空的逐格边缘。对所有正收缩列 $T$，
$$
      \lim_{\mathscr U}\omega_{HZ}(T)=0
        \quad\Longleftrightarrow\quad
      \lim_{\mathscr U}(\omega_H\otimes\omega_Z)(T)=0 .               \tag{2}
$$
用[双向绝对连续](contig.md#结论)每次拆出一张矩形，最后按同样的步骤合回矩形间的联合边缘。张量一个相同的态可先对它切片，见[支撑判别的分离步骤](../intersect/skeleton.md#正向支配与反向支配分开使用)。

用 $\ll$ 表示逐格态沿超滤的这种单向零事件传递，写被支配态在左。对整个超积向量 $v$ 记 $\rho^v$ 为任意代表的向量泛函。按[支撑投影](contig.md#原格支撑投影)，
$$
            v\in E(G^c)\quad\Longleftrightarrow\quad
                                \rho^v_G\ll\omega_G .
$$
此处从任意列正收缩的零事件传递到支配，可对
$\rho^v_G-M\omega_G$ 的正谱投影取沿超滤缓慢趋于无穷的 $M$，如[单向距离 (3)](buffer.md#单向距离)。特别是对任何有界 $G$ 和 $w\in\mathcal K_{\rm loc}$ 均有 $\rho^w_G\ll\omega_G$，这是[远处的有界制备](reset.md#真空生成的部分)。

若 $v\in S(Z)\cap E(Z^c)$，则
$$
                                v\in E((HZ)^c).                       \tag{3}
$$
令 $q_Z$ 为 $E(Z^c)$ 的投影，亦即真空在 $Z$ 上原格列生成的代数中的支撑。于是 $v$ 可由 $q_Z[A]w$ 的有限和逼近，$A$ 支在 $Z$，$w\in\mathcal K_{\rm loc}$。设 $T$ 如 (2)，左侧极限为零。由 Kaplansky 稠密性，用 $Z$ 上的同一范数界的列 $A'$ 在 $w,\Omega$ 上强逼近 $q_Z[A]$。对 $\omega_H$ 取切片 $T_Z$，由 (2) 得 $\lim_{\mathscr U}\omega_Z(T_Z)=0$。由于 $q_Z[A]\Omega\in E(Z^c)$，
$$
       \lim_{\mathscr U}(\omega_H\otimes\omega_Z)({A'}^*T A')
                  =\|[T_Z]^{1/2}[A']\Omega\|^2
$$
可随逼近精度任意小。由 (2) 的反向，$\lim_{\mathscr U}\omega_{HZ}({A'}^*T A')$ 也随之趋于零，再用 $\rho^w_{HZ}\ll\omega_{HZ}$，得到 $[T]^{1/2}q_Z[A]w=0$。这里的零事件传递对同一算子球上的任意小期望均可用，因为真空小而被支配态期望不小的序列可用逐格对角选取合成反例。对 $v$ 取线性闭包便得 (3)。

以 $Z=I$ 即可删去 $I^c$ 内的指定矩形。事实上 $S(I^c)=E(I^c)$，因为 $\mathcal K_{\rm loc}\subset E(I^c)$ 且后者被全部 $I^c$ 上的列保持。

### 从内侧删去

现用 (1) 的 $H$，固定大矩形 $V$ 严格包住 $I$。置 $Z=V\setminus I$。对 $v\in S(I)\cap E(I^c)$，先有 $v\in E(Z^c)$。确实任一 $I$ 上的 $[A]$ 保持 $E(Z^c)$，且 $\mathcal K_{\rm loc}\subset E(Z^c)$。用 $I^c$ 上有界列 $C$ 将 $[C]\Omega$ 逼近 $v$，再左乘 $q_Z$，仍逼近 $v$。

这一次只需整个外部的一向支配
$$
                    \omega_{H\,I^c}\ll\omega_H\otimes\omega_{I^c} .  \tag{4}
$$
逐次拆出各矩形时用[整个外部的有限互信息](../action/direct.md#低能向量的正乘积支配)，合回 $H$ 单独用有界区域的 (2)。

设 $T$ 满足 (2) 的零事件。固定 $C$，用有共同范数界的 $I^c$ 上的列 $C'$ 在 $\Omega$ 上强逼近 $q_Z[C]$。仍有 $\lim_{\mathscr U}\omega_Z(T_Z)=0$，而 $q_Z[C]\Omega\in E(Z^c)$，故
$$
    \lim_{\mathscr U}(\omega_H\otimes\omega_{I^c})({C'}^*T C')
                  =\|[T_Z]^{1/2}[C']\Omega\|^2
$$
随此逼近趋于零。由 (4) 即有 $[T]^{1/2}q_Z[C]\Omega=0$，再逼近 $v$。这里 $C$ 的范数无须随逼近 $v$ 的精度一致有界。由此
$$
            v\in E((H Z)^c)=E((I\setminus H)\cup V^c).
$$

最后去掉 $V^c$。取中间矩形 $I\Subset W\Subset V$，令 $e$ 为 $S(W)$ 的投影。按[空环投影](buffer.md#两个闭空间)的论证有
$$
           e E(L\cup V^c)\subset S(L),\qquad L\subset W.             \tag{5}
$$
这里给出改用 $S(W)$ 的细节。对 $W$ 上的 $A$、$V^c$ 上的 $B$ 和 $w\in\mathcal K_{\rm loc}$，
$$
           \langle[A]w,[B]\Omega\rangle
                    =\langle[A]w,p[B]\Omega\rangle .
$$
事实上[矩形乘法](duality.md#全部有限能量)可先在中间插入全部有限物理能量的闭包投影，再用 $A$ 的单次压缩约化 $\mathcal K_{\rm loc}$。所以 $e[B]\Omega=p[B]\Omega$，而 $e$ 与 $L$ 上的列对易，得乘积列上的 (5)。对于 $L\cup V^c$ 的联合收缩 $J$，只须在上述测试向量 $[A]w$ 上弱逼近 $[J]\Omega$。将 $w$ 先限到大而固定的物理低带，误差乘 $\|A\|$。和[空环投影](buffer.md#两个闭空间)一样，对每张有限表用[低带联合核分解](../action/direct.md#几何与参数)和[有限表提升](../energy/product.md#先压缩再提升)，可用范数不超过二的乘积列的有限和作任意精度的逼近，故仍有 (5)。取 $L=I\setminus H$，因 $ev=v$ 即证 (1)。

## 内部剖分

若 $I$ 是有限个无重叠矩形的剖分，$\Gamma$ 是它们全部边的并，取各片内缩 $u$ 后作上面的 $H$，得到
$$
 S(I)\cap S(I^c)\ \subset\
              \bigcap_{u>0} S(I\cap\Gamma^u) ,                        \tag{6}
$$
其中 $\Gamma^u$ 为边界带。可取任意剖分，亦可先令 $u$ 小于各片的内半径。特别地，[从支撑投影取得的向量](../intersect/skeleton.md#一份向量的两种支撑) $q_I[X]\Omega$ 及其在 $1-p$ 上的部分均满足 (6)。各片的边界带取**一份联合列**。目前未将相接的两条边分开。
