# 在同一份有限维响应中选择不可再缩小的幅度

**研究推导，待复核。** 取[全三次真实表示](pillar.md#不使用单端距离的公式)的实际窗口，$L=\log(e/d)$。允许 $d_{2,a}(j)\le d e^{\lambda |j|}$，$\lambda\to0$。确实在预定任意固定倍的 $L$ 上，可先用 $d^{1-o(1)}$ 代替 $d$ 作该页证明，最后再除原来的 $d$。令 $\nu_j=(p_j-q_j)/d$。在 $|j|\le c_0 L$ 内，取共同的真实角列和私人初端，记
$$
         \mathcal M(v)_j f=
                     \mathcal D_j^{(q)}(\mathfrak T_{3;j:0}v) f ,
        \qquad
    \|G\|_{\rm obs}
      =\sup_{\substack{|j|\le c_0 L,\ n\ge1\\
               \operatorname{supp} f\subset B_n,\ \|f\|_\infty\le1}}
          e^{-|j|}(1+n)^{-C_*}|G_j f| .
$$
$C_*$ 固定足够大。需覆盖该页及[再次表示 (5)](rod.md#换成一条完整物理向量)的各多项式。下文选取各个固定几何参数不依赖 $C_*$。在任何另取的 $j$ 层平移应用时，都重新以该层为中心。$\|\mathcal M\|$ 一致有界，$\|\nu\|_{\rm obs}\le C$，且存在 $|v^{\rm old}|=e^{o(L)}$ 的上盖，使 $\|\nu-\mathcal M(v^{\rm old})\|_{\rm obs}\le e^{-c L}$。这些都是直接由前述真实表示、每步换基与逆为 $1+o(1)$ 及距离得到。

## 两种情形

沿任一超滤，至少有以下一种情形。

1. 有有界的实向量列 $v$ 满足 $\|\nu-\mathcal M(v)\|_{\rm obs}\to0$。
2. 有一列 $\ell\to\infty,\ \ell=o(L)$，$A=e^\ell$，存在 $|v|=A$ 使
$$
     \|\nu-\mathcal M(v)\|_{\rm obs}\le e^{-l_*},
             \qquad l_*/\ell\to\infty .
$$
而在同一族上，凡 $\|\nu-\mathcal M(v')\|_{\rm obs}\le e^{-l'}$，$l'/\ell\to\infty$，均有 $|v'|\ge c A$。

证明只用一份有限维空间。在像空间的单位球中取使体积最大的基，以此基上的欧氏范数代替像上的范数，两者至多相差维数的固定倍。确实每个单位球向量的所有坐标模至多一，否则可增大体积。将 $\mathcal M$ 对该欧氏范数作奇异值分解，维数沿超滤固定，去掉核。记旧系数为 $a_i$，奇异值为 $\sigma_i>0$，$b_i=\sigma_i a_i$ 有共同上盖。先只保留 $b_i$ 极限非零的项。若相应 $a_i$ 全有界，已有第一项。否则取 $l=\max\log^+|a_i|\to\infty$，把 $\log^+(1/|b_i|)=O(l)$ 的项全部加入，再对新清单重算 $l$。只须至多维数次。取最终清单的系数向量 $v$，则 $\ell=\log|v|=l+O(1)$。其余各项皆比 $e^{-M\ell}$ 的任意固定幂小。取适当的 $l_*$ 得第二项前半。若换成 $v'$ 仍有该项所列精度，逐个所留坐标上的相对误差必趋零，故有后半。像为零时直接用第一种情形。

## 第二种情形有一段任意缓慢加长的实际窗口

在第二种情形下把距离单位改为 $\widetilde d=A d$，相应得分和泛函都再除以 $A$。有
$$
              \ell\ll J\ll H\ll l_*,L,\qquad
                  \log H=o(\ell).
$$
本页起 $\ll$ 表左侧与右侧的比趋零。$J$ 可取整数，以下把第 $-J$ 层称为起点。$H/\ell$ 可取充分缓慢趋于无穷，在所需固定倍 $H$ 的窗口有
$$
  d_{2,a}(j)/\widetilde d\le e^{-\ell+o(\ell)},\qquad
  \|\mathfrak T_{3;j:i}^{\pm1}\|\le e^{o(\ell)} .
$$
这是因为 $\lambda\to0$ 且真实换基每步趋于单位。由第二项的近似及 $\|\cdot\|_{\rm obs}$，在这些层逐个去掉 $e^{-|j|}$ 权以后的误差仍小于 $e^{-M H}$ 的每个固定幂，盒权照付。因此[局部增量的表示 (1)](repulse.md#所需的表示和截断)适用，其 $X_j$ 由 $v/A$ 的真实传递取得，所用自由一阶至多 $e^{o(\ell)}$。对粗层同样成立。得到[同外圈代表 (1)–(2)](ribbon.md#结论)及[三以下层 (1)](rung.md#一格中若有伸长的分量)的一份起点 $T$，居中且不变，满足
$$
 \boxed{\begin{aligned}
       &\|T\|_\infty\le e^{C H},\quad
       \|T\|_2 + m_{r_0}(|T|)+r_0+|\Lambda_3 T|\le e^{o(\ell)},\\
       &|\Lambda_{0<p<3}T|\le e^{-cH},\\
       & E_{w,w'}\left|2\widetilde g_\Lambda(w)-2\widetilde g_\Lambda(w')
          -\sum_{i\in B_{3R}}(T_i(w)-T_i(w'))\right|\le e^{-cH}.
 \end{aligned}}                                                       \tag{1}
$$
$\widetilde g$ 用 $\widetilde d$，$r_0$ 也覆盖支撑。末行适用于 $R$ 超过起壁的固定大倍数、至 $e^{y_1H}$，余量可固定。

说明这里各个小量的同时选择。先在 $H=m\ell$，$J=\lfloor\sqrt m\,\ell\rfloor$ 逐个固定整数 $m$ 工作，直至得到 (1)。原有的 $e^{o(H)}$ 此时都是 $e^{o(\ell)}$，各个严格固定指数由同一几何和同一 $x$ 给出。可沿超滤要求这些正对数至多 $\ell/m$，$H/\min(l_*,L)\le1/m$、$\log H<\ell/m$ 等有限多项。取当前最长合格前缀，得共同的 $m\to\infty$。可再包含任意可数个固定幂或逐个所用配置，不要求磁律有预定收敛速度。

## 较低的替代不能使三次行过小

设 $B$ 在该起点满足[较低代表 (1)](rod.md)的条件，以 $h=C_0 J$ 使用，$C_0$ 选足够大的固定数。特别，若 $B$ 仍有 (1) 首行的上盖、$\widetilde q|B-T|\le e^{-\omega(J)}$，即负对数除以 $J$ 趋于无穷，就适用。这里 $\widetilde q$ 指起点的 $q$，换算 $\widetilde d$ 不改变它。则
$$
                   \boxed{\qquad |\Lambda_3 B|\ge e^{-o(\ell)} .\qquad}     \tag{2}
$$
确实取[再次表示 (5)](rod.md#换成一条完整物理向量)的 $\gamma>0$ 充分小固定，令 $C_0=2\log b/(3\gamma)$，则该式的粗层包括原中心及其前后 $\lfloor J/4\rfloor$ 个位置。要求 (1) 的替换误差至多 $e^{-h}$ 已足够。乘回 $A$ 后，$v'=A\mathfrak T_{3;0:-J}\Lambda_3 B$ 在这些位置给出误差 $e^{-c' J}$ 乘盒权。其余位置由 $\nu$ 的距离、$\mathcal M$ 的多项式上盖及 $|v'|\le A e^{o(\ell)}$ 直接用时间权压到 $e^{-c'' J}$。所需 $C_*$ 可以在整个选列以前给定，因为 (5) 的盒幂只由固定的 $x$、通道、原幂及此处 $\gamma$ 等确定。第二种情形给 $|v'|\ge cA$，换基逆上盖即得 (2)。
