# 有序长柱的固定荷能量对球面本征值渐近凹

取[固定荷首态](direction.md)的三维零场周期截面，$A=L^2$，时间无限。设 $m=m_*(\beta)>0$，$c_j=j(j+N-2)$，$E_j=\log(\lambda_0/\lambda_j)$，$j$ 非负整数。以下为研究证明，待复核。

## 结论

固定有限整数 $N\ge3$，固定 $q\ge1$，$\theta_j$ 是非负整数上的有限支撑概率表，且 $\sum_j\theta_j c_j\le c_q$。则
$$
             \boxed{\qquad
                \limsup_{L\to\infty} A
                   \left(\sum_j\theta_j E_j-E_q\right)\le0 .
                    \qquad}                                         \tag{1}
$$
特别地，沿任一共同收敛子列记 $e_j=\lim A E_j$。由[有限截面的荷凸性](../../continuity/charge-face.md)及[球面谱界 (1)](spectrum.md)，$e_j$ 对 $j$ 凸，对 $c_j$ 作分段线性插值则凹。因此
$$
  \begin{aligned}
       0 &\le e_{j+1}-2e_j+e_{j-1}\le 2e_j/c_j
                          \le 1/(\beta m^2),\qquad j\ge1,\\
       \frac{e_{j+1}-e_j}{2j+N-1}
         &\ \downarrow\ \lim_{k\to\infty}\frac{e_k}{c_k}
                 \in[1/(2\rho),1/(2\beta m^2)] .
  \end{aligned}                                                      \tag{2}
$$
$\rho$ 为刚度。事实上后一行左侧是相邻割线斜率，至多为前面从零起所有割线的加权平均。乘回两段长度，得前一行。这里先在每个固定荷上取极限，还没有认定后一行极限就是区间左端。

[只看首态向量的升阶](spectrum.md#三在更高的起始阶上升阶)要求同奇偶且有全锥 Lipschitz 常数。这里用真实层均值定位到小球冠，既能改变奇偶，又能同时取多个目标阶，代价只使用球谐的切向微分。$N=2$ 时若支撑只含 $q$ 的倍数，(1) 也成立，见末节。

## 球冠上的同时变换

按[层转移及球谐记号](direction.md#一层转移与方向的读数)，在第 $q$ 阶取实向量 $F$，以 $\pi$ 表示真空层概率，$(s,s')$ 为平稳相邻层，$M$ 为层均值，$n=M/|M|$，在零处任选。设 $\mathcal D$ 为相邻层差的二阶均值的一半。则
$$
 \begin{gathered}
       \pi|F|^2=1,\quad \mathcal D(F)=1-e^{-E_q}=O(1/A),\\
       |M|\to m,\qquad
       \operatorname{dist}\big(F/|F|,\{\pm v_q(n)\}\big)\to0
                  \quad\text{依 }|F|^2\pi\text{ 概率}.
 \end{gathered}                                                       \tag{3}
$$
最后两项为该文 (3)、(8)。在各阶评价向量的直和上取
$$
              v(n)=\big(\sqrt{\theta_j}v_j(n)\big)_j,
                   \qquad v_0(n)=1 .
$$
固定 $\epsilon>0$。在任一半径足够小的球冠上，
$$
                   t v_q(n)\longmapsto t v(n),\qquad t\in\mathbb R
$$
的 Lipschitz 常数至多为 $1+\epsilon$。确实令 $p_j(n\cdot n')=v_j(n)\cdot v_j(n')$，则 $p_j(1)=1$、$p_j'(1)=c_j/(N-1)$。两半径同号时用 $(1-\sum\theta_j p_j)/(1-p_q)$ 在一处的极限，异号时改用 $(1+\sum\theta_j p_j)/(1+p_q)$，后者趋于一。两种情形都保留半径绝对值之差的平方。半径大小的选择只依赖 $\epsilon,q,\theta,N$。

在 $|M|=m$ 的邻域上按方向取有限张这样的球冠。取光滑非负单位分解 $\chi_i(M)$，第 $i$ 项的支撑在对应的开方向锥内，另加一个在该邻域内为零的补项。对每张球冠作[保常数延拓](spectrum.md#三在更高的起始阶上升阶)，得到定义在整个 $\mathcal H_q$ 上的 $G_i$，补项取零。令
$$
                  G(w,M)=\sum_i\chi_i(M)G_i(w).
$$
在第一变量上它仍为 $(1+\epsilon)$-Lipschitz，且 $G(0,M)=0$，在第二变量上 Lipschitz 常数至多为 $C_\epsilon |w|$。当 $|M|$ 充分接近 $m$，它在 $w=t v_q(n)$ 上给出精确的 $t v(n)$。按正交群平均 $G$，即同时旋转两个输入再将输出转回，得到协变映射 $\bar G$，这些性质不变。

还需要第二变量上更小的误差。对 $w\ne0$ 写
$$
         b(w,M)=\big||M|-m\big|
              +\operatorname{dist}(w/|w|,\{\pm v_q(n)\}).
$$
存在固定 $\delta>0$，当 $\big||M|-m\big|<\delta$ 且 $|M-M'|<\delta$ 时，
$$
    |\bar G(w,M)-\bar G(w,M')|
         \le C_\epsilon |w|\, |M-M'|\, b(w,M).                        \tag{4}
$$
实际上单位分解有有限张，支撑在所取开锥内，故满足小量条件时，在任一输入处非零的项都能使用原方向 $n$。在 $G_i(w)$ 中减掉共同的 $\pm |w|v(n)$，符号取使距离最小的一支，按 $\chi_i$ 的差求和即得。再作群平均即可。$|M|$ 离 $m$ 较远时，用普通 Lipschitz 界即可付给 $b/\delta$。

## 控制换球冠的能量

设 $U(s)=\bar G(F(s),M(s))$。由 (3) 及第一变量 Lipschitz 界，各阶分量满足 $\pi |U_j|^2\to\theta_j$。对一对相邻层，在比较两值时，先选 $|F|,|F'|$ 中较小的那个作固定第一变量来改变 $M$。因此由 (4)，
$$
 |U-U'|\le(1+\epsilon)|F-F'|
   +C_\epsilon \min(|F|,|F'|)\, |M-M'|
           \big(b(F,M)+b(F',M')+\mathbf1_{\{|M-M'|\ge\delta\}}\big).
                                                                    \tag{5}
$$
零值处的 $b$ 任取有界值。右侧第二项的平方均值是 $o(1/A)$。为此用[时间差的高斯核估计](neutral.md#一余轴的时间差)，在整个层空间、转移按真空归一、两端取 $|F|\psi_0$，得到
$$
      \mathbb E\big[|F||F'|\, A^2|M-M'|^4\big]\le C .
$$
由于 $\min(|F|,|F'|)^2\le |F||F'|$，先以较小值的平方乘权，再对 (5) 第二项的平方用 Cauchy。两个 $b$ 的四次矩均按 (3) 趋零，指标项由上式控制。这一选择不要求估计 $|F|^2$ 单边乘权后的层差四阶矩。

每个分量是 $j$ 次球谐表示的协变向量。因此按[协变测试的变分界](spectrum.md#二从一阶升到任意阶)，
$$
    \sum_j (1-e^{-E_j})\pi|U_j|^2
       \le\mathcal D(U)\le (1+\epsilon)^2(1-e^{-E_q})+o(1/A) .
$$
支撑固定，所有用到的 $E_j=O(1/A)$。先送 $L$ 再送 $\epsilon$ 即证 (1)。

## 圆周上的倍数

若 $N=2$ 且 $j=k q$，取复值首态商 $F=|F|e^{\mathrm i\phi}$。直接将 $F$ 换成分量为 $\sqrt{\theta_{kq}}|F|e^{\mathrm i k\phi}$ 的向量。此映射在全平面上为一阶 Lipschitz 压缩，因为 $\sum_k k^2\theta_{kq}\le1$ 且 $1-\cos(k u)\le k^2(1-\cos u)$。各分量的平方范数恰为 $\theta_{kq}$，荷为 $kq$，故有限截面已经有
$$
              \sum_k\theta_{kq}(1-e^{-E_{kq}})
                            \le 1-e^{-E_q}.
$$
这一步不含一般圆周的相邻荷插值。[有偏移的层差](spacing.md)另给包括圆周在内的二阶上界。
