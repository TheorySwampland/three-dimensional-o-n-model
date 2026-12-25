# 有幂次间隙的一侧余图可恢复分离荷表

**研究推导，待复核。** 采用[共同终窗](counter.md#共同终窗)的三维最近邻临界球面模型、原图 $\pi$、镜面、旧桥测度 $\Pi$、留在开负侧的事件 $E$ 和实际余图 $q$，$N=3,4$。本页只需一枚待检格胞。若它到镜面的距离比胞径大固定正幂，则整个格胞平移后可用同一旧历史检验。从余图本身的异胞衰减开始，逐层恢复带背景的同胞标签。二荷短距平方是否可积不影响结论。不用 W。

## 局部输入

设 $R\to\infty$，固定 $0<a\le1$，$1\le d\le L\le R$，$L/d\ge R^a$。全部测试在开正侧，支在直径至多 $C_0d$、距镜面至少 $L$ 的格胞内。以下参数个数固定。按顺序给出 $m+1$ 对标签，正腿 $U_l=z_{P_l}$，负腿 $W_l=\bar z_{Q_l}$，所有窗非负，总权至多 $R^{C_0}$。置
$$
         Z_b=\prod_{1\le l\le b}U_l W_l,\qquad 0\le b\le m+1 .
$$
允许 $m=0$。对每个 $0\le b\le m$，以 $U,W$ 表 $U_{b+1},W_{b+1}$。要求在原图有
$$
 \begin{gathered}
     c_0\le\langle Z_b\rangle\le C_1,\qquad
                       0\le\langle Z_b U W\rangle\le C_1,\\
     \|Z_b U\|_\Theta+\|Z_b W\|_\Theta\le C_1.                       \tag{1}
 \end{gathered}
$$
末行取围着这个胞、距胞心 $C_2d$ 的六张格点镜面，$C_2$ 固定充分大。这些范数是**原图**上取反射共轭的平方根。只要每个前缀有正底，最后完整的一表可以无正底。

存在 $\omega>0$ 使对任意 $M>0$ 有
$$
       \boxed{\quad
           \Pi\{ E,\ |\langle Z_{m+1}\rangle_q-
                      \langle Z_{m+1}\rangle|>R^{-\omega}\}
                                  \lesssim_M R^{-M} .
         \quad}                                                     \tag{2}
$$
$\omega$ 可取 $a/1000$。只须有限组模型、阶数和常数固定。可以同时检验多项式多份位置表、格胞尺度、模板、镜面和旧桥端点。先固定 $R$ 及有限个测试再取充分大偶周期。式 (2) 中的原图读数用全格或足够好的周期逼近都可以。

## 两个原图乘积界

以下 $k$ 为任意固定大整数。取上述模板的若干平移本，允许截成任一前缀和再取复共轭。要求每两胞的间距至少 $dR^{a/4}$，到镜面的距离仍至少 $L$。写 $\varepsilon=R^{-a/8}$。把镜像胞也列入，格胞数固定。各胞分别已放入 $b_i$ 个背景对，$0\le b_i\le m$，以 $Z_i$ 记本胞已放好的背景，$U_i,W_i$ 为下一对，取共轭时交换正负的角色。记
$$
       Z=\prod_i Z_i,\qquad \mathcal L(H)=\langle ZH\rangle/\langle Z\rangle,
       \qquad G^Z_{ij}=\mathcal L(U_i W_j).
$$
用[背景递推 (7)](counter.md#原图镜像平方的上界)，有
$$
 \begin{aligned}
       &\langle Z\rangle\asymp_k1,\qquad
                   \sqrt{G^Z_{ij}}\lesssim_k\varepsilon\quad(i\ne j),\\
       &\left|\sqrt{G^Z_{ii}}-
         \sqrt{\langle Z_iU_iW_i\rangle/\langle Z_i\rangle}\right|
                                      \lesssim_k\varepsilon^2 .    \tag{3}
 \end{aligned}
$$
这里仅用 (1)。两胞时 [远处预测 (2)](../../continuity/prediction.md#结论) 上控两份净一荷配对，额外背景逐对用[四标签根式 (8)](../slow/double.md#从局部读数到全表)加回。因为 $k,m$ 固定，累计误差可逐次用 $O_k(\varepsilon^2)$，放好下一份背景所需的分母正底由同胞比较维持。也允许本胞净一荷在交换过程中选择任一可用候选。

* **同胞中心化。** $k$ 个原胞各取
$$
      D_i=Z_i(U_iW_i-m_i),\qquad
                    m_i=\langle Z_iU_iW_i\rangle/\langle Z_i\rangle .
$$
则
$$
                 \int_E\left|\left\langle\prod_i D_i
                                \right\rangle_q\right|d\Pi
                           \lesssim_k\varepsilon^k .               \tag{4}
$$
由[留侧路径的反射](../slow/half.md#改动一侧的完整路径)，左边至多为原表乘积的镜像范数乘固定常数。在加倍表上对 (3) 用[每组一对的中心化估计 (1)](../slow/center.md#指数小的乘积估计)，得平方至多 $C_k\varepsilon^{2k}$。

* **异胞一正一负。** $2k$ 个原胞分成 $k$ 对不交的有序对 $(i,j)$，每对取
$$
               B_{ij}=Z_i Z_j U_i W_j .
$$
则
$$
                 \int_E\prod_{(i,j)}\langle B_{ij}\rangle_q\,d\Pi
                            \lesssim_k\varepsilon^{2k}.             \tag{5}
$$
在每一张余图中，左侧被积式不超过 $\langle\prod\Re B_{ij}\rangle_q$。确实各均值非负实，指定位置后实部是角度余弦乘振幅的非负幂。给定两块振幅用角度 Ginibre，再用[振幅正关联](../../os/vector/cluster.md#振幅单调差与正链权)。任意乘积仍有非负系数的余弦展开。展开各实部，每项对整对同时取或不取共轭，仍保留每胞一枚净荷。按前述留侧路径估计取反射平方，每胞只有一根额外腿，配成正负对时均为异胞。将所有额外正腿与所有额外负腿任意一一配对，每对作一个槽，由 (3)，$2k$ 个槽的一切响应均为 $O_k(\varepsilon^2)$。在 $\mathcal L$ 中把所有负腿的和作为固定反号源，用[同号 Rayleigh](../traceaxis/direction.md#一条可用的多标签比较)逐个抽取正腿，再保留负腿各一次的项，至多为各正腿行和的乘积。遂得平方至多 $C_k\varepsilon^{4k}$，即 (5)。

## 整体平移和异胞响应

在原正侧将任一上述固定次数测试 $F$ 沿镜面法向移远 $h$ 步，记为 $\tau_h F$。也允许 $F$ 为两胞的 $B_{ij}$。令
$$
       H_q(h)=\langle\tau_h F\rangle_q,\qquad
                   \ell=\lfloor d R^{3a/4}\rfloor .
$$
对任意 $A,M>0$，存在固定阶数 $l$，使除去 $\Pi$ 质量 $O_{A,M}(R^{-M})$ 的留侧历史后，$H_q(h)$ 在整数 $0\le h\le\ell$ 上一致等于某个次数小于 $l$ 的实多项式加 $O(R^{-A})$。确实 $\|F\|_\infty\lesssim R^{C_3}$，$C_3$ 只与总权和次数上界有关。正自伴转移同[只沿一轴消矩 (2)](../slow/half.md#只沿一轴消矩)，故
$$
        \int_E|\Delta^l H_q(h)|\,d\Pi
          \lesssim \|\Delta^l\tau_h F\|_\Theta
          \lesssim_l R^{C_3} L^{-l}.
$$
末步在原态用 $\sup_{0\le t\le1}t^L(1-t)^l\lesssim_l L^{-l}$，再取足够大的周期。$\Delta$ 是向前一格的差分。对至多 $\ell+1$ 个位置求并，离散 Newton 展开余项至多 $\ell^l\sup|\Delta^l H_q|$，取 $l$ 充分大即得断言。这里 $\ell/L\le R^{-a/4}$。

多项式在 $[0,\ell]$ 的最大绝对值与整数网格上的最大绝对值之比至多二，且在长为 $c_l\ell$ 的某个子区间上模至少为最大值的一半。可用在 $[0,1]$ 上固定次数多项式的导数范数界再缩放。故若 $|H_q(0)|\ge R^{-b}$，$0<b<A$ 固定，必有长度至少 $c_l\ell$ 的一段，其上 $|H_q(h)|\ge R^{-b}/4$。

先取 $F=B_{ij}$，两胞相距至少 $2dR^{a/4}$，同时向远侧移动。断言除任意负幂的例外外，
$$
                    \langle B_{ij}\rangle_q\le R^{-a/16}.           \tag{6}
$$
若失败，则按上段取 $b=a/16$，有长为 $c_l\ell$ 的一段满足反向下界。将 $[0,\ell]$ 分为固定多份，在每一份预先安排 $k$ 个位移，使任两份平移本的四个胞之间也相距至少 $dR^{a/4}$。每加入一个位移只须排除 $O_k(dR^{a/4})$ 个整数，故可办到。只需有一份完整落入上述长段。用 (5) 和 Markov，这种情形的质量至多
$$
                         C_{k,l} R^{ka/16}\varepsilon^{2k}.
$$
先按 $M$ 选择 $k$ 即得 (6)。任意多项式个这样的两胞测试可同时适用，只须预先扩大 $M$。尤其可用于下一步按预定网格选出的全部平移和全部前缀组合。在 (6) 内只对**两胞整体**作平移，不在某个给定历史下独立移动两个胞。

## 余图中的同胞中心化

现按 $b=0,\ldots,m$ 依次证明
$$
    \left|\left\langle Z_b\left(U_{b+1}W_{b+1}
           -\frac{\langle Z_{b+1}\rangle}{\langle Z_b\rangle}
                                     \right)\right\rangle_q\right|
                          \le R^{-a/500}                           \tag{7}
$$
在留侧历史上除任意负幂例外成立。此前的各步给 $\langle Z_c\rangle_q\asymp1$ 于 $c\le b$。此项对整体平移的各个位置同时成立，因只有多项式多个位置。$b=0$ 时无需前提。记原图比为 $m_*$。

若 (7) 失败，按上节对本式左侧取绝对值前的测试作整体平移，在固定网格的某一份中选得 $k$ 个平移胞，彼此间距至少 $2dR^{a/4}$。每一胞的绝对偏差都至少为 $R^{-a/500}/4$。在这 $k$ 个胞上，以每一胞的 $Z_b$ 作背景，$\mathcal L_q$ 表合并所有背景并用余图背景均值归一的泛函。令
$$
        h_i=\frac{\langle Z_i U_iW_i\rangle_q}{\langle Z_i\rangle_q},
             \qquad D_i=Z_i(U_iW_i-m_*).
$$
由 (6) 及前缀的同胞正底，在余图上同样应用 (3) 的递推，有
$$
 \begin{aligned}
       &\langle Z\rangle_q\asymp_k1,\qquad
                \mathcal L_q(U_iW_j)\lesssim_k R^{-a/16}
                                                  \quad(i\ne j),\\
       &\left|\sqrt{\mathcal L_q(U_iW_i)}-\sqrt{h_i}\right|
                                                \lesssim_k R^{-a/16}.
 \end{aligned}                                                      \tag{8}
$$
具体地，两胞时先用 (6) 的**未除分母**异胞上界。分母下界从空表逐对恢复，每一步只要求被放入的那一对在本胞有正底。添加无关胞最后一对后任一响应的平方根变化，至多为去掉该对时两项异胞响应乘积的平方根再除以该对自身响应的平方根。因而异胞平方根保持 $O_k(R^{-a/32})$，同胞平方根变化为 $O_k(R^{-a/16})$。此处最终候选 $h_i$ 可以很大或为零，它不作为被放入的背景对。

令 $d_i=1+h_i$，将正腿换成 $U_i/d_i$。归一以后的同胞均值 $\mathcal L_q(U_iW_i)/d_i$ 有界，与 $h_i/d_i$ 的差为 $O_k(R^{-a/16})$。由选取平移胞时的偏差，
$$
      |h_i-m_*|/d_i\gtrsim R^{-a/500} .
$$
确实 $h_i$ 有界时用 $\langle Z_i\rangle_q\lesssim1$，很大时此比有固定正底。在 $\mathcal L_q$ 中对每个因子 $U_i W_i/d_i-m_*/d_i$ 加减自己的归一同胞均值。对展开式中任一非空子表，所取的居中项乘积均值由[中心化乘积 (1)](../slow/center.md#指数小的乘积估计)及 (8) 上控为 $(C_k R^{-a/32})^{\#\text{子表}}$。余下各项是常数。与完全不选居中项的那一项比较，全部非空子表的总误差占比趋零。乘回背景均值与 $\prod d_i$，得到
$$
                \left|\left\langle\prod_i D_i
                                   \right\rangle_q\right|
                                       \gtrsim_k R^{-ka/500}.
$$
按 (4) 和固定网格求并，例外质量至多 $C_{k,l}R^{ka/500}\varepsilon^k$，另加各辅助事件的任意负幂。选 $k$ 充分大就证明了 (7)。乘回各步的原图比并逐项相加，误差为 $O_m(R^{-a/500})$，由此得到 (2)。

## 量词

增加 $k$ 只增加固定常数及开始适用的尺度。原图的 (3)、(4)、(5) 用的是共轭镜像在另一侧的结构，(8) 用的是余图中两胞的非负荷表与有限图交换，不要求余图有反射。若从完整桥上事后选择停止前缀，要求前缀及所用位置全在开负侧，按[最后一步的截断](../slow/energy.md#可任意选择已到达的前缀)放大为留侧的固定端点完整桥即可，前提是所枚举的入步位置、镜面和测试只有多项式多个。若旧路径绕至测试胞的不同侧，或只给固定倍率间隙，这里没有相同结论。
