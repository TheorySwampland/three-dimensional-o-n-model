# 每个径向低态都能由有界磁双锥收缩统一制备

**研究推导，待复核。** 采用[不动场与磁局域代数](effect.md)。令 $O_R=\{(t,x):|t|+|x|<R\}$。以 $D$ 表径向能量，在平面图中也记 $D=(H+\mathcal I H\mathcal I)/2$，$\mathcal I$ 为欧氏单位球反演在磁空间中的酉。

## 结论

取[小方片迹距离 (1)](../twoleg/positive.md)的 $\delta>0$。对每一伸缩不动聚点、每一单位向量 $v\in E_D([0,L])$ 及 $R\ge2$，
$$
 \boxed{\qquad
    \inf_{X\in M(O_R),\ \|X\|\le1}
             \|v-X\Omega\|\le C(1+L)^{1/4} R^{-\delta/2}.
       \qquad}                                                     \tag{1}
$$
更一般地，$L$ 可换成 $\langle\mathcal I v,H\mathcal I v\rangle$。这同时适用于任意可能在整面稀有记录上集中的低态。制备可逐态选取，不声称同一份格点算子或磁多项式对各个场都适用。

## 先用真实格面纯化

在给出该场的格距 $1/N$ 下，按[角空间嵌入](../fixed/sheet.md#整面与局部记录)和[小片输入](effect.md#小片输入)取代表 $\xi_N$，强实现 $\mathcal I v$，且
$$
       \|\xi_N\|=1,\qquad N\langle\xi_N,(1-T_N)\xi_N\rangle
                      \le 1+\langle\mathcal I v,H\mathcal I v\rangle .
$$
可以在任一内层自由超滤中操作。令 $r=R^{-1}$，小片取格半边长 $\lceil 2Nr\rceil$ 的时零方片。对 $R$ 在固定有界段用平凡界即可。以该方片和整个余面作两因子，[小片迹距](../twoleg/positive.md#结论)保证两向量 $\xi_N,\Omega_N$ 在首因子上的约化态满足
$$
        \|\rho_{\xi_N}-\rho_{\Omega_N}\|_1
             \le C(1+\langle\mathcal I v,H\mathcal I v\rangle)^{1/2}
                       r^\delta .
$$
由[同时纯化中的极分解](../action/recovery.md#同时搬动一组向量)，存在余因子上的收缩 $Y_N$，使
$$
             \|\xi_N-Y_N\Omega_N\|^2
                  \le\|\rho_{\xi_N}-\rho_{\Omega_N}\|_1 .
$$
只用两态保真度不小于一减迹距离的一半，以及将最大实重叠写成余因子上收缩的上确界。

将 $[Y_N]$ 单次压回磁空间，记为 $Y$。[每个实时间磁酉及伴随](../fixed/entire.md#估计与结论)在 $M(O_r)$ 中均可用首因子上的真酉强星实现，故 $Y\in M(O_r)'$，且 $\|Y\|\le1$，压缩只改善上一式的近似。

## 将对易代数搬到有限处

以 $W$ 为正楔，令 $T_r$ 是先将坐标缩为原来的 $1/r$ 再施[双锥到楔的图](../coboundary/radial.md#单位双锥到楔)得到的酉。令 $J$ 为楔法向的空间镜像。由图的显式分式，
$$
                T_r \mathcal I=J T_{1/r}.
$$
确实反演把第一空间分子的 $1-|z|^2$ 换为相反数，时间及另一空间分子均同乘正的共同因子，分母随之消掉。等式先在欧氏点词上取得。按[实时间换图](effect.md#图内的两个正时间)，紧内磁窗及其酉在双锥和楔之间双向传递。由[磁楔对偶](../fixed/edge.md#标准楔)，
$$
    \mathcal I M(O_r)'\mathcal I
       =T_{1/r}^* J M(W)' J T_{1/r}
       =M(O_{1/r}).
$$
于是 $X=\mathcal I Y\mathcal I$ 即给 (1)。这里把整个小盘对易代数搬回一只有界双锥，未使用整平面角条件投影等同于局部纯化的断言。

## 对多个低态的同一收缩

还有一份带有限参考的版本。令 $v_1,\dots,v_k$ 为一组正交单位向量，张成空间在 $E_D([0,L])$ 中。取同一组近乎低能且正交的格面代表，可先对 Gram 正交化，因 $k$ 固定。对任意 $r$，小片上所有单位实、复线性组合的约化态由同一个界控制。极化给出
$$
 \big\|\operatorname{Tr}_{\rm out}
               |\xi_{i,N}\rangle\langle\xi_{j,N}|
               -\delta_{ij}\rho_{\Omega_N}\big\|_1
               \le C(1+L)^{1/2}r^\delta
$$
在格距极限的上界。将标号留在小片一侧，比较
$k^{-1/2}\sum_i e_i\otimes\xi_{i,N}$ 与
$k^{-1/2}\sum_i e_i\otimes e_i'\otimes\Omega_N$，其中第二份标号 $e_i'$ 属于待搬动的余侧。两态的小片加首标号约化迹距离至多 $C k(1+L)^{1/2}r^\delta$。同一次余侧极分解、压缩和反演，给一行 $X_i\in M(O_R)$，满足
$$
       \sum_i X_i X_i^*\le1,\qquad
       \frac1k\sum_i\|v_i-X_i\Omega\|^2
                        \le C k(1+L)^{1/2}R^{-\delta}.             \tag{2}
$$
若只在乎一枚输入，用 (1) 可免去 $k$ 的费用。
