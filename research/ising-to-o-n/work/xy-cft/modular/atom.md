# 单点能量分量的四次和消失

**研究推导，待复核。** 采用[分离横区的固定代数](fiber.md)和[外楔交的质量坐标](../atlas/causal.md#三种半径)。沿用 $p=P_v$，$k=P_y$，$Y=-i\partial_k$，物理质量 $\mathsf M$。这里不要求外楔交的零半径部分为零。

## 测度集中于单点的投影

设 $\mathcal M=M(W)$。记 $E_I$ 为 $\mathcal M$ 到 $\mathcal M_I$ 的保真空条件期望，由[固定子空间 (1)](fiber.md#结论)的平均给出。它正、保幺、保伴随、对 $\mathcal M_I$ 双侧线性，且
$$
           E_I(X)\Omega=P_I X\Omega,\qquad
           P_I=\mathbf1_{\{0\}}(p_{I^c}).
$$
它和真空模群 $\sigma_t(X)=\Delta_W^{it}X\Delta_W^{-it}$ 交换，因模群保持 $\mathcal M_I$ 和 $\mathcal H_I$。对模整解析元也和复参数值交换。横区相交只在端点时仍有代数对易及真空乘积式，可先将右区平移任意小正数再取极限。任意有限族内部互不相交的区间有相同的乘积性质，按顺序把一端外的其余各段都放到单个区间里即可。

令
$$
    \Pi=\mathbf1_{\{p>0,\,\widehat R=0\}},\qquad
    \widehat R^2=p^{-1}\int(y-Y)^2d\mu(y).
$$
这是只取光面能量测度为非零单点测度的投影。任一固定端点 $a$ 都有 $\mu(\{a\})=0$ 作为算子成立。确实在 $p$ 的有界谱带，任意固定向量上这些期望随 $a$ 连续，由横向平移协变得到，而在任意有限个点上之和有共同上界。

取固定有界闭区间 $K$，令 $\mathcal P_n$ 为它的第 $n$ 次二进等分。对有界、中心化、自伴的模整解析元 $X\in\mathcal M$，记
$$
       Z_I=E_I(X),\qquad S_n=\sum_{I\in\mathcal P_n} Z_I.
$$
则
$$
 \boxed{\begin{aligned}
          S_n\Omega &\longrightarrow \mathbf1_K(Y)\Pi X\Omega,\\
       \sum_{I\in\mathcal P_n}\omega(Z_I^4)&\longrightarrow 0 .
 \end{aligned}}                                                     \tag{1}
$$
第一行对任意中心化 $X$ 都成立，因为在真空正交补上各 $P_I$ 互相正交，其和递减到整个非零测度只支在 $K$ 内某一点时的投影。下面证明第二行，关键是两个原子分量夹住一份普通磁算子时的物理谱约束。

## 两端都在窄横区

对任意 $\eta,\xi\in\Pi\mathcal H$，置 $\eta_I=\mathbf1_I(Y)\eta,\ \xi_I=\mathbf1_I(Y)\xi$。令 $A$ 为对全部时空平移都范数连续的有界算子，定义 $\alpha_v(t)=\operatorname{Ad}e^{itp}$。则对每个固定实 $t$，
$$
      \sum_{I\in\mathcal P_n}
          |\langle\eta_I,(A-\alpha_v(t)A)\xi_I\rangle|
                                      \longrightarrow0 .            \tag{2}
$$
因两端的平方和有界，可以先用 Fourier 变换紧支的 Schwartz 近似恒等核平滑 $A$ 的全部平移，做到联合能动量转移有界，即两端联合谱点的
$$
             |\Delta p|,\quad |\Delta k|,\quad
             |\Delta q|,\quad q=P_u=\frac{k^2+\mathsf M^2}{4p}
$$
均至多 $L$，超出者间的配对为零。这里和下文的谱支撑可先把两端截在联合谱紧集，按小立方体分割，用代表点代入平移相位，再由测试函数的 Fourier 积分取极限。这样也说明只要求上界，并未要求一般有界算子具有可积的动量核。

在 $\eta_I,\xi_I$ 上再投到 $c\le p\le C,\ \mathsf M\le C$。误差的平方和可任意小，因这组投影和 $Y$ 交换，且原向量在 $p>0$ 上。这里不要求物理质量和 $\Pi$ 交换。再去掉 $|k|\le N$ 的部分。由于 $Y$ 支撑的长度为 $|I|$，由带值 Fourier 变换的 Cauchy 不等式，
$$
        \|\mathbf1_{\{|k|\le N\}}\eta_I\|^2
                       \le N |I|\,\|\eta_I\|^2/\pi .
$$
故固定 $N$ 时费用趋零，另一端相同。

记上述高频谱带的投影为 $F_N$。在允许配对的两端有
$$
                   |p-p'|\le C_{c,C,L}/N\qquad(N>2L+1).
$$
从 $k^2+m^2=4pq$ 减去另一份，利用 $q\ge k^2/(4C)$、$|k^2-k'^2|\le L(2|k|+L)$ 即得。于是 $t\mapsto\alpha_v(t)(F_N A F_N)$ 的弱 Fourier 支撑限于这一小区间。用带宽同阶的光滑 Fourier 截断在此段上恒等于一，反变换的导数 $L^1$ 范数为 $O(1/N)$。故
$$
           \|F_N(A-\alpha_v(t)A)F_N\|
                           \le C_{c,C,L}|t|\|A\|/N.
$$
先取细分极限再令 $N\to\infty$ 即得 (2)。

## 平方和的强极限

先说明为何下面的向量有强极限，
$$
              R_n=\sum_{I\in\mathcal P_n}
                           (Z_I^2-\omega(Z_I^2))\Omega .             \tag{3}
$$
对任意固定的中心化有界 $B\in\mathcal M$，令 $B_n=\sum_I E_I(B)$。$B_n,B_n^*$ 的每一固定阶真空矩对 $n$ 一致有界。展开乘积，按区间标号的相同与否分组。单次出现的标号由中心化和独立性消失。出现 $j\ge2$ 次的同一标号，其组的期望绝对值至多为
$$
      \|B\|^{j-2}\big(\|P_I B\Omega\|^2+\|P_I B^*\Omega\|^2\big).
$$
这里对首尾用 Cauchy 不等式即可。各组分别求和有共同上界。

模解析性给 $S_n'\in\mathcal M'$，满足 $S_n'\Omega=S_n\Omega$，并且 $S_n',S_n'^*$ 也有相同的一致矩界。取
$$
           S_n'=J_W\sigma_{-i/2}(S_n^*)J_W ,
$$
用 Tomita 关系即得。由于 $E_I$ 与模群交换，上段适用于固定的 $\sigma_{-i/2}(X^*)$，故有该界。

下面 $S_n^2\Omega$ 是 Cauchy 列。置 $D=S_n-S_m$，则
$$
            (S_n^2-S_m^2)\Omega=S_n D\Omega+S_m' D\Omega .
$$
对第一项用
$$
       \|S_n D\Omega\|^2
             \le\|D\Omega\|\cdot\|S_n^2(S_n'-S_m')\Omega\| .
$$
第二因子一致有界，因为对 $j=n,m$，其分量的平方至多为
$\|S_n^4\Omega\|\cdot\|S_j'^*S_j'\Omega\|$，由两边对易得到。对第二项同样用
$\|D\Omega\|\cdot\|S_m'^*S_m'D\Omega\|$
及两边的矩界。由 (1) 第一行得证。

减去所有不同区间的交叉项时也有强收敛。固定第 $k$ 层的粗分割，$n>k$。来自两段不同粗区间的部分，对每一对粗段取各自细段和的乘积。由 (1) 第一行和两粗段真空乘积的等距性，这部分强收敛。来自同一粗段内两不同细段的全部交叉项，因不同无序对给正交向量，其范数平方至多为
$$
             2\sum_{D_0\in\mathcal P_k}\|P_{D_0}X\Omega\|^4 .
$$
的确同一粗段内所有细段的平方范数之和至多为粗段本身的平方范数。右侧随 $k\to\infty$ 趋零，因为 $\max_{D_0}\|P_{D_0}X\Omega\|\to0$。否则用有限分支的嵌套子列得到非零测度必须支在某一固定点的正权，矛盾。故交叉项有强极限。最后 $\sum_I\omega(Z_I^2)=\|S_n\Omega\|^2$ 收敛，证得 (3) 有强极限。

## 把强极限测为零

在模整解析元上有
$$
              \omega(AZ_I^2)=\omega(\sigma_i(Z_I)A Z_I).
$$
这是模 KMS 式，只要求 $Z_I$ 解析。将 $A$ 换成 $A-\alpha_v(-t)A$，其中 $t\ge0$，$A\in\mathcal M$ 对时空平移范数连续。配对 (3) 时减均值的标量项消失。余下的是
$$
     \sum_{I\in\mathcal P_n}
       \left\langle P_I \sigma_i(X)^*\Omega,\,
           (A-\alpha_v(-t)A)P_I X\Omega\right\rangle .
$$
因 $\sigma_i(X)^*\Omega$ 和 $X\Omega$ 都正交于真空，两边可分别用
$\mathbf1_I(Y)\Pi$
代替 $P_I$，由 (1) 第一行，误差平方和趋零。现在 (2) 给出极限为零。

这些平移差的伴随作用于 $\Omega$ 张成真空正交补的稠密子空间。先取楔内局部算子并用小支撑的光滑时空平移作平均，可在 $A^*\Omega$ 上得到稠密集。对这些向量取差，再用 $\ker p=\mathbb C\Omega$ 即得。因 $R_n\perp\Omega$，其强极限只能为零。由各区间真空乘积式，
$$
             \sum_I\omega(Z_I^4)
                =\|R_n\|^2+\sum_I\omega(Z_I^2)^2\longrightarrow0 .
$$
这完成 (1)。此结论容许非零的二次和，并未排除单点能量扇区。
