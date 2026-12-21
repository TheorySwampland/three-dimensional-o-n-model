# 切向分带把接近二的确定时刻概率提到二次负幂

取[收缩壳的响应阈值](threshold.md)中全部前提、$H,\Gamma_R,r,v=H^{-\alpha},a,\kappa$。不需要高斯反设。对该文同一个壳上的全部报告，记
$$
           B_R(H,v)=H^{5/2}v^{7/4}+H^2 v\log(2R).
$$
有确定的 $a\le s_R\le H$，使
$$
   \boxed{\qquad
      \Pr\{s_R\|C_{s_R}\|_{\rm op}>\kappa\}
                    \ge c_\kappa\,(a/H)^\kappa /B_R(H,v).
           \qquad}                                                   \tag{1}
$$
$C_s$ 是该壳内原始自旋表除以 $\sqrt{X_R}$ 后的后验协方差，原始精度为 $s/X_R$。可同时限制真实外场的上确界，如该文 (2) 后所述。

特别当 $\log\Gamma_R=o(\log H)$，取 $\alpha$ 缓慢上升到 $2/3$，此时 $B_R(H,v)\le H^{4/3+o(1)}$，故
$$
 \boxed{\qquad
      \Pr\{s_R\|C_{s_R}\|_{\rm op}\ge2-o(1)\}
                                    \ge H^{-2-o(1)}.
       \qquad}                                                      \tag{2}
$$
实际 $s_R$ 位于 $H^{2/3-o(1)}$ 和 $H$ 之间。若改为固定阈值 $1<\kappa<2$，概率至少 $H^{-(4+\kappa)/3-o(1)}$。此前[同一壳的时间积分](threshold.md#结论)仍给更大的概率，(2) 的时刻无需依据报告选择。

## 在长方向上分带

对包含于固定个数宽度至多 $C v$ 的坐标薄层之并的任意观测集，沿用[参考纯噪声的精度凸性](renyi.md)。先把各点分配给各自一层，将该层精度乘以固定的层数，末尾对这些幂积分取平均。现在只看一个宽度至多 $Cv$ 的薄层，法向取第一坐标。在**第二坐标**方向分成连续带，带宽按宏观尺度取
$$
                       l\asymp c_1/(H\sqrt v).
$$
这里 $H\le cR$，$c_1$ 充分小，$c$ 更小，按格层数取整不影响比较。每次只保留奇数或偶数带并将精度加倍，总带数为 $O(1/l)$。先证明弱报告幂估计所需的单带界。

对于固定的第二坐标，另外两个坐标只占宽度 $O(v)$ 的长条。因归一化核由 $\max(|x-y|_\infty,1/R)^{-3/2}$ 的常数倍控制，宏观二维行和至多为 $C\sqrt v$。事实上在 $r\le v$ 的倍增壳用面积 $O(r^2)$，在 $r>v$ 的壳用 $O(vr)$。$v\ge 1/R$ 足以包括对角格点。因此单带与其镜像的点积核 $G_*$ 有
$$
        \|G_*/X_R\|_{\rm op}\le C l \sqrt v .
$$
令 $J$ 为两侧互换，反射面取在宽度至少 $c l$ 的前一间隙处。单带及镜像占 $O(vl R^3)$ 个格点，故
$$
       \frac{\operatorname{tr}(G_* J)}{X_R}
                     \le C v l^{-1/2},\qquad
       \frac{\operatorname{tr}(G_*^2)}{X_R^2}
                     \le C v l\log(2R).
$$
由 $c_1$ 的选择，在总精度 $2H$ 及各步骤的固定放大后仍能用[反射二次矩行列式 (5)–(6)](renyi.md#单带的条件二次矩)。每带对数费用至多为
$$
                         C(Hv l^{-1/2}+H^2 v l\log(2R)).
$$
因此全报告在 $2H$ 的纯噪声似然 $F_{2H}$ 满足
$$
       \log\mathbb E F_{2H}^{\epsilon}
             \le C\epsilon (Hv l^{-3/2}+H^2 v\log(2R))
             \le C'\epsilon B_R(H,v),\qquad \epsilon=c_2 l .
$$
这里期望在真实报告下，按[保留带乘积](renyi.md#按保留带相乘)使用 Hölder 即可。推导没有使用壳的各片是否连续。

## 代入方差损失

按[历史最大值 (1)](tail.md#历史极大值)，对所有 $x\ge0$ 有
$$
   \Pr\left\{\sup_{s\le H} H\|C_s\|_{\rm op}>
                 C\big(B_R(H,v)+H\sqrt v\, x\big)\right\}\le2e^{-x}.
$$
因为 $\alpha<2/3$，$H\sqrt v\log H\lesssim B_R(H,v)$。取 $x=20\log H$ 并积分余尾，在[确定时刻的加权积分](strip.md#两种时间)中将 $vH^{5/2}$ 换成 $B_R(H,v)$，再用[逆厚度低端的两端方差比较](threshold.md#证明及低端比较)即得 (1)。令 $\kappa\uparrow2$ 时需同步依照该文 (1) 选取 $\alpha$，每次先固定再取极限，得到 (2)。
