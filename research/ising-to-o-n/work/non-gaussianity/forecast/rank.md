# 用两根横色把集中窗送到同一个向量

**研究推导，待复核。** 本页是连续核引理，应用在[零漂移的第一处近场](touch.md#结论)。在一列向内递减且互离的环带上，把一根横色缓慢转到另一根的反方向，总的模长损失可以任意小。若在指定位置先转小角，那里有一阶变化，而全段的模长损失仍从二阶开始。

## 假设和结论

$G$ 是三维非零正 Yukawa 混合，局部可积，离零连续。$G(0+)=\infty$。令 $B$ 为一个对称半正定的局部有限正测度核，$v_f$ 是 $B$ 的 Hilbert 空间中对应于实连续紧支窗 $f$ 的向量，
$$
                       \langle v_f,v_h\rangle=B(f,h).
$$
假设对任意非负连续紧支 $f,h$，任意逐点实对称半正定的连续紧支二阶矩阵场 $Q$，有
$$
 \boxed{\quad B\big(f,\, h+[(I+QG)^{-1}(0,h)^\top]_1\big)\ge0 .
       \quad}                                                        \tag{1}
$$
第二项只读两根横色的第一根。也假设把横色输入 $(0,h)$ 换成 $(h,0)$ 时仍成立。这是[同一报告的两列 (4)](touch.md#结论)的特例，一列纯时间，另一列为时间加一根等长横色。只须一张实报告。

固定一点 $z$。有一个只依赖 $B,z$ 的向量 $V_z$，满足对任意序列
$$
     a_j\ge0,\quad \operatorname{supp}a_j\subset B_{s_j}(z),
       \qquad s_j\to0,\qquad G a_j(z)=1,\quad
                  \sup_j\|G a_j\|_\infty<\infty
$$
都有
$$
             \boxed{\qquad  \|v_{a_j}-V_z\|\longrightarrow0 .\qquad} \tag{2}
$$
例如可用归一球窗，不要求在各 $s_j$ 上有幂次增长。另对所有 $f,h\ge0$，
$$
    B(f,h)\ge (G h)(z)\langle v_f,V_z\rangle
                    \ge \|V_z\|^2 (G f)(z)(G h)(z) .                 \tag{3}
$$
在 $B=\mu_z$ 时，$c_z=\|V_z\|^2>0$，由[接触下界 (2)](touch.md#结论)。特别对第一处缩窗后回到球心的一列内尺度，若 $q(s)G(s\,\cdot)\to G_*$ 在穿孔空间局部一致并有局部一致可积性，则
$$
 \boxed{\quad
 \lim_{s\to0} \mu_z\left(\frac{f((\,\cdot-z)/s)}{p(s)},
                         \frac{h((\,\cdot-z)/s)}{p(s)}\right)
            = c_z (G_* f)(0)(G_* h)(0).
       \quad}                                                        \tag{4}
$$
这里 $p(s)=\int_{B_s}G,\ q(s)=s^3/p(s)$，$f,h$ 连续紧支，可带号。按共同平移，$B=\mu_z$ 时 $c_z$ 不随 $z$ 变化。还可把两腿放在各自的内尺度，只需在 (4) 右边各用相应的核。(4) 先缩去一对，再去读另外两根靠近它的磁腿，未将三个极限合并为一次缩放。

## 单行作用与逐层传入

先用 $(h,0)$ 的输入，按[一根横色 (5)](touch.md#结论)的同一选择，对 $h\ge0$ 和固定非负非零窗 $c$ 有
$$
              B(f,h)\le
               2\left(\sup_{\operatorname{supp}h}\frac{Gh}{Gc}\right)
                  B(f,c)\qquad(f\ge0).
$$
故在每个固定紧集内，$\|v_h\|\lesssim\|G h\|_\infty$ 对非负 $h$ 成立。在 (2) 的证明中，可先让每个 $a_j$ 的支撑都不含 $z$。逐窗切掉足够小的球，重新归一，向量改动可使至多 $1/j$，因为每个固定有界窗落在小球内的部分，其磁势一致趋零。归一球的光滑窗本身确实可取，例如在 $B_s$ 上为一、支在 $B_{2s}$、值在 $[0,1]$，用径向递减得到两处势的比较。

给定有限列这样的窗 $a_i$，按由外向内的顺序放置，另取非负输入 $h$，$Gh(z)=1$。下文先固定 $h$，再依次选尽量靠内的 $a_1,\ldots,a_m$。所需极限性质只有
$$
 \begin{aligned}
       Gh&\longrightarrow1&&\text{在每份支撑上},\\
       G a_i&\longrightarrow1&&\text{在 }a_l\text{ 支撑上，若 }i<l,\\
       G a_l&\longrightarrow0&&\text{在 }a_i\text{ 支撑上，若 }i<l .
 \end{aligned}                                                      \tag{5}
$$
前两项来自固定外窗势的连续性。末项因 $\int a_l\le1/G(s_l)\to0$，外窗支撑避开 $z$。可使每一误差在整张有限表上一致任意小，所用支撑互离。$h$ 的支撑可含 $z$。

在每层取横色平面上的单位法向 $\rho_i$。固定小的 $\alpha>0$，$\alpha\sup\|Ga_i\|_\infty\le1/4$，放报告
$$
             Q=\sum_i\frac{\alpha a_i}{1-\alpha G a_i}
                                      \rho_i\rho_i^\top.
$$
对 $w_0=(0,1)^\top$，递推
$$
           w_i=w_{i-1}-\alpha\rho_i\rho_i^\top w_{i-1},
                    \qquad d_i=(w_i-w_{i-1})_1 .
$$
记 $T=(I+QG)^{-1}$。当 (5) 的误差趋零，
$$
        [(T(w_0 h))]_1=\sum_i (d_i+o(1)) a_i .                      \tag{6}
$$
每个 $o(1)$ 容许随位置变化，一致趋零。确实把输出写作 $w_0 h+\sum_i a_i u_i\rho_i$。在 $a_i$ 的支撑上解
$$
   u_i=-\frac{\alpha}{1-\alpha G a_i}\rho_i^\top
                    \left(w_0 Gh+\sum_l G(a_l u_l)\rho_l\right).
$$
同层的算子范数至多 $1/3$，逆有统一上界。来自外层的项有界，来自内层的项由 (5) 在一致范数趋零。有限下三角块的逆有界，故整表的逆也有界。代入常数 $u_i=-\alpha\rho_i^\top w_{i-1}$，余项由 (5) 趋零，同层的 $G a_i$ 与分母恰好配平。这证明 (6)。由 (1) 和测度非负，
$$
               0\le B(f,h)+\sum_i d_i B(f,a_i)+o(1)               \tag{7}
$$
只要 $f\ge0$ 且 $\|v_f\|$ 有界。误差估计用 $|B(f,a_i)|\le\|v_f\|\|v_{a_i}\|$，不要求 $f$ 的一致范数有界。

## 一次较小的转角和一列更小的转角

每一步的 $w\mapsto w-\alpha\rho\rho^\top w$ 能把非零向量的方向转过任意小的带号角 $\theta$，同时模长比例为 $1+O_\alpha(\theta^2)$。确实让 $\rho$ 从 $w$ 的垂直方向起转，输出方向在零角的导数模为 $\alpha$，而模长平方为 $|w|^2-\alpha(2-\alpha)(\rho^\top w)^2$。所以用 $m$ 步转过固定有界总角度，可令末向量的长度与起始长度相差 $O_\alpha(1/m)$ 倍。以下总在固定步数下先使用 (7)。

对 (2) 中的任一序列，取子列 $v_{a_j}\rightharpoonup V$，同时 $\|v_{a_j}\|^2\to L$。先对固定 $f,h\ge0$ 使用其中 $m$ 份窗，转到 $(-1,0)$ 方向。依次往内取窗，每一份对固定 $f$ 的配对都可任意接近 $\langle v_f,V\rangle$。由 (7)，$\sum d_i=-1+O_\alpha(1/m)$，再送 $m\to\infty$ 即得
$$
                    B(f,h)\ge (G h)(z)\langle v_f,V\rangle,
$$
其中已经恢复 $h$ 的任意单位。将 $f$ 也取为一列 $a_j$ 送入，得到
$\langle v_h,V\rangle\ge (G h)(z)\|V\|^2$。若另一序列有弱极限 $V'$，则 $\langle V',V\rangle\ge\|V\|^2$，交换亦然，故 $V=V'$。这一定义就是 $V_z$。

还要证明没有损失模长。令输入 $h$ 先取该子列中的一份外窗，指定更内一份 $a_i$ 作为第一张报告窗，同时在 (7) 中取 $f=a_i$。第一步只把 $w_0$ 朝 $(-1,0)$ 转过一个固定小角 $\epsilon>0$，所以 $d_1=-\epsilon+O_\alpha(\epsilon^2)$。再用 $m$ 步完成剩余的转角。总增量为
$$
                 \sum_{l=1}^{m+1} d_l
                      =-1+O_\alpha(\epsilon^2+1/m).
$$
对已定的 $h,a_i$，余下的窗在共同子列中依次往内选。它们同 $a_i$ 的配对都任意接近 $\langle v_{a_i},V_z\rangle$。保持 $h$ 固定，送 $i\to\infty$，最后才让 $h$ 沿原子列缩小。于是首个未改动的 $B(a_i,h)$ 和所有第二步起的配对均趋于 $\|V_z\|^2$，只有第一步读到 $L$。代入 (7)，得到
$$
         0\le -\epsilon(L-\|V_z\|^2)+O_\alpha(\epsilon^2+1/m).
$$
先送 $m\to\infty$，再除以 $\epsilon$ 送 $\epsilon\downarrow0$，得 $L\le\|V_z\|^2$。另一向由弱收敛自动成立。这证明 (2)、(3)。对 (4) 的非负非零窗，势在 $z$ 处趋于 $(G_* f)(0)>0$，全局上界只用 $p(C s)/p(s)\lesssim_C1$。各自除以在 $z$ 处的势后用 (2)。带号窗再作线性分解。

## 同时选有限多点

对任何互异 $z_1,\ldots,z_k$，还有
$$
              B(f,h)\ge\sum_{i=1}^k
                  (Gh)(z_i)\,\langle v_f,V_{z_i}\rangle
              \ge \sum_{i=1}^k
                   \|V_{z_i}\|^2 (Gf)(z_i)(Gh)(z_i)
                     \qquad(f,h\ge0).                               \tag{8}
$$
只须在每处放前述整列转角，初值为 $(0,(Gh)(z_i))$。不同点组的交叉作用一致趋零，因为各窗的一次质量趋零且有固定距离；在 (6) 的有限下三角计算中这只增加趋零的项。逐组取限，得到首式，次式用 (3)。因固定非零紧支正窗的磁势在每个紧集上有正底，故 $\sum_z\|V_z\|^2$ 在局部有限，非零向量所在位置至多可数。这里没有从任意的 (1) 推出 $B$ 全由这些点产生。
