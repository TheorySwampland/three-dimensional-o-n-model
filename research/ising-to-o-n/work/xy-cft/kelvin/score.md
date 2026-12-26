# 小尺度振幅迫使两份贴边抵消后的读数严格为负

**研究推导，待复核。** 三维最近邻自由 XY，温度取 $\beta_\chi$。用[邻边消去](direction.md)的 $G,X_R,Z_R(f),A_B(w)$，$H=\{x_1>0\}$，$\theta$ 为空间镜像。这里的尺度振幅指 $D_R=X_R^2/R^3$。不设方差归一后的全列收敛或普通增长指数。将[正源删点](../../large-charge/positiveobstacle.md)化为实心盒的两项原格点读数，去掉全部孔集，并在整个边界层相加以后消去邻边同号三点项。

## 两个读数

取 $w(x)=b(x_1)c(x_2,x_3)$ 非零非负光滑紧支，支撑在 $H$ 内，记 $w_R(x)=w(x/R)$。$P$ 为给定第一坐标为零的全部真自旋后的条件期望。给定实光滑 $v$ 紧支于 $H$，置
$$
 W=Z_R(w_R),\quad
 v_R(x)=v(x/R),\quad
 \widehat{q_R}=X_R\widehat{v_R}/\widehat G,\quad
 V=Z_R(q_R),\qquad B_L=H\cap Q_{L R}.
$$
令 $A_+=A_{B_L}(w_R),\ A_-=A_{\theta B_L}(\theta w_R)$。这两个读数只使用实心长方体内的最近邻三次词、单点词和内图二点。对任意有限支撑整荷表 $p$ 均有
$$
              \mathbb E[A_\pm z^p]\ge 0.                            \tag{1}
$$
取[镜像公式](../drift/image.md)的 $\sigma>0$。沿任意 $D_R\le R^{\sigma/2}$ 的列，有
$$
 \boxed{\quad
    \lim_{L\to\infty}\limsup_{R\to\infty}
       \left|\mathbb E[(A_\pm+PW)\bar V]\right|=0 .
 \quad}                                                            \tag{2}
$$
这里两种符号分别成立，未声称 $A_\pm+PW$ 的均方趋零。特别地，跨过接缝后同一个有号平滑逆势仍测得同一项。

若 $p_-=\liminf_R\log_R X_R$ 过小，则上述列可以选得使 (1) 和以下结论同时成立。有仅依赖模型的 $\kappa>0$，若 $p_-\le3/2+\kappa$，则有一列二进 $R\to\infty$、一个非负非零固定 $v$ 及常数 $c_*,L_*>0$，对每个固定 $L\ge L_*$，
$$
 \boxed{\qquad
    \limsup_R \max_{\pm}\mathbb E[A_\pm\bar V]\le -c_* .
 \qquad}                                                           \tag{3}
$$
同一列有 $D_R\le R^{\sigma/2}$，且 $\mathbb E[V\bar z_x]=\sqrt{X_R/R^3}\,v(x/R)$ 恰在整个非正半空间为零。因而排除 (3) 足以取得 $p_->3/2$。这里还没有从 (1) 排除 (3)，$q_R$ 允许有负部。

## 逆势的空间尾部

记 $k$ 是对偶环面的动量，$|k|$ 用到零的环面距离，$\partial_j$ 是第 $j$ 个方向的导数。对 $m=1,\ldots,4$ 逐坐标有
$$
  |\partial_j^m(1/\widehat G)(k)|
            \lesssim_m |k|^{-m}/\widehat G(k) \qquad (k\ne0)        \tag{4}
$$
在几乎所有横频上成立。确实以第 $j$ 轴为时间，[正时间谱](../../non-gaussianity/contact/linear.md#一个时间延拓)及[联合谱锥](../../ward/flux/cone.md)给出 $\widehat G$ 是核
$$
             \frac{1-t^2}{(1-t)^2+2t(1-\cos k_j)},
          \qquad 0\le t\le e^{-c |k_\perp|}
$$
对正测度的积分。每个核的 $m$ 阶导数至多为原核乘 $C_m |k|^{-m}$。在 $t\ge1/2$ 用分母下界 $c'|k|^2$ 及一阶分母导数 $O(|k|)$，其余 $t$ 用分母固定下界。再对倒数求导即得 (4)。

有绝对空间尾界
$$
                      |q_R(x)|\lesssim_v (1+|x|/R)^{-3}.            \tag{5}
$$
在 $|k|\asymp d/R$ 的光滑二进环上分解，$0<d\le C R$，截断的 $m$ 阶导数至多 $C_m(R/d)^m$。由[频率比较](../../infrared/scale.md)有 $X_R/\widehat G(k)\lesssim 1+d^2$，$\widehat{v_R}$ 的 $m$ 阶导数至多 $C_{N,m}R^{3+m}(1+d)^{-N}$，对后者格上分部求和即可。因此每环逆变换的上界为
$$
            C_N d^3(1+d)^{-N}(1+d|x|/R)^{-4}.
$$
大位移时在最大坐标积分四次分部，只用该坐标的导数。对所有环求和即为 (5)。

由 (5) 有 $\|q_R\|_2\lesssim R^{3/2}$。在 $|x|\asymp tR$ 的二进壳，$t\ge1$，将 $|q_R|$ 乘任意 $[0,1]$ 遮罩，其 $Z_R$ 二阶范数至多为
$$
          C (t^{-6} t^3 X_{C tR}/X_R)^{1/2}\lesssim t^{-1/2},
$$
用滑动红外即可。故截断均方收敛且尾部一致。它确实就是频率定义的 $V$，因为普通 $\ell^2$ 收敛和加权 $L^2(\widehat G\,dk)$ 收敛所得极限在几乎处处相同，$\widehat G>0$ 几乎处处。故 $G q_R=X_R v_R$ 逐格成立。

## 读出条件投影

固定足够大的 $L$ 后，$v_R$ 在两个长方体全部割边的内端都为零。按[贴边层 (3)](direction.md#有限保留区的全部贴边项)，
$$
 \mathbb E[A_+\bar V]
     =\frac{w_R^{\mathsf T}G^{B_L}q_R}{R^3 X_R}
                  -\mathbb E[W\bar V]+o_L(1),                       \tag{6}
$$
反面同理，记号 $o_L(1)$ 指固定 $L$ 令 $R\to\infty$。在 (6) 右侧的第一项先把 $B_L$ 换成整个 $H$，再把 $G^H$ 换成 $G^-(x,y)=G(x-y)-G(x-\theta y)$。说明两步的误差。

* 先把 $q_R$ 限在 $Q_{M R}$，由 (5) 后的尾界只损失 $O(M^{-1/2})$，含 $G^{B_L}$ 和 $G^H$ 的估计用逐点单调性。取 $L>4M$ 足够大，对固定 $M$，两个截断窗之间 $G^H-G^{B_L}$ 非负，至多为离开外盒的普通桥质量。前者用 Ginibre，后者因留盒步列的权在删边后只增。按[镜面命中 (2)](../drift/image.md#不损失的方向)，也可先将离盒事件的质量放到全格计算时加上留侧路径权之差 $G^H-\mu\{M_{\rm path}\subset H\}$。六个远面在全格各付 $O(a_R/L)$，$a_R=X_R/R^3$。后一个差在窗积分后为 $o_M(1)$，因距镜面 $<\eta R$ 的窄带可先用 $G$ 支配，在 $q_R$ 槽只付 $O_{M,w}(\eta)$，余下用[镜像公式 (1)](../drift/image.md)。亦可直接用 $G^{B_L}\ge\mu\{M_{\rm path}\subset B_L\}$。
* 相同的窄带截断及镜像公式给 $G^H$ 到 $G^-$ 的误差。在 $G^-$ 上去掉 $Q_{M R}$ 截断仍由同一尾界控制。先固定 $M$，送 $R$、$L$，然后送 $M$，总误差消失。

由[真整面 Markov 性](../../ising-ii/plane.md#整层-markov-性)，$G^-$ 在正侧即条件协方差的均值。故替换后的第一项为 $\mathbb E[(W-PW)\bar V]$，因为 $V$ 在非正侧的部分与 $W-PW$ 正交。镜像一侧换成 $\theta W$，仍有 $P\theta W=PW$。代回 (6) 得 (2)。

## 低谷位置的选择

可减小 $\sigma$，令 $\kappa=\sigma/16$ 且 $p=3/2+\sigma/8<2$。把[正源障碍](../../large-charge/positiveobstacle.md)的高斯加权和记作 $S_R\asymp X_R$。若 $p_-\le3/2+\kappa$，则
$$
            y_j=\log_2 S_{2^j}-pj
$$
有趋向负无穷的子列。又按[超三半纪录](../drift/record.md#全部前缀)，可事先使 $\sigma$ 小到 $y_j$ 也有趋向正无穷的子列。故能选局部极小位置 $j$ 使 $y_j\to-\infty$。取 $R=2^{j-1}$，有 $D_R\le R^{\sigma/2}$ 及
$$
             S_{2R}/S_R\le 2^p,\qquad S_{4R}/S_{2R}\ge 2^p .
$$
由[正源障碍 (2)](../../large-charge/positiveobstacle.md)，进一步减小 $\sigma$ 使 $2^p$ 落在该判据的区间内。沿子列有固定的非负 $v$ 和 $\epsilon>0$ 使
$$
  2\mathbb E[W\bar V]-\mathbb E|V|^2-\mathbb E|W-PW|^2\ge\epsilon .
$$
如需 $\kappa$ 只依赖模型，取一次固定的标准 $w$ 即可。用均方配方得 $2\mathbb E[PW\bar V]\ge\epsilon$，由 (2) 便有 (3)。所有读数由共轭对称为实。这个选择不要求格点有统一的向内增长，也不排除 $q_R$ 具有很长的空间尾部。
