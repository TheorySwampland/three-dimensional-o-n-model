# 用局部平均差的互信息将单点预测提高到所有小于四的矩

**研究推导，待复核。** 用[全格高斯支配](../../../continuity/ergodic.md#一任何平移不变态的高斯支配)和[删块均值的高通报告界](../../replica/high.md#删去块均值的报告)。核心是先对一个频带作单独的高精度测量，再估计整份低精度报告与它的互信息。这样只须传递该频带中可由低精度报告预测的部分。

## 结论

取三维零场最近邻铁磁单位球面 $O(N)$，固定有限 $N\ge3$，在[周期磁化率端点](README.md)的全格态，记 $S_i=\sqrt2\,s_i$。对任意有限区域内总精度矩阵至多 $t I$ 的高斯报告，允许[由全报告模拟的自适应线性试验](../../posterior/prediction.md#有限总精度)。写 $\widehat S_i$ 为给定报告的均值。任取 $1\le p<4$，
$$
   \boxed{\qquad
        \sup_i\|\widehat S_i\|_{L^p}\le C_p t^{1/4},
                         \qquad 0<t\le1 .
            \qquad}                                                 \tag{1}
$$
无需 W、二荷纪录或牛顿振幅。这里加强了[单点预测高矩](../../replica/local.md#结论)中小于三的范围。下文 $V$ 表一座大立方盒内的点数，盒长至少 $C t^{-1/2}$。

## 与另一个信号的互信息

在大盒用全轴报告 $O(s)=s S+W(s)$，$W$ 为独立标准布朗运动，$S$ 合并盒内全部坐标。另给出 $Z$，它给定 $S$ 后与噪声独立。若 $I(S;Z)$ 有限，则
$$
 \boxed{\displaystyle
     I(Z;O(t))\le C\left[V t^{3/2}
                      + t V^{2/3}I(S;Z)^{1/3}\right] .}             \tag{2}
$$
令 $m_s^Z=\mathbb E[S\mid Z,O(s)]$。有
$$
             I(Z;O(t))\le \tfrac12\int_0^t\mathbb E\|m_s^Z\|^2 ds .
$$
确实，给定 $Z$ 后报告相对纯噪声的熵取均值正是右侧。用给定 $Z$ 的信号先验作高斯似然积分，取对数用 Itô 即得，见[创新公式](../../replica/noise.md#补足间隙时的高阶估计)。左边只须从该值扣除不带 $Z$ 的报告相对熵。

取 $1\le l\lesssim t^{-1/2}$，按边长在 $l$ 的固定倍数内的立方体或长方体分块，$P_l$ 取各块平均，$Q_l=I-P_l$。低频由 Jensen 与三维格林核行和上界给
$$
                  \mathbb E\|P_l m_s^Z\|^2\le C V/l .
$$
高频增加一份独立读数 $V'= \sqrt u Q_l S+\xi$，$u=c_0 l^{-2}$，噪声在高频空间取标准高斯，独立于所有旧变量。由[双高通熵界 (2)](../../replica/local.md#从两种精度得到单点高矩)，
$$
       D(\mathcal L(O(s),V')\Vert\gamma_s\otimes\gamma)
                 \le C V(t^{3/2}+u^2 l) .
$$
$\gamma_s$ 为时刻 $s$ 的纯噪声律，先取 $O(t)$ 再降精度到 $s$ 即可。不需对给定 $Z$ 的自旋假设高斯支配。因 $V'$ 给定 $S$ 后独立于 $Z,O(s)$，有
$$
 \begin{aligned}
   \tfrac u2\,\mathbb E\|Q_l m_s^Z\|^2
      &\le \mathbb E D(\mathcal L(V'\mid Z,O(s))\Vert\gamma)\\
      &\le C V(t^{3/2}+u^2 l)+I(Z;V'\mid O(s))\\
      &\le C V(t^{3/2}+u^2 l)+I(S;Z).
 \end{aligned}
$$
首步用均值平方的熵下界，末步用数据处理。故互信息至多
$C t\{V/l+l^2 I(S;Z)\}$。取 $l$ 与 $\min(t^{-1/2},(V/I(S;Z))^{1/3})$ 同阶。若后一数小于一，直接用 $\|S\|^2=2V$；若 $t$ 有固定正下界也如此。证明 (2)。

## 只用差分的可预测部分

设 $F$ 是有 $m$ 行的确定矩阵，$U=FS$ 满足
$\mathbb E e^{v^\top U}\le e^{C\|v\|^2}$。取独立标准高斯 $\xi$，令 $Z=U+\xi$。有 $I(S;Z)\le\mathbb E\|U\|^2/2\le C m$，且 $Z$ 仍有统一的线性次高斯界。给定 $O(t)$ 后的 $Z$ 均值即为 $\widehat U$。用任意线性测试估计条件律相对 $Z$ 边缘的熵再对线性系数优化，
$$
             c\mathbb E\|\widehat U\|^2\le I(Z;O(t))
                    \le C[V t^{3/2}+t V^{2/3}m^{1/3}].             \tag{3}
$$

大盒用二进嵌套铺块。对每块从边长 $l$ 到 $2l$ 的均值差空间作实正交归一，各基向量支撑在父块且在父块上和为零。用这些基向量作行，再除以 $l$，全部实色分别计算。由[逐块零和的红外支配](../../replica/high.md#删去块均值的报告)，满足 (3) 的假设。因 $m\lesssim V/l^3$，当 $l\le t^{-1/2}$ 时，
$$
    V^{-1}\mathbb E\|(P_l-P_{2l})\widehat S\|^2\le C t l .
$$
将从 $1$ 到二进 $L\le t^{-1/2}$ 的各差分按正交性相加，得
$$
          \boxed{\qquad V^{-1}\mathbb E\|Q_L\widehat S\|^2\le C t L .
             \qquad}                                                  \tag{4}
$$
此步把[原估计 (3)](../../replica/local.md#从两种精度得到单点高矩)的 $t^{3/4}\sqrt L$ 改成 $tL$。

取 $1\ll a\le C t^{-1/4}$，固定 $\epsilon>0$ 小，$L$ 取与 $t^{-1/2}a^{-2+\epsilon}$ 同阶的二进数。低频 $(P_L\widehat S)_i$ 由块平均的红外支配及 Jensen 有 $C e^{-c a^\epsilon}$ 的 $a t^{1/4}$ 尾。高频用 (4)，故
$$
    \frac1V\sum_i\Pr(|\widehat S_i|>2a t^{1/4})
             \le C e^{-c a^\epsilon}+C a^{-4+\epsilon}.
$$
更大的 $a$ 用有界性。先按 $p<4$ 选 $\epsilon$ 再积分，给出 (1) 的位置平均。大盒可任取足够大的二进盒。将原报告和所需点一同平移，使原试验包含在大盒内，可用至少固定比例的位置。由全报告模拟及 Jensen 放大到该盒全报告，再平均即得逐点 (1)。

这里不能按已见报告再选少数大的差分行代入 (3)。那样的选择本身携带关于观测噪声的信息，尤其当所测差分信号小于本身的一个标准差时，不能用该信号幅度的平方吸收选择费用。
