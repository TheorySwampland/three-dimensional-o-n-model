# 物理荷的两壁混合与向内分位数增长

**研究推导，待复核。** 沿用[真壁两端 (1)–(4)](wall.md)的几何、正制备及迭代极限。仅假设三维临界自由 XY 的不动磁聚点 $P$ 存在非平凡物理荷 $\chi$。用[未知读数的整面展开](radial.md)，给出两端荷插入下的混合。概率及平均都对**原格**壁计算，测试和阈值可随每个指标变化。

## 结论

取 $0<\kappa\le1$ 使在 $\mathcal K_{\bar\chi}$ 的径向能量 $(d,d+\kappa)$ 内无谱，$d=d_\chi=d_{\bar\chi}$。这个选择可由[物理有限带](../copy/purity.md)完成。令 $a$ 是 $S_s$ 上的 $[0,1]$ 值测试，$a_z$ 为其平移到 $S_{s,z}$ 的测试，$b$ 是 $S_R$ 上模至多一的测试。当 $|z|_\infty\le R/256$、$s\le cR$ 时，
$$
 \boxed{\qquad
   \left|\Pi_{s,z;R}(a_z b)-\mu_s(a)\Pi^{\rm out}_{s,z;R}(b)\right|
                      \le C(s/R)^\kappa+o(1).
       \qquad}                                                     \tag{1}
$$
常数可依赖 $P,\chi,\kappa$。在中心零还可将外边缘精确换为 $\mu_R$。这是一项对乘积测试一致的误差界。

对 $d<3$ 有更强的向内分布比较。任意 $\lambda>1$ 和 $\varepsilon>0$，有 $q_0>0$，对任意固定 $s/R\le q_0$，
$$
 \boxed{\qquad
             \mu_R\{F_R>M\}\,\mu_s\{F_s\le\lambda M\}
                                      \le\varepsilon+o(1)
                      \qquad(M\ge0).
       \qquad}                                                      \tag{2}
$$
因此在全部指标上可以真正比较两壁的中位数。任取每格归一 $\mu_r$ 后的中位数 $m(r)$，则在迭代超滤的大集合内
$$
                            m(s)\ge\lambda m(R).                    \tag{3}
$$
两端所用 $\epsilon,L$ 一致，$m(r)$ 是 $F_r$ 的中位数。对固定的有限尺度链可同时使用 (3)，不要求对数振幅有任何预先的宽度界。

## 在任一子事件上只留同一物理荷

将全部极限合为一个乘积超滤，外层依次为远点、缩宽，最内层为格距。真格标度律仍是同一份 $P$。读数
$$
           W=s^{-d}F_s a
$$
支在 $S_s$，由[两端上界 (3)](wall.md#两端)得 $m_{\lfloor sN\rfloor}(W)\le C s^{-d}$，按迭代上极限读。取[整面展开 (1)–(2)](radial.md#结论)的 $\rho=Bs$。在各个 $t\ge\rho$ 有
$$
      0\le\eta_t(W)\le \eta_t(Z_\epsilon(0))
                    =(2t)^{-d}L_t v_{\bar\chi} .                     \tag{4}
$$
不等式逐格为真，因为零面在小壁外，先把内点投到小壁即可。等号按迭代极限读，左槽取伴随，见[物理正底制备](../fixed/fusion.md#可选保正的制备)。整面超积内的序在物理空间上就是[两孔的角序](../cofinal/polar.md#实正锥与乘法)。该荷是一个可测集上的全部平方可积函数，故 $\eta_t(W)$ 只在 $\bar\chi$ 荷。由 $e^{-C}$ 单射及荷投影与 $L_{2t},C,D$ 对易，$x_\rho(W)$ 也只在该荷。

写
$$
       E_d x_\rho(W)=\rho^{-d}\,c_a v_{\bar\chi}.
$$
这是[底层的单重性](../fixed/cone.md#结论)。由 (4) 及 (2) 的展开，把 $t\to\infty$ 并在 $t^d L_t^*\eta_t(W)$ 上读极限，知 $0\le c_a\le1$，且
$$
   \|\eta_t(W)-c_a (2t)^{-d} L_t v_{\bar\chi}\|
                              \le C s^\kappa t^{-d-\kappa}
                                   \qquad(t\ge Bs).                 \tag{5}
$$

其系数恰为 $c_a=\lim\mu_s(a)$。为避免远点同读数一起变化，将 (2) 的 $Y$ 先换成另一固定距离 $L'>2Bs$ 处的同一归一远点，取 $L'$ 充分大。按[内壁的强对偶 (6)](exterior.md#作为内壁上的强对偶界)，在迭代极限后替换误差至多 $Cs/L'$。确实 $E_p[u_s |W|]\le C s^{-d}$，故该式可用于 $W$，即使它还保留对原 $L$ 的依赖。固定 $L'$ 的配对在时间 $L'/2$ 的镜面上用 (5)，右端由同一归一的 $\bar V$ 热向量给出。两端恰有同一个 $L_{L'/2}v_{\bar\chi}$，故配对为 $c_a+O((s/L')^\kappa)$。送 $L'\to\infty$ 即得所称系数。

## 真实外壁上的余项

置 $D_0=W-c_a Z_\epsilon(0)$。它的 $m_{\lfloor sN\rfloor}$ 仍至多 $C s^{-d}$，零层项的积分见[正核的真壁上盖](../fixed/bright.md#各个物理荷的真壁读数)。用第三轴向上的单镜，(5) 给远端 $t\ge Bs$ 的反射范数上盖。对 $2s\le t<Bs$，该范数由正转移的单调性和 (4) 的上界直接得 $C s^{-d}$，只用 (4) 中的逐格比较，无需把 $W$ 的展开用在此次较短的时间。各处允许镜距在固定紧段内随指标变化，可先在略小于极限的固定镜距处作上盖，再利用正时间连续性。取 $r\ge 2Bs$，用[任意幂传递 (11)](../screen/crossbox.md#任意幂的传递)，取 $\alpha>d+\kappa$，得
$$
        \lim m_{\lfloor rN\rfloor}(D_0)
                                     \le C s^\kappa r^{-d-\kappa}.  \tag{6}
$$
格距送零后这一式仍在自由盒壁的范数中，尚未做外端试验。

将 $D_0$ 平移至 $z$，取 $r=R/32$，缩小结论中的 $c$ 使 $r\ge2Bs$。在 $Q_{4R}$ 中先换作该处的 $r$ 壁预测，再切出以 $z$ 为中心的四倍 $r$ 盒。对 $S_R$ 的任意有界测试，四倍小盒切口处有固定的正比例余量，故 (6) 给
$$
        \lim m_{\lfloor RN\rfloor}(D_0(\cdot-z))
                                     \le C s^\kappa R^{-d-\kappa}.
$$
这里平移记号表示整个读数的位置从中心零改到 $z$。由 $G_R\le C u_R$，与 $R^d G_R b$ 配对即得 (1)，因 $W$ 的平移正是 $s^{-d} F_{s,z}a_z$，而 $Z_\epsilon(z)$ 与外壁配对时可先还原 $s^{-d} F_{s,z}$。

## 两端同时取分位数

在[互斥小盒 (6)](wall.md#互斥与振幅比)的联合律 $\mathbb Q$ 中，取 $b=\mathbf1_{\{F_R>M\}}$，$a=\mathbf1_{\{F_s\le\lambda M\}}$。按 (1) 和[外壁移位 (4)](wall.md#移动一个端点)，有
$$
  \begin{aligned}
       \mu_R(b)\mu_s(a)
       &\le \mathbb Q\{F_R>M,\ F_i\le\lambda M\}
                         +C(\delta+(s/R)^\kappa)+o(1)\\
       &\le C\big(\lambda\delta^{-3}(s/R)^{3-d}
                              +\delta+(s/R)^\kappa\big)+o(1).
  \end{aligned}
$$
先取小的 $\delta$ 再令 $s/R$ 充分小，得到 (2)。若 (3) 失效，则在违例格上选 $m(s)/\lambda<M<m(R)$，左端至少 $1/4+o(1)$，固定 $\varepsilon<1/4$ 即矛盾。

(3) 只比较同一真实格列中的不同物理半径。每格中位数有限，但它们随格距消失均趋于无穷，还不能直接选取覆盖整条无限伸缩轨道的最小值。若能在一列邻近场的各行上以有限分位数实现这些极限估计，便可在整行尺度上取接近下确界的一点，再向外一步比较。临界 $d=3$ 时，上述计数本身亦未给出严格增长。
