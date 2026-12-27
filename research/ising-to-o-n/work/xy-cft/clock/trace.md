# 伸缩不动场的整面磁迹生成

**研究推导，待复核。** 三维最近邻自由 XY 于 $\beta_\chi$，固定任一[伸缩不动磁场](../surplus/rigid.md)。使用[磁面芽](../fixed/sheet.md)、[面角事件域](../fixed/footprint.md)、[低能带的恢复判据](thin.md)、[平面上的应力插入](../operator/normal.md)、[全部偶法向磁后裔](../oddgain/normaljet.md)和[平移反射面的分群](../operator/mirror.md)。不要求 W。

## 整面以及有外环的开框

设 $\Pi$ 是任一平面，在相应欧氏坐标中取为时间零面。记 $\mathcal T(U)$ 为开集 $U\subset\Pi$ 内两色线性磁迹的实光滑紧支窗生成的完备事件域，$\mathcal J(U)$ 为局部磁角事件域，$\mathcal G$ 为完整平面磁芽。则有
$$
       \boxed{\qquad
             \mathcal G=\mathcal J(\Pi)=\mathcal T(\Pi)
                         \pmod p .
              \qquad}                                              \tag{1}
$$
因而对两个开半空间的完整磁事件域 $\mathcal F_\pm$ 有
$$
             \mathcal F_+\perp\!\!\!\perp\mathcal F_-
                                  \mid \mathcal T(\Pi).             \tag{2}
$$
平面无须通过原点。对任意同心开方框 $D_0\Subset C\subset\Pi$ 有
$$
      \boxed{\qquad
        \mathcal J(C)=\mathcal T(C)\vee
                  \mathcal J(C\setminus\overline D_0)
                      \pmod p .
               \qquad}                                              \tag{3}
$$
这里的外环宽度可任意小但须严格为正。整面结论不包含在每个开框中单独用 $\mathcal T(C)$。

## 谱带的包含

由于 $2\Delta<2$，在空间平滑窗上将垂直方向缩到零厚有真二阶极限，见[等时磁迹](../fixed/part.md#哪些乘子能保持物理时间)。同一窗上的高阶矩一致有界，可用 Wick 及平面核的局部可积性，故收敛也在任意固定有限阶中成立。紧内小片生成给 $\mathcal T(U)\subset\mathcal J(U)$，且 $\mathcal T$ 随平移与正伸缩协变。

以 $\mathcal P$ 表单位盘内互离平面磁点词的径向闭包，$V_{\mathcal T},V_{\mathcal J}$ 取[低带条件](thin.md#低带条件)的定义。每一份互离点词可用平面光滑窗的乘积在反射二阶内逼近，因反演后的所有点互离，分离核连续。若含球心，先略移球心处的点。每份这样的乘积在真律下有二阶矩，可用有界截断逼近，而球面条件预测是收缩。因此
$$
                         \mathcal P\subset V_{\mathcal T}
                                          \subset V_{\mathcal J}.
$$
由[应力的平面读数 (1)](../operator/normal.md#平面磁词的径向子空间)及[偶法导 (1)](../oddgain/normaljet.md)，$\mathcal P$ 含每一枚单磁点的全部偶阶法向后裔。于是[移动反射面 (1)](../operator/mirror.md)所需条件成立，得到
$$
               E_{[0,\Delta_2)}(D)V_{\mathcal J}
                                     \subset \mathcal P
                                     \subset V_{\mathcal T} .
$$
因 $A_*=\Delta_2(1-\Delta)/(2-\Delta_2)<\Delta_2$，已覆盖[迭代恢复 (1)–(2)](thin.md#低带条件)所需的整段闭谱带。该结果给 (1) 的后一个等号和 (3)。前一等号用[整面与局部记录](../fixed/sheet.md#整面与局部记录)及[局部角投影 (1)](../fixed/footprint.md#一份坐标无关的事件域)的整面取值，也可由[整面稀网 (7)](../operator/cantor.md#每母格只留一枚互离小窗)直接得出。由给定 $\mathcal G$ 后的两侧独立，(2) 随即成立。

## 球面和开板

磁律的共形协变将 (1)–(2) 搬到任意球面。球面线性磁迹以光滑曲面窗取值，局部图的法向薄层极限仍由 $2\Delta<2$ 保证。说明反演的极点。取反演将平面送到球面，极点在平面外。球面上一点对应平面无穷远，去掉该点的小邻域不影响线性迹的二阶生成，仍由二点积分。开球内外的磁事件域分别由避开任何固定一点的光滑体窗生成，故内、外在球面迹下条件独立。球面芽包含于两开侧各自的事件域，见[共同芽的径向表示](../oddgain/fixed.md#有限带在真球上的矩)。所以芽变量给定球面迹后与自身独立，必为球面迹可测。反向包含由局部薄层极限，故球面也有芽与迹的等号。

平行的两平面给出相应的开板分隔，逐次按 (2) 在两面分开并在各自一侧再添条件即可。这还使[固定滞后的一枚圆盘检验 (1)](../locality/disk.md#反射空间中的一个方向)中的差为零。这里得到的整面生成在磁真空概率空间中使用，尚未据此把额外物理荷空间排除。
