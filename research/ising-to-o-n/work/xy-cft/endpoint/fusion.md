# 三半端点迫使两枚同号磁腿的融合不消失

**研究推导，待复核。** 三维最近邻零场铁磁 XY，取自由磁化率阈值 $\beta_\chi$ 的全格自由态。以下假设一个非零探针的方差归一磁场有**全格距**极限。由[换元与矩收敛](../../ising-ii/mesh.md#第四步全格距分类与二点读数)得伸缩协变及二点的正则变化，这一步只需全格距收敛，见下节。不假设特殊共形协变。以 $Z=\Phi^1+\mathrm i\Phi^2$ 记复磁场，另乘一个正常数，令
$$
 \langle Z(x)\overline{Z(y)}\rangle=|x-y|^{-2\Delta}.
$$
取非零非负 $f\in C_c^\infty(\mathbb R^3)$，$f_\delta(u)=\delta^{-3}f(u/\delta)$，$\vartheta$ 为关于 $u_1=1/2$ 的反射，记
$$
 B_f(\delta)=\mathbb E\left[Z(f_\delta)^2\overline{Z(f_\delta\circ\vartheta)}^{\,2}\right].
$$

## 结论

若 $\Delta=3/4$，则
$$
 \boxed{\qquad
        0<\liminf_{\delta\downarrow0} B_f(\delta)
             \le\limsup_{\delta\downarrow0}B_f(\delta)
             \le 2\left(\int f\right)^4 .
       \qquad}                                                     \tag{1}
$$
所以，一个正窗在任意一列 $\delta\downarrow0$ 上该读数趋零，即足以得到 $\Delta<3/4$。它不要求融合消失有幂速率。这里先取连续极限，再令同号两腿靠拢。反之，[固定格点融合](../../xy-threshold/zero.md)给 $K(x)=o(G(x)^2)$，把两枚同号腿一开始就放在同一格点会丢失这个检验。

[Ising II 的维数界](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/f339630163792719524599b8a05268244be3bf3a/UniqueCFT/Lattice/TwoPoint/Full.lean#L49)可在每个标度协变子列使用全尺度平方泡图估计。这里对 XY 给出另一种排除端点的充分条件，尚未从格点证明这个条件。

## 只用伸缩的二点单位

记 $z_x=e^{\mathrm i\theta_x}$，$G(x)=\langle z_0\bar z_x\rangle$，$g_L=G(Le_1)$，$K(x)=\langle z_0^2\bar z_x^2\rangle$，$b_L=\sqrt{K(Le_1)}$，$X_L=\sum_{|x|_\infty\le L}G(x)$，$a_L=X_L/L^3$。按[方差单位换元 (5)](../../ising-ii/mesh.md#第二步排除接触质量)，固定倍率的伸缩将极限场变成自身的一个正倍数。由[任一非零测试方差严格正](../../os/field.md#任意有符号测试的方差下界)，倍数连续且相乘，故为幂函数。非零分离二点由[已证非高斯子列](https://github.com/TheorySwampland/three-dimensional-o-n-model--lean/blob/3d4a9c060eb9c0616d7eec50ee7ea73653be00c3/ONModel3D/QuantumFieldTheory/SpinField/NonGaussian/Result.lean#L17)和全列收敛给出，也可只用一次正反射配对。二点的旋转和伸缩律即给纯幂核，排除接触质量。

由二点测度收敛及[分离点的格点读取](../../ising-ii/mesh.md#第四步全格距分类与二点读数)，$X_L$ 正则变化于指数 $3-2\Delta$，$g_L\asymp a_L$，且 $g_L$ 正则变化于指数 $-2\Delta$。按 $L^{-3}g_L^{-1/2}\sum_x f(x/L)z_x$ 定标恰得上述 $Z(f)$，各固定阶混合矩也收敛。[严格普通幂上界](../../large-charge/magneticpower.md)及[三半纪录](../../large-charge/strictendpoint.md)给
$$
                      1/2<\Delta\le3/4 .
$$
若取等号 $\Delta=3/4$，则由[折叠荷二 (1)](../../large-charge/foldcharge.md)
$$
         b_L=L^{-3/2+o(1)},\quad
         q_L:=b_L/a_L=L^{o(1)} .                                   \tag{2}
$$
下界不要求 $L^{3/2}g_L$ 有界或有极限。

## 一个保留四点代价的两尺度估计

设 $r=2^i\le R=2^j$，固定 $0<\eta<1/2$，令
$$
 b=\max_{l\le i,\ l\ge0} (2^l/r)^{3/2+\eta} b_{2^l},
     \qquad a=a_r,\qquad A=a_R,\qquad B=b_R,\qquad
     q=\frac{A b}{a B}.
$$
本节只要求[远标三次访问 (1)](../../large-charge/gaussmark.md)的格点前提。即对 $n=r,R$ 有 $X_s/X_n\le C_0(s/n)^\rho$，$1\le s\le n$，其中 $1<\rho\le2$，且
$$
         b_{2^l}\le C_0(R/2^l)^{3/2+\eta}B \quad(0\le l\le j).
$$
取 $r$ 充分大。令 $\vartheta_R$ 反射于 $x_1=2R$，$h$ 为支在 $Q_{3r}$ 中的非负格点权，质量至多 $C_1$，且 $h\ge c_1 r^{-3}$ 于 $Q_{(5/2)r}$，取 $r\le R/4$。写 $z_h=\sum h_xz_x$。则有与 $r,R$ 无关的常数 $c>0$，使
$$
  \boxed{\qquad
      M=\langle z_h^2\overline{z_{h\circ\vartheta_R}}^{\,2}\rangle
                 \ge c A^2\min(1,q^{-3}).
         \qquad}                                                     \tag{3}
$$
下面沿用所引[远标推导](../../large-charge/gaussmark.md#从远标到三个近标)中的接合权和交换式，在两处保留实际端点，不作最坏上界。

取 $x=4Re_1$，让 $u,v$ 独立均匀地分别取在 $2re_1+Q_{r/16}$ 和 $Q_{r/16}$，并取
$$
 D_v=\{y:\epsilon r\le|y-v|_\infty\le2\epsilon r\},
          \qquad H_{st}(l)=\langle z_l^2\bar z_s\bar z_t\rangle .
$$
这里 $\epsilon>0$ 充分小且固定。记 $\operatorname{av}$ 为对 $u,v$ 的平均，另用 $\operatorname{av}_y$ 表示给定 $v$ 在 $D_v$ 的平均。上引证明的几何间距在此只改固定常数。具体有 $|u-v|_\infty\asymp r$，$|u-y|_\infty\asymp r$，$x$ 与全部近点的距离在 $[2R,8R]$。因此取 $\epsilon$ 足够小，使 $G(v-y)/a$ 超过所需固定常数，就如该文 (3) 得到
$$
       C(x-y+v-u)\ge 2G(x-y)G(u-v)+cAa .
$$
$C$ 的自变量为电荷表。背景和辅助偶极只用这些距离界、$D_v$ 的直径和点数。

在 $u\to v$ 的第一色开链上取远标 $x$，得质量 $H_{uv}(x)/8$ 的测度 $\nu_{uv}$，只读远标以后的接合量 $P_y$，置 $T=\sum_{D_v}P_y$。如原证明，所有路径式都可先在有限自由盒作出，固定 $r,R$ 送盒至无穷对非负项取上极限。该文 (4) 和[反向六点交换 (7)](../../large-charge/pointmirror.md#两个方向的六点交换)给出
$$
 c a B^2\le
      C r^{-3}\limsup_{\rm vol}\int T\,d\nu_{uv}
          + C b\operatorname{av}_y H_{yu}(x).                       \tag{4}
$$
确实 $K(x-y)\asymp B^2$，交换误差为 $H_{yu}(x)H_{xv}(y)/G(x-y)$，其中 $H_{xv}(y)\le C A b$。

对原文 (5) 保留两个幂 $q^2+q^3$，则不用 $q\le1$。对三枚互距至少 $l$ 的近点有
$$
       \limsup_{\rm vol}\int P_y P_z P_w\,d\nu_{uv}
       \le C AB\,(aB/A)^3(q^2+q^3)(r/l)^{3\lambda},
       \qquad \lambda=\max(3-\rho,3/2+\eta)<2 .
$$
正是该式中的 $C b[l]^2(B^2a[l]+AB b[l])$。由[同一分格递推](../../large-charge/gaussmark.md#分格和结论)，
$$
      \limsup_{\rm vol}\int T^3\,d\nu_{uv}
           \le C AB\,r^9(aB/A)^3(q^2+q^3).
$$
底层只需 $r^6(aB/A)^3(q^2+q^3)\ge r^6 b^3\gtrsim r^{3/2-3\eta}$，故无需另设小半径条件。

现在对 (4) 平均。$u$ 与 $v$ 独立，$u$ 与 $y$ 也独立，三者边际各受 $Ch$ 支配。由荷矩非负及对 $\vartheta_R$ 的反射 Cauchy，
$$
 \max\left(\operatorname{av} H_{uv}(x),
              \operatorname{av}\operatorname{av}_y H_{yu}(x)\right)
     \le C\langle z_x^2\overline{z_h}^{\,2}\rangle
     \le C\sqrt{K(4Re_1)M}\le C B\sqrt M .
$$
在 $\int T$ 上用 Hölder，先保留 $\nu_{uv}(1)^{2/3}$ 再平均。设 $m=\sqrt M/A$，除以 $aB^2$ 得
$$
                1\le C\big((q^2+q^3)^{1/3}m^{2/3}+q m\big).
$$
若 $q\le1$ 则 $m\gtrsim1$，若 $q>1$ 则 $m\gtrsim q^{-3/2}$。这证明 (3)。

## 在慢变端点选择外尺度

固定 $\rho=5/4$ 与 $0<\eta<1/2$。对任何 $0<\alpha<\eta/2$，利用 (2) 选 $2^{\alpha j}q_{2^j}$ 的无穷多个历史上纪录 $j$。由普通二点的正则变化，
$$
      a_{2^l}/a_{2^j}\le C (2^{j-l})^{3/2+\eta/2}
                \quad(0\le l\le j).
$$
于是外端的二荷前提成立，常数与 $\alpha$ 无关。普通盒和的前提也在所有半径成立。同样对 $l\le i\le j$，
$$
      q=\max_{0\le l\le i}
              (2^{l-i})^{3/2+\eta}
              \frac{a_{2^l}}{a_{2^i}}\frac{q_{2^l}}{q_{2^j}}
             \le C2^{\alpha(j-i)} .
$$
给定任意固定整数 $d\ge2$，取 $i=j-d$，$\alpha=\min(\eta/4,1/d)$，则 (3) 的下界为 $c A^2$，其中 $c$ 与 $d$ 无关。每个 $d$ 可选自己的纪录列。

取固定光滑非负 $h_0$ 支于半径三的立方体内，在半径 $5/2$ 的立方体上至少为一，代 $h_x=r^{-3}h_0(x/r)$。按长度 $4R$ 读场，先沿所选纪录送 $R\to\infty$，得到
$$
                  B_{h_0}(2^{-d-2})\ge c' >0.
$$
这里 $A\asymp g_{4R}$，且各列所得的磁场相同。若只给某一条伸缩协变的子列，不能把外纪录任意换掉。

最后，任取 $f$ 如开头。在 $f\ge c_2>0$ 的小方盒内放一枚尺度 $2^{-d-2}\asymp_f\delta$ 的平移 $h_0$ 窗，使它乘固定 $c_3>0$ 后逐点不超过 $f_\delta$。此处小方盒也随 $\delta$ 缩放。平移移量的法向分量为 $O_f(\delta)$，可将镜距调整为一。具体地，若两窗的中心相距 $l=1+O_f(\delta)$，按伸缩律其配对为 $l^{-4\Delta}B_{h_0}(2^{-d-2}/l)$。先选择中心 $\delta u_0$，再将放置的宽度改为 $l2^{-d-2}$ 即可。切向共同平移不影响配对。由磁荷矩的逐项非负性得 (1) 的下界。上界直接用两种跨窗 Wick 配对，完成证明。
