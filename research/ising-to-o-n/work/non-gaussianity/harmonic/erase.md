# 再加同阶条数的桥不改变旧端点的边缘

**研究推导，待复核。** 三维最近邻零场单位球面，固定有限 $N\ge3$，在偶周期磁化率端点先取周期热力学极限。沿 W 和可积二荷纪录，取[指定桥律](../largefield/remainder.md#图与记号)和[全端点表](catalog.md)的主窗与充分大有限偶周期逼近。主窗 $v$ 取归一后的自旋 $Y$ 的正单位主列，$K v=v$。记 $\Pi_m$ 为 $m$ 条有编号 $v\to v$ 普通桥的未归一共表测度，$p_m$ 为其质量，$\mathcal P_m=\Pi_m/p_m$。

## 读数与结论

在 $k<N$ 个颜色中分成 $b$ 块，每块一根实轴或两根实轴组成的平面。取整数 $\mathbf m=(m_1,\ldots,m_b)$，$m=\sum_j m_j$。将前 $m$ 条桥依次分到这些块。对单实轴，把块内 $2m_j$ 个端点一起均匀打乱。对平面，起点与终点分别在 $m_j$ 枚中均匀打乱，保留它们是起点还是终点。所有打乱使用独立随机数。读出的实际位置表记为 $I$，没有保留哪两个端点属于同一桥。

在 $\mathcal P_{m+j}$ 下只读上述旧表，其律记为 $\Lambda_{\mathbf m;j}$。任取 $0<c<C$、$L<\infty$，
$$
      \boxed{\quad
        \tau^b\!\!
          \sum_{c\le\tau m_i\le C\ \forall i}
             \sup_{0\le j\le L/\tau}
                \|\Lambda_{\mathbf m;j}-\Lambda_{\mathbf m;0}\|_1
                                           \longrightarrow0 .
          \quad}                                                   \tag{1}
$$
$\|\cdot\|_1$ 取绝对质量。不需追加桥数相对旧桥数趋零。这里对旧条数作平均，新条数可依赖旧条数。若每条旧桥只读预定的一枚端点，则[起点的联合平方密度 (3)–(4)](start.md#起点的平方误差)直接给不平均的幂界，且 $m+j$ 可达 $c'\sqrt{\log(1/\eta)}/\tau$。下面只处理每条旧桥的两枚实际端点。

## 允许平面标签的条件报告

用 $V_I$ 为指定位置处的标号乘积，单轴用实坐标，平面的起点、终点分别用
$z=(Y^{a}+\mathrm iY^{a+1})/\sqrt2$ 和 $\bar z$。记 $m_I=\mathbb E V_I$。给定其余未读轴以后，$V_I$ 的条件平均非负。确实可同时固定各实轴的绝对值、各平面的半径及其余轴，实轴按 Ising、平面按 XY 的非负 Fourier 展开即可。给出平面标签时，[表概率与 $\nu_I$](catalog.md#端点和条件概率)的证明仍成立。平面的两份因子互为共轭，其平均相同。

令
$$
        D_{\mathbf m}
             =\prod_{\rm 实轴}(2m_i)!\prod_{\rm 平面}(m_i!)^2,
       \qquad
        C_{\mathbf m}
             =\prod_{\rm 实轴}(2m_i-1)!!\prod_{\rm 平面}m_i! .
$$
两侧都读实际位置的表概率为
$\mathsf P_k(I)=m_I^2/(Z_k D_{\mathbf m})$。每根标号乘同一个 $q$ 的换律仍为全部 $k$ 轴的作用乘 $q$，$s_I=2\tau m$。因此[逐点实场 (1)–(2)](slice.md#结论)中只用总数的证明不变。取 $\beta=0$，将余模式报告的噪声积分掉。对 $0\le x\tau\le L$ 取 $|y|^2=2\tau x$，方向沿一根未读轴，设
$$
             g_I(x)=e^{-x}\nu_I e^{\sqrt{2x}\,M^{k+1}},
                          \qquad M=v^{\mathsf T}Y.
$$
由 Cauchy，对每个固定正紧区间 $J$，
$$
        \mathbb E_{\mathsf P_k}
          \mathbf1_{\{s_I\in J\}}|g_I(x)-R_{s_I}(y)|^2\to0 .         \tag{2}
$$
当 $k=1$ 时，$s_I\in J$ 使[下降阶乘权](slice.md#结论)有一致正下界。实参数 $x$ 在这里不能依表而选，但对所有这类确定参数有一致收敛。

## 只在一侧读实际位置

给定 $\mathbf m$，按 $\pi^{\otimes 2m}$ 独立抽表，$\pi_i=v_i^2$，记为 $\sigma_{\mathbf m}$。把所有标号汇总到 $v$ 后的磁矩是 $C_{\mathbf m}p_m$。在配对展开中，每个实轴的两两匹配、每个平面中从起点到终点的一一匹配都给相同的质量 $p_m$。因此
$$
     \frac{d\Lambda_{\mathbf m;0}}{d\sigma_{\mathbf m}}(I)
          =L_I=\frac{m_I}{C_{\mathbf m}p_m\prod_{i\in I}v_i}.
$$
位置乘积按出现次数计算。令 $Z_k^{(0)}=\mathbb E\exp(M^A\cdot(M')^A)$ 为只在主模式上耦合的配分，$\omega(\mathbf m)=(C_{\mathbf m}p_m)^2/(D_{\mathbf m} Z_k^{(0)})$。则
$$
             d\mathsf P_k=
              \frac{Z_k^{(0)}}{Z_k}
                     L_I^2\,\omega(\mathbf m)\,d\sigma_{\mathbf m}.
$$
两个配分均与 $\eta^{-k}$ 同阶，由[部分临界主模](partial.md#临界空间的维数)。在 (1) 的求和盒内，$p_m$ 有[固定正底](../largefield/remainder.md#停在第-m-条桥)，且 $C_{\mathbf m}^2/D_{\mathbf m}$ 对每个实轴给 $\binom{2m_i}{m_i}4^{-m_i}\asymp\sqrt\tau$，每个平面给一。故 $\omega(\mathbf m)\asymp\tau^b$。在 $\omega(\mathbf m)d\sigma_{\mathbf m}$ 下用 Cauchy，由 (2) 得
$$
        \tau^b\sum_{\mathbf m}
              \mathbb E_{\Lambda_{\mathbf m;0}}
                       |g_I(x)-R_{2\tau m}(y)|\to0 .               \tag{3}
$$

## 从实场改回指定条数

用 $a$ 为全部 $m$ 条旧桥扣完时间后的实际余表，$p_j^a$ 为在余表上另开 $j$ 条指定同窗普通桥的质量。按[指定桥展开](many.md#结论)，
$$
 \begin{aligned}
        g_I(x)&=\mathbb E_{\mathcal P_m}
                      \left[e^{-x}\sum_{j\ge0}\frac{x^j}{j!}p_j^a
                                                   \,\middle|\,I\right],\\
   \frac{d\Lambda_{\mathbf m;j}}{d\Lambda_{\mathbf m;0}}(I)
          &=\frac{p_m}{p_{m+j}}
                    \mathbb E_{\mathcal P_m}[p_j^a\mid I] .
 \end{aligned}                                                      \tag{4}
$$
第一式中 $(k+1)$ 轴的场腿只能彼此连接，旧桥的匹配仍只在原来的块中。第二式直接先扣掉旧桥，最后忘去新桥，允许所有余表共用未归一质量。

若 $j,j+l\le (L+1)/\tau$、$l\tau\to0$，则
$$
      \mathbb E_{\mathcal P_m}|p_{j+l}^{a}-p_j^{a}|
         \le \frac{p_{m+j}}{p_m}
                 \mathbb E_{\mathcal P_{m+j}}
                            |p_l^{a'}-1|\to0 .                     \tag{5}
$$
其中 $a'$ 是再扣 $j$ 条后的余表，先在共同测度上取绝对值，最后用[余图撤场 (2) 的推论](../largefield/remainder.md#结论)。对 $m,j$ 一致。又
$\mathbb E_{\mathcal P_m}p_j^a=p_{m+j}/p_m\le1$。

取 $x=j\le L/\tau$，均值 $j$ 的 Poisson 条数与 $j$ 的差乘 $\tau$ 依概率趋零。用 (5) 处理差额及上述一次矩处理尾，得 $g_I(j)$ 与 $\mathbb E[p_j^a\mid I]$ 在 $\Lambda_{\mathbf m;0}$ 的一次均值下趋同。因此 (3) 的 $g_I(x)$ 可以换成后一项。$R_{2\tau m}(y)$ 只依赖 $\mathbf m$，换成该条件均值的期望至多将一次偏差增加一倍。$p_{m+j}/p_m$ 有固定正底，代 (4) 的第二式，得到对每个确定 $j$ 的 (1) 且对所取 $j$ 一致。

最后，(5) 同时给 $\Lambda_{\mathbf m;j}$ 随 $\tau j$ 的一致连续性，意思是任意 $\tau|j-j'|\to0$ 时，两律的变差趋零，对旧条数范围一致。用 $[0,L]$ 上固定有限网点先求和，再送网孔趋零，就可把上确界放到每个 $\mathbf m$ 之内。这完成 (1)。论证没有对给定伙伴的完整两端表作同样的声明。
