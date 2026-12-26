# 有正余量的方盒内精确实现副本交换

**条件定理，研究推导待复核。** 在[平面磁代数](channel.md)的三项假设下，记 $\mathcal M(O)$ 为开集内部双锥所生成的原磁代数。按[角流从属](../radial/algebra.md)使用真实角流时，另取该处对同一流的识别前提。固定两个有界时空开盒 $O_0\Subset O_1$，要求外盒内有一枚双锥与整个内盒类空。例如内外空间为同心正方形，时间区间严格嵌套，内盒时间半宽小于单侧空间余量。则存在
$$
 \boxed{\qquad
        U=U^*=U^{-1}\in \mathcal M(O_1)\bar\otimes\mathcal M(O_1),
          \qquad U(X\otimes Y)U=Y\otimes X
                    \quad(X,Y\in\mathcal M(O_0)).
       \qquad}                                                       \tag{1}
$$
可令 $U$ 保持总荷，在两份相同的全局内部旋转下不变。同一 $U$ 可在任意两份局部正规表示中读取，包含[化学势基态](../match/ground.md)。没有把整个正方形放大成外接圆。证明分开正规性和核为零两步。

## 两区域的正规乘法

写 $A=\mathcal M(O_0)$，$B=\mathcal M(O_1)'$。可先作共同伸缩到[短时间图](channel.md#紧化与原磁代数)中，用 $D$ 表单位球径向生成元，$\alpha_s^D$ 为它的实时间作用。对 $|s|$ 充分小，$\alpha_s^D(A)$ 与 $B$ 交换。由[可和展开 (2)](success.md#分离插入的一份可和展开)，
$$
       X\otimes Y\longmapsto\omega(\alpha_s^D(X)Y)
$$
延拓为 $A\bar\otimes B$ 上的正规泛函。的确对每个 $s$ 在同一稍大内盒使用该式即可。代数张量平方给非负值，单位球强星稠密性保证正规延拓是态。因 $B\Omega$ 稠密，作这份态的循环表示给满射正规星同态
$$
             \pi_s:A\bar\otimes B\longrightarrow
                               \alpha_s^D(A)\vee B .
$$
只从正规表示尚不能假定两个代数没有共同的中心限制。

## 小时间的核不变

用[局部正生成元的抽象条件 (2)](../../../ising-to-o-n/work/xy-cft/energy/positive.md#局部能量的正下界与总能量上界)和[内区群作用](../../../ising-to-o-n/work/xy-cft/energy/flow.md#实现内区群作用)。在这两处的抽象论证中取 $K=D$，内代数取略大于 $A$ 的磁盒，外代数取 $B$ 的短时移位并生成。真实开盒的严格余量保证该论证所需的两段短时交换和包含。热核条件在此直接成立。若 $\xi_i$ 为包括真空的 $D$ 本征基，$\lambda_i$ 是能量，则
$$
 e^{-uD} X e^{-uD}=\sum_{i,j}
    e^{-u(\lambda_i+\lambda_j)}
            (\xi_i,X\xi_j)|\xi_i\rangle\langle\xi_j| .
$$
由[径向热迹](../../../ising-to-o-n/work/xy-cft/screen/trace.md)，核范数和至多 $\exp(Cu^{-2})$，$0<u\le1$。正映射支配也可直接用
$\operatorname{Tr}(e^{-2uD}X)$，因为对任意列 $X_i,v_i$，
$\|\sum_i X_i e^{-uD}v_i\|^2\le\sum_{i,j}(v_i,v_j)\operatorname{Tr}(e^{-2uD}X_i^*X_j)$
由本征基展开和 Cauchy 即得。

具体所用推论为一份从属于 $B'$ 的自伴 $T$，在小 $s$ 上
$\operatorname{Ad}e^{\mathrm isT}(X)=\alpha_s^D(X)$ 于 $A$。这里不走任何原格实现。所引证明先对 $\alpha_s^D(X)Y$ 用单热因子的完全正上盖，得到相对 $1+D$ 一阶有界、在 $\operatorname{Dom}D$ 上与外代数作型交换的对称导数。按外代数的短时余量作正时间核平均后，预解式证明给本质自伴及与 $B$ 强交换。内算子先磨光时间、沿真轨迹积分对易式再撤去磨光。这样正好只用上面的假设。故 $\pi_s=\operatorname{Ad}e^{\mathrm i sT}\pi_0$，两者的核相同。

## 核为零

取 $Z\in\ker\pi_0$。在 $\Im z<0$ 用
$$
       f_Z(z)=\sum_j e^{-\mathrm i z\lambda_j}
          \big[(\Omega,\,\cdot\,\xi_j)\bar\otimes
                    (\xi_j,\,\cdot\,\Omega)\big](Z)
$$
其中对第一侧取与 $\alpha^D$ 相同的时间符号。对代数张量这就是 $\omega(\pi_s(Z))$ 的下半平面延拓。由实轴段的交换，还可按相反次序从上半平面延拓，两侧界至多 $\|Z\|\exp(C|\Im z|^{-2})$。按[共同复时间](../../../ising-to-o-n/work/xy-cft/modular/transport.md#共同复时间)的小菱形证明，乘 $\exp(-(a-z)^{-3}-(a+z)^{-3})$，取足够小斜率，以最大模原理在跨实轴的同一邻域得到局部一致上界。因此按单位球超弱逼近，该延拓及实轴读数也适用于任意 $Z$，两边分别用热迹可和及 $\pi_s$ 正规性。上一步给实段上恒为零，故 $f_Z(-\mathrm i t)=0$ 于全部 $t>0$。送 $t\to\infty$ 得 $(\omega|_A\bar\otimes\omega|_B)(Z)=0$。两边真空态均忠实，故 $\ker\pi_0=0$。

最后，$A\vee B$ 上真空循环且分离。循环性用 $A$，分离性用余量中与 $O_0$ 类空的一个开双锥。空间张量积的标准表示在 $\mathcal H\otimes\mathcal H$ 上，两份真空的积循环且分离。由冯诺依曼代数标准形的唯一性，可取保持自然锥的酉 $L:\mathcal H\to\mathcal H\otimes\mathcal H$，使 $LXYL^*=X\otimes Y$。共同内部旋转在两边都保持相应的锥，故 $L$ 也交织内部旋转。对两份 $L$ 的输出只交换两个 $A$ 所在的整个 Hilbert 因子，再搬回。所得对合酉与两份 $B$ 逐一交换，从而在 $B'\bar\otimes B'$ 内，并有 (1)。
