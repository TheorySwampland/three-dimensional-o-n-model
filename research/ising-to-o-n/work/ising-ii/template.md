# 方形接触与已有直段的左右延伸

本页对[轴向条带率](area.md)上的余项和接触给出没有额外对数损失的版本。假设仍为[热迹和自由内区](thermal.md)。只对格点平移平均，沿两个原坐标方向读数。写 $S(a,b)$ 为横长 $a$、纵高 $b$ 的矩形平移平均熵，$s(b)$ 为每单位横长的条带率，$s_\infty=\sup_b s(b)$。

## 矩形的直线接触

对 $a,b>0$ 令
$$
 C(a,b)=\partial_1^+ S(a,b)-s(b).
$$
由长度方向凹性，$C\ge0$。给定左右两个宽度 $u,v>0$，在一个高 $b$ 的矩形中依次摆放宽 $u,a,v$ 的三段。左右段给定中央段的量子条件互信息恰为
$$
 S(a+u,b)+S(a+v,b)-S(a,b)-S(a+u+v,b)
 \le \min(u,v) C(a,b). \tag{1}
$$
这里和下文的几何信息表达式都在同一格点平移下算完后再平均。固定 $u$，令 $v\to\infty$，上式左端趋于 $S(a+u,b)-S(a,b)-u s(b)$。再除以 $u$ 令 $u\downarrow0$，得到 $C(a,b)$。

固定 $\alpha,\gamma>0$，令
$$
 D_{\alpha,\gamma}(R)=S(\alpha R,\gamma R)-(\alpha+\gamma)R s_\infty .
$$
由[矩形主项](area.md)，$D_{\alpha,\gamma}$ 有统一上界，下界为 $-C_{\alpha,\gamma}(1+\log R)$（$R\ge1$）。非整数边长的平均熵是邻近四个整数边长的双线性插值，所以同样的估计成立，且几乎处处
$$
 \frac d{dR}D_{\alpha,\gamma}
 =\alpha C(\alpha R,\gamma R)+\gamma C(\gamma R,\alpha R)
 -\alpha[s_\infty-s(\gamma R)]-\gamma[s_\infty-s(\alpha R)]. \tag{2}
$$
这在每个紧区间上可直接积分。两项接触非负，两个差都为 $O_{\alpha,\gamma}(1/R)$。故
$$
 \int_1^T C(\alpha R,\gamma R)\,dR\le C'_{\alpha,\gamma}(1+\log T). \tag{3}
$$

特取 $\alpha=\gamma=1$，设 $X(t)=e^t[s_\infty-s(e^t)]$ 和 $Y(t)=e^t C(e^t,e^t)$。则 $X$ 有界、$Y$ 非负，其负时间积分有限，且 $D_{1,1}(e^t)$ 有一致上界和几乎处处的导数 $2[Y(t)-X(t)]$。这是 [Ising II 的对数时间估计](https://github.com/TheoryLandscape/three-dimensional-ising-model-lean/blob/f339630163792719524599b8a05268244be3bf3a/UniqueCFT/Entropy/Loop/Time.lean) 的矩形对应物。边长跨越格距整数时导数可跳，不能据此声称所有时间上可微。

## 中央含完整矩形的任意两翼

设一个有界区域处在高度 $b$ 的横带内，每一水平切片为一个区间，且整个区域恰由下述三部分组成。中央为完整宽 $a$、高 $b$ 的矩形，左翼和右翼各自处在同高、宽至多为 $l$ 和 $r$ 的紧邻矩形中。允许翼的高度小于 $b$，边界按零测约定。对 $v\ge0$，把中央矩形宽改为 $a+v$，两翼分别刚性接在两端。写所得区域的平移平均熵为 $T(v)$。这等价于沿 $x$ 正向扫动原区域 $v$。其两个水平平移的交和并也为同一族中的短形和长形，此处先取平移量小于 $a$ 即够，故 $T$ 凹。两翼包含的格点平均数有界，$T(v)/v\to s(b)$。

对所有 $u,v>0$，左右延伸形成的条件互信息
$$
 T(u)+T(v)-T(0)-T(u+v)
$$
至多为 $\min(l+u,r+v) C(a,b)$。证明时把左右新增部分分别和原翼并入同一端，中央条件只保留完整矩形，链式公式表明条件互信息只会增加。再把两端补满至整个左右矩形，用 (1) 即得。

若要读零延伸处的导数，须注意前式除以 $u$ 后的翼宽损失。先转到**正延伸处**。以 $L(s),R(s)$ 表示只保留左翼或只保留右翼并接上宽 $a+s$ 完整矩形的熵。则
$$
 T(s)=L(s)+R(s)-S(a+s,b)-J(s),
$$
其中 $J(s)$ 为两翼给定完整矩形的条件互信息，$0\le J(0)\le\min(l,r) C(a,b)$。从各自的平端延伸，条件熵单调性给
$$
 L(s)-L(0),\ R(s)-R(0)\ \le S(a+s,b)-S(a,b).
$$
对 $R$ 使用反向平移，不要求两翼互为镜像。代回并用 $J(s)\ge0$，对任意 $u>0$ 得
$$
 0\le T'_+(u)-s(b)
 \le\frac{T(u)-T(0)}u-s(b)
 \le \left(1+\frac{\min(l,r)}u\right) C(a,b). \tag{4}
$$
若有一翼为空，右端的附加比值为零，也可读到 $u=0$。

因此给定 $\alpha,\gamma>0$ 及 $M<\infty$，任何这样的模板族，只要高 $\gamma R$、中央完整宽度至少 $\alpha R$、两翼宽至多 $MR$，可先抽走中央 $\alpha R/2$ 的宽度再在 (4) 取 $u=\alpha R/2$。由 (3)，该族零延伸处的接触积分从 $1$ 到 $T$ 至多为 $C_{\alpha,\gamma,M}(1+\log T)$，对任意可测的随尺度选择也有效。

例如半径 $R$ 的圆盘中心沿 $x$ 移动 $\epsilon R$ 形成的跑道形区域符合要求。再如从圆盘截去顶部和底部两块，只保留 $|y|<\delta R$，$0<\delta<1$ 固定，中央尚有宽 $2R\sqrt{1-\delta^2}$ 的完整矩形，剩下的边界可保持原圆弧。这些常数尚不对 $\epsilon\downarrow0$ 或 $\delta\uparrow1$ 一致，故本页没有给出[圆盘接触](sweep.md)的同阶改进。
