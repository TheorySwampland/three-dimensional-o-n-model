# 只有镜面反射正性时的斜边反例

沿用[梯图记号](ladder.md)，令 $u=G_{ac}=G_{bd}$、$v=G_{ad}=G_{bc}$，$D=u^2-v^2$，$S=u^2+v^2$。这里的镜面交换 $a,b$ 以及 $c,d$。下例证明，若允许连接不同镜像位置的跨面边，即使所有边都铁磁，跨面耦合矩阵正定，$I^2/(DS)$ 在 $D>0$ 时仍无统一上界。通常的格点键镜面只在同一镜像位置接线，以下反例不属于后一个类别。

## 六点图

左半有 $a,w,c$，右半为相应镜像 $b,w',d$。两条二步路 $awc,bw'd$ 各边取 $J=\sqrt{2s}$，其中 $s>0$ 小。$ab,cd$ 取 $2s$，$ad,bc$ 取 $K$，其中 $0<K<2s$。跨面相互作用在 $a,c$ 对应的两个位置上由矩阵
$$
\begin{pmatrix}2s&K\\K&2s\end{pmatrix}
$$
给出。它正定。分解为实向量外积之和，分别作用于两个自旋分量，跨面指数即为若干 $F\cdot \Theta F$ 之和。对指数取幂级数，每项是半面函数和其反射的乘积之和，同侧 Gibbs 权也成对，故满足通常的镜面反射正性。此论证不要求镜面对称的自旋对以外还有任何置换对称性。

积掉 $w,w'$，每条二步路产生的角差核为
$$
W_s(t)=I_0\left(\sqrt{4s(1+\cos t)}\right).
$$
去常数后的 $\log W_s(t)$ 的前两个余弦系数记作 $t_1,t_2$。由 $I_0(x)=1+x^2/4+x^4/64+O(x^6)$，
$$
t_1=s-s^2/2+O(s^3),\qquad t_2=-s^2/8+O(s^3).
$$
第 $m$ 次 Taylor 项只含频率不超过 $m$ 的谐波，展开在小 $s$ 下对角变量一致收敛。

## 参数和读数

写
$$
\theta_a=A+\alpha,\quad \theta_b=A-\alpha,\quad
\theta_c=B+\gamma,\quad \theta_d=B-\gamma.
$$
可用独立 Haar 概率参数化，因每个二角同态均满射。置
$$
X=A-B,\quad U=\cos X,\quad V=\cos2X,\quad
P=\cos\alpha\cos\gamma,\quad Q=\sin\alpha\sin\gamma.
$$
再记 $P_2=\cos2\alpha\cos2\gamma$、$Q_2=\sin2\alpha\sin2\gamma=4PQ$。镜像和取实部给
$$
u+v=\langle2UP\rangle,\qquad
u-v=\langle2UQ\rangle,\qquad I=\langle Q_2\rangle.
$$

将 $2s(\cos2\alpha+\cos2\gamma)$ 吸收到两个独立单点参考律中。若 $\Delta=t_1-K$，其余指数为
$$
2(t_1+K)UP+2\Delta UQ+2t_2V(P_2+Q_2)
+\sum_{m\ge3} 2t_m\cos(mX)
  [\cos(m\alpha)\cos(m\gamma)+\sin(m\alpha)\sin(m\gamma)].
$$
这里 $t_m$ 是 $\log W_s$ 的第 $m$ 个余弦系数。

记 $f(s,\Delta)=u-v$。它在原点附近实解析，$f(0,0)=0$，$\partial_\Delta f(0,0)=1/2$。因而有唯一局部实解析函数 $\Delta_*(s)$ 使 $f(s,\Delta_*(s))=0$，且 $f(s,0)=O(s^3)$ 保证 $\Delta_*(s)=O(s^3)$。后一界由下述展开也可直接读出。

## 最低非零阶

在 $\Delta=O(s^3)$ 下，以 $\mathbb E_0$ 记未倾斜的积 Haar 平均。令
$$
A_0=\mathbb E_0 Q^2=1/4,\quad
A_1=\mathbb E_0 P^2Q^2=1/64,\quad
A_2=\mathbb E_0 P^4Q^2=1/256.
$$
分别来自单角矩 $1/2,1/8,1/16$ 的平方。利用 $\mathbb E_0U^2=1/2,\ \mathbb E_0 U^2V=1/4$，得到
$$
\begin{aligned}
u-v&=2\Delta A_0+16 t_2s A_1+O(s^4),\\
I&=16\Delta s A_1+64t_2s^2 A_2+O(s^5).
\end{aligned}
$$

具体地，$u-v$ 的首项来自 $2\Delta UQ$，下一项来自 $2t_2VQ_2$ 和 $4sUP$ 的乘积。$I$ 的两项分别来自 $2\Delta UQ$ 与 $4sUP$ 的乘积，以及 $2t_2VQ_2$ 与 $(4sUP)^2/2$ 的乘积。纯二次谐波平方在第四阶可能产生 $P_2Q_2$，但 $\mathbb E_0 P_2Q_2^2=0$。更高谐波在这两行所需的阶数内都被 $X$ 的正交性消去。独立单点参考律相对于 Haar 是 $1+O(s)$ 倍，保留了 $\alpha,\gamma$ 各自反号的对称性，故以上最低阶系数不变。分母中的非常数修正也不影响所列系数。

代入隐函数得到
$$
\Delta_*(s)=-\tfrac12t_2s+O(s^4),\qquad
I(s,\Delta_*(s))=-s^4/64+O(s^5),\qquad
u+v=s+O(s^2).
$$
故取任意足够小的固定 $s>0$，在 $K_*(s)=t_1-\Delta_*(s)$ 有 $0<K_*<2s$ 且 $D=0,I\ne0$。令 $K$ 从下方趋近 $K_*$，由 $\partial_\Delta f>0$ 得 $D>0$，而 $S$ 保持正、$I$ 趋于非零值。因此 $I^2/(DS)$ 发散。

这个例子没有同址接线情形的奇通道正性。特别地，例中 $I<0$。若引入要求 $I\ge0$ 或要求镜面不含斜边的新前提，应另作分析，不能直接引用该反例。
