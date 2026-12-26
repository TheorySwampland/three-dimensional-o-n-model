# 低荷首能量关于球面本征值的统一解析插值

研究推导，待复核。三维最近邻球面，$2\le N<\infty$ 固定，零场，$\beta$ 在有序紧区间 $J$，截面为任意偶宽 $L$ 的正方周期图。沿用[非角向谱隙](filter.md)的记号。面积 $B=L^2$，$E_q$ 为固定宽度先取无穷时间的第 $q$ 荷首能量，$c_q=q(q+N-2)$。

## 结论

存在 $a,\epsilon,C>0$，使得对充分大 $L$ 有函数 $\Xi_L(\beta,u)$，在复域
$$
                  \operatorname{dist}(\beta,J)<L^{-12},
                              \qquad |u|<a
$$
内全纯，实点取实值，且
$$
 \boxed{\qquad
      \Xi_L(\beta,0)=0,\qquad |\Xi_L(\beta,u)|\le C |u|,\qquad
      L E_q(\beta)=\Xi_L(\beta,c_q/L)
                 \quad(\beta\in J,\ 0\le q\le\epsilon\sqrt L).
      \qquad}                                                       \tag{1}
$$
最后一式在各个整数荷处为精确等式。特别写 $\Xi_L=\sum_{j\ge1} b_{j,L}u^j$ 后，
$$
        |\partial_\beta^k b_{j,L}|\le C_k C_1^j L^{12k},
                   \qquad b_{1,L}=\frac1{2\rho}+O_J(L^{-b})
                                                                      \tag{2}
$$
对某个 $b>0$ 成立。第二式由[小荷的幂次余量 (1)](cap.md#结论)用于 $q=1$ 得到。第一式的要点是 $L$ 的次数不随 $j$ 增大，可在读出温度导数时取足够多的荷展开项。这里没有声称 $\beta$ 方向的解析邻域不随宽度改变。

## 方向投影与截断

先在实 $\beta$ 工作。记 $M$ 为层均值，$n=M/|M|$，$m_0=\inf_J m_*(\beta)>0$。取固定 Lipschitz 函数 $0\le\chi\le1$，在 $[0,m_0/4]$ 上为零，在 $[m_0/2,1]$ 上为一。在真空层律 $\pi$ 上有
$$
                          \pi(|M|<m_0/2)\le C e^{-c L}.               \tag{3}
$$
事实上，立方周期中单层密度为 $K^L(s,s)/\operatorname{Tr}K^L$，保留最大特征值项即知真空层律至多为该分布乘 $\operatorname{Tr}P^L=O(L^{(N-1)/2})$。再用[层均值尾 (3)](aspect.md#结论)。设球面概率为 $\omega$，作等距映射
$$
    U:L^2(\omega)\longrightarrow L^2(\pi),\qquad
               U f=\frac{\chi(|M|)}{(\pi\chi^2)^{1/2}} f(n).
$$
以 $\Pi=1-UU^*$ 记补投影。由共同旋转不变，$U$ 到 $f\mapsto f(n)$ 的算子范数差至多 $Ce^{-cL}$。因此由[补空间谱隙的一致性](cap.md#只需补空间的谱隙下界)，对某个 $\gamma>0$，
$$
         \mathcal D(f):=\langle f,(1-P)f\rangle
                   \ge(\gamma/L)\|f\|^2\qquad(f=\Pi f).              \tag{4}
$$
置 $\phi=M/\max(|M|,m_0/4)$。它作为 $M$ 的函数有统一 Lipschitz 界，且在 $\chi$ 的支撑上等于 $n$。所以各坐标的乘法算子满足 $\phi_i U=U n_i$，且与 $\Pi$ 对易。

## 方向坐标共轭后的补空间

取 $\zeta\in\mathbb C^N$，$P_\zeta=e^{\zeta\cdot\phi}P e^{-\zeta\cdot\phi}$。设 $s,t$ 为平稳一步，$\Delta\phi=\phi(s)-\phi(t)$。由[单步层差共轭](../../../ising-to-o-n/work/uniform-phase-diagram/cylinder/neutral.md#一余轴的时间差)在全层空间的版本，对 $|\zeta|\le\sqrt L$，任意固定 $j\ge0$，
$$
    \mathbb E\big[|f(s)g(t)|\,|\Delta\phi|^j
                          e^{2|\zeta||\Delta\phi|}\big]
                    \le C_j B^{-j/2}\|f\|_2\|g\|_2 .
                                                                      \tag{5}
$$
确实先用 Lipschitz 界，再以 $C_j B^{-j/2}$ 乘沿有限个坐标符号方向的 $e^{a\cdot(M_s-M_t)}$ 之和支配，$|a|\le C\sqrt B$。所引共轭估计将每个算子范数控制在 $e^{|a|^2/(2\beta B)}$ 以下。因而 $\|P_\zeta\|\le C$。

写 $\Delta(\zeta)=P_\zeta-P$。对任意复 $f$ 有
$$
 \left|\langle f,\Delta(\zeta) f\rangle\right|
      \le C\frac{|\zeta|}{\sqrt B}\sqrt{\mathcal D(f)}\,\|f\|_2
                        +C\frac{|\zeta|^2}B\|f\|_2^2 .              \tag{6}
$$
把指数差拆成 $\cosh-1$ 与 $\sinh$。前项用 (5) 的 $j=2$。后项交换两端后只留 $\overline f(s) f(t)-\overline f(t) f(s)$，模至多 $2|f(s)-f(t)|\min(|f(s)|,|f(t)|)$，故由 Cauchy 和 (5) 仍得所称界。对一端常数，同一计算给
$$
 \begin{aligned}
    |\langle f,\Delta(\zeta)1\rangle|+
               |\langle 1,\Delta(\zeta) f\rangle|
       &\le C|\zeta| B^{-1/2}\sqrt{\mathcal D(f)}
                           +C|\zeta|^2B^{-1}\|f\|_2 ,\\
     |\langle1,\Delta(\zeta)1\rangle|&\le C|\zeta|^2/B .
 \end{aligned}                                                       \tag{7}
$$

取固定 $c_0>0$ 充分小，$|\zeta|\le c_0\sqrt L$，$|z-1|\le c_0/L$。由 (4)、(6)，
$$
            \Re\langle f,(z-\Pi P_\zeta\Pi)f\rangle
                      \ge \tfrac12 \mathcal D(f)\qquad(f=\Pi f).
$$
因而在补空间中有逆 $R_\zeta=(z-\Pi P_\zeta\Pi)^{-1}$，$\|R_\zeta\|\le C L$。把其看成从 $\sqrt{\mathcal D}$ 的对偶范数到 $\sqrt{\mathcal D}$ 的算子时范数至多二。可先用 $(\Pi(1-P)\Pi)^{-1/2}$ 在两侧作共轭，所得算子及伴随的实部均至少为单位阵的一半。由此即得逆和范数界。

## 球面上的 Schur 补

未共轭时以 $R_0$ 表示上述逆。定义球面算子
$$
      M(z)=U^*P U+U^*P\Pi R_0\Pi P U ,
$$
本节起 $M(z)$ 专指此算子。它与 $O(N)$ 对易，故在第 $q$ 阶球谐上为标量 $m_q(z)$。在上述 $z$ 圆盘内，$z$ 为 $P$ 在该旋转类型中的特征值当且仅当 $m_q(z)=z$。这是从本征方程先解出 $\Pi$ 分量，另一个分量非零是因补空间有逆。

共轭 $e^{\zeta\cdot n} M(z)e^{-\zeta\cdot n}$ 恰将上式两个 $P$ 及首项 $P$ 换为 $P_\zeta$，将 $R_0$ 换为 $R_\zeta$。只须估一个矩阵元，
$$
 \boxed{\quad
       \left|\left\langle1,e^{\zeta\cdot n}
             (M(z)-1)e^{-\zeta\cdot n}1\right\rangle_\omega\right|
                    \le C/L .
       \quad}                                                       \tag{8}
$$
事实上 $U1$ 到层常数的距离为 $O(e^{-cL})$，按已得粗算子范数可直接替换。首项用 (7) 末行。另两端由 $\Pi1=O_{L^2}(e^{-cL})$ 和 (7) 首行分别在 $\sqrt{\mathcal D}$ 的对偶范数下至多 $C/\sqrt L$，中间用 $R_\zeta$ 的第二个界。特别
$$
                      |m_0(z)-1|\le C e^{-cL},\qquad m_0(1)=1,
                                                                      \tag{9}
$$
前者取 $\zeta=0$ 保留上述指数小误差，后者用真空首值。

## 逐阶的精确差分

对球面算子 $T$ 定义
$$
                \mathcal A T=T-\sum_i n_i T n_i
                           =\tfrac12\sum_i[n_i,[n_i,T]] .
$$
这里 $i$ 遍历内部坐标。若 $T$ 的球谐乘子为 $f(q)$，$\mathcal A T$ 的乘子为
$$
        (\mathcal A f)(q)
          = f(q)-\frac{q+N-2}{2q+N-2} f(q+1)
                          -\frac q{2q+N-2} f(q-1),                  \tag{10}
$$
在 $q=0$ 取 $f(0)-f(1)$。这是因为对 $q\ge1$ 的齐次调和多项式 $Y$，$n_iY$ 的 $q-1$ 次部分是 $\partial_iY/(2q+N-2)$ 限到球面，乘回 $n_i$ 求和用 Euler 等式即可。

置
$$
       p_j(x)=\frac{(-1)^j\prod_{\nu=0}^{j-1}(x-c_\nu)}
                         {j!\prod_{\nu=0}^{j-1}(N+2\nu-1)},
                      \qquad p_0=1 .
$$
有 $\mathcal A p_j(c_q)=p_{j-1}(c_q)$，$j\ge1$。由 $c_{q\pm1}=c_q+1\pm(2q+N-2)$，(10) 把 $c_q^j$ 变成 $c_q$ 的 $j-1$ 次多项式，首系数 $-j(N+2j-3)$。在 $q=0,\ldots,j-2$，对 $p_j$ 的结果又均为零，故得递推。于是每个序列均有精确式
$$
                      f(q)=\sum_{j=0}^{q}
                                     p_j(c_q)(\mathcal A^j f)(0).
                                                                      \tag{11}
$$
例如在 $0,\ldots,q$ 上先按三角基 $p_j$ 展开，再依次施以 $\mathcal A^j$ 读零次即可。

将 (8) 左边内的全纯函数在 $\zeta=0$ 作用 $(\Delta_\zeta/2)^j$，正好得到 $(\mathcal A^j m)(0)$，$j\ge1$。在半径 $c_0\sqrt{L/N}$ 的多圆盘上用 Cauchy，
$$
            |(\mathcal A^j m)(0)|
                       \le C C_2^j(2j)! L^{-1-j} .                 \tag{12}
$$
由于 $j!\prod_{\nu<j}(N+2\nu-1)\ge (2j)!/2^j$，这里的阶乘由 (11) 的分母吸收。

## 复温度与解析插值

说明 (8)、(12) 在所需的复温度邻域依然成立。在原先验 $L^2(\sigma)$ 上工作，将实点 $P$ 换成 $K/\lambda$，$U$ 的乘子多乘归一正首函数 $\psi_0$。这只是实点的酉等价。对实 $\beta_0\in J$，取 $|\beta-\beta_0|\le 2L^{-12}$。核逐点变化的模至多 $C B|\beta-\beta_0|\, K_{\beta_0}$，共轭后同一估计的算子范数除以 $\lambda_{\beta_0}$ 至多 $C B|\beta-\beta_0|$，由 (5) 取绝对值得到。实点真空隙至少 $c/B$，可用[整层隙](../../../ising-to-o-n/work/uniform-phase-diagram/cylinder/gap.md#结论)和[虚角下界](../../../ising-to-o-n/work/phase-diagram/flux.md#二顶部凸性与下界)。在距离首值为该下界固定小倍的圆上用 resolvent 级数，得到首投影在算子范数的变化至多 $C B^2|\beta-\beta_0|$。故可取全纯首函数，按双线性积分 $\int\psi_0^2=1$ 归一，二阶范数变化同阶。

此时 $U^*$ 改用双线性转置，归一化分母也用双线性积分。由于首函数及截断为旋转不变量，乘子从球面空间到层空间的算子范数即其层二阶范数。故 $U$ 及 $\Pi$ 变化至多 $C B^2|\beta-\beta_0|$。$\phi_i$ 与投影的对易仍成立。可在全空间取 $(z-\Pi P_\zeta\Pi)^{-1}$ 再两边乘 $\Pi$。其范数仍为 $O(L)$，由预解式恒等式，(8) 中标量的改变至多 $C L^2 B^2|\beta-\beta_0|$。这保留 (8)、(12)。同理 (9) 的首界在复温度可改用 $O(L^{-6})$，$m_0(1)=1$ 仍精确成立。各实中心的邻域相交时按实轴唯一性拼接，首函数的符号不影响结果。

最后置 $z=1+y/L$，令 $Q_*=\lfloor\epsilon\sqrt L\rfloor$，作有限和
$$
    F_L(y,u)=L[m_0(z)-1]+L\sum_{j=1}^{Q_*}
                                   p_j(Lu)(\mathcal A^j m)(0).
$$
按 (12)，第 $j\ge1$ 项的模至多
$$
                        C C_3^j\prod_{\nu<j} (|u|+c_\nu/L).
$$
先取 $a$ 再取 $\epsilon$ 充分小使 $c_{Q_*}/L<a$，在 $|u|\le a$ 时和的模至多 $C'|u|$。常数项为 $O(L^{-5})$。对 $|y|\le c_0/2$ 用稍大圆盘作一次 Cauchy，$|\partial_y F_L|\le C''(|u|+L^{-5})$。故可使 $F_L$ 将该闭 $y$ 圆盘压缩到自身内部，固定点 $y_L(u)$ 全纯，且 $y_L(0)=0$。于是
$$
                         \Xi_L(\beta,u)=-L\log(1+y_L(u)/L)
$$
满足所需界。

对 $u=c_q/L$、$q\le Q_*$，(11) 给出 $F_L=L(m_q(z)-1)$，因为 $j>q$ 的项逐项为零。实点固定点对应的 $z$ 是相应球谐类型的真实特征值，且距一至多 $c_0/(2L)$。取 $c_0$ 小于[非角向谱隙](filter.md#结论)的常数，由[一致下界](cap.md#只需补空间的谱隙下界)，该范围内只有首副本，故 $z=e^{-E_q}$，得 (1)。最后对两变量各用一次 Cauchy 即得 (2) 首界。
