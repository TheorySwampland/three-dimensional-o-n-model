# 内缩的整个远端和任意内孔

**条件推导，待复核。** 仍用三维 $\beta_\chi$ 自由 XY 及[带权压强有界](../action/direct.md#几何与参数)的同一超滤。补充[内缩一致性](uniform.md)，在正向支配中允许无界远端。由此可在[向内打孔](hole.md)时去掉阶梯互信息假设，代价是先在内孔与原区域边缘间留出任意固定正距。另可把全部远端从实现向量中消去。

## 单向支配

令 $U$ 为有限个有界坐标矩形之并，内部不交而边可相接。$H=H(h)$ 为各自内缩 $h>0$ 后的并。$Z$ 是与 $U$ 正距的任意区域，允许无界。对任意 $\epsilon>0$ 存在与 $h$ 无关的 $C_\epsilon$，使
$$
       \boxed{\qquad
          \sup_{h>0}\lim_{\mathscr U}\operatorname{Tr}
              (\omega_{H Z}-C_\epsilon\omega_H\otimes\omega_Z)_+
                       \le\epsilon .\qquad}                          \tag{1}
$$
同[有界版本](uniform.md#一份共同的乘积态)一样，先固定 $h$ 再送格距。

在物理循环空间 $\mathcal K_0$ 取各内缩矩形代数生成的 $N$，以及 $B=\{b(Y):Y\text{ 支在 }Z\}''$。对 $N$ 和 $B$ 的元有共同的短时交换。只须分别对各矩形取固定扩大后用[矩形乘法和两向对偶](../modular/duality.md#全部有限能量)。无界侧先压到 $\mathcal K_0$，有界矩形侧及其时间平移均约化它。

因此按[短时核分解 (3)](../intersect/faithful.md#短时间与核分解)，$x\otimes y\mapsto\omega(x y)$ 在 $N\bar\otimes B$ 上给出正规态 $\psi$。只须一侧有有界包络矩形。因真空在 $N$ 上忠实，若 $q$ 是真空在 $B$ 的支撑投影，则 $\omega|_N\bar\otimes\omega|_B$ 的支撑为 $1\otimes q$。而 $\psi(1\otimes q)=1$，故 $\psi$ 相对该乘积态绝对连续，在正收缩球上一致。这里没有断言两个代数的全部联合表示忠实。

为传到真实联合读数，固定 $h$。这些互离矩形的乘积代数 $\bar\otimes_i N_i$ 通过逐项相乘正规地映入 $N$，$N_i$ 为第 $i$ 个内缩矩形的压缩生成代数。可逐项用[有限族的忠实正规乘积](../intersect/faithful.md#可接触矩形族与远端的忠实正规乘积)。在各矩形及 $Z$ 的原格单侧 Hilbert–Schmidt 超积生成代数上分别作单次压缩通道，如[任意联合读数](../modular/transport.md#任意联合读数)所述。对原格联合正收缩 $T$ 取对应的张量提升，经各通道及上述乘积，得到 $t\in N\bar\otimes B$，$0\le t\le1$，有
$$
          \lim_{\mathscr U}\omega_{H Z}(T)=\psi(t),\qquad
          \lim_{\mathscr U}(\omega_H\otimes\omega_Z)(T)
                                =(\omega|_N\bar\otimes\omega|_B)(t).
$$

确实，两式在各片的乘积上由同层乘法得到。一般 $T$ 的两左端均有逐精度有限张量逼近，按[有界版本](uniform.md#一份共同的乘积态)的 Auerbach 论证，只对有界的各矩形截取坐标，使用[直接核分解 (8)](../action/direct.md#相邻两级相减)允许的整个远端。故两者都是提升后的正规泛函，由乘积上的结果得到两式。对正部的谱投影应用正收缩球上的统一绝对连续，即证 (1)。

## 支撑在内孔之外

取任意物理有界区域 $I$，假定 $U$ 与 $I^c$ 正距。记 $S(I)$ 为整个 Hilbert 超积中 $I$ 上有界列作用于 $\mathcal K_0$ 的复闭张成。取
$$
                  v\in S(I)\cap S(I^c).
$$
固定两个有界矩形 $W\Subset V$，使 $I$ 严格位于 $W$ 内。令 $e$ 为 $S(W)$ 的正交投影。则对任意 $\epsilon>0$ 有与 $h$ 无关的 $M_\epsilon$，使任一固定 $h>0$ 都有列 $C_h$ 满足
$$
    \boxed{\quad
       \sup_a\|C_{h,a}\|\le M_\epsilon,\quad
       \operatorname{supp}C_h\subset (I\setminus H(h))\cup V^c,
       \qquad \|v-[C_h]\Omega\|\le\epsilon .\quad}                    \tag{2}
$$
而且 $e[C_h]\Omega\in S(I\setminus H(h))$，误差不增。这一项由[空环投影 (5)](../modular/excise.md#从内侧删去)立即得到。

## 固定费用

记 $Z_0=V\setminus I$。在[补部支撑投影](../modular/excise.md#从内侧删去)的记号下，
$v\in E(I^c)$ 且 $q_{Z_0}v=v$。可先令 $v=q_{Z_0}[C]\Omega$，$C$ 为 $I^c$ 上的一致有界列，因这种向量在原有向量上足以逼近。按比例只需处理 $\|C\|\le1$。

对任一小 $\eta>0$，用同一侧收缩列 $A$ 使
$\|[A]\Omega-v\|<\eta$，又因 $q_{Z_0}v=v$，取支在 $Z_0^c$ 的有界列 $B_0$ 使 $\|[B_0]\Omega-v\|<\eta$。对于 $H Z_0$ 上任意正收缩列 $T$，在 (1) 中令无界端为 $I^c$，测试 $A^*T A$，再切掉 $H$ 得
$$
 \begin{aligned}
 \langle v,[T]v\rangle
      &\le 2\eta+\eta^2+\gamma+
          C_\gamma\lim_{\mathscr U}
              (\omega_H\otimes\omega_{I^c})(A^* T A),\\
 \lim_{\mathscr U}(\omega_H\otimes\omega_{I^c})(A^* T A)
      &\le 2\eta(2+2\eta)+\|B_0\|_\infty^2
                     \lim_{\mathscr U}(\omega_H\otimes\omega_{Z_0})(T).
 \end{aligned}
$$
第二行按 $H$ 的真空边缘切片，所余正收缩在 $Z_0$ 内，与 $B_0$ 对易。最后用[有界端的反向支配](uniform.md#双向一致绝对连续)将最后的乘积态换到 $H Z_0$ 真空。各常数的选择顺序完全同[统一打孔](hole.md#统一的支配量)。以 $H Z_0$ 的补部作纯化即得 (2)。此处 $I$ 的形状任意，没有假设 $I$ 与任一方的互信息。常数仍可依赖 $U$ 到 $I^c$ 的间隔。
