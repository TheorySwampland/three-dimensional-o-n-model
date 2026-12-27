# 每个可见根的响应与四阶的剩余项

**研究推导，待复核。** 采用[同一零集的各个管](divisor.md#每份报告的管)的三维最近邻零场模型、取态、W、宽二荷纪录及共同子列。$\Phi$ 是去掉二次项、以主窗四阶亏损的四次根定标的极限。该文的 $P_{\mathcal Q}=(I+\mathcal Q\mathcal A)^{-1}$ 作用于连续实向量场，$\mathscr C$ 为严格未来锥。令
$$
          \mathscr D=\bigcup_{\mathcal Q}P_{\mathcal Q}\mathscr C .
$$
以下只用每份 $\mathcal Q$ 连同 $t\mathcal Q,\ 0\le t\le1$ 一起可用，不假定这个并集凸。

## 多重根的梯度

对实连续场 $f\in\mathscr C$，令 $\lambda$ 为 $\Phi(z f)$ 的实根，重数为 $m$。所有非零根都是实的。定义实线性泛函
$$
        r_\lambda(h)=\frac1m\operatorname*{Res}_{z=\lambda}
                           \frac{\partial_h\Phi(z f)}{\Phi(z f)} .
$$
其分母只以单极进入此比值，即使 $\lambda$ 是重根。则
$$
 \boxed{\qquad
           r_\lambda(f)=1,\qquad
           r_\lambda(h)>0\quad (h\in\mathscr D).
 \qquad}                                                            \tag{1}
$$
特别若 $f$ 只有时间色，则由正交轴的反射，$r_\lambda$ 只读时间分量，是有限正测度。这时 $P_{\mathcal Q}^\top r_\lambda$ 在每份报告下都属于未来锥的对偶。这里转置在连续函数与测度的配对下理解。

证明时在包含 $f$ 的任一有限维实空间上限制。取 $\Phi$ 在 $\lambda f$ 处首个非零齐次项 $B$，次数记为 $m_0$。放大该点再用[各个管上的无零点性](divisor.md#每份报告的管)及 Hurwitz，得
$$
      B(a+\mathrm i h)\ne0
          \quad\text{对该空间中所有实 }a,\ h\in\mathscr D .
$$
故 $B(f)\ne0$，$m_0=m$。特别
$$
          r_\lambda(h)=\frac{\partial_h B(f)}{m B(f)} .             \tag{2}
$$
分子 $\partial_h\Phi(z f)$ 在 $\lambda$ 至少消去 $m-1$ 次，比较首项即得 (2)。该式也表明 $r_\lambda$ 是有界线性泛函。

固定 $h\in\mathscr D$。多项式 $B(x f+h)$ 在 $x$ 上只有实根，没有零根。$h$ 沿连续路径从 $f$ 移到指定地方时这些根保持负号。确实先在 $\mathscr C$ 中接到 $b$，再用 $h=P_{t\mathcal Q}b$。路径按最大模范数连续，$B$ 沿路径按 $\Phi$ 的同一个 $m$ 阶导数计算，在每一处的两维限制上都可用前段结论。因此 $x^{m-1}$ 项除以首项为正，代入 (2) 即得 (1)。该证明同样允许基方向 $f$ 在 $\mathscr D$ 中，只须用同一连通性。

## 只移动一条腿

对任意实连续场 $f,h$ 定义
$$
       C_{2l}(f;h)=-
          \frac{1}{(2l-1)!}
             \partial_h\partial_f^{\,2l-1}\log\Phi(0),
             \qquad l\ge2.
$$
若 $f\in\mathscr C$，有
$$
 \boxed{\begin{aligned}
     C_{2l}(f;h)&=\sum_{\lambda}
                        m_\lambda\lambda^{-2l}r_\lambda(h)
                                                   && (l\ge3),\\
     C_4(f;h)&=\sum_{\lambda}
                         m_\lambda\lambda^{-4}r_\lambda(h)
                                     +r_\infty(h).
 \end{aligned}}                                                      \tag{3}
$$
和式遍历不同实根，$m_\lambda$ 为重数，正负两根都计入。$r_\infty$ 是在原闭锥上非负的有界线性泛函。特别 $l\ge3$ 时，一条腿可以按任意报告单独变换，
$$
                C_{2l}(f; P_{\mathcal Q}h)\ge0
                        \qquad (h\in\overline{\mathscr C}).
                                                                    \tag{4}
$$
此处另外 $2l-1$ 条腿仍在原方向 $f$。第四阶的可见根部分也满足 (4)。未证明当 $r_\infty$ 不为零时可对它作同样的单腿变换。

先设 $h$ 是原闭锥方向。取原格点表的实稳定逼近，再限制在 $z f+y h$ 平面，$y$ 取零的对数导数在 $z$ 上半平面虚部非正。减去原点低次多项式不影响 $z$ 的三次及以上系数。由[相邻导数交错](interlace.md#分母的相邻导数)，每个逼近的 $C_{2l}$ 都是非负留数乘实根的负 $2l$ 次幂之和。用这些留数乘根的负四次幂，放在相应的根倒数处。得到的正测度总质量趋于 $C_4(f;h)$，支撑有统一紧界，因[初始整个函数](divisor.md#初始极限)在原点附近不为零。这里可先在固定格距把实稳定多项式精度取得充分高，再沿格距取对角列。

在每个非零根倒数附近，逼近根群由紧一致收敛给出，留数总和按对应根附近小圆周积分趋于 $m_\lambda r_\lambda(h)$。所以测度极限只有在零处还可多出质量，这就是 $r_\infty(h)$。取 $2l-4$ 次矩即得 (3)。对一般实 $h$ 拆成两个原闭锥方向的差即可。由 $f$ 的一致内点余量和 (1)，全部 $r_\lambda$ 范数有统一上界，故级数绝对收敛，$r_\infty$ 有界线性。最后用 (1) 得 (4)。

对于报告后的严格锥方向 $f=P_{\mathcal Q}g$，$g\in\mathscr C$，(3) 第一行、(4) 也成立，且单腿所用的报告可以与 $f$ 所用的不同。先对多项式 $f$ 用[极限式 (5)](divisor.md#每份报告的管)，让 $h$ 也取同一报告的严格锥原像内的多项式。在同一有限表上取记录。用这份实际后验的稳定逼近，以上证明原封不动，而四次指数从六阶起不影响系数。对其余 $h$ 用线性和稠密性。对一般 $f$ 用多项式逼近时，(4) 直接由连续性传递；(3) 第一行的等式可用同一测度紧性再取限。具体地，按 $h=f$ 计的可见根负四次幂和在邻域中一致有界，由报告下 (3) 的第二行及[切片平方和](curvature.md#结论)得到。该切片平方和的一致界由[两种排列](crossed.md#任意有限分量数)给出，只依赖最大模界。$f$ 在该报告的管内有固定余量，因而 $r_\lambda$ 的范数也一致有界。于是六次以上可一致截去大根，再对有限根群用圆周积分。这也说明任意固定 $l\ge3$ 下 $C_{2l}(f;h)\ge0$ 对 $f,h\in\mathscr D$ 成立。

## 两种情形

若 $\Phi(zf)$ 在某个 $f\in\mathscr C$ 上没有根，则所有 $C_{2l}(g;g)$，$l\ge3$，在 $g\in\mathscr C$ 上都为零。确实对这样的 $g$ 有 $0\le g\le c f$，按未来锥次序。由 (3) 及沿直线求导，
$$
          0\le C_{2l}(g;g)\le c^{2l} C_{2l}(f;f)=0 .
$$
多项式恒等性及偶性给
$$
                      \Phi(w)=\exp\{-C_4(w;w)/4\}.
$$
这是纯四阶情形，(1) 没有可用的根。

否则在每个严格未来方向都有可见根，(4) 来自同一批正响应。对于同一份报告的两个方向 $f,h\in P_{\mathcal Q}\mathscr C$，用多项式窗和[该报告的四次式](divisor.md#每份报告的管) $P$，还有
$$
       C_4(f;h)+\tfrac1{16}\partial_h P(f)
                          \ge \sum_\lambda m_\lambda\lambda^{-4}
                                                   r_\lambda(h).
$$
这是第二行用在 (5) 的极限上。由[整盒切片](erase.md#结论)，$P=0$。故在同一份报告的原像锥里，$C_4$ 减去可见根和以后仍有单腿非负性。这里没有让两种方向分别选取不同报告。
