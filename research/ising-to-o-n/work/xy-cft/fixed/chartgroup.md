# 物理反演的时空图与相位的局部判定

**研究推导，待复核。** 取[平面反演](inversion.md)的不动磁聚点、完整物理网 $\mathcal F$、紧交换群 $G$ 和 $I_{\rm p}=J_D\Theta$。以下把反演搬到整个正则类空图，并证明一种消除物理荷相位的判据。下一页[局部群律](group.md)再在该图外使用这些结果。

## 两种伸缩一致

以 $V(r)$ 表[整锥模群](scale.md)在物理空间上按长度乘 $e^r$ 的伸缩。它在磁空间上的限制正是由磁场伸缩律得到的 $L_{e^r}$。事实上它在磁空间上为[磁外网整锥的模群](../armmotion/future.md#伸缩与限制)，由[两网相同](equal.md)即为真磁整锥的模群。以零为下尖、$(a,0)$ 为上尖的双锥递增穷竭整锥，模酉强收敛，见[递增图](../armmotion/future.md#整锥标准)。对整锥紧内实时间磁词，由[盘模酉的全词作用](equal.md#从一次空间回到原磁网)及[盘的速度场 (3)](primary.md#一次生成元在所有测试上的公式)，其实时间流为
$$
       \dot X=X-a^{-1}(2tX-\langle X,X\rangle_{\rm L}e_0),\qquad
          \text{每枚磁腿的对数权导数为 }\Delta(1-2t/a).
$$
这里 $X=(t,y),\ e_0=(1,0,0)$。在每段固定流时间内，紧内支撑上的流及权连同任意有限阶导数都趋向普通伸缩及其磁权。由磁词分布的连续性和这类向量的复稠密性即得所称限制。

$V(r)$ 与时间反演 $\Theta$ 交换。因为后者将未来锥的模生成元送到过去锥的模生成元，二者由[两锥互逆](opposite.md#结论)相差负号，而 $\Theta$ 又反线性。$V(r)$ 还与 $G$ 和保时向 Lorentz 群交换。$I_{\rm p}$ 将 $g\in G$ 共轭到 $g^*$，因每个 $g$ 保单位盘和真空，故同 $J_D$ 交换，且 $\Theta$ 在[真实面乘子](../armmotion/masa.md#结论)上取复共轭，$G$ 由其中的酉组成。

## 正则类空图

写 $q(X)=|y|^2-t^2$，$\mathcal U=\{q>0\}$，$i(X)=X/q(X)$。则对任意开 $O\subset\mathcal U$，
$$
       \boxed{\qquad I_{\rm p}\mathcal F(O)I_{\rm p}^*
                                            =\mathcal F(iO).\qquad}  \tag{1}
$$
首先 $I_{\rm p}$ 保每个过原点的水平半面代数，因[平面反演 (1)](inversion.md#结论)。它固定真空，遂与这些半面的模酉即物理轴推进交换。故与[保时向正 Lorentz 群](../armmotion/boost.md#正确的群律)交换。

任意 $X\in O$ 可经此类变换 $\Lambda$ 送至 $(0,y)$，$y\ne0$。取足够小的水平圆盘 $B\ni y$，使 $\Lambda^{-1}\operatorname{dev} B\subset O$。在其开发展上，(1) 由平面反演和 $i(\operatorname{dev}B)=\operatorname{dev}(iB)$ 取得，后一式见[磁层换图 (2)](inversion.md#磁层与完整模共轭)。用 $\Lambda$ 的对易搬回，开覆盖生成即得 (1)。同一证明在磁层保留紧内实时间磁窗的实际标量变换律。

## 一只盘上的相对对易子

记 $A$ 为任一有界水平开圆盘的物理代数，或其平移及保时向 Lorentz 像。则
$$
                        A\cap (A^G)'=\mathbb C1.                   \tag{2}
$$
只须水平情形。对 $Z$ 属左边，任取 $X\in A$ 为荷 $\chi$ 的算子。在盘边一点切线两侧选择荷为 $\bar\chi,\chi$ 的一对小盘算子，配对非零，按[边界配对 (4)](inversion.md#一次边界配对消去荷)缩小，记为 $Y_\epsilon,W_\epsilon$。令 $Y_\epsilon$ 在盘内，$W_\epsilon$ 在盘外。$Z$ 同 $XY_\epsilon\in A^G$ 及 $W_\epsilon\in A'$ 对易，而 $Y_\epsilon W_\epsilon$ 弱趋非零标量。于是 $Z$ 同 $X$ 对易。各荷生成 $A$，且 $A$ 是因子，见[曲边的拼合 (1)](../cofinal/conditional.md#平面曲线的拼合)。这证明 (2)。

若酉 $W$ 满足
$$
           W A W^*=A,\qquad [W,G]=0,\qquad W|_{p\mathcal K}=1,
$$
则 $W$ 在每个共同特征空间 $\mathcal K_\chi$ 上是标量。确实 $\sigma=\operatorname{Ad}W$ 在 $A^G$ 上恒等，因真空分离且各不动元的真空像在磁空间中。对 $X_j\in A_\chi$ 和任意 $\eta_j\in\mathcal K$，令
$$
           R_\chi\sum_j X_j\eta_j=\sum_j\sigma(X_j)\eta_j .
$$
这是等距，因 $X_j^*X_k\in A^G$。由[各荷的支撑 (5)](../armmotion/boost.md#用一只重叠开盒补入各荷)，出现的 $\chi$ 对应的左侧向量稠密，右侧同样稠密。延拓的酉 $R_\chi$ 显然与 $A'$ 对易，又与 $A^G$ 对易，因 $\sigma$ 固定这些系数。由 (2) 它是标量。而 $X\Omega,\ X\in A_\chi$ 张成 $\mathcal K_\chi$ 的稠密子空间，其上 $W=R_\chi$，故断言成立。

特别，如果这样的 $W$ 另同 $\Theta$ 交换，每个标量都只能是 $\pm1$。事实上 $\Theta g\Theta=g^*$ 且 $\Theta$ 反线性，故 $\Theta$ 逐个保持 $\mathcal K_\chi$。于是
$$
    \boxed{\quad
      \text{沿从恒等开始的强连续路径，若逐点满足以上条件，}
                 \quad W=1 .
           \quad}                                                    \tag{3}
$$
路径上允许换用不同的盘 $A$，因为最后的判定在固定的特征空间上进行。

## 伸缩与反演

由 (3)，
$$
                      I_{\rm p} V(r) I_{\rm p}=V(-r).               \tag{4}
$$
对 $W=I_{\rm p} V(r) I_{\rm p} V(r)$ 应用该判据。它保持每一水平开盘代数，由[整网伸缩](scale.md#整锥模群给出全部物理开区的伸缩)和平面反演。它在磁空间上恒等，因该处两种酉正是欧氏反演和普通伸缩，点词上直接复合即可。它同 $G$ 对易，因为两次反演分别将群元取伴随。最后同 $\Theta$ 交换，由第一节及反演的定义。这就给 (4)。
