# 高精度报告的逐份超额

研究推导，待复核。把[高斯边报告的自相互作用](../resample/margin.md)从 $3|S|^2$ 改成 $c|S|^2/2$。在有界度的标量及圆周图上，报告斜率允许超过 $c$ 达到 $\kappa\sqrt c$ 量级。此处 $c$ 可以逐点选取，所有结论都在固定每份报告后成立。下文[两色配置](sublattice.md)用它消去一色自旋。

## 结论

固定 $N\ge3$，$a\in\{1,2\}$，$d=N-a$。取有限图，点变量 $S_i$ 为实数或复数，作用与测试分别是
$$
   \sum_{ij}J_{ij}\operatorname{Re}(S_i\bar S_j)+
                 \sum_i b_i\operatorname{Re} S_i ,
   \qquad \operatorname{Re}\prod_i S_i^{k_i}\bar S_i^{n_i},
$$
其中 $J,b\ge0$，次数为非负整数。各点取独立的旋转不变先验，实数时即符号对称。只在一点变动先验，设其余模长上界为 $R$，本点 $b_i+R\sum_j J_{ij}\le A$。取均匀球面先验 $(X,U)\in S^{N-1}\subset\mathbb R^a\oplus\mathbb R^d$，本点
$$
            S=l X,\qquad
      \text{先验另乘}\quad
                e^{c|S|^2/2+l z U_1},\qquad z\ge0 .
$$
取任意正紧区间 $I$。存在 $c_0<\infty,\ \kappa>0$，只依赖于 $N,I,A$。在 $c\ge c_0$ 时，沿 $l\in I$ 增大，只要
$$
                \boxed{\qquad dz/dl\le c+\kappa\sqrt c,\qquad}      \tag{1}
$$
测试均值就不减。两点参数间满足同一割线条件即可，作线性插值。可以逐点应用，系数 $J,b$ 也允许不减。没有要求 $k_i,n_i$ 或图的大小有上界。若只用 $dz/dl\le c+K$，则 $K$ 为任意给定常数，取 $c$ 充分大即可。

## 有界的线性作用

给定本点平方模长 $q$，记余图配分为 $Z(q)$，包含本点均匀方向，测试均值记为 $F(q)$。将 $Z(0)$ 归一为一。若本点模长为 $r$，该点的线性作用写成 $r B$，$|B|\le A$。因而
$$
     Z(q)=\sum_{n\ge0}\frac{q^n\mathbb E_0 B^{2n}}{(2n)!},\qquad
        0\le Z'/Z\le A^2/2 ,
$$
其中 $\mathbb E_0$ 指去掉这项线性作用后。$Z,Z',Z''$ 在 $0\le q\le(\max I)^2$ 一致有界，$Z$ 有非负系数。

此外 $Z(q)^2F'(q)$ 的幂级数系数全非负。事实上先把 $r$ 当作变量。测试中的本点尺度贡献是 $r$ 的非负整数幂，微分这一因子后由通常的单项式展开得到非负系数。微分作用所得的协方差乘回配分平方，是两份测试之差乘两份 $B$ 之差的积分的一半。[标量](../resample/moment.md)或[带号半径的两角展开](../resample/disk.md#用带号半径作两副本比较)给每阶非负性。这里将本点当作独立均匀号或单位圆，$r$ 只乘在测试及相应的边、场上，故保留 $r$ 的次数也一样成立。由本点反号，微分前仅出现偶次幂，除以 $2r$ 即得所述断言。特别地，取 $B_0=1+A^2$，则
$$
                    F'\ge0,\qquad e^{B_0 q} F'(q)\ \text{非降}.        \tag{2}
$$
下文只需 (2)。固定 $l$ 降低 $z$ 会增加均值，因为给定 $q$ 后垂直场的积分是 $\Phi_d(z\sqrt{l^2-q})$，降低 $z$ 给出的比值随 $q$ 不减。$\Phi_j$ 是 $j$ 维单位球面第一坐标的指数矩。故只须证 (1) 取等号处的方向导数。

## 两根以上的垂直轴

先取 $d\ge2$，记 $D=c+\kappa\sqrt c$。本点 $q$ 的实际密度为
$$
       \rho(q)\ \propto\
       q^{a/2-1}(l^2-q)^{d/2-1}
                    e^{c q/2}\Phi_d(z\sqrt{l^2-q})Z(q),
                          \qquad 0<q<l^2.
$$
写 $y=l^2-q$，$m_d=(\log\Phi_d)'$。在 $z'=D$ 时，未归一密度的对数导数为
$$
     P(y)=\frac{(d-2)l}{y}
            +(D y+l z)z\,\frac{m_d(z\sqrt y)}{z\sqrt y}.
$$
零点取连续值。它关于 $y$ 先降后升，允许一段为空。确实按[球面指数矩的简单分式](../../../ising-to-o-n/work/phase-diagram/signal.md#得分至多先降后升)，$m_d(v)/v=\sum_j 2/(v^2+\alpha_j)$，$0<\alpha_1<\alpha_2<\cdots$。故
$$
      P'(y)=-\frac{(d-2)l}{y^2}+
             2z\sum_j\frac{D\alpha_j-l z^3}{(z^2 y+\alpha_j)^2}.
$$
随 $y$ 增大，较大 $\alpha_j$ 的相对权增大，而系数只从负变正。第一项可视作参数零。$z=0$ 可直接计算。

因此关于 $q$ 的密度导数符号依次至多为正、负、正。支撑端点的导数在 $d=2$ 时另加正原子，$d>2$ 时没有原子，密度导数可积。总质量导数为零，故上尾的导数至多从负变正一次。由 (2)，只要证明
$$
      \frac d{dl}\mathbb E_\rho f(q)\ge0,\qquad
                       f(q)=1-e^{-B_0 q},                            \tag{3}
$$
便可将 $f'$ 换成 $F'$ 对上尾导数积分。这里 $Z$ 已计入 $\rho$，不需对余图作另一次比较。

### 远离球面时

用反证法。若无 $c_0,\kappa$，可取 $c\to\infty,\ \kappa\downarrow0$ 的反例列。取子列使 $l\to l_0\in I,\ z/c\to r_0\in[0,\infty]$。若 $r_0>l_0$，则最终 $P'(y)\le0$ 在整个 $0<y\le l^2$ 上成立，已经有随机序。为此置 $v=z\sqrt y,\ e(v)=v m_d'(v)/m_d(v)$，只需
$$
               D\le l z^2\,\frac{1-e(v)}{v^2(1+e(v))}.
$$
这是对 $P$ 的第二项求导。右侧除去 $l z^2$ 后在每个有界闭区间有严格正下界，由简单分式知 $e(v)<1$，零点用泰勒展开。$v\to\infty$ 时 $e(v)\to0$，用球面切片中 $v(1-U_1)$ 的一、二阶矩有界即得。因此大 $v$ 时右边至少为 $(1-o(1)) z/l$，由 $v\le zl$ 得到矛盾。以下只需 $r_0\le l_0$。

### 到切平面的距离

令
$$
        p=l-l U_1,\qquad J=p(2l-p),\qquad
        q=J V,\qquad V\sim\operatorname{Beta}(a/2,(d-1)/2).
$$
这里 $V$ 的律指未倾斜的条件律。将 $U_1$ 的球面切片与两项指数相乘，提出不含 $p,V$ 的因子，得到
$$
  \begin{aligned}
      d\mu(p)&\ \propto\
           e^{-c p^2/2-(z-cl)p}
           J^{(N-3)/2}\,\mathcal Z(J)\,dp,\quad 0<p<2l,\\
      \mathcal Z(J)&=\mathbb E_V[e^{-cJ(1-V)/2}Z(JV)] .
  \end{aligned}                                                       \tag{4}
$$
记 $\mathbb E_J$ 为 $V$ 乘括号中权后的归一均值，$g(J)=\mathbb E_J f(JV)$。有一致常数使
$$
   0<c_1\le g'(J)\le C,\qquad
   \mathcal Z(J)\asymp(1+cJ)^{-(d-1)/2},\qquad
   \mathbb E_J(1-V)^k\le C_k(1+cJ)^{-k}\quad(k=1,2).
$$
后两式在 $V=1/2$ 处分开积分即得。第一式由
$$
   g'(J)=\mathbb E_J[V f'(JV)]
      +\operatorname{Cov}_J\!\left(f(JV),\frac{cV}2+
                                      V(\log Z)'(JV)\right).
$$
两项均非负，因 $u Z'(u)/Z(u)$ 是幂级数次数的均值，随 $u$ 不减。第一项有正下界。上界对含 $c$ 的协方差用 $C cJ\operatorname{Var}_J V\le C$ 即可。

沿 $z'=D$，(4) 给出
$$
  \begin{aligned}
    \frac d{dl}\mathbb E_\rho f
     &=2\mathbb E_\mu[p g'(J)]
        +\operatorname{Cov}_\mu(g(J),L(p))
        -\kappa\sqrt c\,\operatorname{Cov}_\mu(g(J),p)+E_{\rm end},\\
    L(p)&=\frac{N-3-cJ\mathbb E_J(1-V)}{2l-p}
                      +2p\,\mathbb E_J[V(\log Z)'(JV)] .
  \end{aligned}                                                       \tag{5}
$$
端点项只在 $N=3$ 出现，是 $2\mu(2l)[f(0)-\mathbb E_\rho f]$，这里 $\mu(2l)$ 表示密度左极限。

### 误差相对于主项消失

令 $u=l-z/c$，$s=c^{-1/2}$。当 $u<0$ 再令 $h=(\sqrt c+c|u|)^{-1}$。由 (4)，
$$
 \begin{array}{c|c|c}
       &\mathbb E_\mu p &\operatorname{Var}_\mu p\\ \hline
   u\ge0 &\asymp u+s &O(s^2)\\
   u<0   &\asymp h   &O(h^2).
 \end{array}                                                         \tag{6}
$$
并且在 $\mu$ 和 $p\,d\mu/\mathbb E_\mu p$ 下都有 $p\to l_0-r_0,\ cp\to\infty$ 依概率成立。详细地，在 $p\le3l/2$，高斯因子之外的权可比于
$$
                 c^{-(d-1)/2}\,p^{a/2-1}
                      \left(\frac{cp}{1+cp}\right)^{(d-1)/2}.
$$
当 $u/s$ 非负有界时令 $p=s x$，取 $1\le x\le2$ 给出归一常数下界，$x^{a/2-1}$ 乘平移高斯给上界。当 $u/s\to\infty$，令 $p=u+s x$。在 $p\ge u/2$ 除去 $u^{a/2-1}$ 后可用常数乘标准高斯控制，$0<p<u/2$ 即使附加 $x^2$ 也只付出 $u/s$ 的多项式乘 $e^{-u^2/(8s^2)}$。当 $u<0$ 时 $u\to0$，$ch\to\infty$，令 $p=h x$ 后指数为 $-(h/s)^2x^2/2-(1-h/s)x$，有统一指数尾，同样取 $1\le x\le2$ 给下界。这些估计也控制加一份 $p$ 的情形。$p>3l/2$ 的部分与归一常数相比指数小，因为 $u\le l$，这一结论在乘 $|L|$ 后仍成立。若 $N>3$，用 $J^{(N-3)/2}/(2l-p)$ 可积。若 $N=3$，分子首项消失，剩余商至多 $C c$。端点项也指数小。

当 $cJ\to\infty$ 时，$cJ\mathbb E_J(1-V)\to d-1$，由 $cJ(1-V)$ 换元即得，$Z\ge1$ 及一致一阶导数界保证对余图一致。又 $(\log Z)'$ 一致有界且等度连续。故 $L$ 减去在 $p=l_0-r_0$、$l=l_0$ 处把 $cJ\mathbb E_J(1-V)$ 换成 $d-1$、第二项把 $V$ 换成一后的常数，在上述两份概率下均依一阶均值趋零。该常数允许随图改变。因 $g(J)\le C p$，(5) 第一个协方差为 $o(\mathbb E_\mu p)$。第二个协方差乘 $\kappa\sqrt c$ 后至多为 $C\kappa\sqrt c\operatorname{Var}_\mu p=o(\mathbb E_\mu p)$，由 (6) 即得。主项至少 $2c_1\mathbb E_\mu p$。这证明 (3) 并排除了反例列。

## 一根垂直轴

余下情形是 $N=3,a=2$。这时球面切片恰好均匀。用上节 $p,J,u,s$，有 $q=J$，$p$ 的密度 $\mu$ 是 $[0,2l]$ 上截断的均值参数 $u$、方差参数 $s^2$ 的高斯密度 $\phi$，乘 $Z(J)$ 后归一。故 $\mu\asymp\phi$。不再对 $q$ 的移动端点求密度导数，直接算
$$
   \frac d{dl}\mathbb E_\mu F(J)
    =2\mathbb E_\mu[pF'(J)]+\operatorname{Cov}_\mu(F(J),W(p))
                  +2\mu(2l)[F(0)-\mathbb E_\mu F(J)],
       \qquad W(p)=2p(\log Z)'(J)-\kappa p/s .
$$
记 $G(p)=F'(J(p))$，
$$
           M=\int_0^{2l} p\,G(p)\phi(p)\,dp .
$$
第一项至少 $c_2 M$，$c_2>0$。据 (2)，若 $0\le p\le p'\le l$ 则 $G(p)\le C G(p')$。

取 $m=\int p\phi(p)\,dp$，定义
$$
  \tau(p)\phi(p)=\int_0^p\!\!\int_p^{2l}(v-w)\phi(v)\phi(w)\,dv\,dw
       =\int_0^p(m-w)\phi(w)\,dw=\int_p^{2l}(v-m)\phi(v)\,dv .
$$
有 $\tau\le s^2$。确实若 $m\ge u$ 用右端的后式，把 $m$ 换成 $u$ 再积分，否则用前式。取两独立副本并将 $F(J)$ 的差沿中间区间积分，得到
$$
   |\operatorname{Cov}_\mu(F(J),W)|
         \le C(1+\kappa/s)\int_0^{2l}G(p)\tau(p)\phi(p)\,dp .
$$
右侧积分至多 $C s M$。证明如下。若 $u\ge-s$，在 $p\le s$ 有 $\phi(p+s)\ge e^{-3}\phi(p)$，且 $G(p)\le C G(p+s)$。平移到 $[s,2s]$ 再用 $s^2\le sp$ 即可。若 $u<-s$，令 $h=s^2/|u|<s$。则 $m\le C h$，因为 $\phi(p)/\phi(0)=e^{-p/h-p^2/(2s^2)}$。在 $p\le h$ 用左积分得到 $\tau(p)\le C h p$。在 $p\ge h$ 用右积分和 $\phi(v)/\phi(p)\le e^{-(v-p)/h}$ 得 $\tau(p)\le ph+h^2$。故全程有 $\tau(p)\le C s p$。

最后，端点项绝对值至多 $C\phi(2l)\int_0^l G(p)\,dp$。对 $s\le p\le l$，因 $u\le l$，
$$
       \frac{\phi(2l)}{\phi(p)}
                     \le e^{-p(2l-p)/(2s^2)}\le e^{-l/(2s)} .
$$
对 $0<p<s$，将 $G(p)$ 放大为 $C G(p+s)$ 并在 $p+s$ 用同一估计。故端点项为 $o(M)$。先取 $\kappa$ 足够小，再取 $c$ 充分大，协方差与端点项合计小于主项，除非主项为零，此时 $F$ 为常数。这证明 (1) 的最后一种情形。
