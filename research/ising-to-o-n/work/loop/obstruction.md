# 单配对完整相交不能由四阶亏损一致控制

这里给出任意有限图问题的反例，适用于 XY 和 Ising。这个结论排除了一种直接简化 Ising I 的方法。它不排除临界立方格上的受限估计，也不排除先选定部分可切换的相交事件，再对三种配对合计的做法。

## 命题

记 $G_{uv}$ 为单位自旋的点积二点函数。在给定有限图上，给每个端点对 $(u,v)$ 一份带随机访问集 $A$ 的有限正测度 $M_{uv}$。只要求对所有 $x,y$ 成立

$$
\begin{aligned}
M_{uv}(x\in A)&=G_{ux}G_{vx},\\
M_{uv}(x,y\in A)&\le C_0 G_{xy}(G_{ux}G_{vy}+G_{uy}G_{vx}).
\end{aligned}
$$

[双副本开迹](../ising-i/trace.md)在 XY 中给出 $C_0=2$。在 Ising 中可取有源流叠加真空流的源连通分支，$C_0=1$，见 Ising I 所用的 [Visit.lean](https://github.com/TheorySwampland/three-dimensional-ising--lean/blob/fc38d2fad590a89f2e4e4d115aeaa85914555057/research/nonzero-qft/output/NonGaussianQFT/Current/Visit.lean) 中的 `visitTwo_le`。

记 $X_u=s_u^1$，在 Ising 中取 $X_u=s_u$。记 $D(a,b,c,d)=-\kappa_4(X_a,X_b,X_c,X_d)$，固定配对 $(a,b)\mid(c,d)$，令

$$
I_{ab\mid cd}=(M_{ab}\otimes M_{cd})(A\cap A'\ne\varnothing).
$$

即使只看固定耦合 $J>0$ 的有限一维自由链，也不存在只依赖模型、该耦合和 $C_0$ 的常数 $C$ 使 $I_{ab\mid cd}\le C D(a,b,c,d)$ 恒成立。实际上，$I_{ab\mid cd}/(G_{ac}G_{bd}+G_{ad}G_{bc})$ 可随链长至少线性增长。

## 一维链

取路径 $0,1,\ldots,n+2$，各边耦合都为 $J>0$，四个端点为 $a=0,b=1,c=n+1,d=n+2$。链上的自由态可从均匀根自旋和独立边增量生成。XY 的每边角增量密度正比于 $e^{J\cos\theta}$，记其一阶余弦矩为 $t$。Ising 的每边符号增量均值为 $t=\tanh J$。两模型都有 $0<t<1$ 且 $G_{uv}=t^{|u-v|}$。

对 $x,y\in S=\{1,\ldots,n+1\}$，

$$
G_{ax}G_{bx}G_{cx}G_{dx}=t^{2n+2},\qquad
G_{ax}G_{by}=G_{ay}G_{bx},\qquad
G_{cx}G_{dy}=G_{cy}G_{dx}.
$$

在两个测度的乘积下令 $T=\sum_{x\in S}\mathbf1_{x\in A\cap A'}$。记 $\int$ 为不另归一的乘积积分。单访和双访给出

$$
\begin{aligned}
\int T&=(n+1)t^{2n+2},\\
\int T^2&\le4 C_0^2 t^{2n+2}\sum_{x,y\in S}t^{2|x-y|}
\le4 C_0^2\frac{1+t^2}{1-t^2}(n+1)t^{2n+2}.
\end{aligned}
$$

因此 Cauchy–Schwarz 给出

$$
I_{ab\mid cd}\ge\frac{(\int T)^2}{\int T^2}\ge\frac{1-t^2}{4 C_0^2(1+t^2)}(n+1)t^{2n+2}.
$$

而 $G_{ac}G_{bd}+G_{ad}G_{bc}=2t^{2n+2}$。

在 XY 中记 $h=\mathbb E[\cos(2\theta)]$ 为边增量的二阶余弦矩，展开 $e^{J\cos\theta}$ 的非负 Fourier 级数即知 $h\ge0$。先对外侧两条边积分，再对中间 $n$ 条边积分，

$$
\begin{aligned}
\langle X_aX_bX_cX_d\rangle
&=t^2\langle\cos^2\theta_b\cos^2\theta_c\rangle
=\frac{t^2}{8}(2+h^n),\\
D(a,b,c,d)&=\frac{t^2}{8}(4t^{2n}-h^n)\le\frac12 t^{2n+2}.
\end{aligned}
$$

在 Ising 中相应四点矩是 $t^2$，故 $D=2t^{2n+2}$。两式都与上述相交下界排斥任何固定倍数的完整相交上界。

若访问集连通、包含两个端点且总质量为 $G_{uv}$，则还能精确计算。条件化为概率后令 $U$ 为 $A$ 从 $b$ 往右延伸的长度，$V$ 为 $A'$ 从 $c$ 往左延伸的长度，均截在 $n$。单访给出 $\Pr(U\ge j)=\Pr(V\ge j)=t^{2j}$，$0\le j\le n$。两次试验独立且相交等价于 $U+V\ge n$，故

$$
I_{ab\mid cd}=t^2\left[t^{2n}+\sum_{j=0}^{n-1}(1-t^2)t^{2j}t^{2(n-j)}\right]
=(1+n(1-t^2))t^{2n+2}.
$$

这直接适用于 XY 开迹和 Ising 双流源分支。

## 对证明路线的限制

Ising I 中 [Hit.lean](https://github.com/TheorySwampland/three-dimensional-ising--lean/blob/fc38d2fad590a89f2e4e4d115aeaa85914555057/research/nonzero-qft/output/NonGaussianQFT/Current/Hit.lean) 的 `le_hitAt` 会选取第一有源流本身碰到另一个完整分支的事件，允许换掉第一端点的配偶。它在三种配对合计后保住至少两份单访质量。这与本反例相容。在交叉配对 $(a,c)\mid(b,d)$ 中，双访估计会出现 $G_{ax}G_{bx}G_{cy}G_{dy}$，乘上 $G_{xy}^2$ 后对 $x<y$ 恰等于 $t^{2n+2}$，二矩上界增长到 $(n+1)^2t^{2n+2}$ 量级。因而三配对二矩中这些交叉项不能直接丢弃。

链上的增长机制也给出一个有条件的立方格检验。若 $G(x)\asymp(1+|x|)^{-\alpha}$ 且 $0<2\alpha<3$，取两组端点内距 $L$、组距 $R\gg L$，在第一组周围放半径 $r_j=2^j L$ 的整厚环带，限 $4L\le r_j\le R/8$。记环带为 $S_j$，取 $u_j=r_j^{-\alpha}$、$v=R^{-\alpha}$，令 $T_j=|A\cap A'\cap S_j|/(|S_j|u_j^2)$。单访给出 $\int T_j\asymp v^2$，双访给出

$$
\int T_i T_j\lesssim
\frac{v^2}{u_i u_j |S_i||S_j|}\sum_{x\in S_i,y\in S_j}G_{xy}^2.
$$

同带二点平方均值为 $O(r_j^{-2\alpha})$，因为 $\sum_{|z|\le Cr_j}(1+|z|)^{-2\alpha}=O(r_j^{3-2\alpha})$。相邻两带同样估计，隔一带以上时用距离下界。所得跨带因子为 $2^{-\alpha|i-j|}$，对 $\sum_j T_j$ 取 Cauchy–Schwarz 得 $I_{ab\mid cd}\gtrsim \log(R/L)R^{-2\alpha}$。另一方面实分量的配对正相关给出 $D\lesssim R^{-2\alpha}$。这一条件检验不宣称已经证明三维 XY 的幂律。
