# 在改变温度的行列上取旋转极限

**研究推导，待复核。** 这里补明[复返标记](root.md#合格尺度的非高斯性及复返)和[变温极限](field.md)所用的旋转输入。只用[分离点的角延拓](../../os/angular.md)的证明。以下假设在每行自由 XY 上按自己的 $X_N$ 取格步 $1/N$，$N\to\infty$，并且对某个固定 $q>0$，
$$
                    X_l/X_N\le C (l/N)^q\quad(1\le l\le N).
$$
这在 $J\le M$ 的标记处已成立，不要求先证整个指数长度上的增长。

## 从格上取到的量

用[滑动红外](../../infrared/scale.md)和位置比较，$X_l/X_N\le C(l/N)^2$ 于 $l\ge N$。在当温的 $X_N$ 单位中，普通实分量二点在分离处的上盖为
$$
          C\begin{cases}
              |x-y|^{q-3},&|x-y|\le1,\\
              |x-y|^{-1},&|x-y|\ge1 ,
             \end{cases}
$$
格步以下把距离下截到一个格步。两侧常数对所有行一致。于是可用[磁紧性和配对聚簇](../../os/field.md)，其中低频的正下盖在亚临界行直接使用该行的可和 Fourier 变换，$X_N$ 约去，不须送当前温度至临界。有限图到全格的坐标及面对角反射正、整体平移及立方对称均保留，内部反号使奇矩消失。

[双标号估计 (2)](../../os/angular.md#两种标号和自相关的消除)本来就在任意有限铁磁图成立。由上界，在一排间距 $t$、窗半径不超过 $t/8$ 的 $2k$ 个点上，每一行的异槽和至多 $C(1+t^{-3})\log(e+k)$，端部另留固定正距。正是[分离密度与插入链 (5)](../../os/angular.md#分离密度和插入链)要求的界。常数先于链长选取。

## 固定一个极限的步骤

余下的[斜镜谱锥](../../os/angular.md#由两张斜镜面得到速度一)、有隙的整带延拓和[逐阶归纳](../../os/angular.md#固定一个分量词完成归纳)，都只读已取得的同一个极限矩族。因立方旋转给 $\pi/2$ 周期，而角延拓的虚向指数至多三，非零 Fourier 模均消失。因而全部分离磁矩具有空间旋转对称。任意碰撞对角面在极限没有质量。具体地，对实分量先按复 Wick 上盖每个固定配对，截在紧集，各配对因子只涉及互不重叠的两点。配成一对的两点距小于 $\delta$ 时该对至多付 $C\delta^q$，来自不同对时先求掉各自的配偶，余下代价至多 $C\delta^3$（这两式均先取行上极限）。于是旋转传至所有紧支窗，再用共同矩界传至 Schwartz 窗和场律。

## 与已有 Lean 声明的分界

对应的原格到连续场步骤可查 [JointChargeMoments.chain](https://github.com/TheorySwampland/three-dimensional-o-n-model--lean/blob/5ed572197ed1a2ae307f42588ef367eef01f9312/ONModel3D/QuantumFieldTheory/SpinField/Critical/InsertionChain.lean#L18) 和 [ChartDensity.sorted](https://github.com/TheorySwampland/three-dimensional-o-n-model--lean/blob/5ed572197ed1a2ae307f42588ef367eef01f9312/ONModel3D/QuantumFieldTheory/SpinField/Critical/Rotation/AngularStep.lean#L62)。前者的窗口估计和后者的反射、插入链均只涉及一份极限律。相反，[SortedStrips.generic_invariant](https://github.com/TheorySwampland/three-dimensional-o-n-model--lean/blob/5ed572197ed1a2ae307f42588ef367eef01f9312/ONModel3D/QuantumFieldTheory/SpinField/Critical/Rotation/Rigidity.lean#L26) 还接收对一份固定格点态的联合收敛。上面借用的是其角归纳，涉及原格态的四分之一圈对称直接对各行取极限即可。此说明没有声称 Lean 已有变温行列定理。
