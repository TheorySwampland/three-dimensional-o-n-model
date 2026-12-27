# 单个孔外的整面与实时间过孔

**原格和物理极限推导，待复核。** 三维最近邻自由 XY 在 $\beta_\chi$。用[局域真空制备](../twoleg/outside.md)、[小开盒循环](../cofinal/open.md)、[曲边对偶](../cofinal/exact.md)和[固定时间热演化](../cofinal/family.md)。无须 W。本页先给出[偏移镜面判据](../armmotion/bridge.md)中只漏掉一只固定孔的极限。再给出实时间的一个局部换序法，供需要把量子插入沿时间移过整面时使用。

## 任一固定孔

在[偏移镜面](../armmotion/bridge.md#两张镜面之间)的坐标中取 $\Pi=\{x=a\}$。在原全格律 $P$ 的一侧任意删弱一组键 $I$，在另一侧删弱 $D$，两组直径在同一有界物理范围中，到 $\Pi$ 均有固定正物理间隙。令 $b_I,b_D$ 为分别归一到均值一的密度，$q=b_I P$。令 $V$ 为 $\Pi$ 上任一非空的固定开区。取 $0\le F\le1$，允许读取整面 $\Pi$ 上除了 $V$ 之外的全部真角。所有测试和改动均可随格距改变。则
$$
 \boxed{\qquad
        q(F)\to0 \quad\Longrightarrow\quad
                       E_P[b_I b_D F]\to 0 .
      \qquad}                                                       \tag{1}
$$
两处改动不要求反射对称。也可只要求每份 $F$ 最终避开 $V$ 内任一固定紧子集。这里使用实际格轴镜，位置按格层取整。

确实，按[分离改动的上界](../twoleg/pillar.md#分离改动的费用)，将 $I$ 的作用补回时整面边缘的密度比有固定上界，所以 $P(F)\to0$。在任意反例子列上取磁聚点及自由超滤，写 $M_n$ 为 $\sqrt F$ 的真实面乘子，$\Omega_n=1$。则 $\|M_n\Omega_n\|_2\to0$。取 $V$ 内严格有余量的小开矩形 $U$。对每个 $\mathcal R(U)$ 中的酉，取在 $V$ 内较小固定紧集上强实现其真空像的实际酉列 $B_n$。由[局部实现](../cofinal/exact.md#所有边界位置的对偶)及精确对易，
$$
                     \|M_n B_n\Omega_n\|_2\le\|M_n\Omega_n\|_2 .
$$
故 $[M_n]$ 杀掉整个物理真空生成空间 $\mathcal K$，因为这些向量的线性包稠密。按[局域真空制备 (1)](../twoleg/outside.md#结论)，$g=E_P[b_I\mid\Pi]$、$h=E_P[b_D\mid\Pi]$ 的二阶范数有界，两份超积向量均属 $\mathcal K$。由整面分隔，(1) 的后件正是 $\langle M_n g,M_n h\rangle\to0$。这也说明若前件只用 $P(F)\to0$，右侧仍趋零。

式 (1) 的几何是**同一张面上**的读数。若 $F$ 还联合读取与本面相离的角，不能把它直接当作本面乘子。对 $V$ 随格距缩小或逃向无穷也未取得一致界。

## 一枚切口沿时间穿过孔

在任一固定磁聚点的原格列及自由超滤上，将 $\Pi$ 移至 $x=0$。令 $T_n$ 是沿 $x$ 的真实一步转移，$H$ 是物理时间能量，$[T_n^{\lfloor nt\rfloor}]\xi=e^{-tH}\xi$ 对 $\xi\in\mathcal K$、$t>0$。给定 $U\Subset V$ 如上。取一致有界的实面算子 $X_n$，在 $\mathcal K$ 上强星实现一枚 $X\in\mathcal R(U)$，即算子和伴随都把每个物理输入送至规定物理输出。令 $M_n$ 为孔外整面的一致有界乘子，任取两列端向量代表 $\xi,\eta\in\mathcal K$，记成 $\xi_n,\eta_n$。固定 $s>0$，对 $|j|<ns$ 考虑
$$
 C_n(j)=
 \begin{cases}
  \langle\xi_n,T_n^{m-j} X_n T_n^j M_n T_n^m\eta_n\rangle,
                                                   &j\ge0,\\
  \langle\xi_n,T_n^{m} M_n T_n^{-j} X_n T_n^{m+j}\eta_n\rangle,
                                                   &j<0 ,
 \end{cases}
              \qquad m=\lfloor ns\rfloor .
$$
这里 $T_n^{-j}$ 在第二行仍是正步数。则对 $-s<t<s$，$C_n(\lfloor nt\rfloor)$ 的超滤极限是 $t$ 的实解析函数。因此任一开子段上的零极限即传至整段，包括 $t=0$。

令 $M$ 为 $[M_n]$ 到 $\mathcal K$ 的单次压缩。由[有余量的局部对偶](../cofinal/exact.md#所有边界位置的对偶)，它与 $V$ 内的物理局部代数对易。对 $t>0$，在 $M_n$ 左侧的所有算子按伴随作用到左端，右侧的作用到右端。两槽都是物理向量，取极限得
$$
          \langle\xi,e^{-(s-t)H} X e^{-tH} M e^{-sH}\eta\rangle .
$$
对 $t<0$ 得
$$
          \langle\xi,e^{-sH} M e^{tH} X e^{-(s+t)H}\eta\rangle .
$$
两式分别全纯于 $0<\Re t<s$、$-s<\Re t<0$，连续到共同虚轴。在 $t=iu$、$|u|$ 足够小时，$e^{iuH}Xe^{-iuH}$ 的支撑仍在 $V$ 的开发展中，见[物理时空协变](../armmotion/boost.md)。故它与 $M$ 对易，两边边值相同。由 Morera 定理穿过该段，得到所述解析性。零点值也是第一式在零的值，依赖同一份单次压缩，不要求 $M_n$ 保持物理空间。这里的时间实解析只对孤立的一张面及两端有正热时间的物理向量成立。
