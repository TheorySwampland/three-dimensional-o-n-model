# 留一条桥以后，振幅协方差只读三次和四次球谐

**研究推导，待复核。** 三维最近邻球面模型，取[周期磁化率端点](../../continuity/endpoint.md) $\beta_*$。先在任意有限球面铁磁图上给出两个余图恒等式。对三、四分量其左侧在每条路径上都有确定符号。再用[分离的二荷与普通磁窗](../offdiagonal/window.md)控制远处振幅探测的总回答。全页不用磁场 Wick。

## 两个恒等式

固定有限 $N\ge3$。分块 $A,B$ 的维数分别为 $N-2,2$。$z=Y+\mathrm i Z$ 由 $B$ 的两根实分量组成，$a_i$ 是 $A$ 的实际平方振幅。先取全图平方半径一。$\mu_{wf}$ 为[普通桥](../traceaxis/active.md#普通链的绝对时间)，质量 $F(w,f)=\langle z_w\bar z_f\rangle$，$w,f$ 允许任意非负窗。$T$ 为完整的实际时间表，$q=\mathbf1-T$。对给定的 $A$ 振幅的有界实函数 $h$，在余图也按实际振幅读同一函数。记
$$
         D_i(q;h)=\operatorname{Cov}_q(a_i,h),\qquad
         p_0=(N-2)/N,\qquad c_l=(N-2)/(N+2l).
$$
则
$$
 \boxed{\begin{aligned}
    \int D_i(q;h)\,d\mu_{if}
         &=(1-p_0/2)\left\langle
                          h (a_i-c_1)z_i\bar z_f\right\rangle ,\\
    \int T_i D_i(q;h)\,d\mu_{wf}
         &=\tfrac12(1-2p_0/3)\left\langle
                          h (a_i-c_2)z_i^2\bar z_w\bar z_f\right\rangle .
 \end{aligned}}                                                       \tag{1}
$$
如 $N=3,4$ 且 $h$ 逐点递增，则 $D_i(q;h)\ge0$，因为每份余图的两块振幅满足[格条件](../../os/vector/cluster.md#振幅单调差与正链权)。此时两条左式的上界允许再对桥加任意 $[0,1]$ 筛选，或将被积式换成绝对值。递减函数换号即可。

给整条桥指定平面 $B$，[共同染色 (2)](../traceaxis/color.md#一份公共的底层测度)使 $A$ 的实际振幅在余图与原图一致。因此左边可先在原图给定 $a$，再读平方半径 $r_i=1-a_i$ 的平面桥。按余图的旋转对称性，$D_i(q;h)$ 中的两项合成为
$$
                 h\,[a_i-p_0(1-T_i)] .
$$
记给定 $a$ 后的桥为 $\mu^B$。第一行中
$$
      \int T_i\,d\mu^B_{if}
            =\tfrac12\langle z_i^2\bar z_i\bar z_f\rangle_B
            =\tfrac12 r_i F_B(i,f)
$$
由一次切口即得。第二行中还用到
$$
           3\int T_i^2\,d\mu^B_{wf}
                     =2r_i\int T_i\,d\mu^B_{wf}.                   \tag{2}
$$
确实在平面角图只给点 $i$ 加上 $t(Y_i^2-Z_i^2)$。点积的角度平均不变，因为共同旋转后给定 $i$ 方向的条件点积平均为常数。按[平面二次实场 (1)](../traceaxis/field.md#两个符号)，记 $I_0(t)$ 为均匀圆周第一坐标的指数矩，
$$
           \int\cosh(t T_i) I_0(t(r_i-T_i))\,d\mu^B_{wf}
                        =I_0(t r_i) F_B(w,f).
$$
比较 $t^2$ 系数并用 $I_0(t)=1+t^2/4+O(t^4)$ 就得 (2)。将 (2) 及一访切口代回，取出常数 $1-2p_0/3$ 即得 (1)。两个式子中保留的是余图的协方差，不能将其替换成给定步列或命中以后的原图协方差。

右边只在 $i$ 处有高次标签，
$$
       H_{l+2}(s)=\big(|s_A|^2-c_l |s|^2\big)(s_Y+\mathrm i s_Z)^l .
$$
这是纯 $l+2$ 次调和多项式，因为对两项取内部空间 Laplace 分别给 $2(N-2)z^l$ 和 $c_l(2N+4l)z^l$。余图平均中原先的常数 $p_0$ 正好因命中时间而变成了消迹系数。

## 任意高阶的单点预测，允许同侧磁腿

以下上界对 $N\ge2$。取宽二荷纪录 $R$，即 $B(R)\le C_0 b_R$，$B(r)=\max_{l\le r}(l/r)^\rho b_l$，$3/2<\rho<3$，$R$ 二进。记 $g_R=F(0,Re_1)$，$b_R^2=\langle z_0^2\bar z_{Re_1}^2\rangle$。取闭坐标半空间 $\mathcal H$ 的全部真自旋。点 $i$ 离边界在 $[cR,C R]$，$0<c<C<\infty$ 固定。取任意固定个数 $r$ 的普通磁窗 $f_j$，都支在 $i+Q_{C R}$ 内且在开对侧，$|f_j|\le C/(R^3\sqrt{g_R})$。$X(f_j)$ 可各取任一单位方向的真实分量，允许有界复系数。令 $P_m$ 为系数有界的 $m$ 次齐次调和多项式，$m\ge2$ 固定。有
$$
     \boxed{\qquad
       \left\|\mathbb E\left[P_m(s_i)\prod_{j=1}^r X(f_j)
                                   \,\bigg|\,\mathcal H\right]\right\|_2
                     \le C_{m,r}\,
                         b_R^{\,m-1}g_R^{-(m-2)/2}.
            \qquad}                                                 \tag{3}
$$
这里不要求磁窗避开 $i$。如前，可在固定几何下先取足够大的偶周期图并用两面反射。

### 反射后只留同一平衡背景

将左边平方写为反射配对，$i'$ 为镜像。展开实色路径配对，若一对腿在 $i$ 的 $P_m$ 内部相接，则对称系数张量的这一迹为零，镜像同理。对其余每种配对，把 $i$ 的 $m$ 根腿全部定为正，$i'$ 的全部为负，剩余普通腿按每对异号定向，必有 $r$ 根正腿、$r$ 根负腿。平面零向量 $e_1\pm\mathrm i e_2$ 的异号内积为二，同号为零，故这项可由该定向的平面矩乘固定常数上控。把普通窗及镜像的模都放大到一枚非负窗 $F_0$，逐项利用平面配对非负，所求平方至多
$$
        C_{m,r} C_m,\qquad
       C_k=\left\langle z_i^k\bar z_{i'}^k
                                         |z(F_0)|^{2r}\right\rangle .
$$
取 $F_0$ 支在 $i+Q_{C' R}$，满足相同的固定常数逐点上界，允许再加一枚这样的窗。这个处理只给 $m,r$ 固定时的估计。

### 在剩余背景上移动次数

对 $k\ge1$ 有
$$
         C_{k+1}C_{k-1}\le ((k+1)/k)^2 C_k^2 .                    \tag{4}
$$
事实上先在[两类非负荷源的实稳定逼近](../../continuity/cone-source.md#两个独立荷源及定向作用)中对固定背景 $|z(F_0)|^{2r}$ 逐腿微分。普通窗可按非负方向取导数，或先给每根腿自己的参数。取剩下的两个正负源分别在 $i,i'$，把负源特化为一，正源变量为 $t$。由荷平衡，得到
$$
              \sum_{k\ge0} C_k t^k/(k!)^2 .
$$
它是非负系数、负实根多项式的局部一致极限。具体将两源先放在右半平面，同时缩放正源及反向缩放负源，可达除负实轴以外的全部乘积参数。背景微分后的多项式仍正负次数相等，先在有限逼近上用该论证。对负实根多项式在零点用 Newton 不等式，得 $C_k/k!$ 对数凹，再取极限，给出 (4)。这里用了微分前后背景都平衡。

由[分离二次标记容许普通窗 (1)](../offdiagonal/window.md#结论)，$C_2\lesssim b_R^2$。还可使 $C_1\gtrsim g_R$。若 $r=0$ 直接用[固定倍率](../twoplane/envelope.md#二荷纪录处的普通轴值)。以下设 $r>0$。

把一枚额外的磁窗 $f$ 取在离 $i,i'$ 均为 $D R$ 量级处，边长 $R$，$D$ 为充分大固定数，在此盒取常数 $1/(R^3\sqrt{g_R})$。由[普通增长 (1)](../twoplane/regular.md#结论)，$V=F(f,f)\asymp1$。对 $k=0,\ldots,r$ 置 $J_k=\langle z_i\bar z_{i'} |z(f)|^{2k}\rangle$，$M_k=\langle |z(f)|^{2k}\rangle\ge V^k$。在共同背景 $|z(f)|^{2k-2}$ 上用[四标签三角](../../large-charge/labelexchange.md#三角不等式)得
$$
       \sqrt{J_k M_{k-1}}
           \ge\sqrt{J_{k-1} M_k}
            -\sqrt{\left\langle z_i\bar z(f)|z(f)|^{2k-2}\right\rangle
                     \left\langle z(f)\bar z_{i'} |z(f)|^{2k-2}
                                                           \right\rangle}.
$$
窗版本用非负源方向的稳定性，或按[加单腿](../offdiagonal/window.md#把窗当作单腿)作极限。两枚混合矩各至多 $C_k\sqrt{g_R}/D$，因为对真空反复根式交换，每种配对中有一根普通腿从 $i$ 或 $i'$ 到 $f$，其余只付 $V$ 的固定次幂。此处 $F(i,f),F(i',f)\lesssim\sqrt{g_R}/D$ 由[单点轴值比较](../../continuity/prediction.md#逐点的尺度比较)。除以 $\sqrt{M_k M_{k-1}}$，逐次相减，再取 $D$ 充分大，得到 $J_r\gtrsim g_R$。在 $F_0$ 中加上此窗仍是固定大小的放大，$C_1\ge J_r$。最后由 (4)，
$$
          C_m\le m!\, (C_2/2)^{m-1}\, C_1^{-(m-2)}
                         \lesssim_m b_R^{2m-2}g_R^{-(m-2)} .
$$
这就证明了 (3)。

## 桥上的积分

当 $h$ 支在 $\mathcal H$，$w,f$ 均为 (3) 的磁窗，$i$ 在所用内盒，(1)、(3) 和 Cauchy 给
$$
   \boxed{\begin{aligned}
     \left|\int D_i(q;h)\,d\mu_{if}\right|
                   &\le C\|h\|_2\, b_R^2/\sqrt{g_R},\\
     \left|\int T_iD_i(q;h)\,d\mu_{wf}\right|
                   &\le C\|h\|_2\, b_R^3/g_R .
   \end{aligned}}                                                    \tag{5}
$$
范数在原始自旋律下取。对 $N=3,4$ 和单调 $h$ 可直接在两式中把 $D_i$ 改成 $|D_i|$。若在内盒对第二行求和，右边为 $C R^3b_R^2(b_R/g_R)\|h\|_2$。因[平面四点上界](../traceaxis/active.md#一访的矩阵)有 $b_R\lesssim g_R$，当时间上指数小于 $3/2$ 时，这在有界 $h$ 上按幂次趋零。

第一行不带从 $i$ 再返回 $f$ 的末段响应。若把它用于一条读到 $i$ 的实际桥前缀，尚须处理该响应与 $D_i$ 的同图乘积。第二行带整条桥及一次标记，但协方差是在**末图**读。两式在报告事件概率趋零时也只给平方根概率，尚未在该事件归一后获得一致比较。
