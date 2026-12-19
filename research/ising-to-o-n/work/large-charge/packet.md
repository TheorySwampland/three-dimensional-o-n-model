# 相邻平均荷的首态给出无条件的多能级上界

取三维临界最近邻 XY，$\beta=\beta_\chi$，在题设原自由截面 $B_R$ 取刚度纪录 $T=\mathcal T_R$。用全格自由纵场磁化 $M(t)$ 定义
$$
 H M(H)=T/R^3,\qquad 0<h\le H/2,\qquad \epsilon=h/H .
$$
在这个截面上，$Q$ 是整层旋转荷，$D$ 是时间卷积，$U$ 是层内作用，$X$ 是层余弦和。用时间边中点的传递
$$
 B_v=e^{vQ/2}D^{1/2}e^{U+hX}D^{1/2}e^{vQ/2},
 \qquad P_v=B_v/\lambda_{v,h},\quad P_v b_v=b_v,\quad \|b_v\|=1 .
$$
$\lambda_{v,h}$ 是首值，$b_v$ 的角 Fourier 系数严格正。与[原层算子](growth.md) $e^{hX/2}e^{vQ}K_Re^{hX/2}$ 非零谱相同，因两者分别为同一算子的两个平方积。按重数将 $P_v$ 的本征值依次写为 $e^{-m_j}$，$0=m_0<m_1\le m_2\le\cdots$。记
$$
 W(v,h)=\log(\lambda_{v,h}/\lambda_{0,0}),\qquad
 J(v,h)=\partial_v W(v,h).
$$
按[平均荷定理](mean.md)令 $I=[\alpha T,2\alpha T]$，对每个 $p\in I$ 由 $J(v(p),h)=p$ 确定 $v(p)$，记对应的能级为 $m_k(p)$。$p$ 是实数。

## 结论

任给 $0<\eta<1$，存在 $c_\eta,C_\eta>0$，使对充分大的纪录 $T$，有一个长度至少为 $(1-\eta)|I|$ 的子集，在其上**同时**有
$$
 \boxed{\qquad R m_k(p)\le C_\eta\left(k\sqrt\epsilon+\frac{k^2}{T}\right)
               \qquad (1\le k\le c_\eta T).\qquad}                     \tag{1}
$$
常数除 $\eta$ 外只依赖模型，子集允许依赖 $h,R$。特别取 $h M(h)=R^{-3}$，有 $1/T\le\epsilon\le T^{-1/2}$，故在上述集合上，
$$
 \boxed{\qquad
 \#\{j\ge1:m_j(p)\le1/R\}\ \ge\ c'_\eta/\sqrt\epsilon
                      \ \ge\ c'_\eta T^{1/4} .\qquad}                   \tag{2}
$$
不再要求第一激发能有任何下界。[相位与实偏移试探](grid.md)在割面荷方差大时已经给出多能级。这里用附近不同偏移下的首态，各取一段互不重叠的荷，再放入同一算子。关键是截到很窄的荷区间时，能量和范数平方同时变小。

## 相邻割面的局部估计

在一个给定偏移下省略下标，在 Fourier 基上给 $(n,n')$ 赋概率
$$
 b(n)P(n,n')b(n').
$$
写 $q=q(n),q'=q(n')$ 为两次总荷，$d=q'-q$，$p_*=\mathbb E q$，$V=\operatorname{Var} q$，$A=\mathbb E d^2$。对称性给 $\mathbb E d=0$。由[相邻割面 (2)、(4)](grid.md)及[平均荷的场导数界](mean.md)，当 $v\in v(I)$ 时，
$$
 p_*=J(v,h),\qquad
 A=2\langle Q b,(1-P)Q b\rangle
 \le h\partial_h W(v,h)\le C\epsilon T/R\le C_* .                       \tag{3}
$$
末步只用 $T\le C R$。以下局部估计只依赖 $C_*$。对任意 $w\ge w_0$ 和任意长度 $2w$ 的实区间 $D_0$，
$$
 \boxed{\begin{aligned}
 \Pr(|q-p_*|\le w/2)&\ge c \min(1,w/\sqrt{1+V}),\\
 \mathbb E[d^2\mathbf1_{\{q\in D_0\}}]
          &\le C A\min(1,w/\sqrt{1+V}).
 \end{aligned}}                                                        \tag{4}
$$
第二式需要控制步幅与当前位置的相关性，不能将它们假设为独立。

**实根与交错。** 先用[相邻割面的有限图逼近](grid.md)及[源荷多项式](interface.md)。由逐点守恒，$q,d$ 分别是第一个割面之前、两割面之间这两组不交顶点的净源量。统一正负约定后，除去各自的固定整数平移，它们的联合生成多项式为
$$
 F(x,y)=\sum_j P_j(x)y^j
$$
的归一化，$F$ 系数非负，且在两个变量均有正虚部时非零。这里对第一组全部正源和清分母后的负源变量乘 $x$，第二组乘 $y$，其他变量保持正实数。时间耦合的 $e^{\pm v}$ 只改变正系数。先在有限多项式上论证。

单变量边缘及每个非零 $P_j$ 只有实非正根，归一化后对应固定整数平移加独立 Bernoulli 和。非空的 $j$ 构成连续整数区间，因 $F(1,y)$ 有相同实根性质。相邻的 $P_j,P_{j+1}$ 根交错。事实上，对 $y$ 求 $j$ 次导后仍稳定，固定上半平面的 $x$，再于 $y=0$ 取对数导数，得到
$$
 (j+1)P_{j+1}(x)/P_j(x).
$$
由 $y$ 根都在闭下半平面，该比的虚部非正。约去公因子后，实极点均为简单极点、留数为正，多项式部分至多一次且斜率非正，这可分别从极点和无穷远处沿上半平面各条射线看出。正实轴上比值为正，故多项式部分为非负常数。于是极点之间各有一个零点，最左还有至多一个，最右没有，常数比值的情形直接成立。

从而在给定步幅 $d=j$ 时，记 $a_j=\mathbb E(q\mid d=j)$，$V_j=\operatorname{Var}(q\mid d=j)$，则
$$
 |a_{j+1}-a_j|\le1,\qquad |V_{j+1}-V_j|\le1 .
$$
这里已把指标移回实际步幅。确实，对应根 $-r$ 的参数为 $u=1/(1+r)$，根零对应必取一，缺一项时可补参数零。两列参数交错，故分别求 $u$ 及 $u(1-u)$ 的和时，差的绝对值至多为该函数在 $[0,1]$ 上的总变差。固定的荷平移对所有 $j$ 相同。

**步幅局部化。** 由全方差分解及对独立副本取差，
$$
 V=\mathbb E V_d+\operatorname{Var}(a_d)\le\mathbb E V_d+A,\qquad
 V_j\ge V-A-|j|-\sqrt A .                                             \tag{5}
$$
这里有限近似时也可取 $A=\mathbb E d^2$，不需要截断阶段的均值恰为零。$d$ 是平移 Bernoulli 和，故 $\mathbb E d^4\le C(A+A^2)$，将独立居中变量的四次方展开后加回均值即可。取 $A\le C_*+1$，这在足够接近极限时成立。

若 $V$ 大于只依赖 $C_*$ 的固定常数，则 $|j|\le V/4$ 时有 $V_j\ge V/2$。由特征函数界 $|\varphi_j(t)|\le\exp(-2V_j\sin^2(t/2))$ 及 Fourier 反演，给定这样的 $j$，任一整数的条件概率至多为 $C/\sqrt V$。给 $D_0$ 内的整数求和后，乘 $j^2$ 再还原步幅分布，所得至多 $C A\min(1,w/\sqrt V)$。其余步幅总贡献至多 $16\mathbb E d^4/V^2\le C A/V^2$。有界 $V$ 时直接用 $A$，即得 (4) 第二式。固定截面上按[两割面逼近](grid.md)先去多项式截断，再令时间柱趋于无穷，实指数矩收敛，故固定整数事件及所需加权和均可取极限。

**中心质量。** 单割面荷为平移 Bernoulli 和的极限，$V$ 足够大时有
$$
 \sqrt V\,\Pr(q=j)
    =(2\pi)^{-1/2}\exp[-(j-p_*)^2/(2V)]+O(V^{-1/2})
$$
对整数 $j$ 一致。具体地，$|t|\le c$ 时居中特征函数的对数为 $-Vt^2/2+O(V|t|^3)$，逐个参数展开，三阶导数由 $C u(1-u)$ 控制。取 $c$ 充分小，特征函数与高斯的差至多 $C V |t|^3 e^{-c' Vt^2}$，积分为 $O(1/V)$。其余圆弧用上述正弦平方界，两个估计都在取极限后保持。对 $|j-p_*|\le\min(w/2,\sqrt V)$ 求和给 (4) 首式。$V$ 有界时先取足够大的固定 $w_0$ 再用 Chebyshev。

## 截断首态

取 $v'=v(p')$，$p'\in I$。取 $\zeta(x)$ 在 $[-1/2,1/2]$ 等于一，在 $[-1,1]$ 外为零，两侧线性过渡。令
$$
 f=\zeta((Q-p')/w)b_{v'}.
$$
由于 $P_{v'}b_{v'}=b_{v'}$ 且矩阵元非负，
$$
 \langle f,(1-P_{v'}) f\rangle
  =\tfrac12\mathbb E\big(\zeta((q-p')/w)-\zeta((q'-p')/w)\big)^2
  \le \frac C{w^2}\mathbb E[d^2\mathbf1_{\{|q-p'|\le w\}}].
$$
最后用了两割面的交换对称。另一方面 $\|f\|^2\ge\Pr(|q-p'|\le w/2)$，故由 (3)–(4)
$$
 \frac{\langle f,(1-P_{v'}) f\rangle}{\|f\|^2}
 \le \frac{C\epsilon T}{R w^2}.                                       \tag{6}
$$
该估计不依赖于 $V$ 的大小。

现在回到共同偏移 $v=v(p)$。取 $a=v-v'$，$y=e^{-aQ/2} f$，总荷支撑不变。因 $B_v=e^{aQ/2}B_{v'}e^{aQ/2}$，有
$$
 \frac{\langle y,P_v y\rangle}{\|y\|^2}
 \ge e^{W(v',h)-W(v,h)+a p'-|a|w}
       \frac{\langle f,P_{v'} f\rangle}{\|f\|^2}.
$$
指数介于 $-|a|(|p-p'|+w)$ 与零之间，因 $W$ 关于偏移的导数单调，两个端点值为 $p,p'$。这些偏移在有限荷支撑上均有界。由 (6) 得
$$
 \frac{\langle y,(1-P_v)y\rangle}{\|y\|^2}
 \le \frac{C\epsilon T}{R w^2}+|v(p)-v(p')|(|p-p'|+w).                  \tag{7}
$$

## 对全部级数用同一个偏移集合

在平均荷轴上考虑正测度 $\mathbf1_I(p)v'(p)\,dp$，总量至多 $C/R$。其中心极大函数大于 $C_1/(\eta R T)$ 的集合长度至多 $\eta |I|$，这里取足够大的固定 $C_1$，使用一维弱 $(1,1)$ 极大不等式。于是在余下的每一个 $p$，对任意 $p'\in I$ 同时有
$$
 |v(p')-v(p)|\le C_\eta |p'-p|/(R T).                                \tag{8}
$$
这里直接在平均荷轴上选集合。

固定这样的 $p$。对于 $k\ge1$，取
$$
 w=w_0\max\{1,\sqrt{T\sqrt\epsilon/k}\}.
$$
选从 $p$ 到 $I$ 边界较长的一侧，以间隔 $3w$ 依次取 $2k$ 个中心，从 $p$ 本身起算。当 $k\le c_\eta T$，有 $6kw\le |I|/2$，只需把 $c_\eta$ 充分减小。由 (7)–(8)，对应的 $2k$ 个归一化试探向量都满足
$$
 \frac{\langle y,(1-P_v)y\rangle}{\|y\|^2}
 \le \frac{C_\eta}R\left(\frac{\epsilon T}{w^2}+\frac{k^2 w^2}T\right)
 \le \frac{C'_\eta}R\left(k\sqrt\epsilon+\frac{k^2}T\right).
$$
这些向量的总荷支撑不交，故正交。对角二次型求和，由变分原理至少为 $\sum_{j=0}^{2k-1}(1-e^{-m_j(p)})\ge k(1-e^{-m_k(p)})$，无需控制非对角矩阵元。因 $T\le C R$，再减小 $c_\eta$ 便有 $1-e^{-m_k(p)}\le1/2$，取对数得 (1)。

在指定场 $hM(h)=R^{-3}$ 处，$M$ 不减、$M(h)/h$ 不增给出前述 $\epsilon$ 范围。于 (1) 取 $k=\lfloor c'_\eta/\sqrt\epsilon\rfloor$，则 $k^2/T\le (c'_\eta)^2$，选小常数即得 (2)。

以上只使用同一根自由柱的不同偏移，先固定截面取时间极限。这里没有额外假设正场二阶矩体积受控。证明中的有限图结构可在其它温度使用，临界论证仍须补充对该族倾斜柱的能级计数上界。例如在某个固定正比例的平均荷集合上若能证明 $1/R$ 以下的激发数为 $o(T^{1/4})$，取更小的 $\eta$ 即与 (2) 矛盾。
