# 给出若干轴的全部端点以后其余轴的临界报告

**研究推导，待复核。** 采用[极点高斯报告](../onset/report.md)的三维最近邻零场球面、固定有限 $N\ge3$、偶周期磁化率端点的周期热力学极限、W、可积二荷纪录及共同磁根和磁谱子列。使用真实同点竖边，指定 $1\le k<N$，前 $k$ 根实轴读出**全部竖边的实际端点表**，不作分胞。结论也包括只剩一根实轴的情形。

## 端点和条件概率

记 $Y=(Y^A,Y^B)$，$A$ 是前 $k$ 轴，$B$ 是其余 $n=N-k$ 轴，$Y'$ 为独立副本。$K$ 为单色归一协方差，$v$ 为正单位主列，$P=I-vv^{\mathsf T}$，$M=v^{\mathsf T}Y,\ X=P Y$。写
$$
       H=\langle Y^A,(Y')^A\rangle,\qquad
       W=H+\langle Y^B,(Y')^B\rangle,\qquad
       Z_k=\mathbb E e^H,\quad Z_N=\mathbb E e^W .
$$
以 $I=(i_{aj})_{a\le k,j\le n_a}$ 记录按轴排序后每组内均匀排序的竖边位置，所有 $n_a$ 都为偶数。置
$$
    V_I=\prod_{a\le k}\prod_{j\le n_a}Y_{i_{aj}}^a,\quad
    m_I=\mathbb E V_I,\qquad
    \mathsf P_k(I)=\frac{m_I^2}{Z_k\prod_a n_a!},\qquad
    \nu_I(f)=\frac{\mathbb E[V_I f(Y^B)]}{m_I}.
$$
零分母处任取。$\nu_I$ 是正概率，给定 $B$ 轴和 $A$ 轴各自绝对值后，$A$ 轴的符号是相互独立的无场铁磁 Ising，故 $V_I$ 的条件均值非负。按[端点表的展开](../largefield/list.md#三份概率)，先抽 $I\sim\mathsf P_k$，再取两份独立的 $\nu_I$，所得两份 $B$ 轴正是按 $e^H$ 倾斜归一的两层在这些轴的边缘。这里不能把 $V_I$ 本身当成全部自旋的非负密度。

对 $B$ 轴给出精度一的报告 $Y^B+\xi$，其中 $\xi$ 为标准实高斯。记 $w$ 为余模式的独立标准高斯列，律为 $\gamma$。相对于纯噪声的条件报告密度为
$$
            L_I(z)=\nu_I\exp\{\langle z,Y^B\rangle-\|Y^B\|^2/2\}.
$$
为同时包括不加主模负平方的强磁窗，取任意固定 $\beta\ge0$，令
$$
   \begin{aligned}
   F_{I,\beta}(y,w)
       &=\nu_I\!\left[
        e^{h\cdot M^B-|h|^2/2-\beta|M^B-h|^2/2}
        e^{\langle w,X^B\rangle-\|X^B\|^2/2}\right],
                      \qquad h=y/\eta,\quad y\in\mathbb R^n,\\
   F_{I,1}(y,w)&=e^{-|y|^2/\tau} L_I(2v y/\eta+w).
   \end{aligned}
$$
在本页 $\beta$ 仅作平方项的系数，与磁化率端点温度无关。

## 条数以外的信息消失

用同一符号 $\mathcal L$ 表[单层剖面](../continuation/response/ising.md#固定空间分块的双层窗口)的径向函数。记
$$
 \begin{gathered}
         s_I=\tau\sum_a n_a,\qquad
         R_s(y)=\frac{\mathcal L((\sqrt s,y))}
                            {\mathcal L(\sqrt s)},\\
        D=\prod_{j\ge2}(1-\ell_j^2)^{-1/2},\qquad
        L_0(w)=\prod_{j\ge2}(1+\ell_j)^{-n/2}
                   \exp\!\left(\frac{\ell_j|w_j|^2}{2(1+\ell_j)}\right).
 \end{gathered}
$$
余报告乘积在二次均值意义下，平方积分为 $D^n$。则
$$
    \boxed{\qquad
          \mathbb E_{\mathsf P_k}\int
            \left|F_{I,\beta}(y,w)
                       -(1+\beta)^{-n/2} R_{s_I}(y)L_0(w)\right|^2
                          \,dy\,d\gamma(w)\longrightarrow0.
          \qquad}                                                   \tag{1}
$$
在 $\mathsf P_k$ 下，$(\tau n_a)_{a\le k}$ 趋于 $(u_a^2)_{a\le k}$，其中 $u\in\mathbb R^k$ 的概率密度正比于 $\mathcal L(u)^2$。因此在这个积分尺度上，其余轴的整个临界报告只保留一个总数，不必记住各轴分别有多少条，也不必记住实际位置。结论不声称在固定整数条数或固定非零 $y$ 处的条件二次均值收敛。

## 归一常数与平方

记 $I_j^*=\int_{\mathbb R^j}\mathcal L(u)^2\,du$。由[双层的部分临界公式](partial.md#临界空间的维数)，
$$
          \eta^j Z_j\ \longrightarrow\
                 (2\pi)^{-j/2}D^j I_j^*
                             \qquad(j=k,N).
                                                                    \tag{2}
$$
按 $e^H$ 归一的律下，各 $\tau\langle Y^a,(Y')^a\rangle$ 趋于 $u_a^2$，$a\le k$。确实先只用 $M^A\cdot (M')^A$ 倾斜，在 $k$ 维线性化，按[主模积分](layer.md#只给主模耦合)的证明得此极限和所有中心余重叠的联合极限。补上 $A$ 轴余重叠的指数由 (2) 一致可积，极限独立于 $u$。在表中每根第 $a$ 色的边乘 $e^{-\lambda_a\tau}$，正好将单轴作用乘同一系数。对固定 $\lambda_a\ge0$，这个换律因子在 $e^H$ 归一律下有一致二次矩，因为实际耦合改为 $2e^{-\lambda_a\tau}-1\in[0,1]$ 时配分不增。故条数的 Laplace 变换收敛，给出所述条数极限。

记 $\mathbb Q_N$ 为 $e^W$ 的归一律，$\Delta=M^B-(M')^B$。将 $\nu_I$ 两份独立化，先积 $w$ 再积 $y$，用表展开合并 $H$，得
$$
    \mathbb E_{\mathsf P_k}\int F_{I,\beta}^2\,dy\,d\gamma
        =\left(\frac{\pi}{1+\beta}\right)^{n/2}
                  \eta^n\frac{Z_N}{Z_k}\,
                    \mathbb E_{\mathbb Q_N}e^{(1-\beta)|\Delta|^2/4}
        \ \longrightarrow\
                 (1+\beta)^{-n}D^n I_N^*/I_k^* .
                                                                    \tag{3}
$$
这里 $\Delta$ 趋于标准高斯且 $e^{|\Delta|^2/4}$ 一致可积，见[实磁小球](radial.md#实磁参数的小球)。右端也是目标函数的平方范数极限，因为 $R_{|u|^2}(y)^2\mathcal L(u)^2=\mathcal L((u,y))^2$ 且 $R_s(y)\le\mathcal L(y)$，后一个不等式也由下文的完全单调性得到。

## 只倾斜一份的下界

固定 $y$、$\lambda\ge0$ 及只读 $w$ 有限个坐标的非负有界连续测试 $f$。令 $\bar f(X^B)=\int f(w+X^B)\,d\gamma(w)$。用 $q=e^{-\lambda\tau}$，有
$$
  \begin{aligned}
       &\mathbb E_{\mathsf P_k} e^{-\lambda s_I}
                         \int f(w)F_{I,\beta}(y,w)\,d\gamma(w)\\
       &\qquad=Z_k^{-1}\mathbb E
          e^{q H+h\cdot M^B-|h|^2/2-\beta|M^B-h|^2/2}\bar f(X^B).
  \end{aligned}                                                     \tag{4}
$$
这里 $h=y/\eta$ 只加在第一层。将 $q M^A\cdot(M')^A$ 作实高斯积分，在前 $k$ 轴加共同实场 $u/\eta$。于是两层的原始独立实场分别为 $(u,y)/\eta$ 与 $(u,0)/\eta$，(4) 右端等于
$$
 \begin{aligned}
   \frac{(\pi q)^{-k/2}}{\eta^k Z_k}\int_{\mathbb R^k}
       &e^{-(1/q-1)|u|^2/\tau}
               l_R((u,y)/\eta)l_R((u,0)/\eta)\\
       {}\cdot&\mathbb E_{u,y}
        \left[
         e^{q\langle X^A,(X')^A\rangle
               -q|M^A-(M')^A|^2/4-\beta|M^B-h|^2/2}
                                                         \bar f(X^B)\right]du ,
 \end{aligned}
$$
其中 $l_R(b)=e^{-|b|^2/2}\mathbb E e^{b\cdot M}$。在这两根独立实场下，有限模式的中心变量和前 $k$ 轴余重叠的极限均由[初始实场的联合极限](../largefield/pressure.md#初始强场的重叠)给出。两层的场即使不同向也成立，对各层先转标架再取交叉矩阵元即可。极限中实场中心变量和余项相互独立，后 $n$ 轴与前 $k$ 轴也独立。故括号的下极限至少为
$$
            D^k 2^{-k/2}(1+\beta)^{-n/2}
                                 \int f(w)L_0(w)\,d\gamma(w).
$$
按 Fatou 对 $u$ 积分，用 (2)，(4) 的下极限至少为
$$
     (1+\beta)^{-n/2}\int f(w)L_0(w)\,d\gamma(w)
       \ \int_{\mathbb R^k}
              e^{-\lambda |u|^2}R_{|u|^2}(y)
                             \frac{\mathcal L(u)^2}{I_k^*}\,du .
                                                                    \tag{5}
$$
这里没有用某根固定的 $y$ 下带场余重叠的指数矩收敛。

## 剖面比的完全单调性

写 $a_j$ 为单层极点根参数，$\theta=1-\sum_j a_j^2$，$c_j=a_j |y|^2/2$。直接取商，
$$
       R_s(y)=\mathcal L(y)e^{-\theta s |y|^2/4}
            \prod_j\left[
              \frac1{1+c_j}
                  +\frac{c_j}{1+c_j}\frac1{1+a_j s/2}\right] .
                                                                    \tag{6}
$$
即 $R_s(y)/\mathcal L(y)$ 是一个概率的 Laplace 变换。取独立指示量 $B_j$ 的成功概率为 $c_j/(1+c_j)$，另取独立均值一指数变量 $\xi_j$，用
$$
               \lambda=\theta |y|^2/4+
                            \sum_j B_j(a_j/2)\xi_j .
$$
其均值有限，由 $\sum a_j^2\le1$ 即得。这种实现可以对 $y$ 可测地取，例如由同一列独立均匀变量取各指示量。

于是对固定 $y$，在 (4)–(5) 上按该概率取平均并乘 $\mathcal L(y)$，再用 Fatou。左边的 $e^{-\lambda s_I}$ 恰换为 $R_{s_I}(y)$，右边相应换为 $R_{|u|^2}(y)$。最后对 $y$ 积分仍可用 Fatou。用非负有界前缀函数在 $L^2(d\gamma)$ 中逼近 $L_0(w)$，误差由 (3) 和 $R_s(y)\le\mathcal L(y)$ 控制。乘回 $(1+\beta)^{-n/2}$，得到 (1) 中两函数的内积下极限至少为 (3) 右端，证明 (1)。

## 在全耦合图上读取

先按前 $k$ 轴展开实际竖边，后 $n$ 轴用共同的高斯报告。即相对于 $\mathsf P_k(dI)\,dy\,d\gamma(w)$ 的联合密度正比于 $F_{I,1}(y,w)^2$，给定 $(I,y,w)$ 两份后 $n$ 轴是 $\nu_I$ 在报告 $2vy/\eta+w$ 处的独立后验。由 (1) 与 Cauchy，此联合律按总变差可换为密度正比于
$$
                      R_{s_I}(y)^2 L_0(w)^2 .                       \tag{7}
$$
确切归一化用当前 $\mathsf P_k$ 积分。不论在此表上再作何种有界可测筛选，误差都趋零。特别实际表的边缘相对于 $\mathsf P_k$ 的密度，在一次均值下等于
$$
             \frac{I_k^*}{I_N^*}
                         \int_{\mathbb R^n} R_{s_I}(y)^2\,dy+o(1).
$$
从 $\mathsf P_k$ 读完表后补入其余轴的全部竖边，其倾斜代价因此只依赖放大后的总数。这里总变差比较始终保留原来的整数条数。
