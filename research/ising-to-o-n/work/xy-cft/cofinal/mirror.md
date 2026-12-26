# 物理轴楔的模共轭就是真面反射

**研究推导，待复核。** 在三维自由 XY、$\beta_\chi$ 的[每个磁聚点](../armmotion/subsequence.md)及同一格距超滤上工作。取[物理轴楔](../modular/axisboost.md#楔代数)的 $\mathcal K_{\rm loc}$、$M,N$、$J,\Delta,\Theta$ 记号。$M$ 为正侧物理楔代数，$N$ 为反向的代数，$\Theta$ 为真面时间反射复共轭和相应的空间镜像之积。则
$$
                    \boxed{\qquad J=\Theta,\qquad M'=N.\qquad}     \tag{1}
$$
两根原坐标轴均可使用。只用磁网对易代数的交换性及其真实共轭，暂不要求全局磁代数不可约。

令 $K$ 为原时间零面上的复共轭。它保持 $\mathcal K_{\rm loc}$，因为真面热转移是实的，实时间演化在 $K$ 下反向，任意有界支撑量子算子列的共轭还在同一支撑。特别
$$
           KMK=M,\qquad K\Omega=\Omega,\qquad K\Theta=\Theta K .
$$
故 $K$ 与 $M,\Omega$ 的 Tomita 算子及模共轭 $J$ 对易，先在 $M\Omega$ 上验证再闭包及取极分解即可。置 $B=J\Theta$，于是
$$
                               KBK=B .
$$

另一方面，按[轴向模群与真实反射在磁场上的作用](../modular/axisboost.md#在全部局部量子激发上变换磁算子)，$B$ 与所有有界区域的磁算子提升对易。这里的磁嵌入由[任意聚点的原格实现](../fixed/entire.md)或[欧氏双锥定位](speed.md#磁双锥的强实现)取得。两种提升对局部磁酉一致，因为两者都可以在一张共同的正余量楔内与真空向量比对；用[小开盒的真空分离](open.md#一个共同的小开盒)即可。各磁楔由紧内有界时空窗的磁酉生成，提升正规。故按[全局磁网对易代数 (1)](../armmotion/masa.md#结论)，$B$ 属于有界面片的磁乘子生成的交换代数 $\mathcal D$。在此代数上有
$$
                           K D K=D^*\qquad(D\in\mathcal D).
$$
确实真实乘子有此性质，$K$ 约化物理空间，限制后仍成立，再取有界强星闭包。因而 $B=B^*$，且 $B^2=1$。

最后用[反射的非负性 (4)](../modular/axisboost.md#一个由格点反射保证符号的算子)：$B^*\Delta^{1/2}$ 在 $\operatorname{Dom}\Delta^{1/2}$ 上正对称。对称性给
$$
      B\operatorname{Dom}\Delta^{1/2}\subset\operatorname{Dom}\Delta^{1/2},
          \qquad \Delta^{1/2}Bv=B^*\Delta^{1/2}v .
$$
因 $B$ 自伴，它同 $\Delta^{1/2}$ 强对易。若负一本征空间非零，可在其中取非零的模谱紧支向量；该向量对 $B^*\Delta^{1/2}$ 的期望严格负，与非负性矛盾。故 $B=1$，得 $J=\Theta$，由 $\Theta M\Theta=N$ 及模对偶即得 (1)。
