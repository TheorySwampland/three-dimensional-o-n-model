# 双线消去后改用真实平移不变的标签

**研究推导，待复核。** 接[双线核 (1)–(2)](pair-kernel.md#核与长度结论)，$\mu>1$，时间和空间暂时都在有限粗环面。原高斯坐标 $\mathcal E,\mathcal O$ 含均值、移除修正源以及可选的局部偶探针。实际的奇标签为末层键主角除以 $E_0$，偶标签为末层实模长减 $d/E_0$。这两个量在[原来的完整积分](neutral.md#在不改分母时加入任意标记)里按所有粗平移平稳。辅助高斯的均值导数未必有此性质。

## 要保持的费用

对每个偶端 $X$ 取 $r(X)=0$，对一对奇端 $X=(i,j)$ 取格距 $r(X)=\operatorname{dist}(i,j)$，写
$$
                     w(X)=\exp[-\alpha d r(X)] .
$$
存在小的 $\alpha,\xi'>0$，使下面真实标签版的核 $B^{\rm a}$ 可写成
$$
                        B^{\rm a}=w\,\widetilde B\,w ,
$$
且 $\widetilde B$ 在行列和中允许费用
$$
       \exp\big\{(2+\xi')d\,|\bar f(X)-\bar f(Y)|\big\}
                        \quad(f\ \text{任意 }1\text{-Lipschitz}).   \tag{1}
$$
可在每项取上确界。基本块的行列和按原来的[电荷阶数](pair-kernel.md#系数阶数)
$$
              \begin{pmatrix}O(e^2)&O(e)\\O(e)&O(e^2)\end{pmatrix},
                                                                    \tag{2}
$$
附加探针的界只要每个固定层和模板有限。还可在 (1) 中加上一份固定小的全部坐标直径指数，减小 $\alpha,\xi'$ 即可，因中心间距离与两份 $r$ 足够控制直径。$f$ 在此取到某一指定端坐标的距离可见后一句。

## 两次线性变换

对每个符号取 $T_\pm=(I,H_\pm)$，作用在均值槽和实际标签减高斯标签的源槽上，$H_\pm=C_\pm^{-1}$。在额外探针上另直和 $I$。在缩小后的实际槽空间中用 $Q_\pm^{\rm a}$，它在实际基本标签上为 $C_\pm$，在探针上为零。由[均值平移](proca.md#两种数据必须分开)，把 $K$ 的每个导数槽先作用上述 $T_\pm$，再按[双线核定义 (1)](pair-kernel.md#核与长度结论)以 $Q_\pm^{\rm a}$ 计算，得到的就是本页 $B^{\rm a}$。例如奇块
$$
                D^{\rm a}=C_-+C_-\,T_-G T_-^\mathsf T C_-
                      =(H_--P_-)^{-1}
$$
为实际键的中心协方差。三、四次导数中无自由高斯加项。偶基本块上的二次导数去掉了自由项 $C_+$，之后乘两端 $H_+$；同理奇块去掉 $C_-$。因此在没有探针时全部矩阵都平移不变。任一探针与一份或两份基本标签的配对也仍平移不变，因为[强制闭整数轨道的换元](neutral.md#在不改分母时加入任意标记)不改标签及其任意乘积。只在两个探针局部支撑相交时，需要把有限距离的误差加到探针对角大块上。该块不进入任何内部连线，故改成真实配对只会给 $B^{\rm a}$ 同一项加有限距离修正。

要证 (1)，先不缩小槽空间，将 $Q_\pm$ 改成
$$
       Q_\pm'=T_\pm^\mathsf T Q_\pm^{\rm a}T_\pm=Q_\pm+R_\pm,
       \qquad R_\pm=\begin{pmatrix}0&I\\I&H_\pm\end{pmatrix}
$$
并在探针部分补零。此后只需将新核 $B'$ 左右各乘 $\operatorname{diag}(T_+,T_-^{\otimes2})$ 及其转置，直接将矩阵乘积中的 $T_\pm$ 移到相邻的 $Q_\pm^{\rm a}$ 即得。末步保持 (1)，因为 $H_\pm$ 都有[先于 $d$ 的正指数](neutral.md#偶源的图)，可支付 (1) 及 $w$ 的换位。

## 检查只出现一条慢线的差额

沿用双线核的 $J,\Pi,D,A,U$。写 $R=R_-$，
$$
       L=(I+\Pi R)^{-1},\qquad
       S=(I+R\Pi)^{-1} R,\qquad
                    \mathcal L=\operatorname{diag}(I,L^{\otimes2}).
$$
只将 $Q_\pm$ 换成 $Q'_\pm$，其它 $K$ 导数不动。由定义
$$
 \begin{split}
       J'&=L J,\qquad A'=\mathcal L A\mathcal L^\mathsf T,\\
       L^\mathsf T D'L&=D+S,\qquad
       \Delta U=\mathcal L^\mathsf T U'\mathcal L-U
             =\operatorname{diag}\big(R_+,(D+S)^{\otimes2}
                                               -D^{\otimes2}\big),\\
       B'&=\mathcal L B(I+\Delta U B)^{-1}\mathcal L^\mathsf T .
 \end{split}                                                       \tag{3}
$$
中间恒等式由 $D'L=(Q+R)(I+GQ)$ 和 $\Pi D=GQ$ 得到，最后一式先将 $\mathcal L$ 传入 $U'$，再用 $B=A(I+UA)^{-1}$。这里保持 $D$ 的原两条慢线项恰好相消。

$\Pi$ 由[单桥界 (3)](graph.md#设定与结论)有至少 $(1+\zeta)d$ 的率，$\zeta>0$ 固定，$L,S$ 同样；$D$ 有任意预定的 $(1-\varepsilon)d$ 率。$\varepsilon>0$ 可取很小，$\ell$ 门槛可相应增加。先取 $\alpha$ 小于[原直径余量](pair-kernel.md#核与长度结论)及 $\zeta/20$，再取 $\varepsilon,\xi'$ 充分小于 $\alpha$。$w^{-1}B w^{-1}$ 已有 (1) 行列和。$w^{-1}\mathcal L w$ 及其相应转置也有此界，因为两个槽各自的位移只付 $(1+\xi'/2+\alpha)d$ 倍距离。

为在最后一式按 Neumann 级数求和，只须估计 $w\Delta U w$。考虑 $D(i,k)S(j,l)$，令 $u=\operatorname{dist}(i,k),v=\operatorname{dist}(j,l)$。有
$$
       u\le v+\operatorname{dist}(i,j)+\operatorname{dist}(k,l).
$$
(1) 只需支付 $(1+\xi'/2)d(u+v)$，两边的 $w$ 吸收 $\alpha d(u-v)$。因此 $D$ 至多支付 $(1+\xi'/2-\alpha)d u$，$S$ 至多支付 $(1+\xi'/2+\alpha)d v$，两者均留正余量。另两项 $S\otimes D,S\otimes S$ 一样。利用 (1) 在矩阵乘积下的三角不等式，得 (3) 所需行列和。由 (2) 的块大小，插入一份有界 $\Delta U$ 仍保持各块阶数。先在不含探针的基本块上取逆，探针不参与 $\Delta U$，故无须随探针改变门槛。至此证明本页结论。

## 真实偶探针的共同分母

以下省略基本块的上标 $\rm a$，$D$ 改为实际键协方差，$\mathcal P$ 为实际键的对称平方。按偶基本站、双键、额外偶探针次序写 $\widetilde B$。在实动量，置
$$
             W=w D^{\otimes2} w,\qquad
       F=\begin{pmatrix}
           H_+-\widetilde B_{++}&-\widetilde B_{+\mathcal P}\\
           - W\widetilde B_{\mathcal P+}&
                                 I-W\widetilde B_{\mathcal P\mathcal P}
          \end{pmatrix}.                                           \tag{4}
$$
对任意两份局部探针 $O,O'$，在固定层热力学极限中有
$$
 \Sigma_{OO'}=\widetilde B_{OO'}
  +\begin{pmatrix}\widetilde B_{O+}&\widetilde B_{O\mathcal P}\end{pmatrix}
        F^{-1}
        \begin{pmatrix}\widetilde B_{+O'}\\
                                      W\widetilde B_{\mathcal P O'}
        \end{pmatrix}.                                             \tag{5}
$$
确实 $A_{OO'}$ 就是探针中心协方差，按 $A=B+B U A$ 解内部两块，单站部分先左乘 $H_+$ 即得。该代数也在有限环面成立，$W$ 的 $w$ 仅在双槽。这里没有把每份外部读数都分解为两枚真流。可取[任意固定层的局部中性函数及其镜像](neutral.md#在不改分母时加入任意标记)。逐层极限时可先在 (1) 留正余量，逐坐标取基本块和有限组外部块极限；实动量的逆由 $C_+$、$D$ 有界与 (2) 保证。后续探针的选择不改变基本块。

考虑共同平移的 Fourier 变数 $(k,\theta)$，$k$ 是两个粗空间频率，$\theta$ 为粗时间频率。对双槽保留相对坐标 $r=i-j\in\mathbb Z^3$，频率相位用平均坐标 $(i+j)/2$，例如读
$$
          e^{i (k,\theta)\cdot(i+j)/2}u(i-j)
$$
的广义平面波。对固定 $r$ 其中心可以是半格，这只是固定相位，实频率下为酉表示，交换两个槽对应 $r\mapsto-r$ 和分量互换。单站仍用普通平面波。取 $f$ 为时间坐标，(1) 允许 $\widetilde B$ 在 $|\operatorname{Im}\theta|<(2+\xi')d$ 的解析延拓，且可再留相对坐标的指数率，按分量的绝对和即给算子范数。热力学核的时间坐标虽无界，可先在每个固定有限集用对应的 $1$-Lipschitz 实函数延拓到充分大环面，如取 $\min_i(f(i)+\operatorname{dist}(i,\cdot))$。取极限即得该方向的费用。在稍小条带内，基本块各细分量任一坐标聚点的符号也按算子范数局部一致收敛。对 $W$ 要用**实际**奇协方差的极点位置，不能从以上价格直接把它延拓越过两倍真实质量。
