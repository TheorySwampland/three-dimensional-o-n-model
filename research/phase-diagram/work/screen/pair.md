# 用两枚外腿各自的一阶预测估计余图乘积

研究推导，待复核。这里转回[两项超额](../approach/cleared.md)及[磁点差分](../approach/predict.md)的实际三、四分量余图，参考态 $\pi$ 在各向同性零场，$m_*(\beta_*)=0$。不使用本目录正被动场反设。下面的无条件不等式只留下两个一阶磁预测的范数乘积。其一个充分条件允许壁上平方和损失半次以下的任一固定幂。尚未证明实际余图满足该条件。

## 两个范数

保留 $S,\theta,X=X_R,m=m(R)=\theta X$，对第一臂 $\omega$ 使用[余图换端 (2)](../approach/remainder.md#有限图的式子)的 $d\mu$，质量 $S$，两端 $y,\Sigma$。实际剩余自旋在每处保留剩余长度，$z_i=X_i+\mathrm iY_i$。固定 $\omega$ 后用 $E'$ 表示余图期望。置
$$
    h_x=K'_{xy},\qquad F_x=H'_{a_x\Sigma}(x),\qquad
                            a_x=\mathbf1_{x+Q_R}.
$$
$R$ 大，取 $r$ 为 $R$ 的充分大固定幂，$B$ 再取 $r$ 的充分大固定幂。照[三次标记](../approach/triplet.md#量和尺度)缩小邻域指数，保证 $S\gtrsim B^{20}$，$L>100B$，$u\le B^{-5}$。$R$ 有界时沿用原有的常数档。记
$$
 G=\{x:\operatorname{dist}(x,A_{\rm old})>B,\
                   \max_{i\in x+Q_{10R}}S'_i\le C_* S\}.
$$
用边长在 $[r,2r]$ 的格胞分割周期。只用碰 $G$ 的胞 $D$，取格中心 $o$ 使 $D\subset o+Q_{2r}$，写 $D^+=o+Q_{10r}$，$\Sigma_D=\mathbf1_{(o+Q_{5r})^c}$。对非负窗 $w=y,\Sigma_D$ 定义
$$
     P_D(w)=\left\|E'[X_w\mid S_{o+\partial Q_{3r}}]\right\|_2,
       \qquad \mathcal H_D=\sum_{i\in D^+}h_i .
$$
$S_{o+\partial Q_{3r}}$ 只在本式表示完整真自旋记录。两种端都在壁外。记 $\mathcal F_y(C_*)$ 为[普通行和的超额](../approach/predict.md#只有普通行和的条件)，取同一 $10R$ 邻域。则
$$
 \boxed{\quad
  \mathbf E D_{\rm 路}^2\le C C_* \theta^2 S^2+C\mathcal F_y(C_*)
       + \frac{C R^6}{S X}\int
         \sum_{D:\,D\cap G\ne\varnothing} P_D(y)P_D(\Sigma_D)\,d\mu .
       \quad}                                                       \tag{1}
$$
$D_{\rm 路}$ 是[原文](../approach/cleared.md#两项超额)的步数。特别地，若有任意固定 $\delta>0$ 使
$$
      P_D(y)P_D(\Sigma_D)\le C C_* S\,r^{-\delta}\mathcal H_D       \tag{2}
$$
于以上各胞，或只在求和积分后成立，即得[磁点差分的目标 (1)](../approach/predict.md#只有普通行和的条件)。确实
$\int\sum_D\mathcal H_D\,d\mu\lesssim\int\sum_x h_x\,d\mu
\lesssim\theta S^2$，最后用[两端包络 (1)](../approach/double.md)及[换端 (2)](../approach/remainder.md#有限图的式子)。取 $R^6 r^{-\delta}\lesssim 1\lesssim m$。这里两份预测只读同一张余图，外端一份可以很远，另一份保留所有远位置。

## 两个差分同时留在胞内

用 $A$ 表 $Q_R$ 上均匀概率卷积，$D_0=1-A$。先在参考态 $\pi$。若 $U_x$ 是一致平移的一批实读数，支在 $x+Q_R$，上确界不超过 $M$，则对任意有限实表 $p$，
$$
          E_\pi\left|\sum_x p_x(D_0 U)_x\right|^2
                     \le C M^2 R^3\sum_x p_x^2 .                    \tag{3}
$$
近距 $O(R)$ 的 Gram 项直接求和。设位移 $z$，$n=|z|_\infty\gg R$。对 $a(z)=E_\pi U_0 U_z$，有
$|D_0^2 a(z)|\le C M^2 (R/n)^4$。说明含混合差时的做法。取 $z$ 最大分量为正时间，两端留出长度 $\ge n/2$ 的同一热段。任意位移 $v\in Q_R$ 在中间变成乘子 $e^{-v_0 E+\mathrm i v'\cdot q}$，$E$ 为一步转移的能量，$q$ 为主支切向动量。由[联合谱锥](../../../ising-to-o-n/work/ward/flux/cone.md#联合谱的下界)，$|q|\lesssim E$。对称平均消掉一次项，故
$$
 \left|1-\operatorname{av}_{v\in Q_R}
                e^{-v_0 E+\mathrm i v'\cdot q}\right|
          \le C R^2 E^2 e^{C R E}.
$$
平方后乘热段，取上确界给所需四次幂，左右端向量范数各至多 $M$。各轴的反射与平移条件在 $\pi$ 上成立。也可逐方向用[局部反射差](../approach/smooth.md#局部基)，此处用谱锥以同时保留所有轴。按三维壳求和，由 Schur 上界得 (3)。

在 $p$ 支于 $D$ 时，(3) 对余图成立，常数至多加一倍。由[完整局部比较 (1)](../approach/inside.md)，$o+Q_{3r}$ 边缘总变差可压到 $O(r^{-10})$，因 $B$ 相对 $r$ 的幂可后取。二次式的上确界至多 $C M^2 r^3 \sum p_x^2$。故即使 $p$ 依赖第一臂也可用。以下用 $U_x=X_x$ 及
$$
             U_x=2\operatorname{Re}(z_x^2 \bar z_{a_x}).
$$
第二项 $M\lesssim R^3$。若 $w$ 在 $o+Q_{3r}$ 外，DLR 分隔后可用 $E'[X_w\mid S_{o+\partial Q_{3r}}]$ 代替 $X_w$。由 (3) 及对偶，利用活动转动、共轭对称，
$$
 \begin{split}
       \|D_0 h\|_{\ell^2(D)}&\lesssim R^{3/2}P_D(y),\\
       \|D_0 F^{\rm out}\|_{\ell^2(D)}
                      &\lesssim R^{9/2}P_D(\Sigma_D),                \tag{4}
 \end{split}
$$
其中 $F^{\rm out}_x=H'_{a_x\Sigma_D}(x)$ 用同一个 $\Sigma_D$，它在 $D+Q_R$ 上均如此定义。第一行的实虚合并只付二，第二行的 $E'[U_x X_{\Sigma_D}]$ 正是 $F^{\rm out}_x$。

现在逐点写
$$
         h F=(Ah)F+h(AF)-(Ah)(AF)+(D_0h)(D_0F).                    \tag{5}
$$
这是点乘恒等式，故不需要平移 $G$ 的指示函数。$h,F$ 及其正平均均非负。对任意 $x\in G$，以 $x+Q_{3R}$ 作胞，按[弱腿时间一次矩 (1)](../../../ising-to-o-n/work/non-gaussianity/twoplane/weak.md#任意有限分量原图上一根弱腿的时间矩)的[余图适用范围](../approach/cleared.md#局部夹逼)，得 $(AF)_x\lesssim m C_* S$。对 $(Ah)F$ 先交换求和，$h_z$ 的系数为 $R^{-3}$ 量级乘 $\sum_{x\in G\cap(z+Q_R)} F_x$，该集非空时取其中一点，所有 $x+Q_R$ 均在它的三倍邻域内，同样得系数 $\lesssim m C_* S$。第三项直接舍去。

在最后一项中，$F^{\rm in}=F-F^{\rm out}$ 由本胞的 $O(r^3)$ 个外端和 $O(R^3)$ 个近端组成，故 $|D_0 F^{\rm in}|\lesssim R^3 r^3$，乘 $|D_0h|$ 后求和至多 $C R^3 r^3 \sum_x h_x\lesssim m S\sum_x h_x$。余下对 (4) 用 Cauchy。这样在每份历史下有
$$
       \sum_{x\in G}h_xF_x
          \lesssim m C_* S\sum_x h_x+
             R^6\sum_{D:\,D\cap G\ne\varnothing} P_D(y)P_D(\Sigma_D).
$$
沿[原有乘积项](../approach/predict.md#对乘积求和)乘 $1/(SX)$ 并积分。另一项 $C_*S H'_{ya_x}(x)$ 仍由[六腿积分](../approach/remainder.md#三维实际纯圆周)支付，靠近第一臂部分照[近访](../approach/cleared.md#已走历史碰到大盒)。这证 (1)。

## 一个容许幂损失的检验

假定对 $w=y,\Sigma_D$ 在 $3r\le l\le4r$ 的若干个整数半径有
$$
 \left\|E'[X_w\mid S_{o+\partial Q_l}]\right\|_2^2
         \le C r^{\alpha_w}
                 \sum_{i\in o+\partial Q_l} (K'_{iw})^2,\qquad
                        \alpha_y+\alpha_{\Sigma_D}<1.              \tag{6}
$$
对 $w=y$ 要求半径数至少 $c r$，对 $\Sigma_D$ 只需一个半径。若行和门槛检验的邻域从 $10R$ 改为 $20r$，则 (2) 成立。

为此对 $j\in o+Q_{4r}$，在 $j$ 周围半径 $r$ 至 $2r$ 逐面用[普通切口 (4)](../../../ising-to-o-n/work/continuity/cut.md#切面)。当前图的相同估计用[两根最强空轴的四点](../approach/entropy.md#换色随后截断步数)，按实色展开保留指定链首次出盒，余下有场且实际半径仍在。邻点移动只在未改区，用[同色移动](../approach/triangle.md#沿路长度的二阶矩)或条件符号。由[完整局部比较](../approach/inside.md)及参考态[两块最大相关](../../../ising-to-o-n/work/continuity/maximal.md)，从中心至每张壁的普通二点 $\lesssim r^{-1}$。在这些半径上求平均得
$$
       h_j\lesssim r^{-2}\mathcal H_D,\qquad
       \sum_{j\in o+Q_{4r}}h_j^2\lesssim r^{-2}\mathcal H_D^2 .      \tag{7}
$$
$P_D(w)$ 不大于用 $l$ 的相应二阶范数，由内壁到外壁的 Markov 性及 Jensen。故对 $y$ 平均 (6) 得
$P_D(y)\lesssim r^{-3/2+\alpha_y/2}\mathcal H_D$。对 $\Sigma_D$，由行和门槛和 $|\partial Q_l|\lesssim r^2$ 得
$P_D(\Sigma_D)\lesssim C_* S r^{1+\alpha_{\Sigma_D}/2}$。即得 (2)，$\delta=(1-\alpha_y-\alpha_{\Sigma_D})/2$。若只检验 (2) 而不通过 (6)，无需把行和门槛移到 $r$。

在纯无场铁磁 Ising 上，(6) 的对应式可取 $\alpha_w=0$。按任意顺序逐一给壁号。已读前缀产生任意实场，当前新号从负改正引起外磁均值的半差，由[条件 Bernoulli 比较](../../../ising-to-o-n/work/embedding/association/gate.md#条件-bernoulli-比较)所用的有场比较至多为删去前缀后无场两点对 $w$ 的和。无场格里再补回前缀只增大该值。由鞅增量的正交性即得平方和。实际余图若先给定全部垂直坐标也有这个结论，但平方和内是条件号的二点，去掉条件时不能把二次矩换成平均的平方。这里保留的未证输入是 (2) 或 (6)。
