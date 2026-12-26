# 有序余弦 XY 的一枚点荷和远处场

**研究推导，待复核。** 采用[固定格距的三向压强与费用](xy.md#方向和二次系数)，有序温度，即固定 $\beta$ 下最大磁化严格正，$\sigma=\rho_\beta>0$ 为自旋刚度。这里先对原格大荷的连续变分式工作。它的密度 $A$ 只假定立方对称，不能在点旁直接以径向场代替极小场。

## 单荷常数

记 $G=A^*$。对 $b\in\mathbb R$ 定义
$$
      \psi_\beta(b)=\min_{\operatorname{div}v=b\delta_0}
                                \int_{\mathbb R^3} A(v)\,dx ,
                  \qquad v\in L^1_{\rm loc}.
$$
则
$$
 \boxed{\qquad
          0<\psi_\beta(1)<\infty,\qquad
          \psi_\beta(b)=|b|^{3/2}\psi_\beta(1).
       \qquad}                                                      \tag{1}
$$
令 $m$ 为任意一份极小场。写
$$
 \begin{aligned}
    A_T(v)&=T^4 A(v/T^2),&
    G_T(h)&=T^4 G(h/T^2),\\
    m_T(x)&=T^2m(Tx),&
    h_T(x)&=\nabla A_T(m_T(x)),\\
    g(x)&=\frac{b x}{4\pi|x|^3},&
    \Phi(x)&=\frac{b}{4\pi\sigma |x|}.
 \end{aligned}
$$
$T\to\infty$ 是第二次长度放大。存在势 $\phi$ 和 $\phi_T(x)=T\phi(Tx)$，使 $h_T=-\nabla\phi_T$。对每个 $r>0$，
$$
 \boxed{\begin{aligned}
     &m_T\to g\quad\text{于强缓增分布},\qquad
       \phi_T\to\Phi\quad\text{于点外局部 }L^2,\\
     &\int_{|x|>r} A_T(m_T-g)\,dx
         +\|h_T+\nabla\Phi\|_{L^2(|x|>r)}^2 \to0,\\
     &\int_{|x|>r} A_T(m_T)\,dx,\
            \int_{|x|>r} G_T(h_T)\,dx
                    \ \longrightarrow\
            \frac1{2\sigma}\int_{|x|>r}|g|^2\,dx .
 \end{aligned}}                                                     \tag{2}
$$
此处不要求 $m$ 平方可积。倒数第二行是对随尺度改变的密度取积分。

## 极小点和势

由[增长式 (7)–(8)](xy.md#方向和二次系数)，记 $H(s)=s\log(1+s)$，则
$$
     cH(|v|)\le A(v)\le K H(|v|),\quad
       \operatorname{Lip}(\nabla A)\le\sigma^{-1},\quad
       \frac\sigma2|h|^2\le G(h)\le\beta\sum_i(\cosh h_i-1).
                                                                    \tag{3}
$$
常数 $K$ 的存在用 $H$ 在零附近二次且在无穷处与 $B(s)=s\log(2+s)$ 同阶。$g$ 在点旁及远处均有有限 $A$ 积分，故按[积分费用的紧性](flow.md#费用和闭集上界)极小场存在，非零荷的最小值严格正。取 $m_1$ 为单位荷可行场，$\operatorname{sgn}(b)m_1(x/\sqrt{|b|})$ 给 $b$ 荷可行场，反向相同，得 (1)。

对紧支光滑无散变分求导，得 $h=\nabla A(m)$ 在全空间旋度为零。由 (3) 和沿任意单位方向取长度 $|m|$ 的差商，
$$
          |h|\le K\log(1+|m|),\qquad
          A(m)+G(h)=m\cdot h\le K H(|m|).
$$
特别 $h\in L^p$ 对每个 $2\le p<\infty$ 成立。故有唯一 $\phi\in L^6$ 使 $h=-\nabla\phi$，由齐次一阶二次 Sobolev 空间的梯度闭包得到。用 $p=4$ 及单位球上的 Sobolev 嵌入，$\phi$ 有界连续且在无穷远趋零。

以下对任意有限费用场 $v$，散度为有限个点量 $\rho$，及任何连续有界势 $u\in L^6$，$\nabla u\in L^2$ 且 $\int G(\nabla u)<\infty$，有
$$
                  \int v\cdot(-\nabla u)=\langle\rho,u\rangle .
                                                                    \tag{4}
$$
被积函数绝对可积由 Fenchel 及 $G$ 偶性。对紧支 $u$ 先用光滑卷积核，$G$ 作用在卷积梯度上至多为 $G(\nabla u)$ 的卷积，故这些函数一致可积，用同一 Fenchel 界和几乎处处收敛即可恢复。一般先在半径 $R$ 至 $2R$ 处按导数 $K/R$ 截断。新增梯度项 $w=u\nabla\chi$ 的模趋零且 $\|w\|_2\to0$，由 $u\in L^6$。其配对直接用 $\int_{|x|>R} A(v)+\int G(w)$ 控制。
截后梯度的 $G$ 可积性用
$$
          G(a+z)\le K_M[G(a)+|z|^2]\qquad(|z|\le M).               \tag{5}
$$
在 $|a|\le1$ 上用 (3)，其余用[同一最大坐标的指数两面界 (7)](xy.md#方向和二次系数)即可。该证明也给 (5) 在 $G_T,\ T\ge1$ 时使用同一常数。

代 $v=m,u=\phi$，Fenchel 取等。故
$$
           \psi_\beta(b)=
             \max_u\left[b u(0)-\int G(\nabla u)\right]
                           =b\phi(0)-\int G(h).                    \tag{6}
$$
这里最大值取 (4) 中的势类。因 $G-\sigma|\cdot|^2/2$ 凸，极大势唯一，梯度相同且在 $L^6$ 后常数也相同。因此全部极小场有同一份势。

## 只用立方反射

取 $b>0$，反号荷由取负得到。以 $|\phi|$ 作比较得 $\phi\ge0$。以 $\min(k,\phi)$ 作 (4) 的测试，得到
$$
       \frac\sigma2\int_{0<\phi<k}|\nabla\phi|^2
                     \le \int_{0<\phi<k}m\cdot h\le bk .
$$
对同一测试用 Sobolev 得 $|\{\phi\ge k\}|\le K_b k^{-3}$。下面从此积分界得到点态界。

按[镜像匹配](../dilution/mirror.md#对偶势和极化)的做法，只取法向为 $e_i$ 或 $e_i\pm e_j$ 的平面。将反射对中较大的势放在原点所在半空间，较小的放在对侧。两边迹相等，最大、最小值在 Sobolev 类中仍有效。反射的正交部分是带号坐标置换，所以 $G$ 积分不变，而源处的线性项不减。由 (6) 的唯一性，$\phi$ 本来就具有这些次序。过原点的反射给精确对称性。

给定 $x\ne0$，令 $M=|x|_\infty$。由坐标反射 $\phi(x)\le\phi(M,0,0)$。以 $x_1-x_2=M/2$ 反射后得到 $\phi(M,0,0)\le\phi(M/2,M/2,0)$，再以 $x_2-x_3=M/4$ 反射，得到上界 $\phi(M/2,M/4,M/4)$。故中心立方 $[-M/4,M/4]^3$ 上 $\phi$ 都不小于 $\phi(x)$。由弱三次界及有界性，
$$
                      |\phi(x)|\le K_b/(1+|x|).                     \tag{7}
$$

取 $E(R)=\int_{|x|>R}[A(m)+G(h)]$。取从 $R/2$ 以内的零升至 $R$ 以外的一的切口 $\eta$，$|\nabla\eta|\le K/R$。以 $\eta\phi$ 作 (4) 的测试，按 (7)，
$$
  E(R)\le\int\eta m\cdot h
       =\int \phi m\cdot\nabla\eta
       \le\tfrac14 E(R/2)+\tfrac14\int G(4\phi\nabla\eta)
       \le\tfrac14 E(R/2)+K_b/R
$$
对 $R\ge1$ 成立。迭代得 $E(R)\le K_b/R$。
在 $R<|x|<2R$ 将 $m$ 按模大于一及不超过一分开，前者用 $A$ 的一次下界，后者用二次下界和 Cauchy，得该带中一次积分至多 $K_b R$。缩放后，
$$
 \begin{aligned}
       |\phi_T(x)|&\le K_b/(T^{-1}+|x|),\\
       \int_{|x|>r}[A_T(m_T)+G_T(h_T)]&\le K_b/r,\\
       \int_{|x|<r}|m_T|&\le K_b(r+1/T).
 \end{aligned}                                                       \tag{8}
$$
第二式在 $r<1/T$ 用总量 $\int[A_T(m_T)+G_T(h_T)]=T\int[A(m)+G(h)]$。第三式在该段用原单位球的一次积分。所有界对 $T\ge1$ 成立。

## 点外的极限和能量

在 $|x|>r$ 上写 $m_T=m_T^0+m_T^1$，以 $|m_T|\le T$ 的部分为 $m_T^0$。由 (3)、[小密度的刚度 (8)](xy.md#方向和二次系数)及 (8)，
$$
 \|m_T^0\|_2^2+\|h_T\|_2^2\le K_b/r,\qquad
                    \|m_T^1\|_1\le K_b/(rT).
$$
事实上 $A_T(z)=(1/(2\sigma)+o(1))|z|^2$ 对 $|z|\le T$ 一致，其外用凸性沿射线给 $A_T(z)\ge c T |z|$。同理 $\nabla A(z)=z/\sigma+o(|z|)$ 在 $z\to0$ 成立，可用缩放后的凸差商夹逼。因此 $h_T-m_T/\sigma$ 在点外局部一次积分趋零。

按 (8) 及 $|h_T|\le |m_T|/\sigma$，两份场在原点没有集中质量，故任一弱极限 $m_*$ 满足
$$
                    \operatorname{div}m_*=b\delta_0,\qquad
                    \operatorname{curl}m_*=0
$$
于全空间。$m_*-g$ 调和且在半径 $R$ 球上的一次积分为 $O(R)$，平均值公式给出它恒为零。按 (8) 的一次增长控制 Schwartz 有界窗族的远尾，即得 (2) 第一项。对势用 (8) 及离点局部的梯度二阶界取局部强二阶极限，极限梯度为 $-g/\sigma$，由无穷远的衰减确定极限是 $\Phi$。

取点外非负紧支光滑 $\chi$。由 (4) 及高低两部分的界，
$$
 \begin{aligned}
    \int\chi[A_T(m_T)+G_T(h_T)]
           &=\int\chi m_T\cdot h_T
             =\int\phi_T\,m_T\cdot\nabla\chi\\
           &\longrightarrow\int\Phi\,g\cdot\nabla\chi
             =\frac1\sigma\int\chi|g|^2.
 \end{aligned}
$$
其中 $m_T^0$ 用弱二阶收敛，$m_T^1$ 用势的局部上界。左端的第一项由 $m_T^0$ 的小密度二次式及弱收敛给下极限，第二项由 $G_T(h_T)\ge \sigma|h_T|^2/2$ 给下极限，各占右端一半。故两份能量都收敛到该半数，$m_T^0,h_T$ 在离点紧集均强二阶收敛，$A_T(m_T^1)$ 的局部积分趋零。

最后由 $A_T(u+v)\le2A_T(u)+2A_T(v)$ 及 $A_T(z)\le |z|^2/(2\sigma)$，在固定紧环上 $\int A_T(m_T-g)\to0$。在该环上还有 $G_T(h_T)\to |g|^2/(2\sigma)$ 的一次强收敛，因为强二阶收敛给出二次下界项的积分收敛，剩余非负项积分趋零。固定正半径的球面是极限能量零测集，(8) 给外尾，便得 (2) 全部结论。
