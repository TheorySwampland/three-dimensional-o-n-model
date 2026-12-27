# 任意多锚点的条件均值与一份同向补偿

**研究推导，待复核。** 取[多锚点角积分](anchorvolume.md)中的有限铁磁球面图，整数 $1\le m\le d-2$ 为锚点数，$v\ge0$ 支在其外，$A=\sum_i v_i s_i$。直接依赖原单元的[实场协方差支配](../../../ising-to-o-n/work/continuity/real-wick.md#被标记的一条路)、[两荷源逼近](../../../ising-to-o-n/work/continuity/cone-source.md#两个独立荷源及定向作用)及[双曲方向移动](../../../ising-to-o-n/work/continuity/cone-heat.md#三个实根事实)。

锚点方向 $e_j$ 的 Gram 表为 $C$，角配分 $F(C)$ 含各锚点之间的直接边。它们在剩余图产生场 $\sum_j a_j e_j$，其中 $a_j$ 为第 $j$ 处锚点向各内点的非负耦合列。$E_C$ 表示给定这些方向的条件期望。取两根空轴 $X,Y$，写 $X_w=X\cdot\sum_i w_i s_i$，
$$
      B_C=E_C X_v^2,\qquad M_j(C)=E_C X_v X_{a_j},\qquad
      b_j=M_j(\mathbf1),\qquad L(C)=\log(F(\mathbf1)/F(C)).
$$
$\mathbf1$ 在角参数指同向 Gram 表，$L\ge0$ 由[配对展开](anchorvolume.md#配分量只需一棵树)。

## 结论

存在下文定义的半正定 $m$ 阶矩阵 $D$，逐项非负。写 $H=\mathbf1^{\mathsf T}D\mathbf1$，右侧 $\mathbf1$ 是全一列。则
$$
 \boxed{\begin{aligned}
           E_C A &= \sum_i M_i(C)e_i,\\
        \sum_i M_i(C)&\ge\sum_i b_i,\\
        \sum_i|M_i(C)-b_i|&\le 2\sqrt{2m L(C)H}.
       \end{aligned}}                                               \tag{1}
$$
给定正定 $C$，记 $\rho=\operatorname{dist}(0,\operatorname{aff}\{e_i\})$。$\rho$ 只度量仿射张成空间到原点的距离。任意 $s>0$ 下另加真实场 $2\sqrt{s}\,X_v$，记此时的空轴二点为
$T_{ij}(s)=E_{C,s} Y_{a_i}Y_{a_j}$。则
$$
 \boxed{\quad
        H\le\frac{m B_C}{\rho^2},\qquad
        H\le C_m e^{4s B_C}\left(
                   B_C+s^{-1}\sum_{i<j:\ C_{ij}<0}T_{ij}(s)\right).
       \quad}                                                       \tag{2}
$$
两个估计可以同时使用。第二个只须在实际夹角超过直角的对子上付额外费用。它也避免了所有方向几乎平行时 Gram 表最小本征值趋零的损失。

## 条件均值的总系数

(1) 第一行是共同转动分部。将 $X$ 向任意正交方向旋转，同时对 $X_v$ 和全部实场求导。$E_C A$ 沿 $X$ 没有分量，故所有坐标合起来恰是第一行。

先令 $C$ 正定。$M_i(C)$ 关于 Gram 各个非对角元光滑，因可把锚点放在固定 $m$ 维子空间中平滑选取，且条件双点不依赖所选标架。令 $\partial_{jk}$ 同时沿两处对称元求导，$j\ne k$。固定 $j$，仅使 $e_j$ 以速度 $u\perp e_j$ 转动。因 $v,a_j$ 非负，[实场协方差支配 (1)](../../../ising-to-o-n/work/continuity/real-wick.md#被标记的一条路)给
$$
                       |(E_C A)'|\le M_j(C)|u|.
$$
对 (1) 第一行求导并与 $u$ 作内积，$M_j|u|^2$ 相消，得
$$
                  \sum_{i,k\ne j}(u\cdot e_i)(u\cdot e_k)
                                      \partial_{jk} M_i \le0 .
$$
这里两个求和指标都异于 $j$。因为 $e_i$ 线性无关，可以令 $u\cdot e_i=x_i-x_j$，其中 $x$ 是任意实列。对 $j$ 求和后将 $j,k$ 顺序相反的项配对，
$$
                     \sum_{j<k}(x_j-x_k)^2
                                 \partial_{jk}\sum_i M_i\le0 .
$$
取 $x_i$ 逐次为 $e_i$ 的各个坐标再相加，得到系数 $2(1-C_{jk})$。沿 $C(t)=(1-t)\mathbf1+tC$，$t>0$ 时此系数是 $2t(1-C_{jk})$。故 $\sum_i M_i(C(t))$ 随 $t$ 不减。令 $t\downarrow0$，得 (1) 第二行。这一步只说**总和**，无需断言其中每一项在分开方向时不减。

## 单侧荷的二阶项

置 $z=X+\mathrm iY$，
$$
    R_C(p)=E_C\exp(z_p+\overline{z_v}),\qquad
      (D_s)_{ij}=-\tfrac14\partial_{a_i}\partial_{a_j}
                                \log R_C(p)\big|_{p=sv},\qquad D=D_0 .
$$
这里导数对正荷表 $p$，负荷不动，$z_w=X_w+\mathrm iY_w$。由空轴共同转动，$R_C(0)=1$，$\partial_{a_i}\log R_C(0)=2M_i(C)$。$R_C$ 是非负系数实稳定多项式的紧一致极限。具体在[两荷源 (3)](../../../ising-to-o-n/work/continuity/cone-source.md#两个独立荷源及定向作用)中把正荷乘 $-\mathrm i$、负荷乘 $\mathrm i$，用总次数平衡使多项式不变，正荷在上半平面、负荷在下半平面时无零。再将负荷实特化为 $v$。实场方向在该平面的正交补内，不必同向。

用 $R_C(u a_i)$ 的负实根逼近及 $\log(1+t)\ge t-t^2/2$（$t\ge0$）得
$$
              \log R_C(u a_i)\ge 2u M_i(C)-2u^2 D_{ii}.
$$
逐项有
$$
                  F(C) R_C(u a_i)\le F(\mathbf1)R_{\mathbf1}(u a_i)
                               \qquad(u\ge0).                        \tag{3}
$$
确实在全部实配对中，空轴复向量 $X\pm\mathrm iY$ 的同号内积为零，异号为二，与原锚方向内积为零。余下各个锚方向的内积改为一只会放大整个非负权乘上的角单项。级数绝对收敛。右边的单侧荷对数用原点切线 $2u b_i$ 即可。于是
$$
              (M_i(C)-b_i)_+\le\sqrt{2 L(C)D_{ii}} .
$$
结合 (1) 第二行，总绝对偏差至多为正偏差的两倍，得 (1) 末行。

## 沿正荷移动的矩阵次序

有
$$
                   e^{-4s B_C}D\ \preceq\ D_s\ \preceq\ D .         \tag{4}
$$
给出所需的实稳定多项式计算。设 $P$ 是非负系数实稳定多项式，常数项正，$H_r(p)=-\partial_r^2\log P(p)$，其中 $r$ 任意实方向。则对 $p,v\ge0$，
$$
              0\le-\partial_v H_r(p)
                       \le 2(\partial_v\log P(p))H_r(p).
$$
将 $P$ 按总次数齐次化为 $P_*$。在末坐标为零、其余各项严格正的任一方向，沿实直线全部根实，因为末坐标非零时可同除该坐标再用实稳定，等于零时取极限，最高项不消失。由[双曲方向沿非零分支移动](../../../ising-to-o-n/work/continuity/cone-heat.md#三个实根事实)，全部严格正向量以及 $x=(p,1)$ 仍是同分支的双曲方向。令 $r'=(r,0),v'=(v,0)$，
$$
       \frac{\partial_{v'} P_*(y x+r')}{P_*(y x+r')}
                            =\sum_j \frac{\omega_j}{y+\lambda_j},
                        \qquad \omega_j\ge0 .
$$
确实 $y$ 在上半平面时，$P_*(yx+r'+t v')$ 关于 $t$ 在上半平面无零，因虚部方向在同一双曲分支，故在 $t=0$ 的对数导数虚部非正。此实有理函数只能有非负留数的实简单极点，且在无穷远为零。各 $-\lambda_j$ 取分母的全部实根，含重数，可令某些留数为零。由齐次性，
$$
       \partial_v\log P(p+t r)=\sum_j\frac{\omega_j}{1+t\lambda_j},
                   \qquad H_r(p)=\sum_j\lambda_j^2 .
$$
前式在零点求二阶导即得所需不等式。沿 $p=sv$，$\partial_v\log P$ 不增，故积分后将右端的一阶导数用其初值即可。传到 $R_C$，初值是 $2B_C$，再取 $r$ 为各 $a_i$ 的任意实线性组合即得 (4)，同时 $D_s$ 半正定。常数多项式直接成立。

若 $s>0$，按正负荷总次数平衡分别将源缩放 $1/\sqrt s,\sqrt s$，则
$$
             (D_s)_{ij}
                =\frac{T_{ij}(s)-\operatorname{Cov}_{C,s}
                                (X_{a_i},X_{a_j})}{4s}.
$$
故 $0\le(D_s)_{ij}\le T_{ij}(s)/(2s)$，仍由实场协方差支配。令 $s\downarrow0$，$D$ 也逐项非负。

## 用实际方向压缩

取在锚点张成空间中的任一单位向量 $b$，$w_i=b\cdot e_i$。直接有
$$
                 \operatorname{Var}_C(b\cdot A)=B_C-w^{\mathsf T}D w .
                                                                    \tag{5}
$$
为核对，比较 $E_C e^{t b\cdot A}$ 与 $R_C((t/2)\sum_i w_i a_i)$ 的前两阶。后者可看成将锚点 $e_i$ 改为 $e_i+(t/2)w_i(X+\mathrm iY)$，再插入方向 $X-\mathrm iY$ 的表 $v$。锚点间内积和各自的双线性平方不变，插入腿与锚点内积为 $t w_i$，恰和前者相同。唯有插入腿彼此相接时后者为零，前者为 $t^2$，这给二阶导数差 $B_C$。因一次项相同，取对数亦然。

在正交基上求和得 $\operatorname{Tr}(C D)\le m B_C$。又 $\rho^{-2}=\mathbf1^{\mathsf T}C^{-1}\mathbf1$，由最小化 $\ell^{\mathsf T}C\ell$ 且 $\sum\ell_i=1$ 即得。因此 $H\le\rho^{-2}\operatorname{Tr}(C D)$。最后由 (4) 和逐项非负，
$$
 e^{-4sB_C} H\le\mathbf1^{\mathsf T}D_s\mathbf1
      \le m\operatorname{Tr}D_s
      \le m\left(\operatorname{Tr}(C D)+
                    2\sum_{i<j:\ C_{ij}<0}(D_s)_{ij}\right),
$$
即 (2)。当 $C$ 退化时，(1) 和 (2) 的第二个上界仍可按连续性使用。
