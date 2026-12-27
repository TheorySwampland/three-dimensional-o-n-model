# 单轴减键的横向旋转以及任意矩阵键表的压强界

**研究推导，待复核。** 沿用[弱轴势](weakpressure.md)的各向同性零磁化点、$N\ge5$ 和 $\Psi(t)\le C t^{1+\alpha}$。另用[真键有号压强 (4)](../pressure/quarter.md#任意键表)、[交叉四腿](../../../ising-to-o-n/work/large-charge/tensorpressure.md#单轴二次权与横向四腿)。取
$$
               a=\alpha/(1+\alpha)\le1/10,\qquad
                         p=1/(1-2a).
$$
按[原场幂](../anisotropy/combine.md#终点横向磁化率与两种稀疏记录)，$p$ 可取任意 $1<p<71/64$。

## 任意实矩阵键

取有限支撑实矩阵表 $A_e$，每条无向最近邻选一个方向一次。记 $F^\circ=F-\mu F$，$\mu$ 是零场平移不变原态。则
$$
 \boxed{\quad
     \log\mu\exp\left(\sum_{e=ij}(s_i^{\mathsf T}A_e s_j)^\circ\right)
        \le C\sum_e\left[
            |c_e|^{5/4}+\|D_e\|^p+\|B_e\|^2\right] ,
          \quad}                                                    \tag{1}
$$
其中 $A_e=c_e I+D_e+B_e$，$D_e$ 实对称无迹，$B_e$ 反对称。单点也可加入任意实对称无迹 $D_i$ 的 $s_i^{\mathsf T}D_i s_i$，右边多 $C\sum_i\|D_i\|^p$。对 $c_e$ 的项是所引真键压强式。这里只需另证单轴键的一个方向。

## 同一空间方向只减一根轴

给定空间方向 $e$，自旋轴 $W$。在齐次偶周期上给所有该向的 $W$ 键降强度 $v\in[0,u]$，$u\le\min(1,\beta/2)$，并加 $t X$。其余轴键不变。记 $M=\langle X_i\rangle$，$T_{ij}=\langle Y_iY_j\rangle$，$Y,Z$ 是两根空轴，另留一根备用。令 $j=i+e$，$G_0=\mu_L(s_i\cdot s_j)$ 为未改图的同向点积，写
$$
      A=G_0/N-\langle W_iW_j\rangle,\qquad
                C=G_0-\langle s_i\cdot s_j\rangle.
$$
则
$$
     NA=C+\langle X_iX_j-Y_iY_j\rangle
                             +(N-1)\langle Y_iY_j-W_iW_j\rangle .
$$
中项由[强平面的协方差比较](../../../ising-to-o-n/work/ising-ii/lorentz.md#任意分量数的协方差支配)至多 $M^2$。末项的方向差在 $Y,W$ 间转动，$\dot Y=W,\ \dot W=-Y$，对 $Y_i W_j$ 分部，
$$
         \langle Y_iY_j-W_iW_j\rangle
           =v\sum_k\langle Y_i W_j(Y_k W_{k+e}+W_k Y_{k+e})\rangle.
$$
在非负实配对中，两枚 $W$ 标签只能彼此相接，改为 $Z$，沿路边权只增。再按[两组交叉项 (3)](../../../ising-to-o-n/work/large-charge/tensorpressure.md#单轴二次权与横向四腿)，
$$
  0\le\langle Y_i W_j Y_k W_l\rangle
        \le\langle Y_i Z_j Y_k Z_l\rangle
        \le 2(T_{ik}T_{jl}+T_{il}T_{jk}).
$$
最后一式的证明不改。用 $Z$ 和备用空轴支配另加任意小实 $Y$ 场后的协方差，在零场取二次系数并用二阶主子式，另一个交叉排列可按正性删去。因此 Cauchy 及[弱轴势 (4)](weakpressure.md#留两根空轴再加实场)给
$$
              NA\le |C|+M^2+C_0 v\left(\sqrt{M/t}+M^2/(t^2 V)\right).
                                                                    \tag{2}
$$
横向红外界同样有效，因为 $Y$ 键未变，过面其它分量的交叉强度都非负，平移差读数只在 $Y$ 上用，零模仍为 $M/t$。

## 同一份相对熵支付标量项

令 $d$ 为改图相对原周期图的相对熵除以体积，取固定 $u,v,t$ 下 $d,M,A,C$ 的任意共同极限值，沿用本身的记号。则
$$
         0\le d\le tM+u A_+,\qquad
                         M\le C_1 d^a,\qquad |C|\le C_1 d^{1/5}.
$$
首式用 Jensen。后两式分别以任意小的 $X$ 场和有号同向真键表作熵对偶，只要原图每点中心化增压各至多 $C s^{1+\alpha}$ 与 $C |s|^{5/4}$。后一个由[真键压强 (4)](../pressure/quarter.md#任意键表)用于大自由窗再除体积，中心化在极限中一致。确实固定非零 $s$ 后，穿边误差除体积消去，得到常值同向真键的体压强上界。大 $d$ 时直接用有界性即可。

置 $d_*=u^p$，$t=d_*^{1-a}$。只需处理 $u$ 小。由 (2)，
$$
               d\le C_2(t d^a+u d^{2a}+u d^{1/5}
                                                +u^2t^{-1/2}d^{a/2}).
$$
在 $d=d_*$ 时各项均至多 $d_*$，最后一项的幂为 $3/2-3a$，第三项用 $2a\le1/5$。所有 $d$ 的次数严格小于一，故 $d\le C d_*$，进而 $A\le C d_*^{2a}$。对 $v$ 积分再撤 $t$，在方向 $e$ 的全部 $W$ 键同时减少强度 $u$，得到每点中心化增压上界 $C d_*$。

## 把表拆成固定个方向

沿所选空间方向用过格点的镜面复制，另两个空间方向用过键中点的镜面复制。前者每条该向键都可分给固定面的一侧，后者的越界作用未改动。反射不变性使用 $W_iW_j=W_jW_i$。因此按[基本立方体的棋盘论证](../thresholdshell/contrast.md#基本立方体的反射)，每条该向键现在就是一个基本单元。任意负系数的位移增压受这些系数分别铺满后的每点增压之和控制。大强度直接用有界性。送体积到无穷，得到 $C\sum_e |u_e|^p$ 的上界。正系数用
$$
              W_iW_j=s_i\cdot s_j-\sum_{b\ne W}s_i^b s_j^b
$$
及 Hölder，因 $p\le5/4$，小系数的真键费用亦可吸收。故对称部分取有限个固定方向的秩一矩阵作基，按方向、正负及空间方向拆成有限组，便得 (1) 中该项，单点项直接用弱轴势和单点棋盘。

最后，单独只改反对称部分，原均值为零。每条边的矩阵 $\beta I+B_e$ 算子范数不超过 $\sqrt{\beta^2+\|B_e\|^2}$。按[实配对](../../../ising-to-o-n/work/os/vector/cluster.md#振幅单调差与正链权)对每个圈，沿行进方向取各边矩阵或其转置，乘积迹的模至多为 $N$ 乘范数积。故配分至多是逐边把强度换成上述范数上界的标量图配分，对数比至多 $C\sum\|B_e\|^2$。再用 Hölder 合并即证。
