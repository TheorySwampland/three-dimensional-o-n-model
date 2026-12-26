# 真四荷压低两条同图桥的近接，及独立桥交点的平移

**研究推导，待复核。** 三维最近邻自由 XY，零场取 $\beta_\chi$。记 $C(P)=\langle z^P\rangle$，$K(x)=C(2x-2\cdot0)$，$G(x)=C(x-0)$，$Q_s$ 为最大范数格盒，$X_R=\sum_{Q_R}G$，$a_R=X_R/R^3$。取
$$
 f=\mathbf1_{Q_R}/(R^3\sqrt{a_R}),\qquad
 V=G(f,f)\asymp1,\qquad d=V^2-\tfrac12\langle|Z_f|^4\rangle .
$$
令 $P$ 是两条**独立** $f\to f$ 普通桥的乘积测度，质量 $V^2$。$Q$ 是**同图**的两条指定配对桥，只除一次真空配分，质量 $V^2-d$。两者均指实际步列的测度，不归一。记 $A,B$ 为两条步列，$h_x(A)$ 为接合次数，含首尾。对位移 $v$ 置
$$
       N(v)=\sum_x h_x(A)h_{x-v}(B),\qquad
                   \mathcal D=\{v:N(v)>0\}.
$$
因此 $\mathcal D$ 是两个访问集的差集。以下所用无限格步列律在每个固定 $R$ 先取自由盒穷竭。[普通桥紧性](image.md)与[双桥指定配对](../../large-charge/twotrail.md)给出该极限，具体说明见下。

## 结论

存在固定 $\delta>0$，对每个 $R\ge2$，
$$
             Q\{\operatorname{dist}_\infty(A,B)\le h\}
        \lesssim (1+h)^{11} R^{-\delta}
              \max_{1\le l\le R}(l/R)^{1/2}\,l^3 K(le_1) .
                                                                    \tag{1}
$$
特别，若
$$
                     Y_R=\sum_{Q_R}K=R^{o(1)},
$$
则存在固定 $\kappa>0$，使除 $O(R^{-\kappa})$ 的 $P$ 质量外，下述二者必居其一，
$$
 \boxed{\begin{aligned}
         &\mathcal D\cap Q_{R^\kappa}=\varnothing,\\
       \text{或}\quad
         &N(v)\ge \kappa\log R\qquad\text{对全部 }v\in Q_{R^\kappa}.
 \end{aligned}}                                                      \tag{2}
$$
第二项发生的 $P$ 质量至少是 $d-O(R^{-\kappa})$。因此如果 $Y_R$ 没有正上幂，则在[正频率的非高斯纪录](../virial/record.md)上，独立两桥的交点在**全部**这些平移下同时保有对数级次数的情形有固定正质量。

## 近接的两处切口

先在有限自由盒。固定一组端点 $i,j,k,l$ 与指定配对 $i\to j,\ k\to l$，令 $Q_{ij,kl}$ 为相应同图测度。对任意 $x,y$，包括 $x=y$，
$$
   \int h_x(A)h_y(B)\,dQ_{ij,kl}
                  \lesssim C(2x+2y-i-j-k-l).                       \tag{3}
$$
取[普通有向流的配对展开](../../large-charge/twotrail.md#一条和两条开迹的权)，在两条路上各选一次对应点的接合。断开这两处接合，把后半路连同其终点标签反向，四条开段都指向相应切口。每处新增两枚终端标签，彼此有编号。保持每边的副本总数，用无向编号副本后再择向，权与方向无关。输出中由这些终端标签即可追溯选中的接合、恢复两条原路。允许某段为零步。因每断一处增加一次配对，原权除以输出权只损失两点总半度加一的二次多项式。舍去输出的配对限制后，按[固定源副本矩](../../large-charge/twotrail.md#单点次数与访问概率)吸收，得到 (3)。

为说明无限格取限，可先固定 $i,j,k,l$。先读第一桥时第二桥的总质量至多为原二点，所以第一条步列的边缘受普通桥支配。另一条同理，因而两者同时紧。固定步列的权由 [Beta 表 (3)](../../large-charge/twotrail.md#一条和两条开迹的权) 给出，所需真空比只改有限多条边，是原自由盒内一个有界局部函数的期望，故有唯一极限。于是得到全格的指定配对律，若只对 (3) 取上界，可直接用 Fatou。

对非负测试 $w$ 写 $P_j(x;w)=\langle z_x^j\bar Z_w^j\rangle$。在全格用[双份荷表乘积界](../../infrared/charged.md#证明)，取
$\mathfrak a=2x+2y-i-j-k-l,\ \mathfrak b=2x-2y$，得到
$$
 C(\mathfrak a)^2 K(x-y)^2\le
        C(4x-i-j-k-l) C(4y-i-j-k-l).
$$
乘四端 $f$ 权求和，Cauchy 后有
$$
     \int h_x(A)h_y(B)\,dQ
           \lesssim K(x-y)^{-1}\sqrt{P_4(x;f)P_4(y;f)} .             \tag{4}
$$
这里 $K(v)\ge G(v)^4\gtrsim(1+|v|_\infty)^{-8}$，由同一乘积界和[全格点二点下界](../../continuity/prediction.md)即可。

## 真四荷的全格和

置
$$
       B_R=\max_{1\le l\le R}(l/R)^{7/4}\sqrt{K(le_1)} .
$$
对 $w=f$ 及 $w=\mathbf1_{Q_{12R}}/(R^3\sqrt{a_R})$ 都有
$$
       \sum_x P_2(x;w)^2\lesssim R^3 B_R^2 .
$$
事实上由[全尺度一访 (2)–(4)](../virial/charge.md#所有尺度)，$|x|_\infty\le24R$ 时有 $P_2(x;w)\lesssim B_R$。外侧二进壳 $|x|_\infty\asymp tR$，$t$ 充分大时有 $P_2(x;w)\lesssim t^{-2}B_R$。平方求和即得。

若 $|x|_\infty\le4R$，取上面第二个 $w$，于是 $P_1(x;w)\gtrsim\sqrt{a_R}$。由[两条腿的相对幂降](cone.md)及[小距离求和 (5)](../kelvin/tree.md)，
$P_2(x;w)\lesssim R^{-\delta}a_R$
对某个 $\delta>0$ 成立。若 $|x|_\infty>4R$，取 $w=f$，两腿都至少有 $R$ 长，直接有
$P_2(x;w)\lesssim R^{-\delta}P_1(x;w)^2$。两种选择都由[钉点同号源 (2)](../../non-gaussianity/reconnect/pin.md#钉点后的同号源)得
$$
 P_4(x;f)\le P_4(x;w)
  \le P_2(x;w)^3/P_1(x;w)^2\lesssim R^{-\delta}P_2(x;w)^2 .
$$
于是 $\sum_xP_4(x;f)\lesssim R^{-\delta}R^3B_R^2$。在 (4) 固定位移 $v=x-y$ 后对 $x$ 求和，再对位移求和即得 (1)。将 $f$ 同时放大到任何固定倍数盒也有同一结论，常数可依赖倍率。

## 独立步列的形状比较

设 $Y_R=R^{o(1)}$。由位置单调性，$R^3 B_R^2\lesssim Y_R$。对固定的 $|v|_\infty\le R$，将独立的第二条步列平移 $v$，此时 $(A,B+v)$ 的 $P$ 推前律受大窗 $\mathbf1_{Q_{2R}}/(R^3\sqrt a_R)$ 的独立两桥逐项支配。这里用全格步列的平移性。由[同图合并 (5)](../../large-charge/twotrail.md#真空比的乘性下界)，同一对步列的独立权至多为同图权乘 $2^{N(v)}$。于是对全部上述固定位移及 $m\ge0$，
$$
  P\left\{\operatorname{dist}_\infty(A,B+v)\le 1,\ N(v)\le m\right\}
                \lesssim 2^m R^{-\delta} Y_{2R}.                    \tag{5}
$$
取 $m=\kappa\log R$，$\kappa>0$ 足够小，再对 $v\in Q_{R^\kappa}$ 作并界，损失可取至多 $O(R^{-\kappa})$。若在此格盒内有相交位移与未相交位移，则相邻的一对位移中恰有一个相交，于是另一个满足 (5) 中的事件。否则全盒相交时，所有 $N(v)$ 都须大于 $m$。这就得到 (2)。

在 $N(0)=0$ 上，同图权逐项至少为独立权。故
$P\{N(0)>0\}\ge P(1)-Q(1)=d$，得到所称下界。再由[单桥接合次数的一阶矩](../../large-charge/twotrail.md#单点次数与访问概率)，
$$
       \int N(0)\,dP\lesssim\sum_x P_2(x;f)^2\lesssim R^3B_R^2 .
$$
因此 $d\lesssim R^{-\kappa}+R^3 B_R^2/\log R$。在[超一次历史](../virial/record.md)的母尺度上，另可将这个末式中的 $B_R$ 换成 $b_R=\sqrt{K(Re_1)}$，因为上述一阶矩只需[全尺度一访](../virial/charge.md#所有尺度)中的平滑指数小于三，可取充分接近三后由[两向纪录传递](../winding/record.md#两方向的纪录传递)恢复。故 $Y_R=R^{o(1)}$ 蕴含 $Y_R\gtrsim(\log R)^2$。此处并未给出每个平移下交点高次数事件的独立性。
