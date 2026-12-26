# 逐点揭示两块分量之间的半径分配

研究推导，待复核。三维齐次偶周期图，任意固定 $N\ge3$，体积 $V$，逆温度在正紧区间。记 $h\in(0,1]$ 为场的模，$M$ 为沿场的每点磁化。本页把改进[弱场幂次](../disorder/average.md)所需的导数上界化到一列非负的鞅增量上。两种响应各自的均值有二次谐波上界。还缺的是同一份过去上的乘积估计。

## 三根轴和一个有序坐标

在三根轴 $X,Y,Z$ 中沿 $L=(X+Z)/\sqrt2$ 加场。先固定这三根轴以外的全部分量，记为 $\mathcal H_0$，逐点剩余长度记为 $d_i$。取
$$
       t_i=1-|Z_i|/d_i,\qquad
       a_i=X_i^2+Y_i^2=d_i^2\,t_i(2-t_i),\qquad
       b_i=Z_i^2=d_i^2(1-t_i)^2 .
$$
分母几乎处处非零。给定 $\mathcal H_0$，先验中 $t_i$ 在 $[0,1]$ 上均匀。实际条件律是这份乘积先验乘以 $XY$ 圆周与 $Z$ 符号的配分之积，再归一。两块各自的纵场强度均为 $h/\sqrt2$，半径分别是 $\sqrt a,\sqrt b$。给定 $t$ 后两块独立，写
$$
 x_i=\mathbb E[X_i\mid\mathcal H_0,t],\qquad
 y_i=\mathbb E[Z_i\mid\mathcal H_0,t],\qquad
 f=\sum_i x_i,\qquad g=\sum_i y_i .
$$
圆周 Ginibre 与符号 Griffiths 给出 $x_i$ 递增，$y_i$ 递减，两个配分的对数混合偏导也都是非负的，后一块的全部半径同时反向。这是[两块半径比较](../disorder/charge.md#两个平面比较)的同一 FKG 论证。因而固定任意一部分 $t$ 后，其余坐标仍然正关联，并随固定值随机增加。单处 $t_i$ 给定其余任意部分的密度都在统一的 $[c,C]$ 内，因为改变一点只动有界项的有界作用。

任选确定的揭示次序。轮到 $i$ 时，把 $\mathcal H_0$ 和已读的 $t$ 合写为 $\mathcal H_{<i}$。对 $0<q<1$ 写
$$
 \begin{aligned}
  A_i(q)&=h\,\operatorname{Cov}
                  (f,\mathbf1_{\{t_i>q\}}\mid\mathcal H_{<i}),\\
  B_i(q)&=h\,\operatorname{Cov}
                  (-g,\mathbf1_{\{t_i>q\}}\mid\mathcal H_{<i}),\\
  \mathcal Q&=\{2^{-k},1-2^{-k}:k=1,2,\ldots\}.
 \end{aligned}
$$
这里 $A_i,B_i$ 是条件响应，两者都非负。令 $c_2=\langle(L_0+\mathrm iY_0)^2\rangle$。则
$$
 \boxed{\begin{aligned}
    \mathbb E[A_i(q)+B_i(q)]
         &\le C q(1-q)c_2\le C q(1-q)M^2,\\
    h(M-h M')&\le
      \frac C V\sum_i\sum_{q\in\mathcal Q}
          \frac{\mathbb E[A_i(q)B_i(q)]}{q(1-q)} .
 \end{aligned}}                                                     \tag{1}
$$
两个结论都可以平均任意预先随机选定的次序。

## 一个阈值上的总通量

条件于 $\mathcal H_0$ 时未加场的作用在 $X,Z$ 共同转动下不变。用 $D=\sum_j (Z_j\partial_{X_j}-X_j\partial_{Z_j})$ 分部，$D(h\sum_j L_j)=h\sum_j(Z_j-X_j)/\sqrt2$。特别
$\mathbb E[f-g\mid\mathcal H_0]=0$。对光滑单点测试 $\phi$ 有
$$
   h\,\mathbb E[(f-g)\phi(t_i)\mid\mathcal H_0]
      =\sqrt2\,\mathbb E\left[
        \frac{x_i y_i}{d_i^2(1-t_i)}\phi'(t_i)\ \middle|\ \mathcal H_0
                             \right].                              \tag{2}
$$
这是因为 $D t_i=X_i\operatorname{sgn}(Z_i)/d_i$。绝对值可先光滑化。按给定 $\mathcal H_0$ 的全协方差公式和过去上的 FKG，把 $(f-g,\mathbf1_{\{t_i>q\}})$ 换成给定过去后的协方差再平均只会降低。故用 (2) 的阈值逼近控制 (1) 第一行即可。

给出所用的一处费用。暂固定除 $i$ 外的全部长度。把 $i$ 的圆周半径改成一时的均值记为 $x_i^*$，把其符号半径单独改成一时的均值记为 $y_i^*$。则
$$
      0\le x_i\le C a_i x_i^*,\qquad
      0\le y_i\le C b_i y_i^* .
$$
确实，乘回配分的均值分子是该半径的非负幂级数，最少需要一次外腿和一次普通端，配分变化至多固定倍。在 $a_i,b_i$ 均有固定正下界处，两式还有固定倍的反向界。可用[固定余荷的占用矩](../../../ising-to-o-n/work/switch/visit/mark.md#余荷固定时的边占用矩)对圆周分子从半径一处削弱固定倍数，用[符号的局部比较](../axis/comparison.md#标量比较)对符号分子作同样处理。给定其它点的资料时，$d_i\ge1/2,\ 1/3\le t_i\le2/3$ 有统一正概率，这里平均掉 $i$ 处的外分量。故
$$
       \mathbb E(x_i^* y_i^*)\le C\mathbb E(x_i y_i)
                = C\langle X_i Z_i\rangle=C c_2/2 .
$$
最后一步用 $L$ 的正交补内旋转。另一方面，(2) 中 $\phi'$ 的系数在 $t_i=q$ 时至多 $C q(1-q)x_i^* y_i^*$，而单坐标密度有统一上界。先取非负光滑近似单位脉冲作 $\phi'$，用这一界后再取极限，得到 (1) 第一行。$c_2\le M^2$ 用[同号比较](../anisotropy/harmonic.md#改变场强的两个界)。

## 同一处更新的两份读数

给定 $\mathcal H_0,t$，两块独立。故无条件时
$$
 \operatorname{Cov}(f,g)
   =\operatorname{Cov}\Big(\sum_i X_i,\sum_i Z_i\Big)
   =\frac V2(M'-M/h).
$$
右式沿 $L,(X-Z)/\sqrt2$ 分解，横向总方差由共同转动给出。给定 $\mathcal H_0$ 后 $f,g$ 的条件均值相等，所以这一步已经揭示的协方差非负。其余协方差是逐次更新的两份鞅差乘积期望之和。

给定 $\mathcal H_{<i}$，将 $t_i$ 记为 $T$，写
$$
   F(T)=\mathbb E[f\mid\mathcal H_{<i},T],\qquad
   G(T)=\mathbb E[-g\mid\mathcal H_{<i},T].
$$
两者均递增。条件下的指示函数协方差核为
$$
   K(s,t)=\Pr(T\le\min(s,t))\Pr(T>\max(s,t))
             \asymp \min(s,t)(1-\max(s,t)).
$$
有
$$
           K(s,t)\le C\sum_{q\in\mathcal Q}
                         \frac{K(s,q)K(t,q)}{q(1-q)} .             \tag{3}
$$
只须看 $s\le t$。在两者之间含 $1/2$ 时取 $q=1/2$。若 $t<1/2$，取 $t\le q<2t$ 的二进点；若 $s>1/2$ 则反射两坐标。三种情况一项就足够。把 (3) 对 $dF(s)dG(t)$ 积分，左边是这一步两份更新量的协方差，右边乘回 $h^2$ 就是 (1) 中该步的上界。逐步累加即得 (1)。这里不必把跳量的上确界与平均变化比较。

## 还需的二阶估计

例如若有
$$
       \mathbb E[A_i(q)B_i(q)]\le C[q(1-q)]^2 M^{4-\eta}            \tag{4}
$$
对所有点和阈值成立，也可仅要求在点平均后成立，则 $h(M-hM')\le C M^{4-\eta}$。由[周期磁化率的二分](../disorder/charge.md#从周期磁化率到下界)，在 $\beta\in\mathcal D_N$ 有 $M_\infty(h)\ge c h^{1/(3-\eta)}$。其中 $\eta=0$ 给 $1/3$，任意固定 $0\le\eta<4/5$ 都改进 $5/11$。这一步不涉及随逆温的单调性。

已证的是 (1)。过去上的 FKG 只给条件均值的单调性，并未给 $A_i(q),B_i(q)$ 这两个条件协方差相反的单调性。它们同取在一份过去上，不能把各自的一阶界直接相乘。把 $Z$ 符号换成另一个圆周也可沿用上述证明，此时取四轴中的第一块平方长度占比作均匀参数，(2) 中的速度换成 $2x_i y_i/d_i^2$。三轴版本不要求多出一根轴。
