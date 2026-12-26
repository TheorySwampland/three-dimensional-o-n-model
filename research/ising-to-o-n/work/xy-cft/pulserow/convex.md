# 凸片的楔交、物理提升与原格双向实现

**研究推导，待复核。** 三维自由 XY，$\beta_\chi$，一列方差单位磁场极限和任一自由超滤。记 $\mathcal K_0$ 为[物理真空生成空间](../cofinal/open.md)，$b$ 为物理一次压缩，$\mathcal H\subset\mathcal K_0$ 为磁空间，$p$ 为投到 $\mathcal H$ 的正交投影，$c(X)=pX|_{\mathcal H}$。$\Omega$ 为共同真空。以下不要求 W、U、压强选列或 $p=1$。

对时间零平面上的开集 $P$，定义
$$
     \mathcal R(P)=
        \{b(X): X\text{ 在一只紧含于 }P
                    \text{ 的有界坐标矩形上}\}''.
$$
由[有界格形量子生成](../cofinal/exterior.md#保留无穷远的一份因子)，任何紧含在 $P$ 内的有界区域上的任意联合量子压缩都在 $\mathcal R(P)$ 中。实际支撑可先收在一只有正余量的有限格形。同一论证把每个生成元换为直径任意小的矩形上的压缩。因此若 $P=\bigcup P_\alpha$ 为开覆盖，则 $\mathcal R(P)=\bigvee\mathcal R(P_\alpha)$，只须对一个紧邻域取 Lebesgue 数。两只不交开集的代数对易，由[同层乘法](../cofinal/multiply.md)或逐个坐标矩形得出。任一非空开集的真空循环，见[开盒循环 (1)](../cofinal/open.md#一个共同的小开盒)。

## 外部的补全

对平面紧集 $C$，写 $C^c=\mathbb R^2\setminus C$。有
$$
      \boxed{\qquad
           \mathcal R(C^c)'=\bigcap_{P\supset C}\mathcal R(P),
                 \qquad P\text{ 有界开}.
         \qquad}                                                     \tag{1}
$$
从右到左只须避开每个严格外部小矩形。反向取左边一枚酉 $T$。在 $C$ 与 $P$ 间取有正余量的有界有限格形 $F$，再取有界开集 $P_0$，$F\prec P_0\Subset P$。由[去掉远端因子 (1)](far.md)，$F^c$ 上的全部联合量子压缩都在 $\mathcal R(C^c)$。因此对 $P_0^c$ 上的同类读数 $T$ 也与其压缩对易。对物理空间任一有限向量表，$T$ 作用前后在 $P_0^c$ 连同表标号上的约化密度矩阵之差在迹范数下沿超滤趋零，否则逐格选一个有界见证再逐矩阵元取极限即矛盾。由[同时纯化](../action/recovery.md#同时搬动一组向量)，在 $P_0$ 上的真实酉可以在这张表上强实现 $T$。加入 $T^*$ 作用过的表也给伴随实现。取所有有限表的网得 $T\in\mathcal R(P)$。不要求 $\mathcal K_0$ 可分。

此处 $C$ 不要求凸。若只要某一开集内的严格包含，而 $C$ 为空，亦可先放一只小球。以下均取非空 $C$。

## 每个方向的同一提升

若 $H$ 是开半面，$W_H$ 是以它为底的标准楔，$V_H=M(W_H)$。则
$$
        c(\mathcal R(H))=V_H,\qquad
        \exists\ \iota_H:V_H\longrightarrow\mathcal R(H)
       \quad\text{正规保幺表示},\quad
       \iota_H(v)p=p\iota_H(v),\quad c\iota_H(v)=v .                 \tag{2}
$$
事实上，$W_H$ 中每份紧内磁制备都在某一 $D\Subset H$ 的发展内。由[任意方向磁楔实现](../cofinal/speed.md#共同的倾斜切分)或[倾斜矩形实现](../fixed/turn.md)，其中酉和伴随能同时强实现在该半面的一只有界紧内框上。压回 $\mathcal K_0$，由本页首段得 $\mathcal R(H)$ 中的收缩，约化磁空间，限制为原酉。因反半面的真空循环，$\Omega$ 分离 $\mathcal R(H)$，故该收缩本身为酉。取代数
$$
       \mathcal R(H)\cap\{p\}'\longrightarrow\mathcal B(\mathcal H),
                         \qquad X\mapsto c(X).
$$
这是忠实正规表示，忠实性仍由真空分离。其像是冯诺依曼代数，故包含 $V_H$。反半面也成立，所以任一 $c(X)$，$X\in\mathcal R(H)$，与反楔磁代数对易，由[磁楔对偶](../fixed/edge.md#标准楔)在 $V_H$ 中。这给出 (2) 及逆表示 $\iota_H$。在 $H$ 内所有物理算子上，$\iota_H c$ 是保真空的正规忠实条件期望，见[条件期望的同一证明](../armmotion/residual.md#两个空间的一道半面)。

现在令 $C$ 为紧凸片，定义
$$
       \widehat M(C)=\bigcap_{H\supset C}V_H .
$$
$H$ 取全体开半面。若 $T\in\widehat M(C)$，所有 $\iota_H(T)$ 是**同一算子**，记作 $\iota_C(T)$。若两半面的法向不反向，则可取一只同时在两半面之外的小开盒 $O$。两份提升均与 $\mathcal R(O)$ 对易且有相同真空像，故相等。若法向反向，插入第三只含 $C$ 的半面即可。这也证明对任意两个嵌套紧凸片的相容性。

每个紧含在 $C^c$ 中的坐标矩形都可同 $C$ 严格线性分离。由相应半面上的提升得
$$
 \boxed{\qquad
      \iota_C(\widehat M(C))\subset \mathcal R(C^c)',\qquad
              c(\mathcal R(C^c)')=\widehat M(C).
      \qquad}                                                       \tag{3}
$$
等号右向包含用 (1) 对每个含 $C$ 的开半面及 (2)。在几何上，$\widehat M(C)$ 也等于 $M$ 在 $\{0\}\times C$ 的开类空补所生成代数的对易子，见[标准楔的分离](frame.md#矩形的两端)。因而该交可包括全部 Poincaré 楔，不只边在时间零面上的楔。

## 两种收敛和开凸片上的期望

由 (1)、(3)，$\widehat M(C)$ 中任一酉及伴随都可以在任意预给的 $P\supset C$ 中用真实酉强实现于磁空间。只须在 (1) 的纯化中取 $\iota_C(T)$，磁空间可分，故可沿超滤对角取同一列。对任一强实现的有限表断言，若通常极限意义下失败，再对一条失败子列取超滤即可。这一结论与另一向的弱定位可并用，后者是说仅支在 $C$ 上的任意有界原格算子列，其磁压缩必在 $\widehat M(C)$ 中。实际只须支撑最终在 $C$ 的每一增厚内。直接用 (2) 即得。

对凸开集 $P$，令
$$
                N_0(P)=\bigvee_{C\Subset P\ \mathrm{紧凸}}\widehat M(C).
$$
则
$$
             c(\mathcal R(P))=N_0(P),\quad
             \iota_P:N_0(P)\longrightarrow\mathcal R(P)\cap\{p\}'
                  \quad\text{为 }c\text{ 的正规右逆} .              \tag{4}
$$
此处 $P$ 先取有界。因 $\mathcal R(P)$ 是各紧内凸片略扩代数的递增并的弱闭包，对内片上的压缩和其代数都可用 (2) 中半面的定位。具体地，对任一有界开 $D$，$\overline D\subset C\Subset P$ 且 $C$ 凸，则 $c(\mathcal R(D))\subset\widehat M(C)$，按紧内凸片递增弱逼近得左向所需上盖。(3) 给反向包含，仍用 $\mathcal R(P)\cap\{p\}'$ 的正规表示及真空分离。于是 $E_P=\iota_P c$ 保持 $\mathcal R(P)$，为保真空的正规忠实条件期望。对不等于全平面的无界凸开集，用相同的内穷竭和外部开盒即可。尤其在每一只开盘或开矩形上有这份**本地**期望，不必把其值只放在更大的楔内。
