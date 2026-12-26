# 有荷三角表只需一份幂阈值

**研究推导，待复核。** 在[有向角核的三角表](../splice/charged.md#设置)上，先从每个非空项抽最小编号的一根正腿。它只需一份上三角小量。其余所有角腿在退火以后按原图的行和支付，无须逐项限制反向核。

## 结论

沿用该文的全部设置，任意固定有限整数 $N\ge3$，偶周期磁化率端点的指定周期极限。取 $K=\log(2+R)$，$0<\eta<1$，$g_s=G_\pi(0,se_1)$。给定 $D,\epsilon>0$，常数 $C_0,C_1>0$ 可选成只依赖这些参数和原设置。令 $k=\lceil C_1 K\rceil$，沿原来的柱极限及宽二荷纪录取限。右侧 $k$ 对 $(x_i,y_i)$ 的深度至多 $R^{1-\eta}$，每对沿一根格轴相距 $s\ge1$，两端深度至少 $C_0 k s i$，不同对的法向间隔至少 $C_0 k s |i-j|$。则一致于水平转移参数和点表，
$$
 \boxed{\qquad
    \mathcal M\{A(x_i,y_j)\le g_s R^{-D-\epsilon}
                                  \text{ 于全部 }i\le j\}
                      \lesssim R^{-D}.
       \qquad}                                                      \tag{1}
$$
也可改成下三角或将所有对同时换向。只要 $C_1$ 固定且 $C_0$ 充分大，还可将阈值中的 $D+\epsilon$ 换成充分大的固定 $B$，只须该表的镜像消去已付得起 $R^{-D}$。

## 先抽一根腿

令 $\nu=\nu_{q,a}$，给定 $\mathcal M$ 的整份记录。对任意一组非负窗的正腿 $L_i$ 和负腿 $B_i$，在 $\nu$ 内仍有[同号标签的逐次比较](../reconnect/pin.md#钉点后的同号源)。事实上固定反号源后，全部预加角腿、辅助窗腿和可见高斯项都在[反向源比较](stripfield.md#两个反向源)使用的实稳定逼近范围内。对同号源作非负方向导数或在非负点特化，仍有 Rayleigh 不等式。

对非空编号集 $S$ 置 $l=\min S$。在 $\nu$ 内给负腿加固定指数源 $\sum_{j\in S}B_j$。依次插入 $i\in S\setminus\{l\}$ 的正腿，只能减小最后插入 $L_l$ 的比值。未加正腿时，由配平该比值就是 $\sum_{j\in S}\nu(L_l B_j)$。而所有正腿在内的指数展开，可只保留每条负腿恰一次的非负项。因此
$$
  \nu\!\left(\prod_{i\in S} L_i B_i\right)
       \le \left(\sum_{j\in S}\nu(L_l B_j)\right)
            \nu\!\left(e^{\sum_{j\in S} B_j}
                          \prod_{i\in S\setminus\{l\}} L_i\right).
                                                                    \tag{2}
$$
这里负源指数在给定平衡表下实际只用 $|S|-1$ 次。取
$L_i=z_{x_i}/\sqrt{g_s},\ B_j=\bar z_{y_j}/\sqrt{g_s}$。
在 (1) 的事件 $E$ 上，第一因子至多 $k R^{-D-\epsilon}$。

## 余腿退火

第二因子在 $\mathcal M$ 下积分，直接消去分母。放宽到左、右所有总荷和辅助指数的全部次数只会增大非负系数之和。将[水平作用](../splice/carry.md#割上算子)补回后粘合，所得上界可写成
$$
 \left\langle \exp\left(t z_H+t\bar z_H+\sum_{j\in S} B_j\right)
                                     \prod_{i\in S\setminus\{l\}}L_i
                  \right\rangle_\pi ,
$$
其中 $H$ 是两侧原磁窗之和，复方向取右半部的约定。固定 $R$ 时全部插入有界且支撑有限。

写 $\mathcal B=t\bar z_H+\sum_{j\in S}B_j$。仍按同号逐腿比较，在反向源 $\mathcal B$ 上加入正源 $t z_H$ 和其余正腿，各次比值均不超过未加任何正腿时的值。故上式至多
$$
      \exp(t\langle z_H\mathcal B\rangle_\pi)
                \prod_{i\in S\setminus\{l\}}\langle L_i\mathcal B\rangle_\pi .
                                                                    \tag{3}
$$
由[宽纪录](../twoplane/regular.md#结论)和[轴值比较](../../continuity/prediction.md#逐点的尺度比较)，局部腿与磁窗之间的任何二点至多 $C\sqrt{g_R/g_s}\lesssim R^{-\eta/2}$。故 (3) 的指数因子一致有界。乘积各项至多
$$
            1+C\sum_{j\ne i}(C_0 k |i-j|)^{-1}
                   + C_t R^{-\eta/2}\le 2
$$
于充分大的 $R$。于是由 (2) 得
$$
  \int_E\left|1-\nu(U)\right|d\mathcal M
               \lesssim_t k\,3^k R^{-D-\epsilon},\qquad
            U=\prod_{i=1}^k (1-L_i B_i).                          \tag{4}
$$

最后取 $C_1\log 3<\epsilon/2$，再取 $C_0$ 充分大。由[带辅助标签的镜像消去 (3)–(4)](../splice/charged.md#反射平方中的额外标签)，
$$
    \mathcal M\{a>a_0\}+
              \int_{\{a\le a_0\}} |\nu(U)|\,d\mathcal M
                 \lesssim R^{-D},\qquad
            a_0=\lceil C_D K/\log K\rceil .
$$
说明这里可先指定 $C_1$。引文的根参数平均上界为 $C(C_0^{-1}+a/k+o(1))$，$a_0/k=o(1)$，而最高次系数和辅助次数求和仅付 $\exp(o(k))$。故任意固定 $C_1>0$ 下均可将 $C_0$ 取得足够大。合并 (4) 即得 (1)。若 $C_1$ 已给定，改取 $B>D+C_1\log 3$ 即可。
