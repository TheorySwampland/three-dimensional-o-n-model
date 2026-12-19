# 非负实场中横向二点的普通边导数

取任意有限无自环图上的铁磁 XY 模型，指数为
$$
 \sum_{ij}J_{ij}\cos(\theta_i-\theta_j)+\sum_i h_i\cos\theta_i ,
 \qquad J_{ij}\ge0,\qquad h_i\ge0 .
$$
每条无向边计一次。写 $Y_i=\sin\theta_i$，$K_h(a,b)=\langle Y_aY_b\rangle$。对任意四个带标签的点，包括重合的点，有
$$
 \boxed{\quad
 \partial_{J_{ij}}K_h(a,b)\le
 K_h(a,i)K_h(b,j)+K_h(a,j)K_h(b,i).
 \quad}                                                               \tag{1}
$$
这里不要求左边非负。特别地，取 $h=u+v+w$，$u,v,w\ge0$，$U=K_hu,V=K_hv$，则
$$
 \partial_{J_{ij}}(u^{\mathsf T}K_hv)\le U_i V_j+U_j V_i.                \tag{2}
$$
与[开路标记一步 (4)](mark.md)相比，两侧都保留了全部场的实际横向读数。以下证明仅用有限图的定向计数，常数与温度、体积、场强都无关。

## 四条标记腿

取两份独立同场，角分别写成 $x+y,x-y$。此环面同态将积 Haar 概率推到积 Haar 概率。双份权重逐项展开为
$$
 \sum_n c_n P_n(x)P_n(y),\qquad
 P_n(x)=\prod_{e=kl}\cos(x_k-x_l)^{n_e}\prod_k\cos(x_k)^{n_k},
 \qquad
 c_n=\prod_e\frac{(2J_e)^{n_e}}{n_e!}
          \prod_k\frac{(2h_k)^{n_k}}{n_k!}.
$$
给每个 $P_n(x)$ 再乘四条带标签的外腿 $\cos x_a,\cos x_b,\cos x_i,\cos x_j$。记其积分为 $W_n$。单角 Fourier 展开将每条边副本定向，点场与四条腿均视作连接固定零角的外边，在原顶点施加平衡约束。因而 $W_n$ 为平衡定向数乘同一二的负次幂。若 $W_n=0$，以下将某些标记腿换成正弦的积分也全部为零。

若 $W_n>0$，均匀选一个平衡定向，令 $\sigma_a,\sigma_b,\sigma_i,\sigma_j$ 为四条标记腿的方向号，外腿的参考朝向均相同。写
$$
 p_{\alpha\delta}=-\mathbb E_n \sigma_\alpha\sigma_\delta,\qquad
 b_4=\mathbb E_n\sigma_a\sigma_b\sigma_i\sigma_j ,
$$
其中 $\alpha,\delta$ 是两个不同标签。把这两条余弦腿换成正弦，积分为 $W_n p_{\alpha\delta}$，四条都换则为 $W_n b_4$，换奇数条积分为零。这里正弦系数较余弦系数多乘方向号除以 $\mathrm i$。

所有 $p_{\alpha\delta}\ge0$。在每个内部点独立均匀配对入出半边，在外端不配对。给定无向配对后，开迹可各自独立公平反向，因各点配对的分母只依赖度数。因此两条腿若互配则方向号相反，否则乘积均值为零。这给出 $p_{\alpha\delta}$ 正是两腿互配的概率。场边的其余外腿可以任意多。

## 两次定向的分色

以下固定同一个 $n$，另取同律独立定向 $\tau$。每条副本包括各类外腿，都在两次定向相同时染红，不同时染蓝。由逐点平衡的和与差可知两色分别平衡。反过来，给定颜色，只需在两色上独立选择平衡定向作为 $\sigma$，再在蓝色反向就唯一得到 $\tau$。故给定颜色后的两套单色定向独立均匀。

于是
$$
 \mathbb E_n[(\sigma_a+\tau_a)(\sigma_i+\tau_i)
             (\sigma_b-\tau_b)(\sigma_j-\tau_j)]\ge0.
$$
确实只有 $a,i$ 红而 $b,j$ 蓝时乘积可能非零，此时条件期望为 $16$ 倍两色各自的两腿方向相关之积，两个因子都非正。另一方面利用 $\sigma,\tau$ 独立及整体反向对称，左边为
$$
 2(b_4+p_{ai}p_{bj}-p_{ab}p_{ij}-p_{aj}p_{bi}).
$$
再互换 $i,j$，得到
$$
 b_4-p_{ab}p_{ij}
 \ge |p_{ai}p_{bj}-p_{aj}p_{bi}|
 \ge (p_{ai}-p_{aj})(p_{bj}-p_{bi}).                                   \tag{3}
$$
末步只用四数非负。当两差均为正时，把右边展开后比较即得，两差均负则先互换 $i,j$，异号时显然。

## 还原实际导数

令 $[H]=Z^{-2}\sum_n c_n W_n^2 H(n)$，$Z$ 是原单份配分函数。此线性泛函非负，未要求归一化为概率。用撇号表示第二份，写 $E_{ij}=\cos(\theta_i-\theta_j)$。有
$$
 \begin{aligned}
 Y_aY_b-Y'_aY'_b
 &=2(\sin x_a\cos x_b\cos y_a\sin y_b
           +\cos x_a\sin x_b\sin y_a\cos y_b),\\
 E_{ij}-E'_{ij}
 &=-2\sin(x_i-x_j)\sin(y_i-y_j).
 \end{aligned}
$$
相乘取期望的一半给协方差，正弦差分别展开即得
$$
 \partial_{J_{ij}}K_h(a,b)
 =4[(p_{ai}-p_{aj})(p_{bj}-p_{bi})].
$$
再将 $K_h(a,i)K_h(b,j)$ 写成 $\langle Y_aY_iY'_bY'_j\rangle$ 的双份期望。按有几条正弦腿在 $x$ 中展开，零条和四条共给 $2[b_4]$，两条给
$2[p_{ai}p_{bj}-p_{ab}p_{ij}-p_{aj}p_{bi}]$。加上 $i,j$ 互换的式子得到
$$
 K_h(a,i)K_h(b,j)+K_h(a,j)K_h(b,i)=4[b_4-p_{ab}p_{ij}].
$$
所有级数均由有限图上的指数级数绝对控制。逐项使用 (3) 即得 (1)，再对 $a,b$ 求非负加权和得到 (2)。
