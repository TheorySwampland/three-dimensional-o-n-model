# 撤去层带内的场后再补探针

三维最近邻铁磁 XY 在 $\beta_\chi$ 取正场 $h$，记
$$
 M=M(h),\quad \chi=M/h,\quad H=(hM)^{-1/3},\quad
 m=m_T(h),\quad v=1/(mH),\quad Q(h)=hM\xi(h)^3 .
$$
全格量作自由穷竭，$\xi$ 为横向核的二阶矩长度。零场点积记为 $G$，$X_r=\sum_{|x|_\infty\le r} G(x)$。使用[首达检测](detector.md)的吸收过程，在第 $t$ 层首达点 $i$ 读取尚未取新标记时的状态 $p$，边为 $\beta_\chi p_xp_y$，场为 $hp_x$，相应磁化记为 $m_{p,h}(x)$。保持同一组边而去掉所有场的点积记为 $G_p$。写
$$
 A_p(i,r)=\frac h{m_{p,h}(i)}\sum_{|y-i|_\infty\le r} p_y G_p(i,y).
$$

## 对零场局部磁化率的增益

若 $Q$ 在零附近有界，则对任意固定 $a>0$、充分小的 $h$ 及充分大的 $v$，
$$
 \boxed{\quad
 \limsup_{t\to\infty}\limsup_{\Lambda\uparrow\mathbb Z^3}
 \mathbb E[A_p(i,\lfloor aH\rfloor)\mid \text{首达第 }t\text{ 层}]
       \le C_a v^{-1/5}.
 \quad}                                                               \tag{1}
$$
于是若在这一假设下刚度无界，必有 $v\to\infty$ 的一列场和首达历史，使**每个**固定 $a>0$ 下这个比值趋零。[原检测 (1)](detector.md)仅给 $8a^3$。现在只须在某个固定倍数的半径上证明局部比值的正下界即可，甚至取首达条件均值的正下界也够。

## 任意削弱状态的不等式

设 $p$ 任意，$m_i=m_{p,h}(i)>0$，$K_p$ 为原场 $hp$ 下的横向核。取包含 $i+[-r,r]^3$ 与盒子交集 $D$ 的集合 $S$。令 $D$ 中每点到 $S^c$ 的最大模距离大于 $s\ge1$。置
$$
 \epsilon=\frac h{m_i}\sum_{y\in S}p_y K_p(i,y),\qquad
 F_s(h)=\left\langle X_0\right\rangle_{h\mathbf1_{\{|x|_\infty>s\}}},
 \qquad X_y=\cos\theta_y .
$$
$F_s$ 取未削弱全格自由极限。对 $0<\delta\le1$，
$$
 \boxed{\quad A_p(i,r)\le
     \frac{2\epsilon}{\delta}
     +\frac{2|D|}{H^3}\left[\frac{F_s(h)}M
                      +\frac{\delta X_{2r}}{2\chi}\right].
 \quad}                                                               \tag{2}
$$
这是有限盒内的逐状态估计，没有临界场曲线假设。

先把 $S$ 内的场全部撤掉。再只给 $D$ 补上强度 $u h$，$0\le u\le\delta$，场仍乘 $p_y$。在这一组场下写 $m^u,C^u,K^u$ 为磁化、纵向截断核和横向核。由 Ward 恒等式、横向核逐点随纵场下降以及磁化单调性，
$$
 m_i\ge m^\delta(i)\ge m^0(i)
    \ge\sum_{y\notin S} h p_y K_p(i,y)=m_i(1-\epsilon).
$$
所以补场全过程中的纵向响应满足
$$
     h\int_0^\delta\sum_{y\in D}p_y C^u(i,y)\,du\le m_i\epsilon .      \tag{3}
$$
对于 $y\in D$，先在 $u=0$ 增边增场到全格外场得 $m^0(y)\le F_s(h)$。在补场中用
$0\le C^u(y,z)\le K^u(y,z)\le G(y-z)/2$，故
$$
                 m^u(y)\le F_s(h)+u h X_{2r}/2 .
$$
再用共同幽灵点的 Ginibre 单调性及带同号荷的非负性，
$$
 \begin{aligned}
 G_p(i,y)&\le\langle \cos(\theta_i-\theta_y)\rangle_u\\
          &=2\langle X_i X_y\rangle_u-
                     \langle\cos(\theta_i+\theta_y)\rangle_u\\
          &\le 2C^u(i,y)+2m_i\,[F_s(h)+\delta h X_{2r}/2].
 \end{aligned}
$$
乘 $hp_y/m_i$ 对 $D$ 求和，再在 $[0,\delta]$ 平均即得 (2)。关键是最后一行保留纵向截断响应，这才使 (3) 能够替换原来未撤场的磁化乘积。

## 选择带宽

取 $S=\{y:|y_1-t|\le b\}$ 与盒子取交，$b\ge r+s$。首达时 $\epsilon$ 正是此时给定历史的终点落在 $S$ 的条件概率。对首达事件 $E$，最近邻性给
$$
 \mathbb E[\epsilon\mid E]\le\frac{\Pr(Z\in S)}{\Pr(Z_1\ge t)}.
$$
先固定 $h,t,b$ 送自由盒穷竭，再送 $t\to\infty$，由[远层尾比](detector.md)右侧趋于 $e^{mb}-e^{-m(b+1)}$。因此若 $m(b+1)\le1$，在 (2) 取同一条件均值和上极限可把 $\epsilon$ 换成 $C m(b+1)$。这给出不预设 $Q$ 上界的版本。

以下使用 $Q$ 有界。由[状态方程的推论](../lee/volume.md)及[任意场插值 (4)](armgain.md)，有
$$
 \chi\asymp X_{\lfloor H\rfloor},\qquad
 M\asymp\sqrt{X_{\lfloor H\rfloor}/H^3},\qquad \xi\le CH .
$$
特别地 $X_{2r}\le C_a\chi$。若 $0<\lambda\le1$，令 $H'=H(\lambda h)$、$x=M(\lambda h)/M$。由[滑动红外估计](../infrared/scale.md)，$X_{\lfloor H'\rfloor}/X_{\lfloor H\rfloor}\le C(H'/H)^2$，故 $x\le C(H/H')^{1/2}=C(\lambda x)^{1/6}$，即 $x\le C\lambda^{1/5}$。对 $s\ge10H$，用[远端场 (5)](cluster.md)取 $\lambda=(H/s)^{5/3}$，得
$$
             F_s(h)/M\le C[\lambda^{1/5}+H^2/(\lambda s^2)]
                        \le C(H/s)^{1/3}.
$$
取 $r=\lfloor aH\rfloor$、$s=\lceil H v^{3/5}\rceil$、$b=r+s$、$\delta=v^{-1/5}$。因 $m(b+1)\le C_a v^{-2/5}$，(2) 即给 (1)。

若刚度无界，在纪录上按[正场归约 (2)](length.md)取 $m=c_*/R$，有 $\mathcal T_R\le C Q^{2/3}v$，于是 $v\to\infty$。先逐场取足够远的首达层，再取足够大的自由盒。对固定正整数 $a$ 用 Markov 不等式及对角选择即可使 (1) 的读数同时趋零，非整数用半径单调性。还能保留[原首达检测](detector.md)中的局域稀疏性，因为那些条件也只删去趋零的首达条件概率。该应用在 $\beta_\chi$ 使用了真实自由柱的纪录归约与全格零场红外比较。尚缺证明首达前方未削弱这一事实能排除 (1) 所迫使的退化。
