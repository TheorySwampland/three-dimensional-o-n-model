# 有序 XY 中互离带号源的交叉项

**研究推导，待复核。** 在[自身归一的二次极限](source.md)中，改为每一团用自己在全空间的独立费用归一。各团的形状和符号任意。原格的高密度磁代价 $A$ 未假设径向，也没有在全部密度上使用正二次下界。

## 结论

给定有限个互离的紧集 $K_i\subset\mathbb R^3$。$\nu_{i,T}$ 支在 $K_i$，总变差有共同上界，弱星趋于 $\nu_i$。令
$$
     \nu_T=\sum_i\nu_{i,T},\qquad
     \nu=\sum_i\nu_i,\qquad
     P=\sum_{i<j}\iint\frac{d\nu_i(x)\,d\nu_j(y)}{4\pi|x-y|}.
$$
沿用 $A_T,G_T,d_T,\sigma$ 及 $U_i=U_{\nu_i}$。则
$$
     \boxed{\qquad
          d_T(\nu_T)-\sum_i d_T(\nu_{i,T})
                         \longrightarrow P/\sigma .
            \qquad}                                                 \tag{1}
$$
右边用相应的 $\nu_{i,T}$ 时误差在所定类上一致，由交叉核连续及测度球弱星紧即可。特别给定每一份 $K_i$ 后，(1) 允许任意内部浓度，包括一个位置同时有大正负荷抵消。结合[自身归一式 (1)](source.md#结论)，有等紧强缓增变分收敛
$$
  \boxed{\qquad \int A_T(v)-\sum_i d_T(\nu_{i,T})
            \ \xrightarrow{\ \Gamma\ }\
           \frac1{\sigma}\left[P+\tfrac12
                                        \|v-U_\nu\|_2^2\right].
        \qquad}                                                     \tag{2}
$$
左边散度为 $\nu_T$，右边为 $\nu$，右边仅在余场平方可积时有限。允许同时减去 $v(F)$。

## 只在各团附近保留原极小场

记 $M_i=m_{i,T}$、$h_i=-\nabla\phi_i=\nabla A_T(M_i)$ 为第 $i$ 团的极小场与势，记
$$
     U_{i,T}=U_{\nu_{i,T}},\qquad
     \Phi_{i,T}=\frac{1}{4\pi\sigma|x|}*\nu_{i,T}.
$$
后两项是线性场与线性势，$-\nabla\Phi_{i,T}=U_{i,T}/\sigma$。在 $K_i$ 外它们局部光滑收敛。取互离的固定有界开邻域 $O_i$，闭包亦互离，边界为有限个光滑片。取 $0\le\chi_i\le1$ 光滑，支在 $O_i$ 内，在 $K_i$ 的固定小邻域为一。

先对势置
$$
          \widetilde\phi_i=\chi_i\phi_i+(1-\chi_i)\Phi_{i,T},
                       \qquad \widetilde h_i=-\nabla\widetilde\phi_i.
$$
对任意实测度 $\nu_{i,T}$，$\widetilde\phi_i$ 的点值取连续代表。线性势只在 $K_i$ 外使用。由[支撑外的强收敛 (8)](source.md#支撑外的强收敛)，
$$
    \int|G_T(\widetilde h_i)-G_T(h_i)|\longrightarrow0 .             \tag{3}
$$
在切口带内，$\widetilde h_i=\chi_i h_i+w_i$，$w_i$ 是 $L^2$ 强收敛的表，且 $\|w_i\|_\infty\le K(1+T)$，由[势的高度界 (4)](source.md#势和全域的尺度界)。故
$$
             G_T(\widetilde h_i)\le K[G_T(h_i)+|w_i|^2]
$$
由[有界势增量 (5)](radial.md#极小点和势)在除以 $T^2$ 后应用即可。两边在切口带内一致可积，左边依测度趋于 $|U_i|^2/(2\sigma)$。在远处再用[尾部能量界 (7)](source.md#支撑外的强收敛)及线性势的衰减，得到 (3)。

对于流要保持散度精确不变。记 $W_i=M_i-U_{i,T}$，在全空间无散。取
$$
          P_i=\operatorname{curl}(-\Delta)^{-1}W_i,\qquad
          \widetilde M_i=U_{i,T}+\operatorname{curl}(\chi_i P_i).
$$
$P_i$ 用核模至多 $C|x|^{-2}$ 的卷积。卷积局部可积，远场绝对收敛，因为[全域一次估计 (4)–(5)](source.md#势和全域的尺度界)给出
$$
                \int_{B_R(x)} |W_i|\le K(R+1/T)
$$
对所有中心成立。为核对 $\operatorname{curl}P_i=W_i$，先在支撑半径 $2R$ 处用内球 $R$ 上为一的光滑切口截断 $W_i$。第二次旋度给出截断场加梯度逆 Laplace 作用于其散度，后者在固定内域至多 $K R^{-2}\cdot R^{-1}\int_{B_{2R}} |W_i|$，趋于零。故 $\widetilde M_i$ 在 $K_i$ 旁等于 $M_i$，在 $O_i$ 外等于 $U_{i,T}$。

在切口所在的任意离源紧带 $D$，有
$$
             \int_D A_T(P_i)\to0 .
$$
确实以支在 $K_i$ 外且在 $D$ 旁为一的另一份切口分出邻近部分。远部核光滑，由 $W_i\to0$ 于分布以及上面的一次积分界，卷积在 $D$ 上一致趋零。可先舍去半径 $R$ 外总共 $O(1/R)$ 的尾部，再对紧支测试的紧族使用收敛。邻近部分将 $M_i$ 分成模不超过 $T^2$ 的低部及其余高部。低部减 $U_{i,T}$ 后在二阶范数趋零，局部核一次可积。高部的一次积分 $\alpha_T=o(T^{-2})$，见同一强收敛式 (8)。其卷积的水平集上界是 $K\alpha_T^{3/2}s^{-3/2}$，将平方反比核在集合上先积分即可。用[按层估计 (2)](source.md#势和全域的尺度界)，其全空间 $A_T$ 积分至多 $K T\alpha_T^{3/2}$。这说明不能直接以全部高部的平方积分控制原函数。

由 $A_T$ 的倍增和立方对称，切口带上
$\int_D A_T(\widetilde M_i-M_i)\to0$，因为差项只有 $(1-\chi_i)(U_{i,T}-M_i)$ 及切口求导与 $P_i$ 的乘积。结合[平方根增量式 (5)](goldstone.md#两个相配的试验)、外部能量界及局部强收敛，得
$$
        \int |A_T(\widetilde M_i)-A_T(M_i)|
                                         \longrightarrow0 .         \tag{4}
$$
此处在 $O_i$ 外使用了同一局部结论及半径 $R$ 外总共 $O(1/R)$ 的能量。

## 两种交叉积分

对函数 $B$ 写 $\Delta B(f_i)=B(\sum_i f_i)-\sum_i B(f_i)$。要证
$$
     \int\Delta A_T(\widetilde M_i)\to P/\sigma,\qquad
     \int\Delta G_T(\widetilde h_i)\to P/\sigma .                     \tag{5}
$$
在各团附近的较小固定域 $D_i\Subset\{\chi_i=1\}$，$K_i\subset D_i$，只保留一份原极小解，其余为光滑的、与 $T$ 一致有界的线性场。该处的交叉积分只需考察
$$
      A_T(M_i+a)-A_T(M_i),\qquad
      G_T(h_i+b)-G_T(h_i),
$$
其中 $a,b$ 是其它线性场或梯度之和。记 $a_*,b_*$ 为其极限，$a_*=\sum_{j\ne i}U_j,\ b_*=a_*/\sigma$。两项的积分分别趋于
$$
    \int_{D_i}\left[
          \sigma^{-1} U_i\cdot a_*+(2\sigma)^{-1}|a_*|^2\right],
       \qquad
    \int_{D_i}\left[U_i\cdot b_*+\tfrac{\sigma}2 |b_*|^2\right].
$$
事实上在 $|M_i|\le B$ 上，用小场二次等价式先保留含 $M_i$ 或 $h_i$ 的线性项，误差一致趋零。在高值部，两种增量的模均至多 $K(1+|M_i|)$，前者用 $A_T$ 的梯度 Lipschitz，后者用[次梯度线段界](goldstone.md#超额与紧性)。因此可先取大 $B$，由[一次积分的控制和弱收敛 (4)–(5)](source.md#势和全域的尺度界)给上述两式。没有将 $M_i$ 本身逐点认作线性场。

剩余紧域上，流的 $A_T$ 差积分趋零，故由[同一平方根估计](goldstone.md#两个相配的试验)得到所有流能量的极限。势在此强二阶收敛，每点至多一份属于切口带，其余项有共同上界，因此和势的 $G_T$ 由 (3) 的同一有界增量式一致可积。无穷远处直接用线性场的二次可积尾。将各片合起来，两种交叉积分都趋于
$$
           \frac1{\sigma}\sum_{i<j}
                      \int_{\mathbb R^3} U_i\cdot U_j=P/\sigma .
$$
末式由[互离支撑的分部积分](interaction.md#交叉积分)得到。这里 $\int|U_i|^2$ 可能无穷，计算只对不同团之间作交叉。

最后以 $\sum_i\widetilde M_i$ 试探整表，用 (4) 和 (5)，给出 (1) 的上界。反向在[势的对偶](source.md#势和全域的尺度界)中试 $\sum_i\widetilde\phi_i$，由 (3) 及 (5) 得
$$
 \begin{aligned}
     d_T(\nu_T)-\sum_i d_T(\nu_{i,T})
         &\ge\sum_{i\ne j}\int\Phi_{j,T}\,d\nu_{i,T}
                            -\int\Delta G_T(\widetilde h_i)+o(1)\\
         &\longrightarrow 2P/\sigma-P/\sigma .
 \end{aligned}
$$
在第 $i$ 团上自己的势值没变，其它势正是线性势，故第一项用的是互离支撑上的连续核。和势是可用对偶测试，因为每个固定 $T$ 下，在任意团的支撑附近只加有界光滑梯度，使用[指数密度的有界扰动](radial.md#极小点和势)即可。此即下界。
