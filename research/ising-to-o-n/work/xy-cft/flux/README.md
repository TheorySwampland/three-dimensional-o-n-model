# 从室荷的实通量到有限阶

三维临界自由 XY。以下是待复核的研究推导。用同一组真壁角，保留荷在原格上的空间反射作用。

| 节点 | 结果 | 依赖 |
|---|---|---|
| Fl1 | [实局部轴向读数在任意分离正底词中的增益严格超过面积幂](axial.md#结论) | [非磁底](../pairball/charge.md)、[守恒初级总重数](../oddgain/conserved.md)、[厚插入的外点读法](../extended/collision.md) |
| Fl2 | [所有可在大盒上按实数相加的对数截断通量均为零](period.md#面积计数) | Fl1、[真格对称](../extended/alphabet.md)。先按整周期平移平均，再保留法向镜偶、切向镜奇 |
| Fl3 | **[每枚物理荷有限阶，固定能带生成的有限子群有跨聚点共同阶数和底能上界](torsion.md#结论)** | Fl2、[周期整数网](../sixshell/gridphase.md)、[重边簇去环](../sixshell/balance.md)、[跨场商群](../fixed/quotient.md) |

这里使用荷群的全部实同态，最初的面标签甚至无须一阶矩。有限循环群上若直接把剩余类换成整数，室内会出现整倍数的额外源，Fl2 不能用于这个替换。

## 直接对有限群作差

| 节点 | 结果 | 依赖 |
|---|---|---|
| Fl4 | [同一份两色开闭给十六张壁角表](reset.md#分类)。整批翻号保留相应反射荷，至少一色的活跃号设成相同时改为真空类 | [无号比较](../risk/uncolored.md)、[点词](../extended/sectorlaw.md)、[室荷](../extended/chamber.md) |
| Fl5 | **[内部反射 $\iota$ 满足 $2(1+\iota)=0$](reflection.md#结论)**。在奇阶部分只能取反 | Fl4、[局部面和](../sixshell/cellular.md)、[两色截断穿越](../risk/bands.md)。直接在有限群中作差 |
