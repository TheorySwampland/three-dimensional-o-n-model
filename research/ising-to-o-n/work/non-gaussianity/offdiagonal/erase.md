# 给横向平面删圈后的势核集中

**研究推导，待复核。** 取[宽纪录有场桥](splice.md)的 $N\ge3$、W、$tX_f$ 及共同极限。$X,Y,Z$ 带 $\sqrt2$。对固定光滑非负紧支 $v$，记 $v_R(x)=v(x/R)/m_R$，以[两轴删圈](../twoplane/tilt.md#同时给第一块加势)由 $q=1$ 走到势 $v_R$，作用在 $Y,Z$ 平面，保留 $X$ 和实场。给定删量后记新半径平方为 $p$。新物理图有指数
$$
          tX_f-\frac12\sum_i v_R(i)(Y_i^2+Z_i^2).
$$
记其期望为 $\langle\ \rangle_{p,v,t}$，$\mathcal P$ 表含实场的真空删圈律，亦即[删量核 (2)](../twoplane/tilt.md#历史的正核)的两份配分同时加入 $tX_f$。确实该场在未改动的坐标内，Laplace 变换中乘上相同的因子，原卷积恒等式不变。

对 $0\le g,h\le C f$ 的固定光滑窗和任意有限 $r\ge1$，
$$
  \boxed{\qquad
        \lim_{t\to\infty}\limsup_R
          \big\|\langle Y_gY_h\rangle_{p,v,t}
                         -\langle g,G_v h\rangle\big\|_{r,\mathcal P}=0 ,
      \qquad
       G_v=G-\alpha G\sqrt v\,(I+\alpha\sqrt v G\sqrt v)^{-1}\sqrt v G .
      \qquad}                                                       \tag{1}
$$
这里 $G_v$ 只在固定紧支上用。旧势是从零开始一次加到确定性的 $v_R$，结论针对真空删圈律，不含额外弱端偏置。

## 任意固定条有场桥的边缘

令 $\Pi_{l,t}$ 为[未删圈多桥测度](../polar/batch.md)，$l\ge1$ 固定。对 $A_i(g)$ 用[端点窗权](separate.md#只取各变量至多一次的系数)。先有
$$
    \lim_{t\to\infty}\limsup_R
    \left|\int\prod_{i=1}^l A_i(g)e^{-L_i(v)}\,d\Pi_{l,t}
                                  -\langle g,G_v g\rangle^l\right|=0 .
                                                                    \tag{2}
$$
在 $K\to\infty$ 的多桥极限中，对前 $l$ 个互异编号，这由[经验时间 (1)](extract.md#经验时间)和可交换性得到。先取各个 $L_i$ 的固定次幂，平均不放回与有放回只差重复编号项，由[实际时间高矩](separate.md#真实时间的高阶界)至多 $C_l/K$。经验平均的乘积按 Hölder 取积。得到的联合矩为各边缘链矩的乘积。各边缘的 $n$ 阶矩至多 $n! C^{n+1}$，所以有正指数矩，从而确定非负联合律，给出 (2) 中的 Laplace 值，见[单桥势核](../polar/field.md#从实际矩到势核)。该论证同样适用于每个固定阶数上趋近上极限的对角列。

将 $K$ 条投影至前 $l$ 条，相对 $\Pi_{l,t}$ 的密度为
$$
       C_{K-l,p'}(t)=\frac{\partial_s^{K-l}P_{p'}(t)}{P_{p'}(t)}
                   \le V_{p',t}(f,f)^{K-l},
         \qquad p'=1-\sum_{i=1}^l T_i,\qquad s=t^2/2 .
$$
此处 $P_{p'}(t)=\langle e^{tX_f}\rangle_{p'}$，$V_{p',t}(f,f)=\langle Y_f^2\rangle_{p',0,t}$。所用[实根上界 (4)](../polar/field.md#大纵场给固定桥数的边缘一致)适用于任何 $p'$。在 $\Pi_{l,t}$ 下 $V_{p',t}(f,f)$ 于先格距再大场时趋一，任意有限阶均成立。为见此，从零条开始归纳，原图由磁 Wick 极限和固定 $t$ 的指数矩收敛得到。已读 $j$ 条以后下一条的质量是当前 $V$。按[纵场桥集中 (1)](../amplitude/transverse.md#窗桥和场)，给定已读记录，归一化地读下一条，当前 $V$ 与新 $V$ 之差的 $a$ 阶范数至多 $C_a(\sqrt V/t+1/t^2)$。乘回质量 $V$ 后由归纳所给的高矩积分即可。这一估计允许各图的 $V$ 很小。

因此对每个固定 $K,l$，投影密度在一以上的部分积分趋零。两测度总质量均趋一，故一以下的部分也趋零。对有界读数即可去掉该密度。先给定充分大的 $K$，再用投影的一致性，就得 (2)，并未要求在 $K$ 和 $t$ 同时增大时有统一的投影误差。

## 给定删量的横向偶矩

在新图每条 $Y$ 开链有显式因子 $e^{-v_RT}$，不能接到 $X$ 场。由[逐路径卷积 (3)](../twoplane/tilt.md#历史的正核)的多桥版本，
$$
         \mathbb E_{\mathcal P}
               \frac{\langle Y_g^{2l}\rangle_{p,v,t}}{(2l-1)!!}
                  =\int\prod_{i=1}^l A_i(g)e^{-L_i(v)}\,d\Pi_{l,t}.
                                                                    \tag{3}
$$
每种配对相同，$Y$ 的归一 $\sqrt2$ 已计入路径质量。故由 (2)，这些偶矩在删圈平均后给出高斯偶矩。

须防止平均前的方差波动被图内的四点亏损抵消。写
$$
       P_p^v(t)=\langle e^{tX_f}\rangle_{p,v,0},\qquad
         U_p=t^{-1}\langle X_f\rangle_{p,v,t}.
$$
假设 $0\le g\le f$，一般常数可按齐次性恢复。由[实铁磁锥管](../../continuity/cone-source.md#实铁磁图)，
$$
       A_p(u)=\log\langle e^{uY_g}\rangle_{p,v,t}
$$
在 $|u|<t$ 为偶全纯函数，取原点值零。实轴上磁腿的展开非负，且有
$$
            \Re A_p(u)\le
       \log P_p^v(\sqrt{t^2+|u|^2})-\log P_p^v(t)
                                   \le |u|^2 U_p/2 .                 \tag{4}
$$
第一步在绝对值以后把 $g$ 放大到 $f$，再把同一窗的合场旋到 $X$。说明最后的旋向比较。给定除 $X,Y$ 以外的全部坐标，平面方向为铁磁圆周图，单点负平方 $-v_R Y^2/2$ 去掉常数后为非负系数的 $\cos(2\theta)$。边权、二次势、合场的 Fourier 展开均有非负模系数，合场与 $X$ 成角只多单位相位。逐项去相位即给所称上界。第二步由沿 $X$ 轴的实根乘积给出对 $t^2$ 的对数凹性，仍可保留上述负二次势。

在半径 $t/2$ 的圆上，$\Re A_p$ 的平均为零。用 (4) 控制绝对值积分，取四阶 Fourier 系数可得
$$
        \left|\langle Y_g^4\rangle_{p,v,t}
                      -3\langle Y_g^2\rangle_{p,v,t}^2\right|
                              \le C U_p/t^2 .
$$
而按[不动的横向坐标](../twoplane/tilt.md#横向分量逐点不动)，$\mathbb E_{\mathcal P} U_p=t^{-1}\langle X_f\rangle_{1,0,t}$，固定 $t$ 后的格距极限为一。这一步的未动坐标就是 $X$，其物理场在新旧图相同。于是用 (3) 的二、四阶得到 $\langle Y_g^2\rangle_{p,v,t}$ 的方差趋零。高阶由条件 Jensen 和 (3) 一致控制，插值并极化即得 (1)。
