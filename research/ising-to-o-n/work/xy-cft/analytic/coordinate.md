# 在修正后的磁柱上规范化实际移动式

**研究推导，待复核。** 用[整周期场 (2)](drive.md#结论)、[柱的平移式](whitney.md)及[正内积](pairing.md#传给字母柱)。$P$ 取 $\tau=0$ 上的一组固定满秩磁图行，可用[一次项](frame.md#结论)所选的那一组。记
$$
     J(\mathbf Y)=P\mathfrak U(\mathbf Y),\qquad
       \mathfrak W(\mathbf Y)=\mathfrak U(\mathbf Y)J(\mathbf Y)^{-1},
       \qquad
       \mathfrak D(\mathbf Y)=
           J(\mathbf Y)(\mathcal L(\mathbf Y)-1)J(\mathbf Y)^{-1}.
$$
$J$ 之所以可逆，先在 $Q$ 使用[实际的基点校准](era.md#零次在实际表上的校准)，此时 $\mathcal L=1$、各个相位的外行都等于基点的球面行。按[不动场的标量响应](insertion.md#结论)及同距的校准，$\mathfrak U$ 在此沿全部相位给同一列基点三次响应，正合 $P$ 的选择。也可在[周期场的第一式](drive.md#结论)取实零次，利用 $R_s(0)$ 的有界逆和[原始图的一次式](frame.md#结论)给相同结论。固定有限读数没有表权损失，故近邻的 $J$ 及逆有共同上盖。

## 以实际位置为原点

记 $p_s=P\mathbf Y_s(0)$，$h_s(y)=P\mathbf Y_s(y)-p_s$，$h_s(0)=0$。由 $\partial h_s(0)=J(\mathbf Y_s(0))R_s(0)+O(w_s)$ 它有同一形式逆，所有固定次数一致有界。以
$$
     z=h_s(y),\qquad
     Y_s(z)=\mathbf Y_s(y),\qquad
     g_s(z)=h_s(y+f_s(y))-h_s(y)
$$
作为磁柱、整表及一步漂移。含有 $u_s=f_s(0)$ 的复合按[任意幂余量的运算](germ.md#有界系数的意义)解释。$g_s(0)$ 可以并且以后就取为 $p_{s+\ell}-p_s$，两者相差 $O_N(w_s^N)$ 对所有 $N$。实际 $w_s$ 仍可用 $|g_s(0)|+e^{-s^\beta}$ 代替。

对 $R=Y,g$，任意给定 $l\ge k\ge0,N$，$\Delta p=p_t-p_s$，都有
$$
 \boxed{\qquad
       [R_t]_k
           =\big[R_s^{[l]}(\Delta p+z)\big]_k+
                  O_{l,k,N}(|\Delta p|^{l+1-k}+W^N).
       \qquad}                                                       \tag{1}
$$
$Y$ 的目标是任意预留余量的 $\mathbf X_\eta$。具体地，$P\mathbf Y_s$ 在字母坐标中有[磁表共同平移](magjet.md#定义与结论)，修正项用[插入的平移](periodic.md#两个实际时刻)及各个固定的全纯复合，立刻有同式。对 $R_s$ 需把 $O$ 取为有限外行 $G$ 即可。于是
$$
             |\Delta p|\le C|\Delta x|+O_N(W^N),\qquad
             |\Delta x|\le C|\Delta p|+O_N(W^N)
$$
由一次同构及二次余量。$h_t(y)$ 等于 $h_s(\Delta x+y)-\Delta p$ 在递增的有限次内的平移。更精确地，先取 $a=|\Delta x|+W$，两边截到充分高阶，则在每个固定次数上可达到 $O(a^A)$，$A$ 任意预定，余量是更高原次数平移产生的。将该式复合两份形式逆，由常数 $O(a^A)$ 及统一有界的一次逆逐阶得到逆式
$$
         h_t^{-1}(z)=h_s^{-1}(\Delta p+z)-\Delta x+O(a^A)
$$
在先提高截断次数后成立。$f_s$ 的零次及两端位移至多 $C a$，再按相同精度代入 $g,Y$ 即得高次式。最后只留 $l$ 次，舍去的部分至多 $C|\Delta p|^{l+1-k}$，$A$ 可大于 $l+N+2$，便得 (1)。对 $t=s+\ell$ 在 $h_s$ 的平移式中取零次，就给上述 $g_s(0)$ 的解释。$w_s$ 的比较用[固定柱速度](uniform.md#结论)及 $W\le C w_s$ 在一步成立。

## 两条约束

$g_s$ 各分量在新的坐标中生成的有界系数理想记作 $\mathcal I_g$。于是
$$
 \boxed{\begin{aligned}
        \partial_z Y_s &\equiv\mathfrak W(Y_s),&
        \partial_z g_s &\equiv\mathfrak D(Y_s)
                                              \pmod{\mathcal I_g},\\
              P Y_s(z)&=p_s+z,&P\mathfrak W&=1 .
 \end{aligned}}                                                       \tag{2}
$$
确实 $g_s\sim A_s f_s$，$A_s=\int_0^1 \partial h_s(y+t f_s(y))\,dt$，$A_s(0)$ 有共同逆。故两种理想随 $h_s$ 换元对应。再在求导**以前**保留时移，得
$$
       1+\partial_z g_s=
              \partial h_s(y+f_s(y))(1+\partial_y f_s)
                                                  (\partial h_s(y))^{-1}
$$
至 $\sim$。在商中 $\partial h_s(y+f_s(y))$ 可换成 $\partial h_s(y)$，后者等于 $J(\mathbf Y_s)R_s$。代入[周期场](drive.md#结论)即得两式。$\mathfrak W$ 满足[一次表权损失](drive.md#结论)，$\mathfrak D$ 在任一小固定正参数空间上为共同有界的全纯有限矩阵。

还可以把[实际正配对 (4)](pairing.md#传给字母柱)的度量按 $h_s^{-1}$ 拉回，记作 $G_s(z)$。它满足 (1) 及
$$
               c\,1\le G_s(0)\le C\,1,\qquad
       \big|\operatorname{skew}\big(G_s(0)\partial_z g_s(0)\big)\big|
                                                    \le C w_s .
                                                                    \tag{3}
$$
这是因为上述时移在一次矩阵上只多 $O(w_s)$。本页的 (2) 在全部形式次数上成立，(3) 的反对称估计仍先只在实际零次上使用。
